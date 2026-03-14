from textblob import TextBlob


class EmotionDetector:
    def __init__(self):
        self.emotion_map = {
            'positive': {
                'keywords': ['good', 'great', 'happy', 'excellent', 'amazing', 'wonderful', 
                            'fantastic', 'love', 'awesome', 'best', 'perfect', 'glad', 'yes'],
                'score_range': (0.1, 1.0)
            },
            'negative': {
                'keywords': ['bad', 'terrible', 'angry', 'sad', 'frustrated', 'hate', 
                            'awful', 'horrible', 'worst', 'pain', 'no', 'wrong'],
                'score_range': (-1.0, -0.1)
            },
            'neutral': {
                'keywords': [],
                'score_range': (-0.1, 0.1)
            }
        }

    def detect(self, text):
        """
        Detect emotion from text using sentiment analysis.
        Returns: emotion type (positive, negative, neutral) and polarity score
        """
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        
        # Classify based on polarity score
        if polarity > 0.1:
            emotion = 'positive'
        elif polarity < -0.1:
            emotion = 'negative'
        else:
            emotion = 'neutral'
        
        return {
            'emotion': emotion,
            'polarity': polarity,
            'text': text
        }
