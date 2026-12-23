import os
from dotenv import load_dotenv

load_dotenv()
import json
import psycopg2

# Read transformed data
with open("data/transformed_users.json", "r") as file:
    users = json.load(file)

# Connect to PostgreSQL
conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    port=os.getenv("DB_PORT")
)

cursor = conn.cursor()

# Insert records
for user in users:
    cursor.execute(
        """
        INSERT INTO users
        (id, name, email, city, company_name)
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (id) DO NOTHING
        """,
        (
            user["id"],
            user["name"],
            user["email"],
            user["city"],
            user["company_name"]
        )
    )

conn.commit()

print("Data loaded successfully!")
print("Total records:", len(users))

cursor.close()
conn.close()