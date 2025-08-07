# Flask Base App – Modular Web Application

This is a modular Flask web application implementing a basic user authentication system (registration and login), using:

- **Flask**
- **Flask-WTF** – Form validation
- **Flask-SQLAlchemy** – ORM for database handling
- **SQLite** – Local database
- **HTML + CSS (dark mode)**
- Scalable and modular project structure

---

## 🚀 Features

- User registration with form field validation
- Password hashing with `werkzeug.security`
- Login authentication with database queries
- Flash messages for errors and success
- Template inheritance (`base.html`) with dark mode styling

---

## 📁 Project Structure

```plaintext
project_root/
├── app/
│   ├── __init__.py
│   ├── models.py
│   ├── forms.py
│   ├── routes.py
│   ├── auth/
│   │   ├── __init__.py
│   │   └── routes.py
│   ├── templates/
│   │   ├── base.html
│   │   ├── index.html
│   │   ├── login.html
│   │   └── register.html
│   └── static/
│       └── style.css
├── init_db.py
├── run.py
├── .gitignore
├── requirements.txt
└── README.md


#
