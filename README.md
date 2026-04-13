# 📝 Blog Post Management System (Backend)

A full-featured **Blog Post Management System** built with **Django & Django REST Framework**.  
This project provides secure authentication, CRUD operations, and RESTful APIs for managing blog posts efficiently.

---

## 🚀 Features

✨ Core Features:
- 🔐 User Registration & Authentication (JWT)
- 📝 Create, Read, Update, Delete (CRUD) Blog Posts
- 👤 Author-based permissions (only owner can edit/delete)
- 🖼️ Image upload support for posts
- 📡 RESTful API with Django REST Framework
- 🔒 Secure endpoints with token authentication
- ⚡ Scalable and clean project structure

---

## 🛠️ Tech Stack

**Backend:**
- Python 3.x
- Django
- Django REST Framework

**Database:**
- PostgreSQL

**Authentication:**
- JWT (SimpleJWT)

---

## 📁 Project Structure

```bash
blog_post_management_system/
|blogpost/
│── api/
│ ├── migrations/
│ ├── models.py
│ ├── serializers.py
│ ├── views.py
│ ├── urls.py
│── blog/
│ ├── settings.py
│ ├── urls.py
│── manage.py
│── requirements.txt
```

---

## ⚙️ Installation & Setup

### 🔹 1. Clone Repository

```bash
git clone https://github.com/ARASIF1-6/blog_post_management_system.git
cd blog_post_management_system
```

### 🔹 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate   # Linux / Mac
venv\Scripts\activate      # Windows
```

### 🔹 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 🔹 4. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 🔹 5. Run Server

```bash
python manage.py runserver
```

Server will run at:

```bash
http://127.0.0.1:8000/
```


