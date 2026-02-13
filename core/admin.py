from django.contrib import admin
# Register your models here.

from django.contrib.auth.admin import UserAdmin
from .models import User, CoachProfile, AthleteProfile

# Register your models here.

# تخصيص ظهور المستخدم في لوحة التحكم لرؤية الحقول الجديدة (الهاتف، النوع)
class CustomUserAdmin(UserAdmin):
    model = User
    list_display = ['username', 'email', 'phone', 'is_coach', 'is_athlete', 'is_staff']
    fieldsets = UserAdmin.fieldsets + (
        (None, {'fields': ('phone', 'is_coach', 'is_athlete')}),
    )

# تسجيل الموديلات
admin.site.register(User, CustomUserAdmin)
admin.site.register(CoachProfile)
admin.site.register(AthleteProfile)