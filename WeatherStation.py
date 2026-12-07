from flask import Flask, jsonify

app = Flask(__name__)

#home
@app.route('/', methods=['GET'])
def Home():
    return jsonify({'data': 'hello world'})

#post sensor values to cloud database
@app.route('/home/post', methods=['POST'])
def PostValues():
    ...

if __name__ ==  '__main__':
    app.run(debug=True)