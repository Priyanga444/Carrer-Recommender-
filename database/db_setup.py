import psycopg2
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT

DB_CONFIG = {
    "host":     "localhost",
    "port":     5432,
    "database": "career_recommender_db",
    "user":     "postgres",
    "password": "admin123",
}

def get_connection():
    return psycopg2.connect(**DB_CONFIG)