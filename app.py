from flask import Flask, request, jsonify, render_template
from duckduckgo_search import DDGS

app = Flask(__name__)

# This serves your index.html file as the homepage
@app.route('/')
def home():
    return render_template('index.html')

# This is your API route for the search functionality
@app.route('/find-answers', methods=['POST'])
def find_answers():
    data = request.json
    question_text = data.get('text', '')

    if not question_text:
        return jsonify({'error': 'No text provided'}), 400

    # Search the web
    with DDGS() as ddgs:
        results = list(ddgs.text(question_text, max_results=3))
    
    # Format results
    context = "\n".join([r.get('body', '') for r in results])
    
    return jsonify({
        'question': question_text,
        'answer': context if context else "No results found."
    })

if __name__ == '__main__':
    app.run(debug=True)