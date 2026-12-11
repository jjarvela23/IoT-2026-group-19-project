from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

storedValues = [{"name": "Thailand", "capital": "Bangkok", "area": 513120},]

#home
@app.route('/', methods=['GET'])
def Home():
    return jsonify({'data': 'hello world'})

#
@app.route('/api/data', methods=['GET'])
def GetData():
    return jsonify(storedValues)
    ...

#Receive new data from sensors
@app.route('/api/sensors', methods=['POST'])
def ReceiveSensors():
    if request.json:
        data = request.json
        storedValues.append(data)
        return "correct", 201
    ...
    return {"error": "data must be JSON"}, 410

if __name__ ==  '__main__':
    
    app.run(debug=True)


def FormJSON():
    current_time = datetime.now()
    postadata = ...
    return 