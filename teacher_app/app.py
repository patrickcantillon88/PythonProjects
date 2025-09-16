from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Initialize database
def init_db():
    with sqlite3.connect('teachers.db') as conn:
        conn.execute('''
            CREATE TABLE IF NOT EXISTS teachers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                subject TEXT NOT NULL,
                email TEXT NOT NULL
            )
        ''')

init_db()

# Home - List all teachers
@app.route('/')
def home():
    query = request.args.get('q', '')
    conn = sqlite3.connect('teachers.db')
    if query:
        teachers = conn.execute('SELECT * FROM teachers WHERE name LIKE ? OR subject LIKE ?', 
                                (f'%{query}%', f'%{query}%')).fetchall()
    else:
        teachers = conn.execute('SELECT * FROM teachers').fetchall()
    conn.close()
    return render_template('home.html', teachers=teachers, query=query)

# Create a new teacher
@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        name = request.form['name']
        subject = request.form['subject']
        email = request.form['email']
        conn = sqlite3.connect('teachers.db')
        conn.execute('INSERT INTO teachers (name, subject, email) VALUES (?, ?, ?)', (name, subject, email))
        conn.commit()
        conn.close()
        return redirect(url_for('home'))
    return render_template('create.html')

# Read teacher profile
@app.route('/read/<int:id>')
def read(id):
    conn = sqlite3.connect('teachers.db')
    teacher = conn.execute('SELECT * FROM teachers WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('read.html', teacher=teacher)

# Update teacher info
@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update(id):
    conn = sqlite3.connect('teachers.db')
    if request.method == 'POST':
        name = request.form['name']
        subject = request.form['subject']
        email = request.form['email']
        conn.execute('UPDATE teachers SET name = ?, subject = ?, email = ? WHERE id = ?', (name, subject, email, id))
        conn.commit()
        conn.close()
        return redirect(url_for('home'))
    teacher = conn.execute('SELECT * FROM teachers WHERE id = ?', (id,)).fetchone()
    conn.close()
    return render_template('update.html', teacher=teacher)

# Delete teacher
@app.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    conn = sqlite3.connect('teachers.db')
    conn.execute('DELETE FROM teachers WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)