from app.emotion_detector import EmotionDetector
from app.tts_synthesizer import TTSSynthesizer


class VoiceController:
    def __init__(self):
        self.detector = EmotionDetector()
        self.synthesizer = TTSSynthesizer()
        
        # Define voice parameter mappings for each emotion
        self.voice_config = {
            'positive': {
                'rate': 170,      # Faster speech
                'pitch': 1.4,     # Higher pitch
                'volume': 1.0
            },
            'negative': {
                'rate': 120,      # Slower speech
                'pitch': 0.8,     # Lower pitch
                'volume': 0.9
            },
            'neutral': {
                'rate': 150,      # Normal speed
                'pitch': 1.0,     # Normal pitch
                'volume': 1.0
            }
        }
    
    def process_text(self, text, output_filename='speech.wav'):
        """
        Main method: detect emotion, apply voice changes, and generate audio
        """
        # Detect emotion
        emotion_result = self.detector.detect(text)
        emotion = emotion_result['emotion']
        
        # Get voice config for this emotion
        config = self.voice_config[emotion]
        
        # Apply voice settings
        self.synthesizer.set_voice_params(
            rate=config['rate'],
            pitch=config['pitch'],
            volume=config['volume']
        )
        
        # Generate audio
        audio_file = self.synthesizer.generate_audio(text, output_filename)
        
        return {
            'emotion': emotion,
            'polarity': emotion_result['polarity'],
            'voice_config': config,
            'audio_file': audio_file,
            'text': text
        }
