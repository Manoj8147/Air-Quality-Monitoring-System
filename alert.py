def get_aqi_category(aqi_value):
    """Returns category and recommended action based on AQI value."""
    if aqi_value <= 50:
        return "Good", "✅ Air quality is satisfactory. Safe for outdoor activities.", "LOW"
    elif aqi_value <= 100:
        return "Satisfactory", "✅ Minor breathing discomfort to sensitive people.", "LOW"
    elif aqi_value <= 200:
        return "Moderate", "⚠️ Breathing discomfort to the people with lungs, asthma and heart diseases.", "MEDIUM"
    elif aqi_value <= 300:
        return "Poor", "🚨 Breathing discomfort to most people on prolonged exposure.", "HIGH"
    elif aqi_value <= 400:
        return "Very Poor", "🛑 Respiratory illness on prolonged exposure.", "CRITICAL"
    else:
        return "Severe", "🛑 Affects healthy people and seriously impacts those with existing diseases.", "CRITICAL"

def trigger_alert(predicted_aqi):
    category, message, risk_level = get_aqi_category(predicted_aqi)
    
    print(f"\n--- [ {risk_level} RISK ] ---")
    print(f"Category: {category}")
    print(f"Predicted AQI: {predicted_aqi:.2f}")
    print(f"Health Advice: {message}")
    print("-" * 25)