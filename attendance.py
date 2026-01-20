from db_connection import get_connection

#add attendace
def add_attendance():
    conn=get_connection()
    cursor=conn.cursor()

    att_id=int(input('enter attendace id: '))
    emp_id=int(input('enter employee id: '))
    date=input('enter date (YYYY-MM-DD): ')
    status=input('enter status: ')

    query="""insert into attendace (att_id,emp_id,date,status) values (%s,%s,%s,%s)"""

    cursor.execute(query,(att_id,emp_id,date,status))
    conn.commit()

    cursor.close()
    conn.close()
    print('attendace added ')

#view attendace
def view_attendance():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute('select*from attendace')
    records=cursor.fetchall()

    print('\n----------attendace record------------\n')
    for row in records:
        print(row)

    cursor.close()
    conn.close()

#attendace summury
def att_summary():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("""select status,count(*)from attendace group by status""")
    
    results=cursor.fetchall()

    print('\n--------------attendace summury--------------\n')
    for status,count in results:
        print(f'{status}:{count}')
    
    cursor.close()
    conn.close()

