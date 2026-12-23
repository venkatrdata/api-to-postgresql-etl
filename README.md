# REST API to PostgreSQL ETL Pipeline

This is a simple ETL project built using Python and PostgreSQL.

The project fetches user data from a REST API, processes it, and stores it in a PostgreSQL database.

### Technologies Used
- Python
- REST API
- PostgreSQL
- SQL
- Git and GitHub

### How It Works
1. Fetch user data from JSONPlaceholder API.
2. Save the raw data as a JSON file.
3. Extract the required fields using Python.
4. Save the transformed data as another JSON file.
5. Load the data into PostgreSQL.

### Project Structure
- `data/` – Stores raw and transformed data.
- `scripts/` – Contains extraction, transformation, and loading scripts.

### How to Run
```bash
pip install requests psycopg2-binary python-dotenv
python scripts/extract.py
python scripts/transform.py
python scripts/load.py
```

Successfully processed and loaded 10 user records into PostgreSQL.

This project helped me understand how a basic ETL pipeline works using Python and SQL.