import logging

logger = logging.getLogger(__name__)

def validate_data(data):
    logger.info("Validation start")

    #check for null
    null_counts = data.isnull().sum()
    if null_counts.sum() > 0:
        logger.warning(f"Null values found : \n {null_counts[null_counts > 0] }")
    else:
        logger.info("No Null values found")

    #check for duplicates
    duplicate_data = data.duplicated().sum()
    logger.info(f"Total duplicates rows : {duplicate_data}")

    return data
