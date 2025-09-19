from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)
DATABASE = 'personas.db'

def init_db():
    conn = sqlite3.connect(DATABASE)
    with open('schema.sql', 'r') as f:
        conn.executescript(f.read())
    conn.commit()
    conn.close()

@app.route('/')
def form():
    return render_template('form.html')

@app.route('/submit', methods=['POST'])
def submit():
    nombre = request.form['nombre']
    apellido = request.form['apellido']
    edad = request.form['edad']

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('INSERT INTO personas (nombre, apellido, edad) VALUES (?, ?, ?)', (nombre, apellido, edad))
    conn.commit()
    conn.close()

    return redirect(url_for('table'))

@app.route('/table')
def table():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    cursor.execute('SELECT nombre, apellido, edad FROM personas')
    personas = [{'nombre': row[0], 'apellido': row[1], 'edad': row[2]} for row in cursor.fetchall()]
    conn.close()
    return render_template('table.html', personas=personas)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
