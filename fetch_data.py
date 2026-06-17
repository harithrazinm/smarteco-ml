import requests
import pandas as pd

CHANNEL_ID = "3292550"
READ_API_KEY = "IM6JPNS65Z3YQN0M"

url = f"https://api.thingspeak.com/channels/{CHANNEL_ID}/feeds.json?api_key={READ_API_KEY}&results=8000"

response = requests.get(url)

data = response.json()

rows = []

for feed in data["feeds"]:

    if feed["field1"] and feed["field2"]:

        rows.append({
            "temperature": float(feed["field1"]),
            "humidity": float(feed["field2"]),
            "created_at": feed["created_at"]
        })

df = pd.DataFrame(rows)

df.to_csv("sensor_data.csv", index=False)

print(df.head())
print("Total Records:", len(df))