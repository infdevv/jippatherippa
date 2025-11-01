import flask
import flask_cors
import random
import json

app = flask.Flask(__name__)
flask_cors.CORS(app)

@app.route('/')
def index():
    return "Use /v1/chat/completions on a proxy-enabled bot to rippa it"
@app.route('/v1/chat/completions', methods=['POST'])
def rippa():
    jsonData = flask.request.get_json()
    res = jsonData["messages"][0]["content"].replace("\n", "\\n")

    response_data = {
        "id": f"chatcmpl-{random.randint(0, 9999)}",
        "object": "chat.completion.chunk",
        "created": 1761964828,
        "model": "pippatherippa",
        "system_fingerprint": "pippatherippa",
        "choices": [{
            "index": 0,
            "delta": {"role": "assistant", "content": res},
            "logprobs": None,
            "finish_reason": "stop"
        }]
    }
    return f"data: {json.dumps(response_data)}\n\ndata: [DONE]\n"
 


app.run(host='0.0.0.0', port=5000)

