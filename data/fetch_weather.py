import requests
import pandas as pd
from datetime import datetime
import boto3
import os
from config import API_KEY, CITY, S3_BUCKET, AWS_REGION

def fetch_weather():
    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    weather = {
        'city': CITY,
        'timestamp': datetime.utcnow().isoformat(),
        'temperature': data['main']['temp'],
        'humidity': data['main']['humidity'],
        'weather': data['weather'][0]['description'],
        'wind_speed': data['wind']['speed']
    }

    df = pd.DataFrame([weather])
    filename = f"weather_{datetime.utcnow().strftime('%Y%m%d_%H%M')}.csv"
    df.to_csv(filename, index=False)
    print(f"Data saved to {filename}")
    return filename

def upload_to_s3(file_path):
    s3 = boto3.client('s3', region_name=AWS_REGION)
    s3.upload_file(file_path, S3_BUCKET, os.path.basename(file_path))
    print(f"Uploaded {file_path} to S3 bucket {S3_BUCKET}")

if __name__ == "__main__":
    file = fetch_weather()
    upload_to_s3(file)

