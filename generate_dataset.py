import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import os

cities = ["Bangalore","Mumbai","Delhi","Hyderabad","Pune"]
sports = ["Football","Badminton","Cricket","Basketball"]
slots = ["Morning","Afternoon","Evening","Night"]
users = ["Corporate","Casual","League"]

data = []

start_date = datetime(2024,1,1)

for i in range(2000):

    date = start_date + timedelta(days=random.randint(0,365))

    city = random.choice(cities)
    sport = random.choice(sports)
    slot = random.choice(slots)
    user = random.choice(users)

    price = random.randint(300,1500)
    bookings = random.randint(5,50)
    utilisation = random.randint(40,100)

    data.append([date,city,sport,slot,user,price,bookings,utilisation])

df = pd.DataFrame(data, columns=[
"Date","City","Sport","Slot","User_Type","Price","Bookings","Utilisation"
])

# Ensure data folder exists
os.makedirs("data", exist_ok=True)

df.to_csv("data/urbanplay_data.csv",index=False)

print("Dataset Generated Successfully!")
