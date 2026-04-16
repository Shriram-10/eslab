import RPi.GPIO as gp
from mfrc522 import SimpleMFRC522

reader = SimpleMFRC522()

try:
    text = input("Enter the text you want save: ")

    print("Now place your tag.")

    reader.write(text)

    print("Data written successfully!")

except Exception as e:
    print(f"An error occurred: {e}")

finally:
    gp.cleanup()