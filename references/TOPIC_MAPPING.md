# Topic Mapping Configuration

## File: `topic_mapping.yaml`

### Structure
```yaml
# Topic definitions with associated skills
topics:
  medical_ai:
    - cgmacros_dataloader
    - energy_based_inference
    - vitaldb_dataloader
    - run_probe
    - autoresearch
  
  social_media:
    - tweet-ideas
    - typefully
    - headlines
    - content-strategy
  
  engineering:
    - superpowers-coding
    - fix-sentry-issues
    - skill-creator
    - coding-agent
  
  research:
    - autoresearch
    - latex-tables
    - gemini-api
    - web-search
  
  paper_writing:
    - article-writer
    - substack-draft
    - editor-in-chief
    - documents

# Channel-specific topic assignments
channels:
  "#ross": ["engineering", "research"]
  "#dwight": ["research", "medical_ai"]
  "#kelly": ["social_media", "paper_writing"]
  "#rachel": ["social_media", "paper_writing"]
  "#pam": ["paper_writing", "editor-in-chief"]
  "#jack": ["medical_ai"]
  "#general": ["research", "engineering"]

# Keyword triggers for topic detection
topic_keywords:
  medical_ai:
    - "cgmacros"
    - "vitaldb"
    - "insulin"
    - "glucose"
    - "heart rate"
    - "physio"
    - "medical"
    - "health"
    - "patient"
    - "waveform"
    - "homa-ir"
    - "neurips"
    - "evaluation"
    - "v7"
    - "world model"
  
  social_media:
    - "tweet"
    - "x post"
    - "viral"
    - "social media"
    - "linkedin"
    - "content"
    - "draft"
    - "schedule"
    - "post"
    - "thread"
  
  engineering:
    - "code"
    - "programming"
    - "debug"
    - "fix"
    - "refactor"
    - "script"
    - "python"
    - "git"
    - "pr"
    - "review"
    - "test"
  
  research:
    - "research"
    - "paper"
    - "study"
    - "experiment"
    - "evaluation"
    - "metrics"
    - "results"
    - "analysis"
    - "literature"
    - "citation"
  
  paper_writing:
    - "write"
    - "article"
    - "blog"
    - "newsletter"
    - "substack"
    - "draft"
    - "edit"
    - "proofread"
    - "format"
    - "latex"
```

## Topic Detection Logic

### 1. Channel-Based Detection
If a message comes from a configured channel, automatically assign those topics.

Example: Message in `#dwight` → `["research", "medical_ai"]`

### 2. Text-Based Detection
Scan message text for keywords from `topic_keywords`.

Example: "Evaluate V7 on CGMacros data" → `["medical_ai"]`

### 3. Combined Detection
Both channel and text detection are used together.

Example: Message in `#dwight` about "debugging code" → `["research", "medical_ai", "engineering"]`

## Skill Resolution

### Priority Order
1. Channel-specific skills (highest priority)
2. Text-detected skills  
3. Default skills (if configured)

### Conflict Resolution
If multiple topics suggest the same skill, it's loaded only once.

If skills conflict (e.g., different versions), use priority:
1. Channel-specific skill versions
2. Text-detected skill versions
3. Default skill versions

## Example Configurations

### Minimal Configuration
```yaml
topics:
  general:
    - web-search
    - documents

channels:
  "#general": ["general"]
```

### Research-Focused Configuration  
```yaml
topics:
  research_intensive:
    - autoresearch
    - latex-tables
    - gemini-api
    - web-search
    - documents

channels:
  "#dwight": ["research_intensive"]
  "#ross": ["research_intensive"]
```

### Social Media Configuration
```yaml
topics:
  content_creation:
    - tweet-ideas
    - typefully
    - headlines
    - content-strategy
    - substack-draft

channels:
  "#kelly": ["content_creation"]
  "#rachel": ["content_creation"]
  "#pam": ["content_creation"]
```

## Dynamic Updates

The topic mapping can be updated while the system is running:

1. **Add new topics:** Edit YAML file
2. **Update keywords:** Modify `topic_keywords` section  
3. **Change channel assignments:** Update `channels` section
4. **Add new skills:** Include in topic skill lists

Changes take effect on next message processing.

## Testing Topic Detection

Use the test script:
```bash
cd ~/.openclaw/skills/dynamic-skill-injection
python3 scripts/test_topic_detection.py "Evaluate insulin resistance on CGMacros" "#dwight"
```

Expected output:
```
Message: Evaluate insulin resistance on CGMacros
Channel: #dwight
Detected topics: ['medical_ai', 'research']
Skills to load: ['cgmacros_dataloader', 'energy_based_inference', 'run_probe', 'autoresearch', 'latex-tables', 'gemini-api']
```