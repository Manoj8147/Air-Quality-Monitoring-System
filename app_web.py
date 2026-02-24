from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_TOKEN = "ec76e9413b5ae41540ce868927380673f5608776"

STATE_CITY_MAP = {
    "Karnataka": ["Bengaluru", "Mysuru", "Hubballi", "Mangaluru"],
    "Delhi": ["Delhi", "Noida", "Gurugram"],
    "Maharashtra": ["Mumbai", "Nagpur", "Pune"],
    "West Bengal": ["Kolkata", "Howrah", "Siliguri"],
    "Tamil Nadu": ["Chennai", "Coimbatore", "Madurai"]
}

def get_eco_status(aqi):
    if aqi <= 50: 
        return {"status": "Pristine", "color": "#2ecc71", "msg": "The earth is breathing clearly."}
    elif aqi <= 150: 
        return {"status": "Balanced", "color": "#f1c40f", "msg": "A light haze settles over the trees."}
    elif aqi <= 250:
        return {"status": "Strained", "color": "#e67e22", "msg": "The environment is under stress."}
    else:
        return {"status": "Critical", "color": "#e74c3c", "msg": "Atmospheric emergency detected."}

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    sel_state = request.form.get('state')
    sel_city = request.form.get('city')
    lat = request.form.get('lat')
    lng = request.form.get('lng')
    current_step = request.form.get('step', 'welcome')

    if request.method == 'POST':
        data = None
        if lat and lng:
            url = f"https://api.waqi.info/feed/geo:{lat};{lng}/?token={API_TOKEN}"
            res = requests.get(url).json()
            data = res.get('data') if res.get('status') == 'ok' else None
        elif sel_city:
            url = f"https://api.waqi.info/feed/{sel_city}/?token={API_TOKEN}"
            res = requests.get(url).json()
            data = res.get('data') if res.get('status') == 'ok' else None

        if data and isinstance(data, dict):
            aqi_val = int(data.get('aqi', 0))
            result = {
                "city": data.get('city', {}).get('name', 'N/A').split(',')[0].upper(),
                "aqi": aqi_val,
                "temp": data.get('iaqi', {}).get('t', {}).get('v', '--'),
                "hum": data.get('iaqi', {}).get('h', {}).get('v', '--'),
                "eco": get_eco_status(aqi_val)
            }
            current_step = 'result'

    return render_template('index.html', locations=STATE_CITY_MAP, result=result, step=current_step)

if __name__ == '__main__':
    app.run(debug=True)