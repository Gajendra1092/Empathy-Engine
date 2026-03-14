import pyttsx3
import os


class TTSSynthesizer:
    def __init__(self):
        self.engine = pyttsx3.init()
        self.output_dir = "output"
        
        # Create output directory if it doesn't exist
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def set_voice_params(self, rate=150, pitch=1.0, volume=1.0):
        """
        Set voice parameters for TTS
        rate: speed of speech (default 150 wpm)
        pitch: pitch level (float, varies by engine)
        volume: volume level (0.0 to 1.0)
        """
        self.engine.setProperty('rate', rate)
        self.engine.setProperty('pitch', pitch)
        self.engine.setProperty('volume', volume)
    
    def synthesize(self, text, filename):
        """
        Synthesize text to speech and save as audio file
        """
        self.engine.save_to_file(text, filename)
        self.engine.runAndWait()
        
        return filename
    
    def generate_audio(self, text, output_filename='speech.wav'):
        """
        Generate audio file from text
        """
        filepath = os.path.join(self.output_dir, output_filename)
        return self.synthesize(text, filepath)
