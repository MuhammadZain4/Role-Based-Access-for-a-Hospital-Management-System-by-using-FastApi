from sqlalchemy import create_engine
import logging
logger=logging.getLogger(__name__)
server=r'DESKTOP-HN5RUV9\SQLEXPRESS'
database='Hospital_management_api'
driver='ODBC Driver 17 for SQL Server'


def get_connection():
    connection_string=(
        f'mssql+pyodbc://@{server}/{database}'
        f'?driver={driver.replace(" ","+")}&trusted_connection=yes'
    )
    return create_engine(connection_string)
engine=get_connection()
logger.info("database connected succesfully")