from django.contrib import admin
from personal.models import Project, Education,Experience,Certificate,ContactMessage

# Register your models here.
admin.site.register(Project)
admin.site.register(Education)
admin.site.register(Experience)
admin.site.register(Certificate)
admin.site.register(ContactMessage)