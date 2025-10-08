from flask import Flask, request, jsonify
import os
import json
import logging

app = Flask(__name__)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

SERVICE_NAME = os.getenv('SERVICE_NAME', 'vuln-service')
API_KEY_PREVIEW = os.getenv('API_KEY', '')[:8]

@app.route('/')
def index():
    return jsonify({
        'message': 'Hello',
        'service': SERVICE_NAME,
        'api_key_preview': API_KEY_PREVIEW
    })

@app.route('/error')
def error():
    user = request.args.get('user')
    try:
        raise RuntimeError('Simulated failure for user=%s' % user)
    except Exception:
        logger.exception('Error while handling /error for user=%s', user)
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/deserialize', methods=['POST'])
def deserialize():
    # Accept json only
    try:
        obj = request.get_json(force=True)
    except Exception:
        return jsonify({'error': 'Invalid JSON payload'}), 400
    return jsonify({'received': obj})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
