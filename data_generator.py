import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

routes = [
    "Vijayawada-Hyderabad",
    "Vijayawada-Chennai",
    "Vijayawada-Visakhapatnam",
    "Hyderabad-Bangalore",
    "Delhi-Mumbai"
]

data = []

start_date = datetime(2024, 1, 1)

for i in range(365):  # 1 year data
    for route in routes:
        for hour in range(6, 23, 3):  # trains every 3 hours
            
            date = start_date + timedelta(days=i)
            weekend = 1 if date.weekday() >= 5 else 0
            holiday = 1 if random.random() < 0.1 else 0
            
            base_passengers = random.randint(200, 400)
            
            # Increase demand in evening
            if 17 <= hour <= 22:
                base_passengers += random.randint(100, 200)
            
            # Weekend boost
            if weekend:
                base_passengers += random.randint(50, 150)
            
            # Holiday boost
            if holiday:
                base_passengers += random.randint(150, 250)

            coaches = random.randint(10, 15)
            capacity = coaches * 72

            passenger_count = min(base_passengers, capacity + random.randint(0, 50))

            data.append([
                route,
                date.strftime("%Y-%m-%d"),
                hour,
                passenger_count,
                coaches,
                random.randint(1, 5),
                weekend,
                holiday
            ])

df = pd.DataFrame(data, columns=[
    "Route", "Date", "Hour",
    "Passenger_Count", "Coaches",
    "Platform", "Weekend", "Holiday"
])

df.to_csv("railway_data.csv", index=False)

print("Dataset Created Successfully!")