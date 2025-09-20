import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget,QLabel , QLineEdit ,QPushButton ,QVBoxLayout ,QMainWindow
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QIcon , QFontDatabase , QIcon


class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.city_label=QLabel("Enter City Name", self)
        self.input=QLineEdit(self)
        self.get_weather=QPushButton("Get Weather",self)
        self.get_temperature=QLabel(self)
        self.emoji_of_weather=QLabel(self)
        self.condition=QLabel(self)
        self.initUI()

    def initUI(self):

        self.setWindowTitle("Weather App")
        self.setWindowIcon(QIcon("weathericon.jpg"))
        vbox=QVBoxLayout()

        vbox.addWidget(self.city_label)
        vbox.addWidget(self.input)
        vbox.addWidget(self.get_weather)
        vbox.addWidget(self.get_temperature)
        vbox.addWidget(self.emoji_of_weather)
        vbox.addWidget(self.condition)

        self.city_label.setAlignment(Qt.AlignCenter)
        self.get_temperature.setAlignment(Qt.AlignCenter)
        self.emoji_of_weather.setAlignment(Qt.AlignCenter)
        self.condition.setAlignment(Qt.AlignCenter)
        self.input.setAlignment(Qt.AlignCenter)

        self.city_label.setObjectName("city_label")
        self.input.setObjectName("input")
        self.get_weather.setObjectName("get_weather")
        self.get_temperature.setObjectName("get_temperature")
        self.emoji_of_weather.setObjectName("emoji_of_weather")
        self.condition.setObjectName("condition")
        

        self.setLayout(vbox)
        QFontDatabase.addApplicationFont("Poppins-Regular.ttf")

        self.setStyleSheet("""

            QLabel{
                font-family: "Trebuchet MS";
             
            }
            QLabel#city_label{
                font-size:60px;
                
                        
            }
            QLabel#get_temperature{
                font-size:50px;
                font-style:italic;
                
                        
            }
            QLabel#condition{
                font-size:50px;
                
         
            }
            QLabel#emoji_of_weather{
                font-size:80px;
                font-family: "Segoe UI Emoji";
                
         
            }
            QPushButton{
                padding:10px;
                font-family: "Trebuchet MS";
                font-size:50px;
                color:#333;
                
                                    
            }
            QLineEdit{
                           font-size:40px;
                        
                           
            }
        
        """)

        self.get_weather.clicked.connect(self.get_weat)

    def get_weat(self):
       
        
        key="096266d1c0ffb4d7d579520b979248ba"
        city=self.input.text()
        url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={key}"

        try:
            response=requests.get(url)
            response.raise_for_status()
            data=response.json()
            if data["cod"] == 200:
                self.display_weather(data)
        except requests.exceptions.HTTPError as HTTP_error:
            match response.status_code:
                case 400:
                    self.display_error("Bad request\nPlease check your input")
                case 401:
                    self.display_error("Unauthorized\nInvalid API key")
                case 403:
                    self.display_error("Forbidden\nAccess is denied")
                case 404:
                    self.display_error("Not found\nCity not found")
                case 500:
                    self.display_error("Internal Server Error\nPlease try again later")
                case 502:
                    self.display_error("Bad Gateway\nInvalid response from the server")
                case 503:
                    self.display_error("Service Unavaible\nServer is down")
                case 504:
                    self.display_error("Gateway Timeout\nNo response from server")
                case _:
                    self.display_error(f"HTTP error occured/n{HTTP_error}")
        except requests.exceptions.ConnectionError:
            self.display_error("Connection Error:\nCheck your internet connection")
        except requests.exceptions.Timeout:
            self.display_error("Timeout Error")

        except requests.exceptions.TooManyRedirects:
            self.display_error("Too many Redirects")
        except requests.exceptions.RequestException as req_error:
            self.display_error(f"Request Error:{req_error}")

    def display_weather(self,data):

        temprature=data["main"]["temp"]
        temprature_f=temprature-273.15
        self.get_temperature.setText(f"{temprature_f:.1f}\u00B0C")
        print(data)
        description=data["weather"][0]["description"]
        self.condition.setText(f"{description}")
        
        weather_id=data["weather"][0]["id"]
        self.emoji_of_weather.setText(self.get_weather_emoji(weather_id))

    def display_error(self,message):
        self.get_temperature.setText(message)

    @staticmethod
    def get_weather_emoji(weather_id):
        if weather_id >= 200 and weather_id <= 232:
            return "⛈️"
        elif weather_id >= 300 and weather_id <= 331:
            return "🌦️"
        elif weather_id >= 500 and weather_id <= 551:
            return "🌧️"
        elif weather_id >= 500 and weather_id <= 551:
            return "🌦️"
        elif weather_id >= 600 and weather_id <= 662:
            return "❄️"
        elif weather_id >= 701 and weather_id <= 741:
            return "🌫️"
        elif weather_id == 762:
            return "🌋"
        elif weather_id == 771:
            return "💨"
        elif weather_id == 781:
            return "🌪️"
        elif weather_id == 800:
            return "☀️"
        elif weather_id >= 801 and weather_id <= 804:
            return "☁️"
        else: 
            return ""
        


if __name__=='__main__':
    app=QApplication(sys.argv)
    weather=WeatherApp()
    weather.show()
    sys.exit(app.exec_())