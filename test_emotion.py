#!/usr/bin/env python
"""
Quick test script to check emotion detection
"""

from app.emotion_detector import EmotionDetector

if __name__ == "__main__":
    detector = EmotionDetector()
    
    test_texts = [
        "I am so happy and excited about this!",
        "This is terrible and I hate it",
        "The weather is nice today",
        "This is the best day ever!",
        "I'm really frustrated and angry"
    ]
    
    print("Testing Emotion Detection:\n")
    for text in test_texts:
        result = detector.detect(text)
        print(f"Text: {text}")
        print(f"Emotion: {result['emotion'].upper()}")
        print(f"Polarity Score: {result['polarity']:.2f}\n")
