import mysql.connector
from flask import Flask, request, render_template
app= Flask(__name__)
@app.route('/login', methods=['GET','POST'])
def login():
    msg=''
    if request.method == 'POST' and 'username' in request.form and 'password' in request.form:
        username = request.form['username']
        password = request.form['password']
        mydb = mysql.connector.connect(
            host="remotemysql.com",
            user="Rz8hqnldk4",
            password="nd0wK03xe0",
            database="Rz8hqnldk4"
        )
        mycursor = mydb.cursor()
        mycursor.execute("SELECT * FROM LoginDetails WHERE Name = %s AND Password = %s", (username,password))