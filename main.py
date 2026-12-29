#date : 28-12-26
import os
from dotenv import load_dotenv
load_dotenv()
import sys
import requests
from PyQt6.QtWidgets import QWidget, QLabel, QPushButton, QLineEdit, QVBoxLayout, QMainWindow, QApplication
from PyQt6.QtCore import Qt

class Weather_app(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label = QLabel("Enter the  city name",self)
        self.input_city = QLineEdit(self)
        self.enter_button = QPushButton("Get_weather",self)
        self.temp_label = QLabel(self)
        self.emoji_label = QLabel(self)
        self.description_label = QLabel(self)
        self.initUI()
    def initUI(self):
        self.setWindowTitle("Weather App")
        vbox = QVBoxLayout()
        vbox.addWidget(self.city_label)
        vbox.addWidget(self.input_city)
        vbox.addWidget(self.enter_button)
        vbox.addWidget(self.temp_label)
        vbox.addWidget(self.emoji_label)
        vbox.addWidget(self.description_label)
        self.setLayout(vbox)
        self.city_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.input_city.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.temp_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.emoji_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.description_label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.input_city.setObjectName("input_city")
        self.enter_button.setObjectName("enter_button")
        self.temp_label.setObjectName("temp_label")
        self.emoji_label.setObjectName("emoji_label")
        self.description_label.setObjectName("description_label")

        self.setStyleSheet("""
                        QLabel,QPushButton{
                        font-size: 20px;
                        font-family: italic;
                        }
                        QLabel#city_label{
                        font-weight: bold;
                        }
                        QPushButton#enter_button{
                        background-color: #4a1035;
                        font-size: 20px;
                        font-family: Arial;
                        }
                        QLineEdit#input_city{
                        font-size: 30px;
                        font-family: Arial;
                        }
                        QLabel#temp_label{
                        font-size: 30px;
                        font-family: Arial;
                        }
                        QLabel#emoji_label{
                        font-size: 50px;
                        font-family: segeo UI emoji;
                        }
                        QLabel#description_label{
                        font-size: 30px;
                        font-family: Arial;
                        }
                            """)

        self.enter_button.clicked.connect(self.Get_weather)
    def Get_weather(self):

        api_key = os.getenv("OPENWEATHER_API_KEY")
        city = self.input_city.text()
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
        try:
            response = requests.get(url)
            response.raise_for_status()
            data = response.json()

            if data["cod"] == 200:
                self.display_weather(data)
        except requests.exceptions.HTTPError as errh:
            match response.status_code:
                case 400:
                    self.display_error("bad request:\nPlease check your input")
                case 401:
                    self.display_error("unauthorised:\nInvalid API key")
                case 403:
                    self.display_error("Forbidden:\nAccess is denied")
                case 404:
                    self.display_error("City Not Found:\nPlease check your input")
                case 500:
                    self.display_error("Internal Server Error:\nPlease try again later")
                case 502:
                    self.display_error("bad Gateway:\nInvalid response from server")
                case 503:
                    self.display_error("Service unavailable:\nserver is down")
                case 504:
                    self.display_error("Gateway timeout:\nNo response from server ")
                case _:
                    self.display_error(f"HTTP error:\n{errh}")
        except requests.exceptions.ConnectionError:
            self.display_error("Connection error:\nPlease check your internet connection")
        except requests.exceptions.Timeout:
            self.display_error("Timeout Error:\nThe request timed out")
        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many redirects:\nPlease the URL")
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request Error:\n{req_error}")
    def display_error(self, message):
        self.temp_label.setText(message)
        self.emoji_label.clear()
        self.description_label.clear()

    def display_weather(self, data):
        self.setStyleSheet("font-size: 20px;")
        temp_k = data["main"]["temp"]
        temperature_c = temp_k - 273.15
        weather_id = data["weather"][0]["id"]
        weather_description = data["weather"][0]["description"]
        print(data)
        self.description_label.setText(weather_description)
        self.emoji_label.setText(self.get_emoji(weather_id))
        self.temp_label.setText(f"{temperature_c:.0f}°C")
    @staticmethod
    def get_emoji(weather_id):
        if 200 <= weather_id <= 232:
            return "⛈️️"
        elif 300 <= weather_id <= 321:
            return "🌦️"
        elif 500 <= weather_id <= 531:
            return "🌧️"
        elif 600 <= weather_id <= 622:
            return "❄️☃️"
        elif 701 <= weather_id <= 754:
            return "〰️"
        elif weather_id == 762:
            return "🌋"
        elif weather_id == 771:
            return "💨"
        elif weather_id == 781:
            return"🌀"
        elif weather_id == 800:
            return"🌞"
        elif 801 <= weather_id <= 804:
            return"☁️"
        else:
            return""



if __name__ == "__main__":
    app = QApplication(sys.argv)
    weather_app = Weather_app()
    weather_app.show()
    sys.exit(app.exec())