# 👨‍💻 Personal Portfolio Website

A dynamic and responsive **Personal Portfolio Website** developed using **Python and Django** to showcase my technical skills, projects, education, certifications, and professional experience.

The portfolio is designed to provide a clear overview of my technical background, development journey, and practical experience in building web applications. It features a clean and user-friendly interface with dedicated sections for introducing myself, highlighting my skills, and presenting my development projects.

The website includes a dynamic project management system that allows projects to be displayed based on categories such as Full Stack Development, Machine Learning, Data & BI, and Web Development. Visitors can explore individual projects, view their descriptions, understand the technologies used, and access relevant project links.

Built with Django on the backend, the application uses MySQL for database management and HTML, CSS, JavaScript, and Bootstrap for the frontend. Django's admin panel makes it easier to manage portfolio content, project information, and featured projects without manually editing the source code.

The main goal of this project is to create a professional online presence, demonstrate practical web development knowledge, and provide recruiters and developers with an easy way to explore my skills and projects.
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
