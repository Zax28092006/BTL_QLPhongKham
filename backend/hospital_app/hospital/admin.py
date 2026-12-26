from django.contrib import admin
from django.urls import URLResolver, URLPattern

from hospital.models import *

class MyAdminSite(admin.AdminSite):
    site_header = 'Hospital Admin'

    def get_urls(self):
        return super().get_urls()

admin_site = MyAdminSite()

admin_site.register(Patient)
admin_site.register(Doctor)
admin_site.register(User)
