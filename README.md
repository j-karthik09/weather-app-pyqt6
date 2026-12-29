# Weather App
![Weather App](screenshot.png)

A desktop weather application built with Python and PyQt6 that fetches live weather data using the OpenWeather API.

## Features
- Search weather by city name
- Displays temperature, weather condition, and emoji icon
- Error handling for invalid city names
- API key stored securely using environment variables

## Tech Stack
- Python
- PyQt6
- OpenWeather API
- Requests
- python-dotenv

## Setup
1. Clone the repository
2. Install dependencies:
   pip install -r requirements.txt
3. Create a `.env` file and add your API key:
   API_KEY=your_openweather_api_key
4. Run the app:
   python main.py
