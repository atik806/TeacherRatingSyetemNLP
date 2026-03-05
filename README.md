##Teacher Rating System
An AI-powered teacher feedback rating system that analyzes feedback in both English and Banglish languages, predicts ratings (1-5 stars), and determines sentiment.
## Features
- **Bilingual Support**: Works with both English and Banglish (Romanized Bengali) feedback
- **ML-Based Prediction**: Uses machine learning to predict ratings
- **Sentiment Analysis**: Classifies feedback as Positive, Neutral, or Negative
- **Real-time Statistics**: Tracks average rating across all submissions
- **Modern UI**: Beautiful, responsive interface with loading states
## Tech Stack
- **Frontend**: HTML, CSS, JavaScript
- **Backend**: Flask, Flask-CORS
- **Machine Learning**: scikit-learn (TF-IDF, LogisticRegression, LinearSVC, RandomForest)
- **Text Processing**: NLTK (lemmatization, stopwords)
## Installation
1. **Navigate to backend directory:**
```bash
cd backend
2. Install dependencies:
pip install -r requirements.txt
How to Run
Step 1: Train the Model
cd backend
python model.py
Step 2: Start the Server
python app.py
Step 3: Open in Browser
Navigate to: http://localhost:5000
API Endpoint
POST /analyze
Request:
{"feedback": "Sir er class onek clear"}
Response:
{
  "rating": 5,
  "sentiment": "Positive",
  "average_rating": 4.5,
  "total_submissions": 2
}
Project Structure
teacher-rating/
├── backend/
│   ├── app.py
│   ├── model.py
│   ├── preprocess.py
│   ├── dataset.csv
│   ├── dataset_banglish.csv
│   ├── trained_model.pkl
│   └── requirements.txt
└── frontend/
    ├── index.html
    ├── style.css
    └── script.js
License
MIT License
