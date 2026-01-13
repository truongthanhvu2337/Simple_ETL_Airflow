from api_request import fetch_data
from transform import transform_weather_data

import psycopg2


def connect_db():
    print("Connecting to the PostgreSQL database...")
    try:
        conn = psycopg2.connect(
            dbname="mydatabase",
            user="user",
            password="password",
            host="db",
            port="5432"
        )
        return conn
    except psycopg2.Error as e:
        print(f"Error connecting to database: {e}")
        raise


def create_table(conn):
    print("Creating weather_data table if not exists...")
    create_table_query = """
    CREATE SCHEMA IF NOT EXISTS dev;
    CREATE TABLE IF NOT EXISTS dev.weather_data (
        id SERIAL PRIMARY KEY,
        city Text,
        temperature float,
        weather_description Text,
        wind_speed float,
        time TIMESTAMP,
        inserted_at TIMESTAMP DEFAULT NOW(),
        utc_offset Text

    );
    """
    with conn.cursor() as cursor:
        cursor.execute(create_table_query)
        conn.commit()
    print("Table created or already exists.")


def insert_record(conn, data):
    print("Inserting record into weather_data table...")
    insert_query = """
    INSERT INTO dev.weather_data
    (city, temperature, weather_description, wind_speed, time, utc_offset)
    VALUES (%s, %s, %s, %s, %s, %s);
    """
    values = (
        data['city'],
        data['temperature'],
        data['weather_description'],
        data['wind_speed'],
        data['time'],
        data['utc_offset']
    )

    with conn.cursor() as cursor:
        cursor.execute(insert_query, values)
        conn.commit()


def main():
    conn = None
    try:
        data = fetch_data()
        transformed_data = transform_weather_data(data)
        conn = connect_db()
        create_table(conn)
        insert_record(conn, transformed_data)
    except Exception as e:
        print(f"An error occurred: {e}")
    finally:
        if conn is not None:
            conn.close()
            print("Database connection closed.")
