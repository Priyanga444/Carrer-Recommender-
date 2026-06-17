import psycopg2

DATABASE_URL = "postgresql://neondb_owner:npg_2liNX7sMexKQ@ep-broad-surf-aotq00sv-pooler.c-2.ap-southeast-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"

try:
    conn = psycopg2.connect(DATABASE_URL)
    print("Connected Successfully!")
    conn.close()
except Exception as e:
    print("Error:", e)