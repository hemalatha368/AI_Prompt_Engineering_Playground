from flask import Flask, render_template, request, jsonify
from config import Config
from prompt_engine import generate_prompt

app = Flask(__name__)

# Load project configuration
app.config.from_object(Config)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/generate", methods=["POST"])
def generate():
    data = request.get_json()

    task = data.get("task", "").strip()
    technique = data.get("technique", "zero_shot")

    if not task:
        return jsonify({
            "success": False,
            "error": "Please enter a task."
        })

    if technique not in app.config["SUPPORTED_TECHNIQUES"]:
        return jsonify({
            "success": False,
            "error": "Invalid prompting technique."
        })

    prompt = generate_prompt(task, technique)

    return jsonify({
        "success": True,
        "prompt": prompt
    })


if __name__ == "__main__":
    app.run(debug=app.config["DEBUG"])