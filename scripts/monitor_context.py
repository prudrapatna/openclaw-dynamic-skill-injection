#!/usr/bin/env python3
"""
Context Monitor for Dynamic Skill Injection
Detects topics from conversation context and maps to skills
"""

import re
import yaml
from typing import List, Dict, Set
from pathlib import Path
import json

class ContextMonitor:
    def __init__(self, mapping_path: str = None):
        """Initialize with topic mapping configuration"""
        if mapping_path is None:
            # Default path
            mapping_path = str(Path.home() / ".openclaw" / "skills" / "dynamic-skill-injection" / "topic_mapping.yaml")
        
        self.mapping_path = mapping_path
        self.load_mapping()
    
    def load_mapping(self):
        """Load topic mapping from YAML file"""
        try:
            with open(self.mapping_path, 'r') as f:
                self.mapping = yaml.safe_load(f)
        except FileNotFoundError:
            print(f"Warning: Mapping file not found at {self.mapping_path}")
            self.mapping = {
                'topics': {},
                'channels': {},
                'topic_keywords': {}
            }
    
    def detect_topics(self, text: str, channel: str = None) -> List[str]:
        """
        Detect topics from text and channel context
        
        Args:
            text: Message text to analyze
            channel: Channel name (e.g., "#dwight")
        
        Returns:
            List of detected topic names
        """
        topics = set()
        
        # 1. Add channel-specific topics
        if channel and 'channels' in self.mapping:
            channel_topics = self.mapping['channels'].get(channel, [])
            topics.update(channel_topics)
        
        # 2. Detect topics from text keywords
        if 'topic_keywords' in self.mapping:
            text_lower = text.lower()
            
            for topic, keywords in self.mapping['topic_keywords'].items():
                # Check if any keyword appears in text
                for keyword in keywords:
                    if keyword in text_lower:
                        topics.add(topic)
                        break
        
        return list(topics)
    
    def get_skills_for_topics(self, topics: List[str]) -> List[str]:
        """
        Get skills to load for detected topics
        
        Args:
            topics: List of topic names
        
        Returns:
            List of skill names to load
        """
        skills = set()
        
        if 'topics' not in self.mapping:
            return []
        
        for topic in topics:
            if topic in self.mapping['topics']:
                skills.update(self.mapping['topics'][topic])
        
        return list(skills)
    
    def analyze_conversation(self, messages: List[Dict], channel: str = None) -> Dict:
        """
        Analyze conversation history to detect topics
        
        Args:
            messages: List of message dicts with 'text' and optionally 'sender'
            channel: Channel context
        
        Returns:
            Dict with analysis results
        """
        # Combine recent messages for context
        recent_text = " ".join([msg.get('text', '') for msg in messages[-5:]])
        
        topics = self.detect_topics(recent_text, channel)
        skills = self.get_skills_for_topics(topics)
        
        return {
            'topics': topics,
            'skills': skills,
            'context_text': recent_text[:200] + "..." if len(recent_text) > 200 else recent_text
        }
    
    def save_mapping(self, path: str = None):
        """Save current mapping to YAML file"""
        save_path = path or self.mapping_path
        with open(save_path, 'w') as f:
            yaml.dump(self.mapping, f, default_flow_style=False)
    
    def add_topic_keyword(self, topic: str, keyword: str):
        """Add a keyword to a topic for detection"""
        if 'topic_keywords' not in self.mapping:
            self.mapping['topic_keywords'] = {}
        
        if topic not in self.mapping['topic_keywords']:
            self.mapping['topic_keywords'][topic] = []
        
        if keyword not in self.mapping['topic_keywords'][topic]:
            self.mapping['topic_keywords'][topic].append(keyword)
    
    def map_channel_to_topic(self, channel: str, topic: str):
        """Map a channel to a topic"""
        if 'channels' not in self.mapping:
            self.mapping['channels'] = {}
        
        if channel not in self.mapping['channels']:
            self.mapping['channels'][channel] = []
        
        if topic not in self.mapping['channels'][channel]:
            self.mapping['channels'][channel].append(topic)

def test_monitor():
    """Test the context monitor"""
    # Create a test mapping
    test_mapping = {
        'topics': {
            'medical_ai': ['cgmacros_dataloader', 'run_probe'],
            'research': ['autoresearch', 'latex-tables']
        },
        'channels': {
            '#dwight': ['medical_ai', 'research']
        },
        'topic_keywords': {
            'medical_ai': ['cgmacros', 'insulin', 'glucose'],
            'research': ['evaluate', 'metrics', 'paper']
        }
    }
    
    # Save test mapping
    test_path = "/tmp/test_topic_mapping.yaml"
    with open(test_path, 'w') as f:
        yaml.dump(test_mapping, f)
    
    # Test monitor
    monitor = ContextMonitor(test_path)
    
    # Test 1: Channel-based detection
    topics = monitor.detect_topics("Hello", channel="#dwight")
    print(f"Test 1 - Channel detection: {topics}")
    
    # Test 2: Text-based detection
    topics = monitor.detect_topics("Evaluate insulin resistance on CGMacros data")
    print(f"Test 2 - Text detection: {topics}")
    
    # Test 3: Combined detection
    topics = monitor.detect_topics("Need to evaluate metrics for paper", channel="#dwight")
    print(f"Test 3 - Combined detection: {topics}")
    
    # Test 4: Skill mapping
    skills = monitor.get_skills_for_topics(['medical_ai', 'research'])
    print(f"Test 4 - Skill mapping: {skills}")
    
    return monitor

if __name__ == "__main__":
    print("Testing Context Monitor...")
    monitor = test_monitor()
    print("\nContext Monitor test complete!")