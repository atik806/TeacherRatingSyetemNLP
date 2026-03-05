from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from model import predict

app = Flask(__name__, static_folder='../frontend')
CORS(app)

@app.route('/')
def home():
    return send_from_directory('../frontend', 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory('../frontend', filename)

submissions = []

@app.route('/analyze', methods=['POST'])
def get_prediction():
    data = request.json
    text = data.get('feedback', '')

    if not text.strip():
        return jsonify({'error': 'Empty feedback'}), 400

    rating, sentiment = predict(text)
    submissions.append(rating)

    avg_rating = round(sum(submissions) / len(submissions), 2)

    return jsonify({
        'rating': rating,
        'sentiment': sentiment,
        'average_rating': avg_rating,
        'total_submissions': len(submissions)
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
