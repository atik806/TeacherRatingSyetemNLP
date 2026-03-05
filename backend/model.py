import pandas as pd
import pickle
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GridSearchCV
from sklearn.pipeline import Pipeline
import warnings
warnings.filterwarnings('ignore')

from preprocess import preprocess


def trainModel():
    print("Loading datasets...")
    
    df_english = pd.read_csv('dataset.csv')
    df_banglish = pd.read_csv('dataset_banglish.csv')
    
    df = pd.concat([df_english, df_banglish], ignore_index=True)
    
    print(f"English dataset: {len(df_english)} samples")
    print(f"Banglish dataset: {len(df_banglish)} samples")
    print(f"Combined dataset: {len(df)} samples")
    print(f"Rating distribution:\n{df['rating'].value_counts().sort_index()}")
    
    print("\nPreprocessing text...")
    df['clean_text'] = df['text'].apply(preprocess)
    
    print("\nTraining with GridSearchCV...")
    
    classifiers = {
        'LogisticRegression': (LogisticRegression(max_iter=2000, random_state=42), {
            'clf__C': [0.1, 1, 10],
        }),
        'LinearSVC': (LinearSVC(max_iter=2000, random_state=42), {
            'clf__C': [0.1, 1, 10],
        }),
        'RandomForest': (RandomForestClassifier(n_estimators=100, random_state=42), {
            'clf__n_estimators': [50, 100, 200],
        }),
    }
    
    tfidf_params = {
        'tfidf__ngram_range': [(1, 2), (1, 3)],
        'tfidf__max_features': [3000, 5000, None],
    }
    
    best_score = 0
    best_model = None
    best_name = ""
    
    for name, (clf, clf_params) in classifiers.items():
        print(f"\nTesting {name}...")
        
        pipeline = Pipeline([
            ('tfidf', TfidfVectorizer()),
            ('clf', clf)
        ])
        
        combined_params = {**tfidf_params, **clf_params}
        
        grid_search = GridSearchCV(
            pipeline, 
            combined_params, 
            cv=5, 
            scoring='accuracy',
            n_jobs=-1,
            verbose=1
        )
        
        grid_search.fit(df['clean_text'], df['rating'])
        
        print(f"  Best score: {grid_search.best_score_:.4f}")
        
        if grid_search.best_score_ > best_score:
            best_score = grid_search.best_score_
            best_model = grid_search.best_estimator_
            best_name = name
    
    print(f"\n{'='*50}")
    print(f"Best Model: {best_name} with accuracy: {best_score:.4f}")
    print(f"{'='*50}")
    
    with open('trained_model.pkl', 'wb') as f:
        pickle.dump(best_model, f)
    print("Model saved as trained_model.pkl")


def predict(text):
    with open('trained_model.pkl', 'rb') as f:
        model = pickle.load(f)
    clean = preprocess(text)
    
    rating = model.predict([clean])[0]
    
    if rating >= 4:
        sentiment = "Positive"
    elif rating == 3:
        sentiment = "Neutral"
    else:
        sentiment = "Negative"
    
    return int(rating), sentiment


if __name__ == '__main__':
    trainModel()
