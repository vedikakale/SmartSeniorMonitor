
import time
import board
import busio
import csv
import os
import adafruit_dht
import adafruit_ssd1306

from datetime import datetime
from PIL import Image, ImageDraw, ImageFont

# Sensor setup
sensor = adafruit_dht.DHT22(board.D4)

# OLED setup
i2c = busio.I2C(board.SCL, board.SDA)
oled = adafruit_ssd1306.SSD1306_I2C(
    128, 64, i2c, addr=0x3C
)

font = ImageFont.load_default()

# Example alert thresholds
MIN_TEMP = 18
MAX_TEMP = 28

MIN_HUMIDITY = 30
MAX_HUMIDITY = 60

# CSV data file
filename = "readings.csv"

if not os.path.exists(filename):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Date",
            "Time",
            "Temperature_C",
            "Humidity_Percent",
            "Status"
        ])

print("Smart Senior Room Monitor")
print("Monitoring started!")

try:
    while True:
        try:
            temperature = sensor.temperature
            humidity = sensor.humidity

            # Check readings
            alerts = []

            if temperature < MIN_TEMP:
                alerts.append("TEMP LOW")

            if temperature > MAX_TEMP:
                alerts.append("TEMP HIGH")

            if humidity < MIN_HUMIDITY:
                alerts.append("HUMIDITY LOW")

            if humidity > MAX_HUMIDITY:
                alerts.append("HUMIDITY HIGH")

            if alerts:
                status = ", ".join(alerts)
            else:
                status = "NORMAL"

            # Buzzer alert simulation
            if alerts:
                buzzer_status = "BUZZER ALERT"
            else:
                buzzer_status = "BUZZER OFF"

            print(buzzer_status)

            # Get current date and time
            now = datetime.now()

            # Save readings
            with open(filename, "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([
                    now.strftime("%Y-%m-%d"),
                    now.strftime("%H:%M:%S"),
                    temperature,
                    humidity,
                    status
                ])

            # Update OLED
            image = Image.new("1", (128, 64))
            draw = ImageDraw.Draw(image)

            draw.text((5, 2), "SENIOR MONITOR",
                      font=font, fill=255)

            draw.text((5, 17),
                      "Temp: " + str(round(temperature, 1)) + " C",
                      font=font, fill=255)

            draw.text((5, 30),
                      "Humidity: " + str(round(humidity, 1)) + "%",
                      font=font, fill=255)

            if alerts:
                draw.text((5, 47), "CHECK ROOM!",
                          font=font, fill=255)
            else:
                draw.text((5, 47), "Status: NORMAL",
                          font=font, fill=255)

            oled.image(image)
            oled.show()

            print("----------------------")
            print("Temperature:", temperature, "C")
            print("Humidity:", humidity, "%")
            print("Status:", status)
            print("Saved to:", filename)

        except RuntimeError as error:
            print("Sensor reading error:", error)

        time.sleep(2)

except KeyboardInterrupt:
    print("Monitoring stopped.")

finally:
    oled.fill(0)
    oled.show()
    sensor.exit()

