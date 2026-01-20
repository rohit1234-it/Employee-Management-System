from login import login
from admin_dash import admin
username=input('enter username: ')
password=input('enter password: ')

user=login(username,password)

if user:
    print('welcome',user['username'])
    admin()
    print('Role: ',user['role'])

    if user['role']=='web developer':
        print('admin dashboard')
    else:
        print('employee dashboard')
else:
    print('invalid username or password') 
