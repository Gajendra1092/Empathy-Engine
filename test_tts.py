#!/usr/bin/env python
"""
Test TTS synthesis
"""

from app.emotion_detector import EmotionDetector
from app.tts_synthesizer import TTSSynthesizer

if __name__ == "__main__":
    detector = EmotionDetector()
    synthesizer = TTSSynthesizer()
    
    test_text = "I am so excited about this amazing opportunity!"
    
    print(f"Text: {test_text}")
    
    # Detect emotion
    result = detector.detect(test_text)
    print(f"Emotion: {result['emotion']}")
    
    # Generate audio with default settings
    synthesizer.set_voice_params(rate=150, pitch=1.0, volume=1.0)
    output_file = synthesizer.generate_audio(test_text, 'test_output.wav')
    
    print(f"Audio saved to: {output_file}")
