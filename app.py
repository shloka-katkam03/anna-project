from flask import Flask, render_template, request, jsonify
import requests

app = Flask(__name__)

# Paste your OpenRouter API key here
API_KEY = "YOUR_API_KEY"

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():

    user_message = request.json['message']

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "openai/gpt-3.5-turbo",
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are Anna, an AI health assistant. "
                    "Give simple health advice for symptoms. "
                    "Suggest basic precautions and recommend seeing a doctor for serious symptoms."
                )
            },
            {
                "role": "user",
                "content": user_message
            }
        ]
    }

    try:

        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers=headers,
            json=data
        )

        result = response.json()

        print(result)

        if "choices" in result:
            reply = result["choices"][0]["message"]["content"]
        else:
            reply = "API Error: " + str(result)

        return jsonify({
            "reply": reply
        })

    except Exception as e:

        return jsonify({
            "reply": "Error: " + str(e)
        })


if __name__ == "__main__":
    app.run(debug=True)