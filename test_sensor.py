import time
import board
import adafruit_dht

sensor = adafruit_dht.DHT22(board.D4)

print("Smart Senior Monitor")
print("Reading temperature and humidity...")

while True:
    try:
        temperature = sensor.temperature
        humidity = sensor.humidity

        print("----------------------")
        print("Temperature:", temperature, "C")
        print("Humidity:", humidity, "%")

    except RuntimeError as error:
        print("Reading error:", error)

    time.sleep(2)
