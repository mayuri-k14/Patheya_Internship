import psycopg
from psycopg.rows import dict_row

from config.settings import settings


def get_connection():

    conn = psycopg.connect(
        host=settings.DB_HOST,
        dbname=settings.DB_NAME,
        user=settings.DB_USER,
        password=settings.DB_PASSWORD,
        port=settings.DB_PORT,
        row_factory=dict_row
    )

    return conn