from flask import Flask, request, jsonify, render_template
from duckduckgo_search import DDGS

app = Flask(__name__)

# This route shows the home page
@app.route('/')
def home():
    # You can change this string to show a welcome message or render an HTML file
    return "The AnswerFinder is live! Send a POST request to /find-answers to get started."

# This is your search tool route
@app.route('/find-answers', methods=['POST'])
def find_answers():
    data = request.json
    question_text = data.get('text', '')

    if not question_text:
        return jsonify({'error': 'No text provided'}), 400

    # 1. Search the web
    with DDGS() as ddgs:
        results = list(ddgs.text(question_text, max_results=3))
    
    # 2. Format results
    context = "\n".join([r.get('body', '') for r in results])
    
    # 3. Return the result
    return jsonify({
        'question': question_text,
        'answer': context if context else "No results found."
    })

if __name__ == '__main__':
    app.run(debug=True)