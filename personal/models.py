from django.db import models


CATEGORY_CHOICES = [
        ('full_stack', 'Full Stack'),
        ('ml &dl', 'ML & DL'),
        ('data_bi', 'Data & BI'),
        ('web', 'Web Dev'),
    ]
# Create your models here.
class Project(models.Model):
    title = models.CharField(max_length=150)
    slug = models.SlugField(unique=True)
    # category = models.CharField(max_length=50,default='Full Stack')
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='Full Stack')
    description = models.TextField()
    problem = models.TextField(blank=True,null=True)
    approach = models.TextField(blank=True,null=True)
    result = models.TextField(blank=True,null=True)
    technologies = models.CharField(max_length=300,help_text="Python, Django, Sql, FastApi, REST APIs")
    github_link = models.URLField(blank=True)
    live_link = models.URLField(blank=True)
    image = models.ImageField(upload_to='project/',blank=True,null=True)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    def get_tech_list(self):
        if self.technologies:
            return [t.strip() for t in self.technologies.split(',') if t.strip()]
        return []

class Experience(models.Model):
    period = models.CharField(max_length=50)
    role = models.CharField(max_length=120)
    company = models.CharField(max_length=120)
    tags = models.CharField(max_length=300)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['order']

    def get_tag_list(self):
        return [t.strip() for t in self.tags.split(',') if t.strip()]

    def __str__(self):
        return f"{self.role} - {self.company}"


class Education(models.Model):
    duration = models.CharField(max_length=50)
    degree = models.CharField(max_length=150)
    institution = models.CharField(max_length=150)
    details = models.TextField(blank=True)

    def __str__(self):
        return self.degree


class Certificate(models.Model):
    title = models.CharField(max_length=150)
    issuing_organigation = models.CharField(max_length=150)
    category = models.CharField(max_length=50,default="DATA & AI")
    issue_date = models.DateField(blank=True,null=True)
    certificate_image = models.ImageField(upload_to='certificate/',blank=True,null=True)
    credential_url = models.URLField(blank=True,null=True)

    def __str__(self):
        return self.title

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"