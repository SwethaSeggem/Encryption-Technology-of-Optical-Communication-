from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

class CustomUserAdmin(UserAdmin):
    list_display = ['username', 'email', 'user_type', 'first_name', 'is_staff', 'is_verified']
    list_filter = ['user_type', 'is_staff', 'is_active', 'is_verified']
    search_fields = ['username', 'email', 'first_name']
    
    fieldsets = UserAdmin.fieldsets + (
        ('Custom Fields', {
            'fields': ('user_type', 'phone', 'is_verified')
        }),
    )

admin.site.register(User, CustomUserAdmin)
