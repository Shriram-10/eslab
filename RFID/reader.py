import RPi.GPIO as gp
from mfrc522 import SimpleMFRC522

reader = SimpleMFRC522()

try:
    print("Hold a tag nearby to scan.")

    id, text = reader.read()

    print(f"Tag factory ID: {id}")
    print(f"Stored Data: {text}")

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    gp.cleanup()