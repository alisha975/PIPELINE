import logging

logger = logging.getLogger(__name__)


def transform_data(data):
    logger.info("Transforming data")

    #fill  missing values
    data['rating'] = data['rating'].fillna('Not Rated')
    data['duration'] = data['duration'].fillna('unknown')
    data['date_added'] = data['date_added'].fillna('unknown')
    data['country'] = data['country'].fillna('unknown country')
    data['cast'] = data['cast'].fillna('unknown cast')
    data['director'] = data['director'].fillna('unknown director')

     
    #Extract duration minutes and duration seasons
    data['duration_minutes'] = data['duration'].str.extract(r'(\d+) min').astype(float)
    data['duration_seasons'] = data['duration'].str.extract(r'(\d+) Season').astype(float)

    #drop orginal duraton column
    data.drop(columns=['duration'], inplace=True)


    logger.info("Transformatuon complete")

    return data




