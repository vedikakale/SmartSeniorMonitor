import board
import busio
import adafruit_ssd1306
from PIL import Image, ImageDraw, ImageFont

i2c = busio.I2C(board.SCL, board.SDA)

oled = adafruit_ssd1306.SSD1306_I2C(
    128, 64, i2c, addr=0x3C
)

oled.fill(0)

image = Image.new("1", (128, 64))
draw = ImageDraw.Draw(image)

font = ImageFont.load_default()

draw.text((5, 5), "Senior Monitor", font=font, fill=255)
draw.text((5, 25), "System Online!", font=font, fill=255)
draw.text((5, 45), "OLED Working", font=font, fill=255)

oled.image(image)
oled.show()
