"""Temperature monitoring API"""
from flask import Flask, jsonify, send_from_directory
from datetime import datetime
import os
from sensors import read_cpu_temp

app = Flask(__name__)

# Configuration
FRONTEND_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'frontend')

@app.route('/')
def index():
    """Serve frontend in development mode"""
    return send_from_directory(FRONTEND_DIR, 'index.html')

@app.route('/api/temp')
def get_temp():
    """Get current temperature"""
    temp = read_cpu_temp()
    if temp is not None:
        return jsonify({
            'temperature': round(temp, 2),
            'timestamp': datetime.now().isoformat(),
            'unit': 'celsius'
        })
    else:
        return jsonify({'error': 'Failed to read temperature'}), 500

@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    # Development mode
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=True)
