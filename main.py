import logging
import os
import config

from src.extract import extract_data
from src.load import load_data
from src.transform import transform_data
from src.validate import validate_data


log_dir = "logs"

if not os.path.exists(log_dir):
    os.makedirs(log_dir)


logging.basicConfig(
    filename=os.path.join(log_dir, 'pipeline.log'),
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

def main():
    file_path =config.FILE_PATH

    try:
    # Extract data
        data = extract_data(file_path)

        #validae data
        data = validate_data(data)

        #Transform data
        data =transform_data(data)


        #load data
        load_data(
                data=data, 
                db_user=config.DB_USER, 
                db_password=config.DB_PASSWORD, 
                db_host=config.DB_HOST, 
                db_port=config.DB_PORT, 
                db_name=config.DB_NAME, 
                table_name=config.TABLE_NAME
            )

        logger.info("Data Pipeline completed successfully!")

    except Exception as e:
        logger.error(f"Pipeline failed: {e}")



if __name__ == "__main__":
    main()