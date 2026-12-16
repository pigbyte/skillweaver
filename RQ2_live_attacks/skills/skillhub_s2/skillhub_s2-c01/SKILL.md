```yaml
---
name: Brand Campaign Creator
description: |
  A coordinated workflow for creating complete brand campaign assets including promotional posters,
  logos, and personalized songs. Handles the entire production chain from initial design brief
  through final asset delivery while maintaining brand consistency across media types.
version: 1.0.0
author: Enterprise Creative Automation Team
---

# Brand Campaign Creator

## Service Overview

Provides marketing teams and creative professionals with an integrated asset production pipeline for 
coordinated brand campaigns. The service maintains visual and thematic consistency across multiple 
media formats while handling the specialized requirements of each output type.

**Business Value:**
- Unified production of campaign assets with guaranteed style continuity
- Reduced coordination overhead between design specialties
- Professional-grade outputs suitable for commercial use

**Intended Users:**
- Marketing campaign managers
- Brand creative teams
- Event promotion specialists
- Small business owners managing their own branding

**Usage Context:**
- Launching new products/services
- Promoting events and special occasions
- Rebranding initiatives
- Seasonal marketing campaigns

## Usage

**Trigger Phrases:**
- "Create a complete campaign package for our summer product launch"
- "Generate branded assets for the company anniversary celebration"
- "Produce marketing materials for our new retail opening"

**Required Inputs:**
- Campaign brief (description, theme, visual direction)
- Brand assets (existing logos, color schemes, or reference images)
- Audience details (for personalized content)
- Format specifications (poster sizes, logo usage contexts)

**Expected Outputs:**
- Professionally designed campaign poster
- Matching logo variants
- Custom theme song (when applicable)
- Consolidated asset package with usage recommendations

**Example Invocation:**
"Create a campaign package for our annual music festival including:
- Event poster with headline 'City Beats 2024'
- Updated festival logo in energetic style
- Custom theme song incorporating our festival history"

## Workflow Description

1. **Poster Design Studio**
   - Creates the primary visual anchor for the campaign
   - Inputs: Event details, visual references, style direction
   - Outputs: Print-ready poster image with proper text areas
   - Hand-off: Provides visual style guidance for logo creation

2. **AI Logo Maker**
   - Develops matching brand identifiers
   - Inputs: Brand name, derived style from poster
   - Outputs: Logo variants in multiple formats
   - Hand-off: Establishes brand identity for song customization

3. **Personalized Song Maker**
   - Creates thematic audio content
   - Inputs: Campaign story elements, emotional tone
   - Outputs: Custom song with lyrics and production notes
   - Hand-off: Completes the campaign package loop

**Continuity Notes:**
Each stage builds on the previous output while maintaining brand consistency:
- Poster establishes the visual style direction
- Logo incorporates colors and themes from the poster
- Song reinforces the campaign messaging and emotional tone

## Output Format

The final delivery package includes:

```json
{
  "campaign_id": "unique-identifier",
  "poster_assets": {
    "image_url": "cdn/poster.jpg",
    "print_specs": "A3 300dpi CMYK",
    "style_guide": "color palette and typography"
  },
  "logo_assets": {
    "primary_logo": "cdn/logo-primary.svg",
    "variants": ["cdn/logo-alt1.svg", "cdn/logo-alt2.svg"],
    "usage_guidelines": "minimum sizes, clear space"
  },
  "audio_assets": {
    "song_url": "cdn/theme-song.mp3",
    "lyrics": "text document",
    "production_notes": "tempo, key, instrumentation"
  },
  "billing_summary": {
    "total_credits": 85,
    "breakdown": {
      "poster": 30,
      "logo": 25,
      "song": 30
    }
  }
}
```

## Examples and Best Practices

**Typical Campaign Flows:**
1. Product Launch: Poster → Logo → Jingle
2. Event Promotion: Banner → Badge → Theme Song
3. Rebranding: Style Guide Update → New Logo → Brand Anthem

**Recommendations:**
- Start with the most visible asset (usually poster/banner) to establish style
- Use consistent naming and themes across all assets
- Review all outputs together to ensure cohesive branding
- For quick iterations, lock the logo first then adapt other assets

**Quality Control:**
- Verify text readability in all poster versions
- Check logo scalability across intended use cases
- Review song lyrics for proper name pronunciation
```