import psycopg2

conn = psycopg2.connect(
    user="postgres",
    password="postgres",
    host="localhost",
    dbname="astral_db"
)
cursor = conn.cursor()

def clean_data():
    """
    remove rows where ratings are all either 1500 or 0,
    and report the number of rows deleted.
    """
    cursor.execute("""
        DELETE FROM players
        WHERE ((bullet_rating = 1500 OR bullet_rating = 0)
        AND (blitz_rating = 1500 OR blitz_rating = 0)
        AND (rapid_rating = 1500 OR rapid_rating = 0))
    """)
    deleted_rows = cursor.rowcount
    conn.commit()
    print(f"{deleted_rows} row(s) deleted.")

# clean_data()
