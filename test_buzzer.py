from gpiozero import PWMOutputDevice
from time import sleep

buzzer = PWMOutputDevice(17)

try:
    print("Testing buzzer signal...")

    buzzer.value = 0.5
    sleep(1)

    buzzer.value = 0

    print("Test complete!")

except KeyboardInterrupt:
    print("Stopped")

finally:
    buzzer.off()

