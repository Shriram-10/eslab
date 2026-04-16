import RPi.GPIO as gp
from time import sleep, time
import sqlite3

trig = 23
echo = 24

gp.setmode(gp.BCM)
gp.setup(trig, gp.OUT)
gp.setup(echo, gp.IN)

gp.output(trig, gp.LOW)

conn = sqlite3.connect('radar_log.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS readings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        dist_cm REAL,
        speed_cms REAL
    )
''')
conn.commit()

sleep(2)

def get_dist():
    gp.output(trig, gp.HIGH)
    sleep(0.00001)
    gp.output(trig, gp.LOW)

    pulse_start = time()
    pulse_end = time()

    while gp.input(echo) == gp.LOW:
        pulse_start = time()
    while gp.input(echo) == gp.HIGH:
        pulse_end = time()

    pulse_duration = pulse_end - pulse_start
    dist = (pulse_duration * 34300) / 2

    return dist

time_interval = 0.5

try:
    while True:
        d1 = get_dist()

        sleep(time_interval)

        d2 = get_dist()

        speed = abs(d2 - d1) / time_interval

        print(f"{d2:.1f} cm | speed: {speed:.1f} cm/s")
        cursor.execute("INSERT INTO readings (distance_cm, speed_cms) VALUES (?, ?)", (d2, speed))
        conn.commit()

        sleep(0.5)

except KeyboardInterrupt:
    conn.close()
    gp.cleanup()
    

