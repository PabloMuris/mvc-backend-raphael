
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

# Registrando o model
admin.site.register(User)