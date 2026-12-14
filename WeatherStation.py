from flask import Flask, request, jsonify
from datetime import datetime

app = Flask(__name__)

#store values, for testing purposes
storedValues = []

#home
@app.route('/', methods=['GET'])
def Home():
    return jsonify({'data': 'hello world'})

#display stored values
@app.route('/api/data', methods=['GET'])
def GetData():
    return jsonify(storedValues)

#Receive new data from sensors
@app.route('/api/sensors', methods=['POST'])
def ReceiveSensors():
    if request.is_json:
        data = request.get_json()
        data["time"] = datetime.now()
        #for testing
        storedValues.append(data)
        return jsonify({"success": "data sent"}), 201
    return jsonify({"error": "data must be JSON"}), 415

if __name__ ==  '__main__':
    
    app.run(debug=True)
