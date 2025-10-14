from flask import Flask, jsonify, request, render_template
app = Flask(__name__)

@app.route('/')
def index():
    return "Flask app running"

@app.route('/api')
def api():
    import json, os
    path = os.path.join(app.root_path, 'data.json')
    with open(path) as f:
        return jsonify(json.load(f))

if __name__ == '__main__':
    app.run(debug=True)
