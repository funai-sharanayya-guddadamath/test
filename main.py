import os
from flask import Flask, request, jsonify, render_template

# Point Flask to the 'templates' folder
app = Flask(__name__, template_folder='templates')

# 1. The UI Route (Visual Website)
@app.route('/')
def home():
    # This serves the HTML file we just created
    return render_template('index.html')

# 2. The API Route (Backend Logic)
@app.route('/data', methods=['POST'])
def receive_data():
    try:
        content = request.json
        print(f"Received: {content}")
        
        # Determine a response based on input
        user_msg = content.get('message', '')
        reply = f"I received your message: '{user_msg}'. Validated by Cloud Run!"

        return jsonify({
            "status": "success",
            "message": reply,
            "your_data": content
        }), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)