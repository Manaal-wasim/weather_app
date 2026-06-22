from flask import Flask, render_template, request
import requests
import os

app = Flask(__name__)

# Replace with your actual API key
API_KEY = '731524b22f07919f29af17af4f147e56'
BASE_URL = 'http://api.openweathermap.org/data/2.5/weather'
def get_weather_class(weather_id):
    # Weather codes reference: https://openweathermap.org/weather-conditions
    if 200 <= weather_id < 300:  # Thunderstorm
        return 'stormy'
    elif 300 <= weather_id < 600:  # Drizzle/Rain
        return 'rainy'
    elif 600 <= weather_id < 700:  # Snow
        return 'snowy'
    elif 800 == weather_id:  # Clear
        return 'sunny'
    elif 801 <= weather_id <= 804:  # Clouds
        return 'cloudy'
    else:
        return 'sunny'  # default

@app.route('/', methods=['GET', 'POST'])
def index():
    weather_data = None
    error = None
    
    if request.method == 'POST':
        city = request.form.get('city')
        country = request.form.get('country')
        
        if city and country:
            try:
                # Construct the query parameters
                params = {
                    'q': f'{city},{country}',
                    'appid': API_KEY,
                    'units': 'metric'  # For Celsius
                }
                
                response = requests.get(BASE_URL, params=params)
                response.raise_for_status()  # Raises an error for bad status codes
                
                data = response.json()
                
                # Extract relevant weather information
                weather_data = {
                    'city': data['name'],
                    'country': data['sys']['country'],
                    'temp': data['main']['temp'],
                    'description': data['weather'][0]['description'],
                    'icon': data['weather'][0]['icon'],
                    'weather_class': get_weather_class(data['weather'][0]['id'])
                }
                
            except requests.exceptions.RequestException as e:
                error = f"Error fetching weather data: {str(e)}"
            except (KeyError, IndexError):
                error = "Invalid data received from weather service"
        else:
            error = "Please enter both city and country"
    
    return render_template('index.html', weather=weather_data, error=error)

if __name__ == '__main__':
    app.run(debug=True)