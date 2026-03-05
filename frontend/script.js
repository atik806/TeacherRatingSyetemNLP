async function SubmitFeedback() {
    const feedbackInput = document.getElementById('feedback');
    const button = document.getElementById('analyzeBtn');
    const resultDiv = document.getElementById('result');
    const errorDiv = document.getElementById('error');
    const btnText = button.querySelector('.btn-text');
    const loader = button.querySelector('.loader');
    
    const feedback = feedbackInput.value;
    
    if (!feedback.trim()) {
        return alert('Please enter your feedback!');
    }
    
    button.disabled = true;
    btnText.textContent = 'Analyzing...';
    loader.classList.remove('hidden');
    resultDiv.classList.add('hidden');
    errorDiv.classList.add('hidden');
    
    try {
        const response = await fetch('/analyze', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ feedback: feedback })
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Unknown error occurred');
        }

        const data = await response.json();

        document.getElementById('rating').textContent = data.rating;
        document.getElementById('sentiment').textContent = data.sentiment;
        document.getElementById('sentiment').className = 'sentiment-badge ' + data.sentiment;
        document.getElementById('avg').textContent = data.average_rating;
        document.getElementById('total').textContent = data.total_submissions;
        document.getElementById('stars').textContent = '⭐'.repeat(data.rating);
        
        resultDiv.classList.remove('hidden');
        
        feedbackInput.value = '';
        
    } catch (err) {
        errorDiv.textContent = err.message || 'Connection failed. Make sure backend is running!';
        errorDiv.classList.remove('hidden');
        console.error(err);
    } finally {
        button.disabled = false;
        btnText.textContent = 'Analyze Feedback';
        loader.classList.add('hidden');
    }
}
