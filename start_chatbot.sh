#!/bin/bash

# Smart Chatbot Startup Script
echo "🤖 Starting Smart Chatbot with Sentiment Analysis..."

# Check if virtual environment exists
if [ ! -d "chatbot_env" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv chatbot_env
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source chatbot_env/bin/activate

# Install dependencies
echo "📚 Installing dependencies..."
pip install -q flask pandas

# Start the application
echo "🚀 Starting the chatbot application..."
echo "📱 Open your browser and go to: http://localhost:8080"
echo "⏹️  Press Ctrl+C to stop the server"
echo ""

python3 chatbot_app.py