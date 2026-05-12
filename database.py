import sqlite3
from datetime import datetime

def init_database():
    """
    Initialize the SQLite database with required tables.
    This creates two tables:
    1. inventory - stores current stock levels for each item
    2. logs - tracks all inventory events and changes
    """
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS inventory (
            item_id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_name TEXT UNIQUE NOT NULL,
            current_quantity INTEGER NOT NULL,
            min_threshold INTEGER DEFAULT 30,
            last_updated DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS logs (
            log_id INTEGER PRIMARY KEY AUTOINCREMENT,
            event TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('SELECT COUNT(*) FROM inventory')
    if cursor.fetchone()[0] == 0:
        sample_items = [
            ('Dark Chocolate Bars', 100, 50),
            ('Milk Chocolate Bars', 150, 75),
            ('White Chocolate Bars', 80, 40),
            ('Chocolate Truffles', 60, 30),
            ('Chocolate Chips', 200, 100),
            ('Cocoa Powder', 120, 60)
        ]
        
        cursor.executemany(
            'INSERT INTO inventory (item_name, current_quantity, min_threshold) VALUES (?, ?, ?)',
            sample_items
        )
        
        cursor.execute(
            'INSERT INTO logs (event) VALUES (?)',
            ('Database initialized with sample items',)
        )
    
    conn.commit()
    conn.close()
    print("✓ Database initialized successfully")


def update_inventory(item_name, new_quantity):
    """
    Update inventory quantity for a specific item.
    This simulates what would happen when sensors detect stock changes.
    """
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    
    cursor.execute(
        '''UPDATE inventory 
           SET current_quantity = ?, last_updated = ? 
           WHERE item_name = ?''',
        (new_quantity, datetime.now(), item_name)
    )
    
    cursor.execute(
        'INSERT INTO logs (event) VALUES (?)',
        (f'Updated {item_name} to quantity {new_quantity}',)
    )
    
    conn.commit()
    conn.close()


def get_all_inventory():
    """
    Retrieve all inventory items with their current status.
    Returns a list of dictionaries with item details.
    """
    conn = sqlite3.connect('inventory.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT item_id, item_name, current_quantity, min_threshold, last_updated
        FROM inventory
        ORDER BY item_name
    ''')
    
    items = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return items


def get_recent_logs(limit=10):
    """
    Get recent activity logs for the dashboard.
    Shows what's been happening in the warehouse.
    """
    conn = sqlite3.connect('inventory.db')
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute(
        'SELECT event, timestamp FROM logs ORDER BY timestamp DESC LIMIT ?',
        (limit,)
    )
    
    logs = [dict(row) for row in cursor.fetchall()]
    conn.close()
    
    return logs


def add_log(event_message):
    """
    Add a new log entry for tracking warehouse events.
    """
    conn = sqlite3.connect('inventory.db')
    cursor = conn.cursor()
    
    cursor.execute(
        'INSERT INTO logs (event) VALUES (?)',
        (event_message,)
    )
    
    conn.commit()
    conn.close()


if __name__ == '__main__':
    init_database()