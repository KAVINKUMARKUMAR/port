from django.contrib import admin
from .models import Project, Tech,Experience,Message

@admin.register(Tech)
class TechAdmin(admin.ModelAdmin):
    list_display = ('name', 'logo')
    search_fields = ('name',)

@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title', 'description')
    filter_horizontal = ('tech',)

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ('job_title', 'company', 'date_range', 'location', 'remote')
    filter_horizontal = ('skills',)

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email','message','date', 'time', 'created_at')
    list_filter = ('date', 'created_at')
    search_fields = ('name', 'email', 'message')
    ordering = ('-created_at',)
