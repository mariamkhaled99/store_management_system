from django.contrib import admin
from .models import User

class UserAdmin(admin.ModelAdmin):
	list_display = ("email", "username", "role", "is_active", "is_staff", "date_joined")
	search_fields = ("email", "username")
	list_filter = ("role", "is_active", "is_staff")
	ordering = ("date_joined",)

admin.site.register(User, UserAdmin)
