from django.shortcuts import render,redirect ,get_object_or_404
from django.contrib import messages
from personal.models import Project,Certificate,Experience,Education
from personal.forms import ContactMessageform
# Create your views here.
def home(request):
    if request.method == 'POST':
        form = ContactMessageform(request.POST) 
        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been submitted successfully.')
            return redirect('contact')
    else:
        form = ContactMessageform()

    skills_data = [
        # Core
        {"name": "Python", "category": "core", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg"},
        {"name": "Django", "category": "core", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/django/django-plain.svg"},
        {"name": "FastAPI", "category": "core", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/fastapi/fastapi-original.svg"},
        {"name": "HTML5", "category": "core", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/html5/html5-original.svg"},
        {"name": "CSS3", "category": "core", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/css3/css3-original.svg"},
        {"name": "JavaScript", "category": "core", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/javascript/javascript-original.svg"},
        {"name": "SQL", "category": "core", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/mysql/mysql-original.svg"},
        # {"name": "Git", "category": "core", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg"},

        # Data & ML
        {"name": "Pandas", "category": "data", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pandas/pandas-original.svg"},
        {"name": "NumPy", "category": "data", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/numpy/numpy-original.svg"},
        {"name": "Matplotlib", "category": "data", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/matplotlib/matplotlib-original.svg"},
        {"name": "Seaborn", "category": "data", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg"},
        {"name": "Power BI", "category": "data", "icon": "https://img.icons8.com/color/48/power-bi.png"},
        {"name": "Excel", "category": "data", "icon": "https://img.icons8.com/color/48/microsoft-excel-2019--v1.png"},
        {"name": "Scikit-Learn", "category": "ml", "icon": "https://upload.wikimedia.org/wikipedia/commons/0/05/Scikit_learn_logo_small.svg"},
        {"name": "Random Forest", "category": "ml", "icon": "https://img.icons8.com/color/48/tree-structure.png"},
        {"name": "Regression", "category": "ml", "icon": "https://img.icons8.com/fluency/48/line-chart.png"},
        {"name": "Classification", "category": "ml", "icon": "https://img.icons8.com/fluency/48/categorize.png"},
        # {"name": "EDA & Stats", "category": "data", "icon": "https://img.icons8.com/fluency/48/combo-chart.png"},

        # Backend
        {"name": "Django", "category": "backend", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/django/django-plain.svg"},
        {"name": "FastAPI", "category": "backend", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/fastapi/fastapi-original.svg"},
        {"name": "REST API", "category": "backend", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/fastapi/fastapi-original.svg"},
        {"name": "JavaScript", "category": "backend", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/javascript/javascript-original.svg"},
        
        # Database
        {"name": "MySQL", "category": "Database", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/mysql/mysql-original.svg"},
        {"name": "Oracle SQL", "category": "Database", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/oracle/oracle-original.svg"},
        {"name": "PostgreSQL", "category": "Database", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/postgresql/postgresql-original.svg"},

        # Frontend
        {"name": "HTML5", "category": "frontend", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/html5/html5-original.svg"},
        {"name": "CSS3", "category": "frontend", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/css3/css3-original.svg"},
        {"name": "JavaScript", "category": "frontend", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/javascript/javascript-original.svg"},
        {"name": "Bootstrap", "category": "frontend", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/bootstrap/bootstrap-original.svg"},
        {"name": "Tailwind", "category": "frontend", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/tailwindcss/tailwindcss-original.svg"},

        # Tools
        {"name": "VS Code", "category": "tools", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/vscode/vscode-original.svg"},
        {"name": "Jupyter", "category": "tools", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/jupyter/jupyter-original.svg"},
        {"name": "PyCharm", "category": "tools", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/pycharm/pycharm-original.svg"},
        {"name": "GitHub", "category": "tools", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/github/github-original.svg"},
        {"name": "Postman", "category": "tools", "icon": "https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/postman/postman-original.svg"},
    ]

    # Featured vs Remaining Projects safe filtering
    featured_project = Project.objects.filter(is_featured=True).first() or Project.objects.first()
    if featured_project:
        remaining_projects = Project.objects.exclude(id=featured_project.id)
    else:
        remaining_projects = Project.objects.all()

    context = {
        'featured_project': featured_project,
        'projects': Project.objects.all().order_by('-id'),
        'experiences': Experience.objects.all(),
        'education': Education.objects.all(),
        'certificates': Certificate.objects.all(),
        'skills_data': skills_data,  
        'form': form
    }
    return render(request, 'home.html', context)


def project_details(request,slug):
    project = get_object_or_404(Project,slug=slug)
    return render(request,'portfolio/project_details.html',{'project':project})