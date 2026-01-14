from flask import Flask, request, jsonify
from flask_cors import CORS
import logging
from datetime import datetime

app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*"}})

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

@app.route('/echo', methods=['POST'])
def echo():
    try:
        data = request.get_json()
        logger.info(f"Received data: {data}")
        
        response = {
            'success': True,
            'echoed_data': data,
            'server_timestamp': datetime.now().isoformat()
        }
        
        logger.info(f"Sending response: {response}")
        return jsonify(response), 200
    
    except Exception as e:
        logger.error(f"Error processing request: {str(e)}")
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400

if __name__ == '__main__':
    logger.info("Starting Flask echo server on http://localhost:5000")
    app.run(host='localhost', port=5000, debug=True)
