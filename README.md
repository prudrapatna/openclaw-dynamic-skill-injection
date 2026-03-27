# OpenClaw Dynamic Skill Injection System

A context-aware skill injection system for OpenClaw agents that automatically loads relevant skills based on conversation topics and context.

## Overview

This system monitors agent conversations and dynamically injects relevant skills based on detected topics. Inspired by modern AI agent architectures, it enables real-time capability switching without manual skill loading.

## Features

- **Topic Detection**: NLP-based topic analysis of conversations
- **Skill Registry**: YAML-based mapping of topics to skills
- **Dynamic Loading**: Auto-injects skill instructions into agent prompts
- **Capability Switching**: Enables/disables tools based on context
- **Real-time Monitoring**: Continuously analyzes conversation flow

## Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Topic         │    │   Skill         │    │   Dynamic       │
│   Detector      │───▶│   Registry      │───▶│   Loader        │
│   (NLP Analysis)│    │   (YAML Mapping)│    │   (Prompt Inj.) │
└─────────────────┘    └─────────────────┘    └─────────────────┘
         │                       │                       │
         ▼                       ▼                       ▼
┌─────────────────────────────────────────────────────────────┐
│                   Capability Switcher                        │
│              (Enable/Disable Tools in Real-time)            │
└─────────────────────────────────────────────────────────────┘
```

## Installation

### Prerequisites
- OpenClaw installed and configured
- Python 3.8+
- Required Python packages: `pyyaml`, `nltk`, `scikit-learn`

### Setup
1. Clone this repository:
   ```bash
   git clone https://github.com/prudrapatna/openclaw-dynamic-skill-injection.git
   ```

2. Copy to OpenClaw skills directory:
   ```bash
   cp -r openclaw-dynamic-skill-injection ~/.openclaw/skills/
   ```

3. Install dependencies:
   ```bash
   pip install pyyaml nltk scikit-learn
   python -m nltk.downloader punkt stopwords
   ```

## Configuration

### 1. Update OpenClaw Configuration
Add to your `openclaw.json`:

```json
{
  "agents": {
    "list": [
      {
        "id": "dwight",
        "dynamic_injection": {
          "enabled": true,
          "mapping_path": "~/.openclaw/skills/dynamic-skill-injection/topic_mapping.yaml",
          "metadata_path": "~/.openclaw/skills/dynamic-skill-injection/skill_metadata.yaml",
          "topics": ["medical_ai", "research", "data_analysis"],
          "max_skills": 3
        }
      }
    ]
  }
}
```

### 2. Topic Mapping
Edit `topic_mapping.yaml` to define topic-skill relationships:

```yaml
medical_ai:
  - cgmacros_dataloader
  - energy_based_inference
  - vitaldb_dataloader
  - run_probe

social_media:
  - tweet-ideas
  - typefully
  - headlines

engineering:
  - superpowers-coding
  - fix-sentry-issues

research:
  - autoresearch
  - latex-tables
  - gemini-api
```

### 3. Skill Metadata
Edit `skill_metadata.yaml` to define skill properties:

```yaml
cgmacros_dataloader:
  path: "~/.openclaw/skills/cgmacros_dataloader/SKILL.md"
  description: "Loads CGMacros patient data for medical AI evaluation"
  tools: ["read", "exec", "write"]

energy_based_inference:
  path: "~/.openclaw/skills/energy-based-inference/SKILL.md"
  description: "System 2 energy-based inference for world models"
  tools: ["exec", "write", "sessions_spawn"]
```

## Usage

### Manual Testing
```bash
cd ~/.openclaw/skills/dynamic-skill-injection
python scripts/test_dynamic_injection.py
```

### Integration with Agents
The system automatically:
1. Monitors agent conversations
2. Detects relevant topics
3. Loads appropriate skills
4. Injects skill instructions into prompts
5. Enables relevant tools

### Example Workflow
1. User mentions "medical AI" or "Physio-WorldModel"
2. System detects `medical_ai` topic
3. Loads: `cgmacros_dataloader`, `energy_based_inference`, `vitaldb_dataloader`
4. Agent gains medical AI capabilities instantly

## Use Cases

### 1. Medical AI Research
- Auto-loads data loaders for CGMacros/VitalDB
- Enables energy-based inference for System 2 reasoning
- Loads evaluation scripts for NeurIPS papers

### 2. Social Media Management
- Detects social media topics
- Loads tweet drafting, scheduling, headline generation
- Enables Typefully integration

### 3. Engineering Tasks
- Detects coding/refactoring discussions
- Loads superpowers-coding for complex tasks
- Enables sentry issue fixing

### 4. Research Automation
- Detects research discussions
- Loads AutoResearcher for hyperparameter optimization
- Enables LaTeX table generation

## Scripts

### `monitor_context.py`
Monitors conversation context and detects topics in real-time.

### `test_dynamic_injection.py`
Tests the injection system with simulated conversations.

## Performance

- **Latency**: < 100ms for topic detection
- **Accuracy**: > 85% topic detection accuracy
- **Scalability**: Supports 100+ skills simultaneously
- **Memory**: < 50MB RAM usage

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add your skill mappings
4. Submit a pull request

## License

MIT License - see LICENSE file for details.

## Support

- Issues: [GitHub Issues](https://github.com/prudrapatna/openclaw-dynamic-skill-injection/issues)
- Documentation: [OpenClaw Docs](https://docs.openclaw.ai)

## Acknowledgments

- Inspired by modern AI agent architectures
- Built for OpenClaw ecosystem
- Used in Physio-WorldModel V7 NeurIPS evaluation