#!/usr/bin/env python
"""
End-to-end test: emotion detection + voice synthesis
"""

from app.voice_controller import VoiceController

if __name__ == "__main__":
    controller = VoiceController()
    
    test_cases = [
        "I am so happy and excited!",
        "This makes me really angry and frustrated",
        "The weather is okay today"
    ]
    
    print("=" * 60)
    print("EMPATHY ENGINE - END-TO-END TEST")
    print("=" * 60)
    
    for i, text in enumerate(test_cases, 1):
        print(f"\nTest Case {i}:")
        print(f"Text: {text}")
        
        result = controller.process_text(text, f'test_{i}.wav')
        
        print(f"Emotion Detected: {result['emotion'].upper()}")
        print(f"Polarity Score: {result['polarity']:.2f}")
        print(f"Voice Settings:")
        print(f"  - Rate (speed): {result['voice_config']['rate']} wpm")
        print(f"  - Pitch: {result['voice_config']['pitch']}")
        print(f"  - Volume: {result['voice_config']['volume']}")
        print(f"Output: {result['audio_file']}")
    
    print("\n" + "=" * 60)
    print("Test complete! Audio files saved to output/ directory")
    print("=" * 60)
