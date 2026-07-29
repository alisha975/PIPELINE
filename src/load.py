import logging
from sqlalchemy import create_engine

logger = logging.getLogger(__name__)

def load_data(data, db_user, db_password, db_host, db_port, db_name, table_name):

    logger.info(f"Loading data into PostgreSQL table: {table_name}...")

    try:
        connection_string = f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
        engine = create_engine(connection_string)

        
        # table_name = 'netflix_data' 
        data.to_sql(
            name=table_name, 
            con=engine, 
            if_exists='replace', 
            index=False
        )

        logger.info(f"Success! Data saved to the '{table_name}' table.")
    except Exception as e:
        logger.error(f"Failed to load Database : {e}")
        raise
