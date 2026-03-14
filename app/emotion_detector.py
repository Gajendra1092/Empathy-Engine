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
        Returns: emotion type and polarity score
        """
        blob = TextBlob(text)
        polarity = blob.sentiment.polarity
        
        # Classify into more granular emotions based on polarity and keywords
        text_lower = text.lower()
        emotion = self._classify_emotion(text_lower, polarity)
        
        return {
            'emotion': emotion,
            'polarity': polarity,
            'text': text
        }
    
    def _classify_emotion(self, text, polarity):
        """
        Classify into more detailed emotion categories
        """
        # Check for strong intensity
        exclamation_count = text.count('!')
        question_count = text.count('?')
        
        if polarity > 0.5:
            # Very positive emotions
            if any(word in text for word in ['amazing', 'incredible', 'fantastic', 'excellent', 'love', 'best']):
                return 'excited'
            elif any(word in text for word in ['good', 'nice', 'happy', 'glad', 'pleased']):
                return 'happy'
            else:
                return 'positive'
        
        elif polarity > 0.1:
            return 'happy'
        
        elif polarity < -0.5:
            # Very negative emotions
            if any(word in text for word in ['angry', 'furious', 'hate', 'terrible', 'awful', 'horrible']):
                return 'angry'
            elif any(word in text for word in ['sad', 'depressed', 'down', 'miserable']):
                return 'sad'
            else:
                return 'negative'
        
        elif polarity < -0.1:
            return 'negative'
        
        else:
            # Neutral range - look for question patterns
            if question_count > 1 or 'wondering' in text or 'curious' in text:
                return 'inquisitive'
            else:
                return 'neutral'
