from database import get_all_inventory
from market_analyzer import get_market_trend

def generate_recommendation(item_name, current_qty, min_threshold, market_trend):
    """
    Core recommendation logic that combines inventory levels with market trends.
    
    Decision Matrix:
    1. LOW STOCK + RISING PRICES → Restock NOW (urgent)
    2. LOW STOCK + FALLING PRICES → Wait if possible, but monitor
    3. LOW STOCK + STABLE PRICES → Restock soon (normal priority)
    4. SUFFICIENT STOCK → No action needed
    
    Args:
        item_name: Name of the item
        current_qty: Current quantity in stock
        min_threshold: Minimum acceptable quantity
        market_trend: Market analysis data from market_analyzer
    
    Returns:
        Dictionary with recommendation details
    """
    
    if min_threshold > 0:
        stock_level_pct = (current_qty / min_threshold) * 100
    else:
        stock_level_pct = 100
    
    if current_qty <= min_threshold * 0.5:
        stock_status = 'critical'
        stock_urgency = 3
    elif current_qty <= min_threshold:
        stock_status = 'low'
        stock_urgency = 2
    elif current_qty <= min_threshold * 1.5:
        stock_status = 'moderate'
        stock_urgency = 1
    else:
        stock_status = 'sufficient'
        stock_urgency = 0
    
    trend = market_trend.get('trend', 'neutral')
    trend_score = market_trend.get('trend_score', 0)
    price_change = market_trend.get('price_change_pct', 0)
    cocoa_impact = market_trend.get('cocoa_impact', '')
    product_factor = market_trend.get('product_factor', '')
    
    if stock_urgency == 0:
        action = 'No action needed'
        priority = 'none'
        reason = 'Stock levels are healthy. Monitor for seasonal demand changes.'
        color = 'green'
        
    elif stock_urgency >= 2 and trend == 'rising':
        action = 'RESTOCK NOW'
        priority = 'urgent'
        base_reason = f'Stock is {stock_status} and chocolate prices are rising ({price_change:+.1f}%). Buy before costs increase further.'
        if cocoa_impact:
            reason = f'{base_reason} {cocoa_impact}'
        else:
            reason = base_reason
        color = 'red'
        
    elif stock_urgency >= 2 and trend == 'falling':
        action = 'Monitor closely - consider waiting'
        priority = 'medium'
        base_reason = f'Stock is {stock_status} but chocolate prices are falling ({price_change:+.1f}%). Wait for better rates if possible.'
        if cocoa_impact:
            reason = f'{base_reason} {cocoa_impact}'
        else:
            reason = base_reason
        color = 'orange'
        
    elif stock_urgency >= 2 and trend == 'stable':
        action = 'Restock soon'
        priority = 'high'
        base_reason = f'Stock is {stock_status}. Chocolate prices are stable - good time to reorder.'
        if cocoa_impact:
            reason = f'{base_reason} {cocoa_impact}'
        else:
            reason = base_reason
        color = 'orange'
        
    elif stock_urgency == 1 and trend == 'rising':
        action = 'Consider restocking'
        priority = 'medium'
        base_reason = f'Stock is moderate but chocolate prices are trending up ({price_change:+.1f}%). Consider ordering ahead of price increases.'
        if cocoa_impact:
            reason = f'{base_reason} {cocoa_impact}'
        else:
            reason = base_reason
        color = 'yellow'
        
    else:
        action = 'Monitor'
        priority = 'low'
        reason = 'Stock levels acceptable. Continue monitoring chocolate market trends.'
        color = 'green'
    
    return {
        'item_name': item_name,
        'current_qty': current_qty,
        'min_threshold': min_threshold,
        'stock_status': stock_status,
        'stock_level_pct': round(stock_level_pct, 1),
        'market_trend': trend,
        'price_change_pct': round(price_change, 2),
        'action': action,
        'priority': priority,
        'reason': reason,
        'color': color,
        'urgency_score': stock_urgency
    }
    
    # Generate recommendation based on combined factors
    if stock_urgency == 0:
        # Stock is sufficient
        action = 'No action needed'
        priority = 'none'
        reason = 'Stock levels are healthy. Monitor for seasonal demand changes.'
        color = 'green'
        
    elif stock_urgency >= 2 and trend == 'rising':
        # Low stock AND rising prices = URGENT
        action = 'RESTOCK NOW'
        priority = 'urgent'
        base_reason = f'Stock is {stock_status} and chocolate prices are rising ({price_change:+.1f}%). Buy before costs increase further.'
        if cocoa_impact:
            reason = f'{base_reason} {cocoa_impact}'
        else:
            reason = base_reason
        color = 'red'
        
    elif stock_urgency >= 2 and trend == 'falling':
        # Low stock BUT falling prices = WAIT IF POSSIBLE
        action = 'Monitor closely - consider waiting'
        priority = 'medium'
        base_reason = f'Stock is {stock_status} but chocolate prices are falling ({price_change:+.1f}%). Wait for better rates if possible.'
        if cocoa_impact:
            reason = f'{base_reason} {cocoa_impact}'
        else:
            reason = base_reason
        color = 'orange'
        
    elif stock_urgency >= 2 and trend == 'stable':
        # Low stock and stable prices = NORMAL RESTOCK
        action = 'Restock soon'
        priority = 'high'
        base_reason = f'Stock is {stock_status}. Chocolate prices are stable - good time to reorder.'
        if cocoa_impact:
            reason = f'{base_reason} {cocoa_impact}'
        else:
            reason = base_reason
        color = 'orange'
        
    elif stock_urgency == 1 and trend == 'rising':
        # Moderate stock but prices rising = PREEMPTIVE
        action = 'Consider restocking'
        priority = 'medium'
        base_reason = f'Stock is moderate but chocolate prices are trending up ({price_change:+.1f}%). Consider ordering ahead of price increases.'
        if cocoa_impact:
            reason = f'{base_reason} {cocoa_impact}'
        else:
            reason = base_reason
        color = 'yellow'
        
    else:
        # Other cases = MONITOR
        action = 'Monitor'
        priority = 'low'
        reason = 'Stock levels acceptable. Continue monitoring chocolate market trends.'
        color = 'green'
    
    return {
        'item_name': item_name,
        'current_qty': current_qty,
        'min_threshold': min_threshold,
        'stock_status': stock_status,
        'stock_level_pct': round(stock_level_pct, 1),
        'market_trend': trend,
        'price_change_pct': round(price_change, 2),
        'action': action,
        'priority': priority,
        'reason': reason,
        'color': color,
        'urgency_score': stock_urgency
    }


def get_all_recommendations():
    """
    Generate recommendations for all inventory items.
    Returns a list of recommendations sorted by priority.
    """
    inventory = get_all_inventory()
    recommendations = []
    
    print("\n" + "="*50)
    print("GENERATING RESTOCKING RECOMMENDATIONS")
    print("="*50)
    
    for item in inventory:
        market_trend = get_market_trend(item['item_name'])
        
        rec = generate_recommendation(
            item_name=item['item_name'],
            current_qty=item['current_quantity'],
            min_threshold=item['min_threshold'],
            market_trend=market_trend
        )
        
        recommendations.append(rec)
        
        print(f"\n{rec['item_name']}:")
        print(f"  Stock: {rec['current_qty']} units ({rec['stock_status']})")
        print(f"  Market: {rec['market_trend']} ({rec['price_change_pct']:+.1f}%)")
        print(f"  → {rec['action']} [{rec['priority'].upper()}]")
        print(f"  Reason: {rec['reason']}")
    
    print("\n" + "="*50 + "\n")
    
    priority_order = {'urgent': 0, 'high': 1, 'medium': 2, 'low': 3, 'none': 4}
    recommendations.sort(key=lambda x: priority_order.get(x['priority'], 5))
    
    return recommendations


if __name__ == '__main__':
    recommendations = get_all_recommendations()
    
    print("\nTOP PRIORITY ITEMS:")
    print("-" * 50)
    for rec in recommendations[:3]:
        print(f"{rec['item_name']}: {rec['action']}")