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
├── data_pipe.ipynb 
├── config.py
├── main.py
├── requirements.txt
└── README.md
```

---
---

##  Development Journey

This project was developed in two phases to simulate a real-world software development workflow—from rapid prototyping to a modular, production-style ETL pipeline.

### 🔹 Phase 1: Prototype in Jupyter Notebook

The file **`data_pipe.ipynb`** contains the complete end-to-end implementation of the ETL pipeline in a single Jupyter Notebook.

The notebook was used to:

- Explore and understand the Netflix dataset
- Read the CSV file using Pandas
- Perform data validation
- Handle missing values
- Transform the dataset
- Connect to PostgreSQL
- Load the processed data into the database
- Verify the ETL workflow

This phase focused on experimentation, learning, and validating the overall pipeline before refactoring the code.

---

### 🔹 Phase 2: Production-Style Python Project

After validating the workflow in the notebook, the pipeline was refactored into a modular Python project following software engineering best practices.

The code was organized into separate modules based on the ETL process:

| Module | Responsibility |
|---------|----------------|
| `extract.py` | Reads data from the CSV file |
| `validate.py` | Performs data quality checks |
| `transform.py` | Cleans and transforms the dataset |
| `load.py` | Loads processed data into PostgreSQL |
| `config.py` | Loads configuration from environment variables |
| `main.py` | Orchestrates the complete ETL pipeline |

Additional improvements made during this phase include:

- ✅ Modular project structure
- ✅ Environment variable management using `.env`
- ✅ Logging for pipeline monitoring
- ✅ Separation of concerns
- ✅ Improved code readability and maintainability
- ✅ Better error handling

> **Note:** The Jupyter Notebook (`data_pipe.ipynb`) is included for learning and experimentation, while the modular Python implementation represents the recommended production-style solution.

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

##  Dataset

Dataset Used:

Netflix Movies and TV Shows Dataset

Source:
https://www.kaggle.com/datasets/shivamb/netflix-shows

---

##  Installation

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

##  Output

The pipeline will:

- Read Netflix dataset
- Validate records
- Transform the dataset
- Insert records into PostgreSQL
- Generate pipeline logs

---

## Screenshots

- VS Code project structure
  
  <img width="335" height="526" alt="image" src="https://github.com/user-attachments/assets/1cea26af-0026-4e93-9e03-08293b4d1097" />

- PostgreSQL table
  
  <img width="998" height="651" alt="image" src="https://github.com/user-attachments/assets/0a040bd7-7928-4d55-83d6-ae6aa2d30657" />

- Pipeline log
  
  <img width="1129" height="587" alt="image" src="https://github.com/user-attachments/assets/8d81c44c-9a79-43fc-b45d-542fe646072d" />


---

##  What I Learned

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

##  Future Improvements

- Add unit tests
- Dockerize the application
- Schedule using Apache Airflow
- Support multiple CSV files
- Add data quality checks
- Create pipeline monitoring dashboard
- Integrate with cloud storage (AWS S3 / GCS)

---

##  Author

**Alisha Kumari**

If you found this project helpful, feel free to ⭐ this repository.
