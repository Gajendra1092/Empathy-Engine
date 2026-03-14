#!/usr/bin/env python
"""
Comprehensive test suite for the Empathy Engine
Tests emotion detection, voice controller, and intensity scaling
"""

from app.voice_controller import VoiceController

def run_tests():
    controller = VoiceController()
    
    test_cases = [
        {
            'text': 'This is absolutely amazing and fantastic!',
            'expected_emotion': 'excited',
            'description': 'High intensity positive'
        },
        {
            'text': 'I am happy about this.',
            'expected_emotion': 'happy',
            'description': 'Moderate positive'
        },
        {
            'text': 'That sounds good.',
            'expected_emotion': 'positive',
            'description': 'Mild positive'
        },
        {
            'text': 'The weather is nice.',
            'expected_emotion': 'neutral',
            'description': 'Neutral emotion'
        },
        {
            'text': 'Do you know where it is? What do you think?',
            'expected_emotion': 'inquisitive',
            'description': 'Questioning/curious'
        },
        {
            'text': 'I am disappointed.',
            'expected_emotion': 'negative',
            'description': 'Mild negative'
        },
        {
            'text': 'This makes me extremely sad.',
            'expected_emotion': 'sad',
            'description': 'Strong negative sadness'
        },
        {
            'text': 'I am absolutely furious about this!',
            'expected_emotion': 'angry',
            'description': 'High intensity anger'
        }
    ]
    
    print("=" * 80)
    print("EMPATHY ENGINE - COMPREHENSIVE TEST SUITE")
    print("=" * 80)
    
    passed = 0
    failed = 0
    
    for i, test_case in enumerate(test_cases, 1):
        text = test_case['text']
        expected = test_case['expected_emotion']
        description = test_case['description']
        
        result = controller.process_text(text, f'test_{i}.wav')
        emotion = result['emotion']
        intensity = result['intensity']
        
        # Check if emotion matches expected
        match = '✓' if emotion.lower() == expected.lower() else '✗'
        if emotion.lower() == expected.lower():
            passed += 1
        else:
            failed += 1
        
        print(f"\nTest {i}: {match}")
        print(f"  Description: {description}")
        print(f"  Text: \"{text}\"")
        print(f"  Detected: {emotion.upper()} (Expected: {expected.upper()})")
        print(f"  Intensity: {intensity:.2f}")
        print(f"  Voice Config:")
        print(f"    - Rate: {result['voice_config']['rate']} wpm")
        print(f"    - Pitch: {result['voice_config']['pitch']}")
        print(f"    - Volume: {result['voice_config']['volume']}")
    
    print("\n" + "=" * 80)
    print(f"SUMMARY: {passed} passed, {failed} failed out of {len(test_cases)} tests")
    print("=" * 80)
    
    return passed, failed


if __name__ == "__main__":
    run_tests()
