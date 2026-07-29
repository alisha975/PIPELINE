import pandas as pd
import logging


logger = logging.getLogger(__name__)

def extract_data(file_path: str):
    logger.info(f"starting data extraction from {file_path}")
    try:
        data = pd.read_csv(file_path)
        logger.info(f"Data extracted successfully from {file_path}")
        return data
    except Exception as e:
        logger.exception(f"Error extracting data from {file_path}: {e}")
        raise
