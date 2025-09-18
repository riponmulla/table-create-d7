from django.contrib import admin


from myapp.models import *
# Register your models here.

admin.site.register(Studentmodel)
admin.site.register(Teachermodel)
admin.site.register(Productmodel)
