# The Empathy Engine

A service that detects emotions in text and synthesizes expressive speech based on detected sentiment.

## Project Overview

This project bridges the gap between text-based emotion detection and expressive voice synthesis. Instead of robotic TTS, the Empathy Engine modulates vocal characteristics (pitch, rate, volume) to match the emotional content of the text.

## Features

- **Emotion Detection**: Analyzes text to classify emotion (Positive, Negative, Neutral)
- **Voice Modulation**: Adjusts pitch, rate, and volume based on detected emotion
- **Web Interface**: Simple UI to test the service in real-time
- **Audio Output**: Generates .wav files with emotion-aware synthesis

## Setup

### Prerequisites
- Python 3.8+
- pip

### Installation

1. Clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate virtual environment:
   - Windows: `venv\Scripts\activate`
   - MacOS/Linux: `source venv/bin/activate`

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running Tests

Test the emotion detection:
```bash
python test_emotion.py
```

## Design Choices

### Emotion Detection
Using TextBlob's sentiment analysis for quick polarity-based emotion classification. This provides sentiment scores ranging from -1.0 (negative) to 1.0 (positive).

### Mapping Strategy
- **Positive emotions** (+polarity): Increase pitch and rate for upbeat feel
- **Negative emotions** (-polarity): Decrease pitch and rate for calm/serious tone
- **Neutral emotions** (~0 polarity): Keep default voice parameters

## Project Structure

```
empathy-engine/
├── app/
│   └── emotion_detector.py      # Emotion detection logic
├── templates/                    # HTML templates (coming soon)
├── static/                       # CSS, JS files (coming soon)
├── output/                       # Generated audio files
├── test_emotion.py              # Test scripts
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```
