import time
import board
import adafruit_dht
import busio
import adafruit_ssd1306

from PIL import Image, ImageDraw, ImageFont

# Initialize sensor
sensor = adafruit_dht.DHT22(board.D4)

# Initialize OLED
i2c = busio.I2C(board.SCL, board.SDA)

oled = adafruit_ssd1306.SSD1306_I2C(
    128, 64, i2c, addr=0x3C
)

# Prepare display
font = ImageFont.load_default()

print("Smart Senior Room Monitor")
print("Monitoring started!")

try:
    while True:
        try:
            temperature = sensor.temperature
            humidity = sensor.humidity

            # Create display image
            image = Image.new("1", (128, 64))
            draw = ImageDraw.Draw(image)

            # Display readings
            draw.text((5, 3), "SENIOR MONITOR", font=font, fill=255)
            draw.text((5, 20), "Temperature:", font=font, fill=255)
            draw.text((85, 20), str(round(temperature, 1)) + " C",
                      font=font, fill=255)

            draw.text((5, 38), "Humidity:", font=font, fill=255)
            draw.text((85, 38), str(round(humidity, 1)) + "%",
                      font=font, fill=255)

            draw.text((5, 54), "Monitoring Active", font=font, fill=255)

            # Update OLED
            oled.image(image)
            oled.show()

            print("Temperature:", temperature, "C")
            print("Humidity:", humidity, "%")

        except RuntimeError as error:
            print("Sensor reading error:", error)

        time.sleep(2)

except KeyboardInterrupt:
    print("Monitor stopped.")

finally:
    oled.fill(0)
    oled.show()
    sensor.exit()
