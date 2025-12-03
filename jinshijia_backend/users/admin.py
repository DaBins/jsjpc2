from django.contrib import admin
from .models import User

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('id', 'phone', 'nickname', 'is_staff', 'created_at')
    search_fields = ('phone', 'nickname')
    list_filter = ('is_staff', 'is_active')
