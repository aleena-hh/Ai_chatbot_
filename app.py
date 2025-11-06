from flask import Flask, send_file, request, jsonify

app = Flask(__name__)

# Serve index.html from the main folder
@app.route('/')
def home():
    print("Serving index.html!")  # Debug print to confirm
    return send_file('index.html')

# Endpoint to analyze user message (called from JavaScript in index.html)
@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.get_json()
    message = data.get("message", "")
    # Simple scam detection logic - change or upgrade for your needs
    scam_keywords = ["prize", "winner", "lottery", "urgent", "bank", "verify", "account", "password"]
    message_lower = message.lower()
    if any(word in message_lower for word in scam_keywords):
        result = "Warning: This message may be a scam!"
    else:
        result = "No obvious scam detected."
    return jsonify({"result": result})

if __name__ == '__main__':
    app.run(debug=True)
