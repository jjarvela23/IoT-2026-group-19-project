from flask import Flask, request, jsonify
from datetime import datetime
import api.db_api as database

app = Flask(__name__)

#store values, for testing purposes
db = ""

def DatabaseInstance():
    credentials = database.Credentials("localhost", 5432, "databasename", "admin", "password")
    db = database.openConnection(credentials)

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
        sample = database.Sample(data["device_id"], data["temperature"], data["humidity"], data["pressure"], data["time"])
        database.addSample(db, sample)
        #TODO send to database
        return jsonify({"success": "data sent"}), 201
    return jsonify({"error": "data must be JSON"}), 415

if __name__ ==  '__main__':
    DatabaseInstance()
    app.run(debug=True)
    
