"""Sensor reading functions"""

def read_cpu_temp():
    """Read CPU temperature from thermal zone"""
    try:
        with open('/sys/class/thermal/thermal_zone0/temp', 'r') as f:
            temp = int(f.read().strip()) / 1000.0
        return temp
    except Exception as e:
        print(f"Error reading temperature: {e}")
        return None

def read_pm25():
    """
    Placeholder for PM2.5 sensor reading
    Replace this with your actual sensor code later
    """
    # TODO: Implement PM2.5 sensor reading
    return None
