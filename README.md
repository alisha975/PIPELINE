#  Netflix Data Pipeline using Python & PostgreSQL

A modular ETL (Extract, Transform, Load) data pipeline built with Python that reads Netflix titles data from a CSV file, validates and transforms the data, and loads it into a PostgreSQL database.

This project demonstrates fundamental Data Engineering concepts such as data ingestion, validation, transformation, logging, environment configuration, and database loading.

---

##  Project Overview

This pipeline performs the following operations:

1. Extracts data from a CSV file.
2. Validates the dataset.
3. Cleans and transforms the data.
4. Loads the processed data into PostgreSQL.
5. Logs every pipeline step.

---

## Architecture

```
                  Netflix CSV
                       │
                       ▼
              Data Extraction
                       │
                       ▼
              Data Validation
                       │
                       ▼
            Data Transformation
                       │
                       ▼
            PostgreSQL Database
                       │
                       ▼
                  Pipeline Logs
```

---

##  Project Structure

```
netflix-data-pipeline/
│
├── data/
│   └── netflix_titles.csv
│
├── logs/
│   └── pipeline.log
│
├── src/
│   ├── extract.py
│   ├── validate.py
│   ├── transform.py
│   └── load.py
│
├── config.py
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Technologies Used

- Python 3.x
- Pandas
- PostgreSQL
- SQLAlchemy
- python-dotenv
- Logging

---

## 🔄 ETL Pipeline Flow

### 1️⃣ Extract

- Reads Netflix CSV dataset
- Handles file reading errors
- Logs extraction status

---

### 2️⃣ Validate

Checks the dataset for:

- Missing values
- Duplicate records

Validation logs are stored in the log file.

---

### 3️⃣ Transform

Performs the following transformations:

- Fill missing ratings
- Fill missing country values
- Fill missing director names
- Fill missing cast names
- Fill missing duration values
- Extract movie duration (minutes)
- Extract TV show seasons
- Remove the original duration column

---

### 4️⃣ Load

- Connects to PostgreSQL
- Loads cleaned data into the database
- Replaces the existing table
- Logs successful execution

---

## 📊 Dataset

Dataset Used:

Netflix Movies and TV Shows Dataset

Source:
https://www.kaggle.com/datasets/shivamb/netflix-shows

---

## 🛠️ Installation

Clone the repository

```bash
git clone https://github.com/alisha975/DATA_PIPELINE.git

cd data-pipeline
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

Windows

```bash
venv\Scripts\activate
```

Linux / Mac

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ⚙️ Environment Variables

Create a `.env` file

```
DB_USER=postgres
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=your port
DB_NAME=postgres
TABLE_NAME=netflix_data
```

---

## ▶️ Run the Project

```bash
python main.py
```

---

## 📁 Output

The pipeline will:

- Read Netflix dataset
- Validate records
- Transform the dataset
- Insert records into PostgreSQL
- Generate pipeline logs

---

## 📸 Screenshots

You can add:

- VS Code project structure
- PostgreSQL table
- Pipeline log
- Terminal output

---

## 📚 What I Learned

During this project, I learned:

- ETL (Extract, Transform, Load)
- Data Ingestion
- Modular Python project structure
- Logging
- PostgreSQL integration
- SQLAlchemy
- Environment variables using dotenv
- Building maintainable data pipelines

---

## 🚀 Future Improvements

- Add unit tests
- Dockerize the application
- Schedule using Apache Airflow
- Support multiple CSV files
- Add data quality checks
- Create pipeline monitoring dashboard
- Integrate with cloud storage (AWS S3 / GCS)

---

## 👩‍💻 Author

**Alisha Kumari**

If you found this project helpful, feel free to ⭐ this repository.
