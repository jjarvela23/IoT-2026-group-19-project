from flask import Flask, jsonify
from datetime import datetime

app = Flask(__name__)

#home
@app.route('/', methods=['GET'])
def Home():
    return jsonify({'data': 'hello world'})

#
@app.route('/api', methods=['GET'])
def GetSmth():
    
    ...

#Receive new data from sensors
@app.route('/api/sensors', methods=['POST'])
def ReceiveSensors():
    ...

if __name__ ==  '__main__':
    
    app.run(debug=True)


def FormJSON():
    current_time = datetime.now()
    postadata = ...
    return 