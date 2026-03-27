#!/usr/bin/env python3
"""
Test Dynamic Skill Injection System
"""

import sys
import os
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from scripts.monitor_context import ContextMonitor

def test_medical_ai_context():
    """Test medical AI context detection"""
    print("="*60)
    print("TEST 1: Medical AI Context")
    print("="*60)
    
    # Default mapping path
    mapping_path = str(Path.home() / ".openclaw" / "skills" / "dynamic-skill-injection" / "topic_mapping.yaml")
    
    if not os.path.exists(mapping_path):
        print(f"Creating test mapping at: {mapping_path}")
        # Create minimal test mapping
        test_mapping = {
            'topics': {
                'medical_ai': ['cgmacros_dataloader', 'energy_based_inference', 'run_probe'],
                'research': ['autoresearch', 'latex-tables', 'gemini-api']
            },
            'channels': {
                '#dwight': ['medical_ai', 'research'],
                '#ross': ['engineering', 'research'],
                '#kelly': ['social_media']
            },
            'topic_keywords': {
                'medical_ai': ['cgmacros', 'insulin', 'glucose', 'heart rate', 'physio', 'v7', 'world model'],
                'research': ['evaluate', 'metrics', 'paper', 'neurips', 'experiment'],
                'engineering': ['code', 'debug', 'fix', 'python', 'script'],
                'social_media': ['tweet', 'post', 'viral', 'content']
            }
        }
        
        os.makedirs(os.path.dirname(mapping_path), exist_ok=True)
        import yaml
        with open(mapping_path, 'w') as f:
            yaml.dump(test_mapping, f)
    
    # Create monitor
    monitor = ContextMonitor(mapping_path)
    
    # Test cases
    test_cases = [
        {
            'text': 'Evaluate V7 model on CGMacros data for insulin resistance classification',
            'channel': '#dwight',
            'expected_topics': ['medical_ai', 'research'],
            'description': 'Medical AI research in Dwight channel'
        },
        {
            'text': 'Need to debug the run_probe.py script for Gate 3 evaluation',
            'channel': '#ross',
            'expected_topics': ['engineering', 'research'],
            'description': 'Engineering task in Ross channel'
        },
        {
            'text': 'Create viral X post about AI agentic shift',
            'channel': '#kelly',
            'expected_topics': ['social_media'],
            'description': 'Social media in Kelly channel'
        },
        {
            'text': 'Run counterfactual evaluation with energy-based inference',
            'channel': None,
            'expected_topics': ['medical_ai', 'research'],
            'description': 'Medical AI without channel context'
        }
    ]
    
    # Run tests
    for i, test in enumerate(test_cases, 1):
        print(f"\nTest {i}: {test['description']}")
        print(f"  Text: {test['text']}")
        print(f"  Channel: {test['channel']}")
        
        topics = monitor.detect_topics(test['text'], test['channel'])
        skills = monitor.get_skills_for_topics(topics)
        
        print(f"  Detected topics: {topics}")
        print(f"  Skills to load: {skills}")
        
        # Check if expected topics are subset of detected topics
        expected_set = set(test['expected_topics'])
        detected_set = set(topics)
        
        if expected_set.issubset(detected_set):
            print(f"  ✓ PASS: All expected topics detected")
        else:
            missing = expected_set - detected_set
            print(f"  ✗ FAIL: Missing topics: {missing}")
    
    return monitor

def test_skill_loading_simulation():
    """Simulate skill loading based on context"""
    print("\n" + "="*60)
    print("TEST 2: Skill Loading Simulation")
    print("="*60)
    
    # Simulate different contexts
    contexts = [
        {
            'name': 'NeurIPS Paper Writing',
            'text': 'Write LaTeX tables comparing V7, Gemini 3.1 Pro, and TimesFM 2.5 results',
            'channel': '#dwight',
            'expected_skills': ['latex-tables', 'autoresearch', 'gemini-api']
        },
        {
            'name': 'Social Media Campaign',
            'text': 'Draft viral X thread about agentic AI shift and schedule posts',
            'channel': '#kelly',
            'expected_skills': ['tweet-ideas', 'typefully', 'headlines']
        },
        {
            'name': 'Code Debugging',
            'text': 'Fix the sentry issues in the V7 evaluation pipeline',
            'channel': '#ross',
            'expected_skills': ['fix-sentry-issues', 'superpowers-coding']
        }
    ]
    
    # Create monitor with test mapping
    mapping_path = str(Path.home() / ".openclaw" / "skills" / "dynamic-skill-injection" / "topic_mapping.yaml")
    monitor = ContextMonitor(mapping_path)
    
    for context in contexts:
        print(f"\nContext: {context['name']}")
        print(f"Text: {context['text']}")
        
        topics = monitor.detect_topics(context['text'], context['channel'])
        skills = monitor.get_skills_for_topics(topics)
        
        print(f"Topics: {topics}")
        print(f"Skills: {skills}")
        
        # Check for expected skills
        expected_skills = set(context['expected_skills'])
        loaded_skills = set(skills)
        
        intersection = expected_skills.intersection(loaded_skills)
        if intersection:
            print(f"  ✓ Loaded relevant skills: {intersection}")
        else:
            print(f"  ⚠️  No expected skills loaded")
        
        if loaded_skills - expected_skills:
            print(f"  ⚠️  Additional skills loaded: {loaded_skills - expected_skills}")

def test_real_world_scenarios():
    """Test real-world scenarios from our current work"""
    print("\n" + "="*60)
    print("TEST 3: Real-World Scenarios")
    print("="*60)
    
    mapping_path = str(Path.home() / ".openclaw" / "skills" / "dynamic-skill-injection" / "topic_mapping.yaml")
    monitor = ContextMonitor(mapping_path)
    
    scenarios = [
        # Current Physio-WorldModel evaluation
        {
            'scenario': 'Gate 3 Counterfactual Evaluation',
            'text': 'Run Gate 3 evaluation on CGMacros data using adapted V7 model with energy-based inference',
            'channel': '#dwight',
            'description': 'Medical AI evaluation task'
        },
        # Dynamic skill injection development
        {
            'scenario': 'Skill System Development',
            'text': 'Build dynamic skill injection system with topic detection and YAML configuration',
            'channel': '#ross',
            'description': 'Engineering system development'
        },
        # Social media about our work
        {
            'scenario': 'Social Media About NeurIPS',
            'text': 'Draft X thread about our real NeurIPS evaluation vs wireframe mockup findings',
            'channel': '#kelly',
            'description': 'Social media content creation'
        },
        # Paper writing
        {
            'scenario': 'NeurIPS Paper Draft',
            'text': 'Write methodology section about channel mismatch and real evaluation results',
            'channel': '#pam',
            'description': 'Paper writing and editing'
        }
    ]
    
    for scenario in scenarios:
        print(f"\nScenario: {scenario['scenario']}")
        print(f"Description: {scenario['description']}")
        
        topics = monitor.detect_topics(scenario['text'], scenario['channel'])
        skills = monitor.get_skills_for_topics(topics)
        
        print(f"Detected: {len(topics)} topics, {len(skills)} skills")
        print(f"Topics: {', '.join(topics)}")
        print(f"Skills: {', '.join(skills[:3])}{'...' if len(skills) > 3 else ''}")

if __name__ == "__main__":
    print("Dynamic Skill Injection System Test")
    print("="*60)
    
    # Run tests
    monitor = test_medical_ai_context()
    test_skill_loading_simulation()
    test_real_world_scenarios()
    
    print("\n" + "="*60)
    print("TEST COMPLETE")
    print("="*60)
    print("\nNext steps:")
    print("1. Integrate with OpenClaw agent prompts")
    print("2. Test with real agents (Dwight, Kelly, Ross)")
    print("3. Monitor performance and adjust topic detection")
    print("4. Expand skill registry with more skills")