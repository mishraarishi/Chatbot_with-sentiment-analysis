# Smart Chatbot with Sentiment Analysis

A web-based chatbot application that combines conversational AI with real-time sentiment analysis using Natural Language Processing (NLP) techniques.

## Features

### 🤖 Intelligent Chatbot
- Natural conversation flow with context-aware responses
- Predefined response patterns for greetings, farewells, questions, and help requests
- Dynamic response generation based on user sentiment

### 💭 Real-time Sentiment Analysis
- Analyzes emotional tone of user messages (positive, negative, neutral)
- Confidence scoring for sentiment predictions
- Visual sentiment indicators and scoring system
- Word-based sentiment scoring using predefined lexicons

### 📊 Analytics Dashboard
- Live sentiment tracking and visualization
- Session statistics and conversation analytics
- Sentiment distribution charts
- Confidence metrics and mood tracking

### 🎨 Modern Web Interface
- Responsive design that works on desktop and mobile
- Real-time chat interface with typing indicators
- Beautiful gradient designs and smooth animations
- Intuitive user experience with clear visual feedback

## Technology Stack

- **Backend**: Python Flask framework
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **Data Processing**: Pandas for analytics and data handling
- **NLP**: Custom sentiment analysis using lexicon-based approach
- **Styling**: Modern CSS with gradients, animations, and responsive design
- **Icons**: Font Awesome for beautiful UI icons

## Installation

1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python chatbot_app.py
   ```

4. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## Project Structure

```
chatbot-project/
├── chatbot_app.py          # Main Flask application
├── requirements.txt        # Python dependencies
├── README.md              # Project documentation
├── templates/
│   └── index.html         # Main HTML template
├── static/
│   ├── css/
│   │   └── style.css      # Stylesheet with modern design
│   └── js/
│       └── chatbot.js     # Frontend JavaScript logic
```

## How It Works

### Sentiment Analysis Engine
The chatbot uses a lexicon-based approach for sentiment analysis:

1. **Text Preprocessing**: Cleans and normalizes user input
2. **Word Scoring**: Matches words against positive/negative lexicons
3. **Sentiment Classification**: Determines overall sentiment based on word scores
4. **Confidence Calculation**: Provides confidence metrics for predictions

### Conversation Flow
1. User types a message in the chat interface
2. Message is sent to Flask backend via AJAX
3. Sentiment analysis is performed on the message
4. Appropriate response is generated based on content and sentiment
5. Results are displayed with visual sentiment indicators

### Analytics Features
- **Real-time Updates**: Live tracking of conversation metrics
- **Sentiment Distribution**: Visual breakdown of positive/negative/neutral messages
- **Session Statistics**: Total messages, average confidence, dominant mood
- **Historical Data**: Conversation history with timestamps and sentiment data

## API Endpoints

- `GET /` - Main chatbot interface
- `POST /chat` - Send message and get response with sentiment analysis
- `GET /analytics` - Get conversation analytics and statistics
- `GET /history` - Retrieve conversation history

## Customization

### Adding New Response Patterns
Edit the `conversation_data` and `responses` dictionaries in `chatbot_app.py`:

```python
self.conversation_data = {
    'your_category': ['pattern1', 'pattern2'],
    # ... existing categories
}

self.responses = {
    'your_category': ['response1', 'response2'],
    # ... existing responses
}
```

### Expanding Sentiment Lexicons
Add words to the sentiment word lists:

```python
self.positive_words = [
    # ... existing words
    'your_positive_word'
]

self.negative_words = [
    # ... existing words
    'your_negative_word'
]
```

### Styling Customization
Modify `static/css/style.css` to change:
- Color schemes and gradients
- Layout and spacing
- Animations and transitions
- Responsive breakpoints

## Future Enhancements

- **Machine Learning Integration**: Replace lexicon-based analysis with trained ML models
- **Multi-language Support**: Add support for multiple languages
- **Voice Integration**: Add speech-to-text and text-to-speech capabilities
- **User Authentication**: Add user accounts and conversation persistence
- **Advanced Analytics**: More detailed sentiment trends and insights
- **Export Features**: Allow users to export conversation data

## Educational Value

This project demonstrates:
- **NLP Fundamentals**: Text processing and sentiment analysis
- **Web Development**: Full-stack application development
- **Data Visualization**: Real-time analytics and charting
- **User Experience**: Modern, responsive web design
- **API Development**: RESTful endpoints and AJAX communication

## Contributing

Feel free to fork this project and submit pull requests for improvements. Some areas for contribution:
- Enhanced sentiment analysis algorithms
- Additional conversation patterns
- UI/UX improvements
- Performance optimizations
- Documentation updates

## License

This project is open source and available under the MIT License.

---

**Built with ❤️ for learning NLP and web development**