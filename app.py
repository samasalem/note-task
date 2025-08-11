from flask import Flask, request, render_template_string, redirect, url_for
import pymysql

app = Flask(__name__)

# Database Connection
db = pymysql.connect(
    host='localhost',
    user='appuser',
    password='sama',
    database='notesdb'
)

# HTML Template
html = """
<!DOCTYPE html>
<html>
<head>
    <title>My Notes App</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 40px; background-color: #f8f9fa; }
        h1 { color: #343a40; }
        textarea { width: 100%; height: 100px; margin-bottom: 10px; font-size: 16px; }
        input[type=submit] { padding: 10px 20px; font-size: 16px; cursor: pointer; background-color: #28a745; color: white; border: none; border-radius: 5px; }
        .note { background: white; padding: 15px; margin: 10px 0; border-left: 5px solid #28a745; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
        .timestamp { color: #6c757d; font-size: 14px; }
    </style>
</head>
<body>
    <h1>My Note-Taking App</h1>
    <form method="post" action="/">
        <textarea name="note" placeholder="Write your note here..." required></textarea><br>
        <input type="submit" value="Save Note">
    </form>
    <hr>
    {% for note, timestamp in notes %}
        <div class="note">
            <div class="timestamp">{{ timestamp }}</div>
            <div class="content">{{ note }}</div>
        </div>
    {% endfor %}
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        note = request.form['note']
        if note.strip():
            with db.cursor() as cursor:
                cursor.execute("INSERT INTO notes (note) VALUES (%s)", (note,))
                db.commit()
        return redirect(url_for('home'))

    with db.cursor() as cursor:
        cursor.execute("SELECT note, timestamp FROM notes ORDER BY timestamp DESC")
        notes = cursor.fetchall()
    return render_template_string(html, notes=notes)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
