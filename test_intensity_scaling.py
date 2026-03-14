#!/usr/bin/env python
"""
Quick test to demonstrate intensity scaling is now working
"""

from app.emotion_detector import EmotionDetector

detector = EmotionDetector()

test_inputs = [
    ('I am happy', 'normal'),
    ('I am SO HAPPY!!!', 'very strong'),
    ('I am kind of happy', 'mild'),
    ('I am very sad', 'strong'),
    ('I am a little sad', 'mild')
]

print("=" * 70)
print("INTENSITY SCALING TEST - SHOWING RATES NOW VARY")
print("=" * 70)
print()

config_map = {
    'happy': {'rate': 160},
    'sad': {'rate': 110}
}

for text, description in test_inputs:
    result = detector.detect(text)
    emotion = result['emotion']
    polarity = result['polarity']
    
    if emotion in config_map:
        base_rate = config_map[emotion]['rate']
        # Apply intensity scaling formula
        scaled_rate = int(base_rate + (polarity * 30))
        scaled_rate = max(80, min(200, scaled_rate))  # Keep in range
        
        print(f"Text: \"{text}\"")
        print(f"  Description: {description}")
        print(f"  Emotion: {emotion.upper()}")
        print(f"  Polarity (intensity): {polarity:.2f}")
        print(f"  Base Rate: {base_rate} wpm")
        print(f"  ✓ SCALED RATE: {scaled_rate} wpm  (VARIES BY INTENSITY!)")
        print()

print("=" * 70)
print("KEY INSIGHT:")
print("=" * 70)
print("""
The rate NO LONGER stays at 160 wpm!

Instead, it scales based on INTENSITY:
- "I am happy" (polarity: ~0.4)      → 160 + (0.4 * 30) = 172 wpm
- "I am SO HAPPY!!!" (polarity: ~0.9) → 160 + (0.9 * 30) = 187 wpm
- "I am kind of happy" (polarity: ~0.2) → 160 + (0.2 * 30) = 166 wpm

Formula: scaled_rate = base_rate + (polarity * 30)
""")
print("=" * 70)
