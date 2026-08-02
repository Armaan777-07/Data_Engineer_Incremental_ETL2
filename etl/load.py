import sqlite3
from datetime import datetime

def load_incremental(posts_df):
    with sqlite3.connect("etl_project.db") as conn:
        cursor = conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            post_id INTEGER PRIMARY KEY,
            customer_id INTEGER,
            title TEXT
        )
        """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS etl_log (
            run_time TEXT,
            status TEXT,
            records_loaded INTEGER
        )
        """)
        cursor.execute("SELECT MAX(post_id) FROM posts")
        last_id = cursor.fetchone()[0]

        if last_id is None:
            last_id = 0

        new_posts = posts_df[posts_df["post_id"] > last_id]

        new_posts.to_sql(
            "posts",
            conn,
            if_exists="append",
            index=False
        )
        cursor.execute("""
        INSERT INTO etl_log VALUES (?, ?, ?)
        """, (
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "SUCCESS",
            len(new_posts)
        ))
