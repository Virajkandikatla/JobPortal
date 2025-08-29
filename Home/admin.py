from django.contrib import admin
from .models import UserContactRequest,UserJobApplication
from django.utils.html import format_html
# Register your models here.
@admin.register(UserContactRequest)
class ContactAdmin(admin.ModelAdmin):
    readonly_fields = ['name', 'email', 'number', 'message','date']

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return True

@admin.register(UserJobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'company', 'applied_at', 'view_resume')
    search_fields = ('name', 'email', 'company')
    list_filter = ('company', 'applied_at')

    def get_readonly_fields(self, request, obj=None):
        return [field.name for field in self.model._meta.fields]

    def view_resume(self, obj):
        if obj.resume:
            return format_html(f'<a href="{obj.resume.url}" target="_blank">View Resume</a>')
        return "No Resume"
    
    view_resume.short_description = 'Resume'