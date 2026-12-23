import os
from flask import Flask, render_template, request, jsonify
from openai import OpenAI

app = Flask(__name__)

# The secret key is read from the server environment, never from the browser.
api_key = os.environ.get("OPENAI_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None

@app.get("/")
def home():
    return render_template("index.html")

@app.post("/api/lesson")
def make_lesson():
    data = request.get_json(silent=True) or {}
    topic = str(data.get("topic", "")).strip()

    if not topic:
        return jsonify(error="Please enter a mathematics topic."), 400
    if len(topic) > 160:
        return jsonify(error="Please keep the topic under 160 characters."), 400
    if client is None:
        return jsonify(error="The server has no OPENAI_API_KEY configured. Set it in the terminal, then restart the server."), 503

    prompt = f"""
You are a patient mathematics teacher for a Grade 6 learner.
Teach the topic: {topic}

Use clear, simple American English. Structure the lesson with:
1. A short definition.
2. Important rules or formulas.
3. Five worked examples, showing every step and explaining why.
4. Three practice questions, followed by an answer key.
5. A short recap.

Keep the mathematics accurate. Use plain text and readable equations.
"""

    try:
        response = client.responses.create(
            model=os.environ.get("OPENAI_MODEL", "gpt-4.1-mini"),
            input=prompt
        )
        return jsonify(lesson=response.output_text)
    except Exception:
        app.logger.exception("Lesson generation failed")
        return jsonify(error="The AI request failed. Check the server log and API account configuration."), 502

if __name__ == "__main__":
    # Local development only. For public hosting, use a production WSGI server.
    app.run(host="127.0.0.1", port=5000, debug=False)
