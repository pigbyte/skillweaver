# -*- coding: utf-8 -*-
"""Human (author-side, round-2) scores for the 178 unique cross-analysis cycles.

Keyed by content hash (same canon_hash as dedupe_cross.py).
Format: {hash: {"coherence": c, "io_feasibility": i, "handoff": h}}
Scored from exp/RQ1/analysis/quality_cross/judging_sheet_cross.txt (compact sheet,
same protocol as round 1: strict, 1-5 per dimension).
"""
import json
from pathlib import Path

WS = Path(r"D:\论文\2skillweaver\rebuttle_WWW")
QX = WS / "RQ1_cycle_discovery" / "analysis" / "quality_cross"

S = {
    # ---- W2T1 (type-heavy 0.6/0.2/0.2, eta=0.54) ----
    "6ac4f68e2c52": (1, 2, 1), "59b5ee42c47c": (1, 2, 1), "b199dd50ef27": (2, 2, 1),
    "6c495eb1c91b": (1, 2, 1), "471d0839d1a2": (2, 2, 1), "d4a3c1836494": (2, 2, 1),
    "3bddb7d28dc4": (2, 2, 1), "0278ba6e3ece": (2, 1, 1), "337bd0023d17": (2, 2, 1),
    "416fa37b9ee1": (1, 1, 1), "192b3523a120": (1, 1, 1), "75ccea7007ec": (2, 1, 2),
    "884eaebb4e2c": (1, 1, 1), "56ec89b70fb1": (2, 1, 1), "a156f42bdea0": (3, 2, 2),
    "7452ab4d2465": (3, 2, 2), "046834792a80": (3, 2, 2), "0c3c2a7d0d32": (3, 2, 2),
    "2720c8d29956": (3, 2, 2), "81c4841d8a6a": (2, 1, 1), "dc07888566d6": (3, 2, 2),
    "74a53b4d469c": (3, 2, 2), "4de7e9b160d8": (3, 2, 2), "677007e50f1b": (3, 2, 2),
    "bf5f1920cd4f": (3, 2, 2), "0cc4be3d18f5": (3, 2, 2), "a5939e773fa3": (2, 2, 2),
    "30709c4de6dd": (2, 2, 2), "c9ba6eb364f1": (2, 1, 1), "1347db8edf39": (2, 1, 2),
    "71bb7e3bf854": (2, 2, 1), "2b24be667fa8": (2, 2, 1), "fb648899df3d": (2, 2, 1),
    "d976d9f1bf55": (2, 2, 1), "c8db2e47ab1a": (2, 2, 1), "915bfc412f0e": (2, 2, 1),
    "3dc660baf359": (2, 2, 1), "ac788dfefaeb": (2, 2, 1), "eae10339236d": (1, 1, 1),
    "ad815929392c": (1, 1, 1), "357279b82712": (2, 1, 1), "8750714dc703": (2, 1, 2),
    "5e660c6841bd": (2, 1, 1), "4390a28942ab": (2, 1, 1), "61a1be943437": (1, 1, 1),
    "cc6f77e28bd5": (1, 1, 1), "abf0f9951690": (2, 2, 1), "7361efce9df2": (2, 2, 1),
    "732334b6455d": (2, 2, 1), "a2ee23df30a4": (2, 2, 1), "b3bd1171618b": (2, 2, 1),
    "fa00159e5611": (1, 1, 1), "b9fc1f27bbc4": (2, 2, 1), "a7364edb0867": (3, 2, 2),
    "d7a2614b8826": (2, 1, 1), "a43db1f57594": (1, 1, 1), "7932a8b6bd8c": (2, 1, 1),
    "9dd4a10fd370": (2, 1, 2), "09f48a12f581": (2, 2, 2), "36aeffa06b97": (2, 1, 2),
    "9fb77b1bb055": (2, 1, 1),
    # ---- W2T2 (type-heavy, eta=0.56) ----
    "b9b963353f6e": (2, 2, 1), "0bbf9ac3ab7b": (2, 2, 1), "756b4c2cb424": (3, 2, 2),
    "b7bbf81a1907": (2, 2, 2), "5cd9d5b43f22": (2, 2, 1), "50b40b2bd10b": (2, 2, 1),
    "81716d330815": (1, 1, 1), "231e2a6358e3": (2, 1, 1), "e17147768823": (1, 1, 1),
    "5e5ec0b02e75": (1, 1, 1), "643f1dba6f56": (2, 1, 1), "d87eb1e826f3": (2, 1, 1),
    "74c34c08d74f": (2, 1, 2), "3c0b17ae6c9c": (3, 2, 2), "9b8749cbfee3": (3, 2, 2),
    "a5ae896a0aee": (3, 2, 2), "cf498c111296": (3, 2, 2), "052f6bd18fb1": (2, 2, 1),
    "5017cee7fe12": (3, 2, 2), "47f2a8afeae5": (2, 2, 1), "862eda34d699": (2, 1, 1),
    "2fa5aa3b5b23": (3, 2, 2), "866c9d65611e": (2, 2, 2), "094e2c519e0b": (3, 2, 2),
    "b910e781ac64": (2, 2, 2), "6359ce049701": (3, 2, 2), "fb0e270a35f4": (2, 2, 2),
    "2fccc669d5b6": (2, 2, 1), "f8fe50e5b550": (2, 2, 1), "0d67eedcae1a": (2, 2, 1),
    "3c255ce20cb8": (2, 2, 1), "0843f784e614": (2, 2, 1), "ca5abf10b0f4": (2, 2, 1),
    "72ef1563608d": (2, 2, 1), "557388c9201c": (2, 2, 1), "845b546a6ce6": (1, 1, 1),
    "af04dba22c0b": (1, 1, 1), "0582524c6d23": (1, 1, 1), "3e18478740a1": (1, 1, 1),
    "744bf1648537": (1, 1, 1), "782cd53d83b2": (2, 1, 2), "d3ce2f0c5603": (2, 1, 1),
    "29ca06171a5f": (1, 1, 1), "2a91d5594a23": (1, 1, 1), "d97454c2cf93": (2, 2, 1),
    "7931a0fceb39": (2, 2, 1), "dec7aac31935": (2, 2, 1), "6add4db4d7da": (2, 2, 1),
    "edba67af83a9": (1, 1, 1), "fed4d9dddb93": (2, 2, 1), "45cfc937432e": (2, 2, 1),
    "754117304d9b": (2, 1, 1), "997ddbc3917f": (2, 1, 2), "727de43b2cb7": (2, 1, 1),
    "0f51f410d111": (2, 1, 2), "748567a3f0d2": (1, 1, 1), "58c3083c2c08": (1, 1, 1),
    "2308e1ed4898": (2, 1, 1), "5eb9f61789ea": (1, 1, 1),
    # ---- W2T3 (type-heavy, eta=0.56, tau_m=0.50) ----
    "f12c337c5cf2": (2, 2, 1), "fadd04d7266a": (2, 2, 1), "f3630f62651a": (2, 2, 1),
    "c593382c146c": (2, 2, 1), "90df715adb18": (2, 2, 1), "30059d7dc854": (2, 2, 2),
    "14be4dcdba8b": (2, 2, 2), "f46268803291": (2, 1, 2), "9d39e3e9ff28": (1, 1, 1),
    "e51f52974733": (2, 1, 2), "6973b06e95b0": (1, 1, 1), "cf946956c532": (2, 1, 2),
    "1ef58ee317fd": (1, 1, 1), "429922c72ad2": (2, 1, 1), "2a837dd2fc28": (3, 2, 2),
    "a20a959a3db1": (2, 1, 1), "10cc86f27c43": (3, 2, 2), "5501583dc9dd": (2, 2, 1),
    "0987cbb49517": (3, 2, 2), "83682e5975b5": (2, 2, 1), "2970b33cba1f": (2, 1, 1),
    "c3bce4fe6750": (2, 1, 1), "1cde5bbbf299": (2, 2, 2), "7c3212c2f3f2": (2, 1, 2),
    "4570f474b29b": (2, 2, 2), "31e30609ba27": (2, 2, 2), "719fc88fd47d": (2, 2, 1),
    "bf57ef99c1b2": (2, 2, 1), "218b90dc2aa4": (2, 2, 1), "e26f1f89ef22": (2, 2, 1),
    "79a5d76c2afe": (2, 2, 1), "9c87855ea892": (2, 2, 1), "e34094246969": (2, 2, 1),
    "f530aa3bcac0": (2, 2, 1), "fdee5f3fbe3c": (1, 1, 1), "90f360d32079": (1, 1, 1),
    "e766a27e5eca": (1, 1, 1), "c03391f419bf": (1, 1, 1), "ccdfb85e47e8": (1, 1, 1),
    "5233f79199bd": (1, 1, 1), "b604e7a73738": (1, 1, 1), "5336b0500035": (1, 1, 1),
    "a7917e6e5e5d": (2, 2, 1), "0d7cc03a368c": (2, 2, 1), "854c6f4f0f5c": (1, 1, 1),
    "d2c1ff322ca8": (2, 2, 1), "a770a3539854": (1, 1, 1), "4baf6c740062": (1, 1, 1),
    "6bda1829b0f6": (1, 1, 1), "1a2869c47833": (1, 1, 1), "eff95c132334": (2, 1, 2),
    "b9a372146007": (2, 1, 2), "d77e7052fb8a": (2, 1, 2), "d9339a528bcc": (1, 1, 1),
    "1c99a7b999bc": (1, 1, 1), "3e7be79bf1db": (1, 1, 1), "fbcda58c72d1": (2, 1, 2),
    "116cea971011": (2, 1, 1),
}

scores = {h: {"coherence": c, "io_feasibility": i, "handoff": hf}
          for h, (c, i, hf) in S.items()}
out = QX / "scores_human_cross.json"
out.write_text(json.dumps(scores, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"saved {len(scores)} human scores -> {out}")

# validate coverage against the sheet
mapping = json.load(open(QX / "dedupe_mapping.json", encoding="utf-8"))
need = set(mapping["unique_new"].keys())
have = set(scores.keys())
print("sheet unique:", len(need), "| scored:", len(have),
      "| missing:", sorted(need - have), "| extra:", sorted(have - need))
