from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from users.models import CustomUser

# Register your models here.
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'phone')
    list_display_links = ('username', 'email', 'phone')



admin.site.register(CustomUser, CustomUserAdmin)