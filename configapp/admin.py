from django.contrib import admin
from .models import *

class OTM_ERP(admin.ModelAdmin):
    list_display = ('student_id', 'student_first_name',  'student_last_name', 'student_phone_number')
    list_display_links = ['student_id', 'student_first_name']
    search_fields = ['student_first_name']

admin.site.register(Students, OTM_ERP)
admin.site.register([Groups, OTMs])