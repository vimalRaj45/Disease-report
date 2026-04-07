import psycopg2
from database import DATABASE_URL

def reset_db():
    print("Connecting to database to reset...")
    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()
    
    print("Dropping existing tables...")
    cur.execute("DROP TABLE IF EXISTS patient_history CASCADE")
    cur.execute("DROP TABLE IF EXISTS patients CASCADE")
    cur.execute("DROP TABLE IF EXISTS users CASCADE")
    
    conn.commit()
    cur.close()
    conn.close()
    print("Database reset successfully. Now initializing...")
    
    from database import init_db
    init_db()
    print("Database re-initialized from scratch.")

if __name__ == '__main__':
    reset_db()
