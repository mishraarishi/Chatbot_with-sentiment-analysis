from flask import Flask, render_template, request, jsonify
import pandas as pd
import re
import random
from datetime import datetime
import json

app = Flask(__name__)

class SentimentAnalyzer:
    def __init__(self):
        # Load sentiment words (simplified approach)
        self.positive_words = [
            'good', 'great', 'excellent', 'amazing', 'wonderful', 'fantastic', 'awesome', 
            'love', 'like', 'happy', 'joy', 'pleased', 'satisfied', 'perfect', 'brilliant',
            'outstanding', 'superb', 'marvelous', 'terrific', 'fabulous', 'incredible',
            'delighted', 'thrilled', 'excited', 'cheerful', 'optimistic', 'positive'
        ]
        
        self.negative_words = [
            'bad', 'terrible', 'awful', 'horrible', 'hate', 'dislike', 'sad', 'angry',
            'frustrated', 'disappointed', 'upset', 'annoyed', 'furious', 'disgusted',
            'depressed', 'miserable', 'unhappy', 'worried', 'stressed', 'anxious',
            'concerned', 'troubled', 'disturbed', 'irritated', 'negative', 'poor'
        ]
        
        # Load conversation data
        self.load_training_data()
    
    def load_training_data(self):
        """Create sample training data for the chatbot"""
        self.conversation_data = {
            'greetings': [
                'hello', 'hi', 'hey', 'good morning', 'good afternoon', 'good evening'
            ],
            'farewells': [
                'bye', 'goodbye', 'see you', 'farewell', 'take care'
            ],
            'questions': [
                'how are you', 'what is your name', 'who are you', 'what can you do'
            ],
            'help': [
                'help', 'assist', 'support', 'guide'
            ]
        }
        
        self.responses = {
            'greetings': [
                "Hello! How can I help you today?",
                "Hi there! What's on your mind?",
                "Hey! I'm here to chat and help you out.",
                "Good day! How are you feeling?"
            ],
            'farewells': [
                "Goodbye! Have a wonderful day!",
                "See you later! Take care!",
                "Farewell! It was nice chatting with you!",
                "Bye! Feel free to come back anytime!"
            ],
            'questions': [
                "I'm your friendly AI chatbot! I can chat with you and analyze the sentiment of your messages.",
                "I'm here to have conversations and understand how you're feeling through your words.",
                "I'm an AI assistant that loves to chat and can tell if you're feeling positive, negative, or neutral!"
            ],
            'help': [
                "I can help you by having a conversation and analyzing the emotional tone of your messages!",
                "I'm here to chat and provide sentiment analysis. Just talk to me naturally!",
                "Feel free to share your thoughts, and I'll respond while analyzing your sentiment!"
            ],
            'positive_response': [
                "I'm so glad you're feeling positive! That's wonderful to hear!",
                "Your positive energy is contagious! Keep it up!",
                "It's great to see you in such a good mood!",
                "I love your positive attitude!"
            ],
            'negative_response': [
                "I'm sorry you're feeling down. Is there anything I can do to help?",
                "I understand you might be going through a tough time. I'm here to listen.",
                "I hear that you're not feeling great. Would you like to talk about it?",
                "I'm here for you. Sometimes talking can help when we're feeling negative."
            ],
            'neutral_response': [
                "I see. Tell me more about what's on your mind.",
                "That's interesting. How do you feel about that?",
                "I understand. What would you like to discuss?",
                "Thanks for sharing. What else is happening?"
            ]
        }
    
    def preprocess_text(self, text):
        """Clean and preprocess the input text"""
        text = text.lower()
        text = re.sub(r'[^\w\s]', '', text)  # Remove punctuation
        return text
    
    def analyze_sentiment(self, text):
        """Analyze sentiment of the input text"""
        processed_text = self.preprocess_text(text)
        words = processed_text.split()
        
        positive_score = sum(1 for word in words if word in self.positive_words)
        negative_score = sum(1 for word in words if word in self.negative_words)
        
        # Calculate sentiment
        if positive_score > negative_score:
            sentiment = 'positive'
            confidence = min(0.9, 0.5 + (positive_score - negative_score) * 0.1)
        elif negative_score > positive_score:
            sentiment = 'negative'
            confidence = min(0.9, 0.5 + (negative_score - positive_score) * 0.1)
        else:
            sentiment = 'neutral'
            confidence = 0.5
        
        return {
            'sentiment': sentiment,
            'confidence': round(confidence, 2),
            'positive_score': positive_score,
            'negative_score': negative_score
        }
    
    def get_response(self, user_input, sentiment_result):
        """Generate appropriate response based on input and sentiment"""
        processed_input = self.preprocess_text(user_input)
        
        # Check for specific conversation patterns
        for category, patterns in self.conversation_data.items():
            for pattern in patterns:
                if pattern in processed_input:
                    return random.choice(self.responses[category])
        
        # Generate response based on sentiment
        sentiment = sentiment_result['sentiment']
        if sentiment == 'positive':
            return random.choice(self.responses['positive_response'])
        elif sentiment == 'negative':
            return random.choice(self.responses['negative_response'])
        else:
            return random.choice(self.responses['neutral_response'])

# Initialize the sentiment analyzer
analyzer = SentimentAnalyzer()

# Store conversation history
conversation_history = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    try:
        user_message = request.json.get('message', '')
        
        if not user_message.strip():
            return jsonify({'error': 'Empty message'}), 400
        
        # Analyze sentiment
        sentiment_result = analyzer.analyze_sentiment(user_message)
        
        # Get chatbot response
        bot_response = analyzer.get_response(user_message, sentiment_result)
        
        # Store conversation
        conversation_entry = {
            'timestamp': datetime.now().isoformat(),
            'user_message': user_message,
            'bot_response': bot_response,
            'sentiment': sentiment_result
        }
        conversation_history.append(conversation_entry)
        
        return jsonify({
            'bot_response': bot_response,
            'sentiment': sentiment_result,
            'timestamp': conversation_entry['timestamp']
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/history')
def get_history():
    return jsonify(conversation_history)

@app.route('/analytics')
def analytics():
    if not conversation_history:
        return jsonify({'message': 'No conversation data available'})
    
    # Create DataFrame for analysis
    df = pd.DataFrame([
        {
            'timestamp': entry['timestamp'],
            'sentiment': entry['sentiment']['sentiment'],
            'confidence': entry['sentiment']['confidence'],
            'positive_score': entry['sentiment']['positive_score'],
            'negative_score': entry['sentiment']['negative_score']
        }
        for entry in conversation_history
    ])
    
    # Calculate analytics
    sentiment_counts = df['sentiment'].value_counts().to_dict()
    avg_confidence = df['confidence'].mean()
    
    analytics_data = {
        'total_messages': len(conversation_history),
        'sentiment_distribution': sentiment_counts,
        'average_confidence': round(avg_confidence, 2),
        'most_common_sentiment': df['sentiment'].mode().iloc[0] if not df.empty else 'neutral'
    }
    
    return jsonify(analytics_data)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=8080)