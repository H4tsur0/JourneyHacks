from flask import Flask, render_template, jsonify, request
from database import init_database, get_all_inventory, get_recent_logs
from recommendation import get_all_recommendations
from simulate_sensors import simulate_sensor_reading
import json
import os

app = Flask(__name__)

init_database()


@app.route('/')
def dashboard():
    """
    Main dashboard route - displays the warehouse overview.
    Shows inventory levels, recommendations, and recent activity.
    """
    try:
        inventory = get_all_inventory()
        recommendations = get_all_recommendations()
        logs = get_recent_logs(limit=10)
        
        urgent_count = sum(1 for r in recommendations if r['priority'] == 'urgent')
        low_stock_count = sum(1 for i in inventory if i['current_quantity'] <= i['min_threshold'])
        
        return render_template(
            'dashboard.html',
            inventory=inventory,
            recommendations=recommendations,
            logs=logs,
            urgent_count=urgent_count,
            low_stock_count=low_stock_count
        )
    except Exception as e:
        return f"Error loading dashboard: {str(e)}", 500


@app.route('/api/inventory')
def api_inventory():
    """
    API endpoint to get current inventory data as JSON.
    Useful for external integrations or mobile apps.
    """
    try:
        inventory = get_all_inventory()
        return jsonify({
            'success': True,
            'data': inventory
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/recommendations')
def api_recommendations():
    """
    API endpoint to get current recommendations as JSON.
    """
    try:
        recommendations = get_all_recommendations()
        return jsonify({
            'success': True,
            'data': recommendations
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/simulate', methods=['POST'])
def api_simulate():
    """
    API endpoint to trigger a sensor reading simulation.
    This allows the dashboard to update in real-time.
    """
    try:
        sensor_data = simulate_sensor_reading()
        return jsonify({
            'success': True,
            'message': 'Sensor reading completed',
            'data': sensor_data
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/api/logs')
def api_logs():
    """
    API endpoint to get recent activity logs.
    """
    try:
        limit = request.args.get('limit', 10, type=int)
        logs = get_recent_logs(limit=limit)
        return jsonify({
            'success': True,
            'data': logs
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@app.route('/health')
def health_check():
    """
    Health check endpoint to verify the application is running.
    """
    return jsonify({
        'status': 'healthy',
        'service': 'Smart Warehouse Inventory System'
    })


@app.errorhandler(404)
def not_found(e):
    return render_template('404.html'), 404


@app.errorhandler(500)
def server_error(e):
    return f"Internal server error: {str(e)}", 500


if __name__ == '__main__':
    print("\n" + "="*50)
    print("SMART WAREHOUSE INVENTORY SYSTEM")
    print("="*50)
    print("Starting Flask application...")
    print("Dashboard will be available at: http://127.0.0.1:5000")
    print("="*50 + "\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
    
    # Run the Flask development server
    # debug=True enables auto-reload when code changes
    app.run(debug=True, host='0.0.0.0', port=5000)