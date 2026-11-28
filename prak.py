from flask import Flask, jsonify, render_template

app = Flask(__name__)

# 5 data dummy sensor kelembapan
data_sensor = [
    {"id": 1, "kelembapan": 65.2},
    {"id": 2, "kelembapan": 70.0},
    {"id": 3, "kelembapan": 58.7},
    {"id": 4, "kelembapan": 62.4},
    {"id": 5, "kelembapan": 74.1}
]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/sensor', methods=['GET'])
def get_sensor():
    return jsonify(data_sensor)

if __name__ == '__main__':
    app.run(debug=True)