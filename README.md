# Pi Zero Temperature Monitor

Real-time CPU temperature monitoring for Raspberry Pi Zero with web interface.

## Features

- Real-time temperature graphing
- Statistics (min/max/avg)
- Auto-updating Chart.js visualization
- REST API for temperature data
- Easy to extend for other sensors (PM2.5, etc.)

## Development Mode (Testing)

Run locally without system installation:
```bash
./run_dev.sh
```

Access at: `http://localhost:5000`


## Project Structure
```
pi-temp-monitor/
├── backend/          # Flask API
├── frontend/         # Web interface
├── systemd/          # Service configs
├── run_dev.sh        # Development mode
└── install.sh        # Production installer
```

## API Endpoints

- `GET /api/temp` - Current temperature
- `GET /api/health` - Health check

## Adding PM2.5 Sensor

Edit `backend/sensors.py` and implement `read_pm25()` function.

## License

MIT
