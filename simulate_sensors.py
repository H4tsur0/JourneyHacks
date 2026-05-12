import random
import json
import time
from database import update_inventory, get_all_inventory, add_log

def simulate_sensor_reading():
    """
    Simulates warehouse sensors that detect inventory changes.
    In a real system, this would be:
    - Weight sensors on shelves
    - RFID scanners tracking items
    - Barcode scanners at entry/exit points
    
    For the hackathon, we randomly adjust quantities to simulate usage.
    """
    
    items = get_all_inventory()
    
    sensor_data = {}
    
    print("\n" + "="*50)
    print("SENSOR READING SIMULATION")
    print("="*50)
    
    for item in items:
        item_name = item['item_name']
        current_qty = item['current_quantity']
        
        change = random.randint(-10, 5)
        
        new_quantity = max(0, current_qty + change)
        
        sensor_data[item_name] = new_quantity
        
        update_inventory(item_name, new_quantity)
        
        if change < 0:
            print(f"📉 {item_name}: {current_qty} → {new_quantity} (used {abs(change)} units)")
        elif change > 0:
            print(f"📈 {item_name}: {current_qty} → {new_quantity} (added {change} units)")
        else:
            print(f"➡️  {item_name}: {current_qty} (no change)")
    
    with open('sensor_data.json', 'w') as f:
        json.dump(sensor_data, f, indent=2)
    
    add_log("Sensor reading completed - all items updated")
    
    print("\n✓ Sensor data saved to sensor_data.json")
    print("="*50 + "\n")
    
    return sensor_data


def continuous_simulation(interval=10):
    """
    Run continuous sensor simulation (useful for demo).
    This simulates sensors that constantly monitor stock levels.
    
    Args:
        interval: Time in seconds between readings
    """
    print("Starting continuous sensor simulation...")
    print(f"Readings every {interval} seconds. Press Ctrl+C to stop.\n")
    
    try:
        while True:
            simulate_sensor_reading()
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\n\nSimulation stopped by user.")


if __name__ == '__main__':
    print("Running single sensor simulation...")
    simulate_sensor_reading()
    
    # continuous_simulation(interval=10)