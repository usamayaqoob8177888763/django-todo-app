# 📝 Django Todo App

This is a simple, user-authenticated Todo List web application built using Django.

---

## 🚀 Features

- User Registration & Login (with profile display)
- Add, Update, and Delete Tasks
- Due Dates and Task Status (Pending / Done)
- Responsive Bootstrap UI
- Profile page integration
- Flash messages for feedback
- Secure login/logout using Django's auth system

---

## 📦 Technologies Used

- Python 3
- Django 4.x
- Bootstrap 5
- SQLite (Default, easy to switch to PostgreSQL)

---

## 💻 Local Installation

```bash
# Clone the repository
git clone https://github.com/your-username/todo-django.git
cd todo-django

# Create virtual environment
python -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Migrate database and run server
python manage.py migrate
python manage.py runserver
