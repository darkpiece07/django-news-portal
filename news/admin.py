from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from .models import User, News

@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    fieldsets = DjangoUserAdmin.fieldsets + (
        ('Role', {'fields': ('role',)}),
    )

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('id','title', 'author', 'created_at')
