import subprocess

print("Say cheese!")

# The subprocess.run() command takes a list. 
# Each word and parameter from the terminal command becomes its own string in the list.
# -o means "output file"
# -t 1000 means "give the camera 1000 milliseconds (1 sec) to adjust light before snapping"
subprocess.run(["libcamera-still", "-o", "/home/pi/Desktop/photo.jpg", "-t", "1000"])

print("Photo saved to Desktop!")


from gpiozero import MotionSensor, LED

led = LED(18)
sensor = MotionSensor(4)
i = 0

def capture_photo():
    led.blink(on_time = 0.5, off_time = 0.2, n = 3, background = False)
    filepath = f"/home/pi/Desktop/image_{i}.jpg"
    i += 1
    subprocess.run(["libcamera-still", "-o", filepath, "-t", "1000"])
