from django.contrib import admin
from .models import Student, HometaskEntry


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "access_code", "total_points")
    search_fields = ("name", "access_code")
    readonly_fields = ("total_points", "access_code")
    ordering = ("-created_at",)

    def total_points(self, obj):
        return obj.total_points
    total_points.short_description = "Points"


@admin.register(HometaskEntry)
class HometaskEntryAdmin(admin.ModelAdmin):
    list_display = ("id", "student", "points", "created_at")
    search_fields = ("student__name", "student__access_code")
    list_filter = ("created_at",)
    readonly_fields = ("created_at",)
    ordering = ("-created_at",)
