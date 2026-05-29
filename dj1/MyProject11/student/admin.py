from django.contrib import admin
from .models import Student

# Register your models here.
# admin.site.register(Student)
@admin.register(Student)

class Studentadmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'city')

    search_fields = ('name', 'city')

    list_filter = ('age', 'city')
     

