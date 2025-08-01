# 🌤️ Weather Data Pipeline using Python, AWS S3, and Athena

This project demonstrates a real-time weather data pipeline built using Python. It automatically collects current weather data from a public API, stores the data in AWS S3, and enables SQL-based querying using AWS Athena. The pipeline is fully automated using Windows Task Scheduler to simulate cron jobs.

---

## 📌 Objective

The purpose of this project is to build a near-real-time data pipeline that:
- Fetches live weather data at scheduled intervals
- Stores each new data point as a uniquely timestamped CSV
- Uploads the data to AWS S3
- Enables SQL-based analysis of weather trends using Athena

---

## 🔧 Technologies Used

- Python (ETL scripting)
- OpenWeatherMap API (real-time weather source)
- AWS S3 (data lake storage)
- AWS Athena (serverless querying)
- Windows Task Scheduler (cron simulation on Windows)
- Git Bash (command line interface)

---

## 📁 Project Structure

- `data/fetch_weather.py`: The main script that extracts, transforms, and loads weather data
- `data/config_sample.py`: A sample config file for user inputs (API key, city, S3 details)
- `.gitignore`: Prevents sensitive files like real config from being tracked
- `README.md`: Project documentation and usage guide

---

## 🚀 How It Works

1. **Extract**: Python fetches live weather data using the OpenWeatherMap API.
2. **Transform**: Extracted data is cleaned and converted into a CSV format with key fields such as temperature, humidity, and wind speed.
3. **Load**: Each CSV file is uploaded to a specified AWS S3 bucket.
4. **Query**: AWS Athena is used to run SQL queries directly on the S3 bucket to analyze weather data over time.

---

## 🔁 Automation Process

- The script is scheduled to run automatically using Windows Task Scheduler.
- It runs every hour (or a custom interval), fetching new weather data each time.
- Each new CSV file is timestamped and stored, creating a growing time-series dataset in S3.

---

## 🧠 Learning Objectives

This project helps you gain practical experience with:
- API integration and data wrangling in Python
- File-based data pipelines
- Cloud storage and access control in AWS S3
- Serverless querying with AWS Athena
- Basic job automation using Task Scheduler

---

## 🛠️ Setup Steps

1. Clone the repository locally.
2. Create your own `config.py` using the provided `config_sample.py` format.
3. Install the required Python libraries.
4. Run the script manually to test local execution and S3 upload.
5. Configure Windows Task Scheduler to automate script execution hourly.
6. Set up an external table in Athena to query the uploaded CSV files.

---

## 📊 Use Case Scenarios

Once data starts accumulating:
- You can calculate hourly or daily temperature averages.
- Detect trends in weather conditions over time.
- Build dashboards or reports using Athena or visualization tools.
- Extend the pipeline to include multiple cities or enrich with additional data.

---

## 📌 Best Practices

- Never upload your actual `config.py` or API keys to GitHub.
- Use `.gitignore` to exclude sensitive files from version control.
- Add error logging to capture issues with API calls or S3 uploads.
- Optimize Athena costs by compressing CSV files or switching to Parquet.

---

## 🛡️ License

This project is open-sourced under the MIT License.

---

## 🤝 Contributing

Pull requests are welcome. For major changes, open an issue first to discuss your ideas or features.
