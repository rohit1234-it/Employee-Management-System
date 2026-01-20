from db_connection import get_connection

def login(username,password):
    conn=get_connection()
    cursor=conn.cursor(dictionary=True)

    cursor.execute(
            "SELECT * FROM users WHERE username=%s AND password=%s",

        (username,password)
    )
    result=cursor.fetchone()
    cursor.close()
    conn.close()

    if result:
        return result
    else:
        return None