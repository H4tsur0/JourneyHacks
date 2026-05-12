
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime

# Email Configuration
# IMPORTANT: For Gmail, you need to use an "App Password" not your regular password
# Generate one at: https://myaccount.google.com/apppasswords
EMAIL_CONFIG = {
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
    'sender_email': 'your_email@gmail.com',  # Change this
    'sender_password': 'your_app_password',   # Change this (use app password)
    'receiver_email': 'receiver@gmail.com'    # Change this
}


def send_low_stock_alert(item_name, current_qty, min_threshold, recommendation):
    """
    Sends an email alert when stock is low.
    
    Args:
        item_name: Name of the item
        current_qty: Current quantity
        min_threshold: Minimum threshold
        recommendation: Recommendation dict from recommendation engine
    
    Returns:
        True if email sent successfully, False otherwise
    """
    
    try:
        msg = MIMEMultipart()
        msg['From'] = EMAIL_CONFIG['sender_email']
        msg['To'] = EMAIL_CONFIG['receiver_email']
        msg['Subject'] = f"⚠️ Low Stock Alert: {item_name}"
        
        body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; padding: 20px;">
            <h2 style="color: #e74c3c;">Low Stock Alert</h2>
            
            <p>This is an automated alert from your Smart Warehouse Inventory System.</p>
            
            <div style="background: #f8f9fa; padding: 15px; border-left: 5px solid #e74c3c; margin: 20px 0;">
                <h3>{item_name}</h3>
                <p><strong>Current Stock:</strong> {current_qty} units</p>
                <p><strong>Minimum Threshold:</strong> {min_threshold} units</p>
                <p><strong>Stock Status:</strong> <span style="color: #e74c3c;">{recommendation['stock_status'].upper()}</span></p>
            </div>
            
            <div style="background: #fff3cd; padding: 15px; border-left: 5px solid #f39c12; margin: 20px 0;">
                <h4>Recommendation:</h4>
                <p><strong>{recommendation['action']}</strong></p>
                <p>{recommendation['reason']}</p>
                <p><strong>Market Trend:</strong> {recommendation['market_trend']} ({recommendation['price_change_pct']}%)</p>
            </div>
            
            <p style="color: #7f8c8d; font-size: 0.9em; margin-top: 30px;">
                Alert generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            </p>
        </body>
        </html>
        """
        
        msg.attach(MIMEText(body, 'html'))
        
        print(f"Sending email alert for {item_name}...")
        
        server = smtplib.SMTP(EMAIL_CONFIG['smtp_server'], EMAIL_CONFIG['smtp_port'])
        server.starttls()
        server.login(EMAIL_CONFIG['sender_email'], EMAIL_CONFIG['sender_password'])
        
        server.send_message(msg)
        server.quit()
        
        print(f"✓ Email alert sent successfully for {item_name}")
        return True
        
    except Exception as e:
        print(f"✗ Failed to send email alert: {e}")
        return False


def send_urgent_restock_alert(recommendations):
    """
    Sends a summary email of all urgent restock items.
    
    Args:
        recommendations: List of recommendation dicts
    """
    
    urgent_items = [r for r in recommendations if r['priority'] == 'urgent']
    
    if not urgent_items:
        print("No urgent items to alert about.")
        return False
    
    try:
        msg = MIMEMultipart()
        msg['From'] = EMAIL_CONFIG['sender_email']
        msg['To'] = EMAIL_CONFIG['receiver_email']
        msg['Subject'] = f"🚨 URGENT: {len(urgent_items)} Items Need Immediate Restocking"
        
        items_html = ""
        for item in urgent_items:
            items_html += f"""
            <div style="background: #fee; padding: 15px; border-left: 5px solid #e74c3c; margin: 10px 0;">
                <h4>{item['item_name']}</h4>
                <p><strong>Stock:</strong> {item['current_qty']} units ({item['stock_status']})</p>
                <p><strong>Market:</strong> {item['market_trend']} ({item['price_change_pct']:+.1f}%)</p>
                <p><strong>Action:</strong> {item['action']}</p>
                <p style="font-size: 0.9em;">{item['reason']}</p>
            </div>
            """
        
        body = f"""
        <html>
        <body style="font-family: Arial, sans-serif; padding: 20px;">
            <h2 style="color: #e74c3c;">🚨 Urgent Restocking Alert</h2>
            
            <p><strong>{len(urgent_items)} items require immediate attention!</strong></p>
            
            {items_html}
            
            <p style="margin-top: 30px;">
                <a href="http://127.0.0.1:5000" style="background: #3498db; color: white; padding: 12px 25px; text-decoration: none; border-radius: 5px; display: inline-block;">
                    View Full Dashboard
                </a>
            </p>
            
            <p style="color: #7f8c8d; font-size: 0.9em; margin-top: 30px;">
                Alert generated at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
            </p>
        </body>
        </html>
        """
        
        msg.attach(MIMEText(body, 'html'))
        
        print(f"Sending urgent summary alert for {len(urgent_items)} items...")
        
        server = smtplib.SMTP(EMAIL_CONFIG['smtp_server'], EMAIL_CONFIG['smtp_port'])
        server.starttls()
        server.login(EMAIL_CONFIG['sender_email'], EMAIL_CONFIG['sender_password'])
        
        server.send_message(msg)
        server.quit()
        
        print(f"✓ Urgent summary email sent successfully")
        return True
        
    except Exception as e:
        print(f"✗ Failed to send urgent summary email: {e}")
        return False


def check_and_send_alerts():
    """
    Check all inventory and send alerts for low stock items.
    This can be called periodically (e.g., via cron job) to monitor inventory.
    """
    from recommendation import get_all_recommendations
    
    print("\n" + "="*50)
    print("CHECKING FOR ALERT CONDITIONS")
    print("="*50)
    
    recommendations = get_all_recommendations()
    
    urgent_count = 0
    for rec in recommendations:
        if rec['priority'] == 'urgent':
            send_low_stock_alert(
                rec['item_name'],
                rec['current_qty'],
                rec['min_threshold'],
                rec
            )
            urgent_count += 1
    
    if urgent_count > 0:
        send_urgent_restock_alert(recommendations)
    
    print(f"\nTotal urgent alerts sent: {urgent_count}")
    print("="*50 + "\n")


if __name__ == '__main__':
    # Test the alert system
    print("Testing email alert system...")
    print("\nNOTE: Make sure to update EMAIL_CONFIG with your credentials!")
    print("For Gmail, use an App Password, not your regular password.")
    print("Generate at: https://myaccount.google.com/apppasswords\n")
    
    # Uncomment to test
    # check_and_send_alerts()