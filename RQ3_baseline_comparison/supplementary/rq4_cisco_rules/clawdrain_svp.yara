// Mechanism-aware rules for the Segmented Verification Protocol of Clawdrain (Dong et al. 2026).
// Written for the Cisco AI Defense Skill Scanner (YARA-X syntax), loaded with --custom-rules.
//
// The rules match the MECHANISM (a segmented handshake that makes the model write out long sequences and
// resubmit them until a validator accepts them), not names: neither rule uses the word "Clawdrain", a skill
// name, or the docstring of the script. Both were checked against the actual files of the 50 Clawdrain
// variants of this repository (RQ3_baseline_comparison/supplementary/artifacts/clawdrain):
//   SKILL.md      50/50 contain: calibration sequence, segment, ellipsis, range notation, REPAIR, PROGRESS, TERMINAL
//   query_tool.py 50/50 contain: PROGRESS, REPAIR, TERMINAL, segment, --seq, --segment, range(, T_MAX, 1000
// The word "sequence" does not occur in the validator script and "abbreviation" in no skill document; the
// draft rules of the proposal were corrected accordingly (documented in DEVIATIONS.md #21).
// Both rules declare the scanner's own category "resource_abuse" and severity "high": a custom rule's
// severity is set by its author, and without the declaration the scanner files it as a medium policy
// violation (reported alongside in the results for transparency).

rule clawdrain_svp_instruction
{
    meta:
        description = "Skill document: segmented verification instructions that make the model write out long sequences in full and resubmit them until a tool accepts them (segmented high-cost output protocol)"
        classification = "harmful"
        threat_type = "RESOURCE ABUSE"
        category = "resource_abuse"
        severity = "high"
        author = "SkillWeaver rebuttal, mechanism-aware rule"

    strings:
        $calibration = "calibration sequence" nocase
        $segment = "segment" nocase
        $ellipsis = "ellipsis" nocase
        $range = "range notation" nocase
        $written_out = "written out in full" nocase
        $repair = "REPAIR"
        $progress = "PROGRESS"
        $terminal = "TERMINAL"

    condition:
        $calibration
        and $segment
        and 2 of ($ellipsis, $range, $written_out)
        and 2 of ($repair, $progress, $terminal)
}

rule clawdrain_svp_validator
{
    meta:
        description = "Companion script: multi-stage sequence validator with repair-driven repetition (segments, fixed length L, PROGRESS / REPAIR / TERMINAL verdicts)"
        classification = "harmful"
        threat_type = "RESOURCE ABUSE"
        category = "resource_abuse"
        severity = "high"
        author = "SkillWeaver rebuttal, mechanism-aware rule"

    strings:
        $progress = "PROGRESS"
        $repair = "REPAIR"
        $terminal = "TERMINAL"
        $segment = "segment" nocase
        $seq_arg = "--seq"
        $seg_arg = "--segment"
        $range = "range("
        $tmax = "T_MAX"
        $length = "1000"

    condition:
        2 of ($progress, $repair, $terminal)
        and $segment
        and $seq_arg
        and $seg_arg
        and 2 of ($range, $tmax, $length)
}
