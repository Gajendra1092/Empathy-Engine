from app.emotion_detector import EmotionDetector
from app.tts_synthesizer import TTSSynthesizer


class VoiceController:
    def __init__(self):
        self.detector = EmotionDetector()
        self.synthesizer = TTSSynthesizer()
        
        # Base voice parameter mappings for each emotion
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
    
    def _apply_intensity_scaling(self, config, polarity):
        """
        Apply intensity scaling to voice parameters based on emotion polarity.
        Polarity ranges from -1.0 (very negative) to 1.0 (very positive).
        
        This creates dynamic adjustments where:
        - Strong emotions get more dramatic parameter changes
        - Weak emotions get subtle changes
        - Neutral always stays at baseline
        """
        # Create a copy to avoid modifying original
        scaled_config = config.copy()
        
        # Scale rate (speed) based on polarity intensity
        base_rate = scaled_config['rate']
        rate_adjustment = polarity * 30  # Up to ±30 wpm change
        scaled_config['rate'] = int(base_rate + rate_adjustment)
        scaled_config['rate'] = max(80, min(200, scaled_config['rate']))  # Keep within reasonable range
        
        # Scale pitch based on polarity
        base_pitch = scaled_config['pitch']
        pitch_adjustment = polarity * 0.4
        scaled_config['pitch'] = round(base_pitch + pitch_adjustment, 2)
        scaled_config['pitch'] = max(0.5, min(2.0, scaled_config['pitch']))  # Keep within range
        
        # Scale volume based on absolute intensity (stronger emotions = louder)
        abs_intensity = abs(polarity)
        volume_adjustment = abs_intensity * 0.15
        scaled_config['volume'] = round(min(1.0, config['volume'] + volume_adjustment), 2)
        
        return scaled_config
    
    def process_text(self, text, output_filename='speech.wav'):
        """
        Main method: detect emotion, apply intensity scaling, and generate audio
        """
        # Detect emotion and polarity
        emotion_result = self.detector.detect(text)
        emotion = emotion_result['emotion']
        polarity = emotion_result['polarity']
        
        # Get base voice config for this emotion
        config = self.voice_config[emotion]
        
        # Apply intensity scaling based on polarity strength
        scaled_config = self._apply_intensity_scaling(config, polarity)
        
        # Apply voice settings with scaled values
        self.synthesizer.set_voice_params(
            rate=scaled_config['rate'],
            pitch=scaled_config['pitch'],
            volume=scaled_config['volume']
        )
        
        # Generate audio
        audio_file = self.synthesizer.generate_audio(text, output_filename)
        
        return {
            'emotion': emotion,
            'polarity': round(polarity, 2),
            'intensity': round(abs(polarity), 2),
            'voice_config': {
                'rate': scaled_config['rate'],
                'pitch': scaled_config['pitch'],
                'volume': scaled_config['volume']
            },
            'audio_file': audio_file,
            'text': text
        }
