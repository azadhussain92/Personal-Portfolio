# 👨‍💻 Personal Portfolio Website

## 📌 Project Overview

The **Personal Portfolio Website** is a dynamic, database-driven web application developed using **Python, Django, and MySQL** to establish a professional online presence and showcase my technical expertise, development projects, and professional journey.

Unlike a static portfolio, this application uses Django's backend functionality to manage and display portfolio content dynamically. It provides an interactive platform where visitors can explore my profile, technical skills, educational background, certifications, and hands-on development projects.

The application includes a structured project management system that organizes projects into multiple categories, including Full Stack Development, Machine Learning, Data & BI, and Web Development. Each project has its own details, including descriptions, technologies used, project images, and relevant links. Featured projects can also be highlighted to make important work more visible.

### Key Functional Highlights

- **Dynamic Content Management:** Manage portfolio information and project details through Django Admin.
- **Project Categorization:** Organize and filter projects based on development domains.
- **Featured Projects:** Highlight selected projects on the portfolio homepage.
- **Project Details:** Display individual project information, descriptions, technology stacks, and links.
- **Database Integration:** Use MySQL to store and manage portfolio data.
- **Responsive Design:** Provide a consistent browsing experience across desktop, tablet, and mobile devices.
- **Reusable Architecture:** Organize application functionality using Django apps, models, views, templates, and URL routing.

### Project Objective

The primary objective is to build a maintainable and dynamic portfolio application that demonstrates practical knowledge of backend development, database integration, Django application architecture, and frontend technologies while providing recruiters and developers with a central place to explore my technical work.
## 🚀 Tech Stack

### Backend
- Python
- Django
- MySQL

### Frontend
- HTML5
- CSS3
- JavaScript
- Bootstrap
- Tailwind CSS

### Tools
- Visual Studio Code
- Git
- GitHub
- MySQL Workbench

## ✨ Features

- Dynamic Home Page
- About Me Section
- Technical Skills
- Project Portfolio
- Project Categories
- Project Details
- Featured Projects
- Resume Section
- Contact Section
- Responsive User Interface
- Django Admin Panel for Content Management
- MySQL Database Integration

## 📂 Project Categories

Projects are organized into the following categories:

- Full Stack Development
- Machine Learning
- Data & BI
- Web Development

## 📁 Project Structure

```text
personal_port/
│
├── manage.py
├── requirements.txt
├── .gitignore
│
├── personal_port/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── personal/
│   ├── migrations/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
│
├── templates/
├── static/
└── media/
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/azadhussain92/Personal-Portfolio.git
```

### 2. Navigate to Project Folder

```bash
cd Personal-Portfolio
```

### 3. Create Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure MySQL Database

Create a MySQL database:

```sql
CREATE DATABASE personal;
```

Configure your database credentials in Django settings or environment variables.

### 7. Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Create Superuser

```bash
python manage.py createsuperuser
```

### 9. Run Development Server

```bash
python manage.py runserver
```

Open your browser:

```text
http://127.0.0.1:8000/
```

Admin Panel:

```text
http://127.0.0.1:8000/admin/
```

## 🗄️ Database

MySQL is used as the database for storing portfolio-related information and project details.

## 🌐 Deployment

Deployment is planned using:

- Render – Web Hosting
- TiDB Cloud – MySQL-Compatible Cloud Database
- GitHub – Source Code Management

## 👨‍💻 Developer

**Azad Hussain**

Python Backend Developer

- GitHub: [azadhussain92](https://github.com/azadhussain92)
- Portfolio: Coming Soon

---

⭐ If you find this project interesting, feel free to explore the repository!
