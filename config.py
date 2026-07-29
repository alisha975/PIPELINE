import os
from dotenv import load_dotenv

# Load environment variables from the .env file
load_dotenv()

# Assign variables
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
TABLE_NAME = os.getenv("TABLE_NAME")

FILE_PATH = os.getenv("FILE_PATH")