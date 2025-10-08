from flask import Flask, request, jsonify
import yaml
import secrets as s
import pickle

app = Flask(__name__)

with open('config.yaml', 'r') as f:
CONFIG = yaml.safe_load(f)

@app.route('/')
def index():
# return a value that uses the hardcoded secret
return jsonify({
'message': 'Hello',
'service': CONFIG.get('service_name'),
'api_key_preview': s.API_KEY[:8]  # leaks secret prefix
})

@app.route('/error')
def error():
# uncaught exception with internal details
raise RuntimeError('Something went wrong with processing user=%s' % request.args.get('user'))

@app.route('/deserialize', methods=['POST'])
def deserialize():
# insecure: untrusted pickle deserialization
data = request.get_data()
obj = pickle.loads(data) 
return jsonify({'received': str(obj)})

if __name__ == '__main__':
app.run(host='0.0.0.0', port=5000, debug=True)
