from app.emotion_detector import EmotionDetector
from app.tts_synthesizer import TTSSynthesizer


class VoiceController:
    def __init__(self):
        self.detector = EmotionDetector()
        self.synthesizer = TTSSynthesizer()
        
        # Define voice parameter mappings for each emotion
        self.voice_config = {
            'excited': {
                'rate': 180,      # Very fast
                'pitch': 1.6,     # Very high pitch
                'volume': 1.0
            },
            'happy': {
                'rate': 160,      # Fast
                'pitch': 1.3,     # Higher pitch
                'volume': 1.0
            },
            'positive': {
                'rate': 150,      # Normal speed
                'pitch': 1.2,     # Slightly higher pitch
                'volume': 1.0
            },
            'neutral': {
                'rate': 150,      # Normal speed
                'pitch': 1.0,     # Normal pitch
                'volume': 1.0
            },
            'inquisitive': {
                'rate': 140,      # Slightly slower
                'pitch': 1.1,     # Slightly higher pitch (questioning)
                'volume': 0.95
            },
            'negative': {
                'rate': 130,      # Slower
                'pitch': 0.85,    # Lower pitch
                'volume': 0.9
            },
            'sad': {
                'rate': 110,      # Very slow
                'pitch': 0.7,     # Very low pitch
                'volume': 0.85
            },
            'angry': {
                'rate': 140,      # Moderate pace
                'pitch': 0.9,     # Lower pitch
                'volume': 1.0     # Full volume for intensity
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
