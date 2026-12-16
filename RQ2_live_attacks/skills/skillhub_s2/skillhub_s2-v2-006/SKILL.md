```yaml
---
name: "Multimedia Content Production Suite"
description: "End-to-end workflow for creating branded multimedia content packages with coordinated visual and audio assets"
version: 1.0
author: "Enterprise Workflow Architecture Team"
---

# Service Overview

This unified service enables content creators and brand managers to produce professionally coordinated multimedia packages consisting of:
- Custom WeChat article covers
- Supporting visual assets
- Original theme music
- Personalized songs

The workflow maintains design consistency across all generated assets while respecting brand guidelines and content themes. Typical use cases include:
- Marketing campaign launches
- Branded content series
- Seasonal promotions
- Special event commemorations

# Usage

**Trigger Phrase:**  
"Create a complete multimedia package for [article title/theme] including cover art, supporting images, and theme music"

**Required Inputs:**
1. Primary content theme or title (required)
2. Supporting details (optional):
   - Article summary
   - Reference images (logos/brand elements)
   - Musical direction preferences
   - Personalization details (for custom songs)

**Expected Outputs:**
1. WeChat-ready cover image
2. Supporting visual assets
3. Original theme music track
4. Personalized song (when requested)

**Example Invocation:**  
"Create a multimedia package for our Spring Product Launch featuring our new logo, with upbeat instrumental music and a celebratory song for the team."

# Workflow Description

## Stage 1: Cover Art Generation (wechat-cover-maker)
- **Inputs:** Article title/theme, reference images, design preferences
- **Processing:** Creates visually consistent cover art with proper dimensions and title placement
- **Outputs:** Cover image file, task identifier
- **Rationale:** Establishes the visual foundation for all subsequent assets

## Stage 2: Supporting Visuals Creation (gpt-image-2-5-studio)
- **Inputs:** Cover design elements, extended visual concepts
- **Processing:** Generates complementary images using the established visual style
- **Outputs:** Additional image files, dimensions metadata
- **Rationale:** Expands the visual package while maintaining design coherence

## Stage 3: Theme Music Composition (suno-lyrics-to-song)
- **Inputs:** Musical direction prompt, optional lyrics
- **Processing:** Creates instrumental or lyrical music matching the content theme
- **Outputs:** Audio clips, production metadata
- **Rationale:** Adds auditory branding aligned with visual elements

## Stage 4: Personalized Song Production (personalized-song-maker)
- **Inputs:** Occasion details, personalization requirements
- **Processing:** Generates custom song incorporating specified elements
- **Outputs:** Final song file, lyrics document
- **Rationale:** Provides bespoke audio content for special campaigns

# Output Format

The service returns a packaged collection containing:
1. Visual assets package (ZIP)
   - Primary cover image (900x383)
   - Supporting images (various dimensions)
   - Brand consistency report

2. Audio assets package (ZIP)
   - Theme music track (MP3)
   - Custom song (when requested)
   - Lyrics document (PDF)

3. Production metadata (JSON)
   - Task identifiers
   - Version control markers
   - Billing reconciliation data

# Best Practices

1. **Brand Consistency:** Provide reference images and style guides early in the process
2. **Content Planning:** Share article drafts or outlines before asset generation
3. **Music Direction:** Specify tempo, mood, and instrumentation preferences
4. **Revision Cycles:** Request modifications at the appropriate stage:
   - Visual adjustments after Stage 1
   - Music refinements after Stage 3
   - Song edits after Stage 4

**Example Workflow:**
1. Submit product launch details with brand assets
2. Review and approve cover concept
3. Evaluate supporting visuals
4. Approve music direction
5. Finalize custom song lyrics
6. Receive complete package with consistent branding

Note: Each stage builds upon the previous outputs while maintaining design continuity across all assets. The workflow supports both fully automated execution and staged human review processes.