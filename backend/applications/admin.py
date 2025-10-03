from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Application, ApplicationDocument


class ApplicationDocumentInline(admin.TabularInline):
    model = ApplicationDocument
    extra = 0


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "institution", "course", "amount_requested", "status", "created_at")
    list_filter = ("status", "created_at")
    search_fields = ("student__username", "institution", "course")
    inlines = [ApplicationDocumentInline]
    actions = ["approve_applications", "reject_applications"]

    def approve_applications(self, request, queryset):
        queryset.update(status="approved")
    approve_applications.short_description = "Approve selected applications"

    def reject_applications(self, request, queryset):
        queryset.update(status="rejected")
    reject_applications.short_description = "Reject selected applications"


@admin.register(ApplicationDocument)
class ApplicationDocumentAdmin(admin.ModelAdmin):
    list_display = ("id", "application", "file", "uploaded_at")
