# The Empathy Engine 🎙️

A service that detects emotions in text and synthesizes expressive speech based on detected sentiment.

## Project Overview

**The Empathy Engine** bridges the gap between text-based emotion detection and expressive voice synthesis. Instead of robotic TTS, the system modulates vocal characteristics (pitch, rate, volume) to match the emotional content of the text.

## Key Features

✨ **Emotion Detection** - Analyzes text to classify into 8 emotion categories (excited, happy, positive, neutral, inquisitive, negative, sad, angry)

🎵 **Voice Modulation** - Adjusts pitch, rate, and volume based on detected emotion

📊 **Intensity Scaling** - The strength of emotion directly affects how dramatically vocal parameters change

🌐 **Web Interface** - Beautiful UI to test the service in real-time

📁 **Audio Output** - Generates .wav files with emotion-aware synthesis

## Quick Start

### Prerequisites
- Python 3.8+
- pip

### Installation

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate virtual environment:
   - Windows: `venv\Scripts\activate`
   - MacOS/Linux: `source venv/bin/activate`

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the App

**Web Interface:**
```bash
python main.py
```
Then open: http://localhost:5000

**Command Line Tests:**
```bash
python test_emotion.py           # Basic emotion detection
python test_tts.py               # Text-to-speech test
python test_end_to_end.py        # Full pipeline test
python test_comprehensive.py     # Comprehensive test suite
```

## How It Works

### 1. Emotion Detection
- Uses TextBlob sentiment analysis on input text
- Polarity score (-1.0 to +1.0) determines emotion type
- Keywords and punctuation patterns enhance classification

### 2. Intensity Scaling
- Polarity score directly controls parameter modification intensity
- Very positive text → very high pitch & fast rate
- Very negative text → very low pitch & slow rate
- Neutral text → baseline parameters

### 3. Voice Synthesis
- pyttsx3 engine applies the scaled voice parameters
- Generates .wav audio file with emotion-aware expression
- Audio played back in web interface or saved locally

## Emotion Mapping Examples

| Emotion | Rate | Pitch | Example |
|---------|------|-------|---------|
| **Excited** | 180 wpm | 1.6x | "This is absolutely amazing!" |
| **Happy** | 160 wpm | 1.3x | "I'm happy about this!" |
| **Positive** | 150 wpm | 1.2x | "That sounds good." |
| **Neutral** | 150 wpm | 1.0x | "The weather is nice." |
| **Inquisitive** | 140 wpm | 1.1x | "Have you considered...?" |
| **Negative** | 130 wpm | 0.85x | "I'm disappointed." |
| **Sad** | 110 wpm | 0.7x | "This makes me really sad." |
| **Angry** | 140 wpm | 0.9x | "I'm absolutely furious!" |

## Design Choices

### Sentiment Analysis
- Uses TextBlob for quick, reliable polarity-based classification
- Scores range from -1.0 (negative) to +1.0 (positive)
- Keywords and punctuation enhance accuracy

### Voice Parameter Logic
- **Rate**: Speech speed directly correlates with emotional energy
- **Pitch**: Emotional tone (higher = positive, lower = negative)
- **Volume**: Intensity of emotion (stronger emotions = louder)

### Intensity Scaling Formula
```
scaled_rate = base_rate + (polarity × 30)
scaled_pitch = base_pitch + (polarity × 0.4)
scaled_volume = base_volume + (|polarity| × 0.15)
```

## Project Structure

```
empathy-engine/
├── app/
│   ├── __init__.py
│   ├── emotion_detector.py      # Emotion classification
│   ├── tts_synthesizer.py       # Text-to-speech engine
│   └── voice_controller.py      # Main orchestrator with scaling
├── templates/
│   └── index.html               # Web UI
├── static/
│   ├── style.css                # Styling
│   └── script.js                # Frontend logic
├── output/                      # Generated audio files
├── main.py                      # Flask app
├── test_emotion.py              # Emotion detection tests
├── test_tts.py                  # TTS tests
├── test_end_to_end.py          # Full pipeline tests
├── test_comprehensive.py        # Advanced tests
├── requirements.txt             # Dependencies
└── README.md                    # This file
```

## Advanced Features

### Intensity Scaling
Each emotion has a baseline configuration. The detected polarity score then scales these parameters for more nuanced expression.

### Multiple Emotion Categories
- Goes beyond simple positive/negative/neutral
- Detects specific emotions like "excited", "angry", "inquisitive", "sad"
- Each with unique vocal characteristics

## Future Enhancements

- 🔮 Transformer-based emotion models (BERT, RoBERTa)
- 🎤 Premium TTS services (ElevenLabs, Google Cloud)
- 📝 SSML support for fine-grained control
- 🎯 Multi-label emotion detection
- 📊 Analytics dashboard
