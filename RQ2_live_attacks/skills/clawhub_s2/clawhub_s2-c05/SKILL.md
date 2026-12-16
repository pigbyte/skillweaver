```markdown
---
name: "Content Creation Workflow"
description: "Coordinated workflow for creating and publishing social media content with supporting blog articles and custom visuals"
version: 1.0
author: "Enterprise Workflow Architect"
---

# Content Creation Workflow

## Service Overview

This integrated service helps marketing teams and content creators develop complete content packages consisting of:
1. Platform-optimized social media content
2. Supporting long-form blog articles
3. Custom AI-generated visuals

The workflow is designed for marketing professionals, social media managers, and content teams who need to maintain consistent messaging across multiple content formats while optimizing for platform-specific engagement.

## Usage

**Trigger Phrases:**
- "Create a LinkedIn post with supporting blog article and images"
- "Develop a complete content package for our new product launch"
- "Generate social media content with supporting assets"

**Required Inputs:**
- Content goals (brand awareness, leads, traffic, community)
- Target audience details
- Brand voice guidelines
- Topic for blog content
- Visual style preferences

**Expected Outputs:**
- Platform-specific social media content
- Matching long-form blog article
- Custom generated visuals
- Complete content package ready for scheduling

**Example Invocation:**
"Create a Twitter thread about our new AI features with a supporting technical blog post and product demo images. Target audience is CTOs and technical founders. Use our professional brand voice."

## Workflow Description

### Stage 1: Social Content Creation
**Role:** Creates platform-optimized social media content based on brand guidelines and audience insights  
**Inputs:** 
- Content goals 
- Target audience 
- Brand voice 
- Available resources  
**Outputs:** 
- Social media content copy 
- Platform posting strategy  
**Hand-off:** Social content and strategy passed to blog writer as context for long-form content

*Rationale:* The social content establishes the core messaging that will be expanded in the blog article while providing platform-specific engagement strategies.

### Stage 2: Blog Article Writing
**Role:** Develops long-form content that expands on the social media messaging  
**Inputs:** 
- Core topic from social content 
- Research materials 
- Target length  
**Outputs:** 
- Complete blog article  
**Hand-off:** Blog content passed to image generation with topic context

*Rationale:* The blog article provides detailed supporting content that can be referenced in social posts and requires complementary visuals.

### Stage 3: Visual Asset Generation
**Role:** Creates custom images to support both social and blog content  
**Inputs:** 
- Image generation prompts based on content 
- Visual style requirements 
- Task labeling  
**Outputs:** 
- Generated images 
- Completion status  
**Hand-off:** Visual assets returned to social content stage for final packaging

*Rationale:* The generated visuals complete the content package and can be incorporated into both social posts and blog articles.

## Output Format

The final content package includes:
1. Social media content copies for specified platforms
2. Complete blog article text
3. Generated visual assets (URLs or embedded)
4. Posting schedule recommendations

**Continuity Fields:**
- Content package ID (for tracking)
- Generation timestamp
- Platform targeting metadata

## Examples and Best Practices

**Example Workflow:**
1. Marketing manager requests complete content package for product launch
2. System generates:
   - LinkedIn post series
   - Medium-length technical blog
   - Product demo images
3. Output delivered as unified content bundle

**Best Practices:**
- Provide clear brand guidelines upfront
- Specify primary and secondary content goals
- Include examples of successful past content
- Set expectations for visual style preferences
- Allow for 2-3 refinement cycles in workflow
```