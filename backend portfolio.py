from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # Allow frontend requests

# --- Home route ---
@app.route('/')
def home():
    return "Flask backend is running!"

# --- Dummy chat route (no AI yet) ---
@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get("message", "")
    if not user_message:
        return jsonify({"error": "No message provided"}), 400

    # Temporary dummy reply to make backend work
    return jsonify({"reply": f"You said: {user_message}"})

if __name__ == "__main__":
    app.run(debug=True)