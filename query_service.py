from database import get_connection
from datetime import datetime

# Client creates query
def add_query(username, issue):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
    INSERT INTO queries (username, issue, status, created_at)
    VALUES (?, ?, ?, ?)
    """, (
        username, issue, "Open",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()

# Client views own queries
def get_client_queries(username):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id, issue, status, created_at FROM queries WHERE username=?",
        (username,)
    )

    data = cur.fetchall()
    conn.close()
    return data

# Management views all queries
def get_all_queries():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT * FROM queries")
    data = cur.fetchall()

    conn.close()
    return data

# Management updates status
def update_status(qid, status):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "UPDATE queries SET status=? WHERE id=?",
        (status, qid)
    )

    conn.commit()
    conn.close()
    return cur.rowcount
    
    
