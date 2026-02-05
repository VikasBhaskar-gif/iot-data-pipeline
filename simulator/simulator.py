import random
import time

while True:
    temperature = round(random.uniform(25, 35), 2)
    humidity = round(random.uniform(40, 70), 2)

    print(f"Temp: {temperature} °C | Humidity: {humidity} %")
    time.sleep(2)
