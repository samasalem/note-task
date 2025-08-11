
# 📝 Simple Flask Note-Taking App

A minimal web-based note-taking application built with **Flask**.  
It allows users to create, view, and delete notes — all stored in a database.  
Perfect for learning Flask basics or as a starter project.

---

## 🚀 Features
- Add new notes with a title and content
- View all saved notes in a clean interface
- Delete notes when no longer needed
- Backend powered by **Flask**
- Database storage with **SQLite**
- Simple and responsive design

---

## 🛠 Tech Stack
- **Backend:** [Flask](https://flask.palletsprojects.com/)
- **Database:** MySQL / SQLite
- **Frontend:** HTML, CSS (Bootstrap optional)
- **Language:** Python 3

---

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/sama-salem/note-task.git
cd note-task
````

### 2️⃣ Create a Virtual Environment (optional but recommended)

```bash
python -m venv venv
source venv/bin/activate    # On Mac/Linux
venv\Scripts\activate       # On Windows
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Configure the Database

For **SQLite** (default), no setup needed.
For **MySQL**, update `app.py` or `config.py` with your DB credentials:

```python
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://user:password@localhost/notesdb'
```

### 5️⃣ Run the App

```bash
python app.py
```

Visit: **[http://127.0.0.1:5000/](http://127.0.0.1:5000/)**

---


## 🧑‍💻 Contributing

Pull requests are welcome!
If you’d like to improve the app, feel free to fork the repository and submit changes.

---

## 📜 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

```

