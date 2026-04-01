from flask import Flask, render_template, request, redirect
import mysql.connector

app = Flask(__name__)

# Database connection
import random
import os
from urllib.parse import urlparse
 

 
# 🔥 GET DATABASE URL
db_url = os.getenv("mysql://root:xDaSJsoFSgNMxhCOsUcqBSwYrbimESTC@interchange.proxy.rlwy.net:33441/railway")
 
# 👉 fallback for local testing (IMPORTANT)
if not db_url:
    db_url = "mysql://root:xDaSJsoFSgNMxhCOsUcqBSwYrbimESTC@interchange.proxy.rlwy.net:33441/railway"
 
url = urlparse(db_url)
 
# 🔥 DATABASE CONNECTION
db = mysql.connector.connect(
    host=url.hostname,
    user=url.username,
    password=url.password,
    database=url.path[1:],   # ✅ correct way (remove "/")
    port=url.port
)
 
cursor = db.cursor()



# READ
@app.route('/')
def index():
    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()
    return render_template('index.html', students=data)

# CREATE
@app.route('/add', methods=['POST'])
def add():
    cursor.execute("SELECT MAX(id) FROM students")
    result = cursor.fetchone()
 
    if result[0] is None:
            
            id = 1
    else:
            
            id = result[0] + 1
    name = request.form['name']
    age = request.form['age']
    course = request.form['course']
    marks = request.form['marks']

    sql = "INSERT INTO students (id, name, age, course, marks) VALUES (%s, %s, %s, %s, %s)"
    values = (id,name, age, course, marks)

    cursor.execute(sql, values)
    db.commit()

    return redirect('/')

# UPDATE
@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    name = request.form['name']
    age = request.form['age']
    course = request.form['course']
    marks = request.form['marks']

    sql = "UPDATE students SET name=%s, age=%s, course=%s, marks=%s WHERE id=%s"
    values = (name, age, course, marks, id)

    cursor.execute(sql, values)
    db.commit()

    return redirect('/')

# DELETE
@app.route('/delete/<int:id>')
def delete(id):
    cursor.execute("DELETE FROM students WHERE id=%s", (id,))
    db.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)