from django.contrib import admin
from .models import CustomUser, FileShare, ClusterInput

# Register your models here.

@admin.register(CustomUser)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'name', 'email', 'phone', 'age', 'gender')
    list_filter = ('gender', 'age')
    search_fields = ('username', 'email', 'name')

@admin.register(FileShare)
class FileShareAdmin(admin.ModelAdmin):
    list_display = ('sender', 'receiver', 'sent_at')
    list_filter = ('sent_at',)
    search_fields = ('sender__username', 'receiver__username')

@admin.register(ClusterInput)
class ClusterInputAdmin(admin.ModelAdmin):
    list_display = ('submitted_by', 'age', 'gender', 'income', 'spending_score', 'predicted_cluster', 'submitted_at')
    list_filter = ('gender', 'predicted_cluster', 'submitted_at')
    search_fields = ('submitted_by__username',)
