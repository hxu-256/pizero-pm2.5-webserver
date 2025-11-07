"""Configuration for temperature monitor"""
import os

# Flask settings
PORT = int(os.environ.get('PORT', 5000))
DEBUG = os.environ.get('DEBUG', 'False').lower() == 'true'

# Sensor settings
SENSOR_TYPE = 'cpu_temp'  # Change to 'pm25' when ready
UPDATE_INTERVAL = 2  # seconds

# Paths (for production installation)
INSTALL_PATH = '/opt/temp-monitor'
WEB_ROOT = '/var/www/html'
