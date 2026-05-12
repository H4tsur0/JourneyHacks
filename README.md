# Smart Inventory Management System

A comprehensive warehouse inventory management system with real-time monitoring, market trend analysis, and automated recommendations for restocking.

## Features

- **Real-time Inventory Tracking**: Monitor stock levels across multiple chocolate products
- **Market Trend Analysis**: Integration with Yahoo Finance for price trend monitoring
- **Smart Recommendations**: AI-powered restocking recommendations based on inventory levels and market conditions
- **Sensor Simulation**: Simulated IoT sensors for automatic inventory updates
- **Web Dashboard**: Modern, responsive web interface for monitoring and management
- **Alert System**: Email notifications for low stock situations
- **Activity Logging**: Complete audit trail of all inventory changes

## Project Structure

```
smart_inventory/
├── app.py                 # Main Flask application
├── database.py           # SQLite database operations
├── market_analyzer.py    # Yahoo Finance integration for market trends
├── recommendation.py     # AI-powered restocking recommendations
├── simulate_sensors.py   # IoT sensor simulation
├── alerts.py            # Email alert system
├── requirements.txt      # Python dependencies
├── inventory.db         # SQLite database (auto-created)
├── sensor_data.json     # Latest sensor readings
├── static/
│   └── style.css        # Dashboard styling
└── templates/
    └── dashboard.html   # Main dashboard template
```

## Prerequisites

- Python 3.8 or higher
- Internet connection (for market data fetching)

## Installation & Setup

### 1. Clone/Download the Project

Navigate to your projects directory and ensure you're in the `smart_inventory` folder:

```bash
cd path/to/smart_inventory
```

### 2. Install Dependencies

Install all required Python packages:

```bash
pip install -r requirements.txt
```

This will install:
- Flask 3.0.0 (web framework)
- yfinance 0.2.36 (market data)
- pandas 2.2.0 (data analysis)
- requests 2.31.0 (HTTP requests)

### 3. Initialize Database

The database will be automatically created when you first run the application. The system comes pre-loaded with sample chocolate inventory items.

### 4. Run the Application

Start the Flask development server:

```bash
python app.py
```

Or using Python launcher:

```bash
py app.py
```

The application will start and display:

```
==================================================
SMART WAREHOUSE INVENTORY SYSTEM
==================================================
Starting Flask application...
Dashboard will be available at: http://127.0.0.1:5000
==================================================
```

### 5. Access the Dashboard

Open your web browser and navigate to:

**http://127.0.0.1:5000**

## Usage

### Dashboard Overview

The main dashboard shows:
- **Overview Metrics**: Urgent actions, low stock items, total inventory
- **Inventory Table**: Current stock levels for all items
- **Recommendations Grid**: Prioritized restocking recommendations
- **Activity Feed**: Recent warehouse activities

### Key Features

#### 1. Real-time Monitoring
- View current stock levels
- Monitor minimum thresholds
- Track last update times

#### 2. Market Intelligence
- Automatic market trend analysis
- Price change monitoring
- Restocking recommendations based on market conditions

#### 3. Sensor Simulation
Run sensor simulation to update inventory:

```bash
python simulate_sensors.py
```

This simulates IoT sensors detecting stock changes and updates the database.

#### 4. Market Analysis
Analyze current market trends:

```bash
python market_analyzer.py
```

#### 5. Generate Recommendations
View restocking recommendations:

```bash
python recommendation.py
```

### API Endpoints

The system provides REST API endpoints:

- `GET /api/inventory` - Get current inventory data
- `GET /api/recommendations` - Get restocking recommendations
- `POST /api/simulate` - Trigger sensor simulation
- `GET /api/logs` - Get activity logs
- `GET /health` - Health check

## Configuration

### Email Alerts (Optional)

To enable email notifications for low stock alerts:

1. Edit `alerts.py`
2. Update the `EMAIL_CONFIG` dictionary with your Gmail credentials
3. Generate an App Password from Google Account settings
4. Use the App Password (not your regular password)

### Market Data

The system uses Yahoo Finance tickers for market analysis:
- Hershey (HSY) - Chocolate manufacturers
- Mondelez (MDLZ) - Chocolate brands
- Nestle (NESN.SW) - Global chocolate producer

For demo purposes, the system falls back to mock data if Yahoo Finance is unavailable.

## Troubleshooting

### Common Issues

1. **Module Not Found Errors**
   - Ensure all dependencies are installed: `pip install -r requirements.txt`

2. **Database Errors**
   - Delete `inventory.db` and restart the app to recreate the database

3. **Port Already in Use**
   - Change the port in `app.py`: `app.run(port=5001)`

4. **Market Data Unavailable**
   - The system automatically uses mock data for demonstrations

### Database Reset

To reset the database with fresh sample data:

```bash
# Stop the application
# Delete inventory.db
rm inventory.db

# Restart the application
python app.py
```

## Development

### Running Individual Components

Test individual modules:

```bash
# Test database operations
python database.py

# Test market analysis
python market_analyzer.py

# Test recommendations
python recommendation.py

# Test sensor simulation
python simulate_sensors.py
```

### Adding New Items

To add new inventory items, modify the sample data in `database.py`:

```python
sample_items = [
    ('New Item Name', initial_quantity, min_threshold),
    # ... existing items
]
```

## Production Deployment

For production use:

1. Use a production WSGI server (Gunicorn, uWSGI)
2. Set `debug=False` in `app.py`
3. Configure proper database (PostgreSQL, MySQL)
4. Set up proper logging
5. Use environment variables for sensitive data

## License

This project is for educational and demonstration purposes.

## Support

For issues or questions, check the troubleshooting section or examine the code comments for detailed explanations of each component.