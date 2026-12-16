from flask import Flask, request, jsonify
from datetime import datetime
import api.db_api as database

app = Flask(__name__)

#amount of samples displayed at once
sample_amount = 5

credentials = database.Credentials("host", 5432, "database", "user", "password")

#home
@app.route('/', methods=['GET'])
def Home():
    return jsonify({'data': 'hello world'})

#display stored values from database
@app.route('/api/data', methods=['GET'])
def GetData():
    db = database.openConnection(credentials)
    data = []
    for sample in database.getLatestSamples(db, sample_amount):
        json = {"device_id": sample.device_id,
                "temperature": sample.temperature,
                "humidity": sample.humidity,
                "pressure": sample.pressure,
                "timestamp": sample.timestamp
        }
        data.append(json)
    return jsonify(data)

#Receive new data from sensors
@app.route('/api/sensors', methods=['POST'])
def ReceiveSensors():
    if request.is_json:
        data = request.get_json()
        data["time"] = datetime.now()
        sample = database.Sample(data["device_id"], data["temperature"], data["humidity"], data["pressure"], data["time"])
        db = database.openConnection(credentials)
        database.addSample(db, sample)
        #TODO send to database
        return jsonify({"success": "data sent"}), 201
    return jsonify({"error": "data must be JSON"}), 415

if __name__ ==  '__main__':
    db = database.openConnection(credentials)
    database.createTable(db)
    app.run(host='0.0.0.0', port=5000, debug=True)
    
