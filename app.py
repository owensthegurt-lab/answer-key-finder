from flask import Flask, request, jsonify
from duckduckgo_search import DDGS  # This is your "AI search" tool

app = Flask(__name__)

@app.route('/find-answers', methods=['POST'])
def find_answers():
    data = request.json
    question_text = data.get('text', '')

    # 1. Search the web for this specific text
    with DDGS() as ddgs:
        # We perform a targeted search for the question
        results = list(ddgs.text(question_text, max_results=3))
    
    # 2. Format the results into a context for the AI
    context = "\n".join([r['body'] for r in results])
    
    # 3. Ask the AI to synthesize the answer based ONLY on these results
    # (You can use an AI API here like OpenAI or a free proxy)
    answer = call_ai_model(f"Using these search results: {context}, answer this: {question_text}")
    
    return jsonify({'answer': answer})