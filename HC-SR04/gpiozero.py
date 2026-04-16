from gpiozero import DistanceSensor
from time import sleep
import sqlite3

sensor = DistanceSensor(echo = 24, trigger = 23, max_distance = 2.0)

time_interval = 0.5

conn = sqlite3.connect('radar_log.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS readings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
        distance_cm REAL,
        speed_cms REAL
    )   
''')
conn.commit()

try:
    while True:
        d1 = sensor.distance * 100
        sleep(time_interval)
        d2 = sensor.distance * 100
        speed = abs(d2 - d1) / time_interval
        cursor.execute("INSERT INTO readings (distance_cm, speed_cms) VALUES (?, ?)", (d2, speed))
        conn.commit()
        print(f"{d2:.1f} cm | speed: {speed:.1f} cm/s")

        sleep(0.5)
except KeyboardInterrupt:
    conn.close()