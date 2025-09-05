from django.contrib import admin
from . models import task
class addcolumn(admin.ModelAdmin):
    list_display=('task','is_completed','created_at','updated_at')
    search_fields=('task',)

admin.site.register(task,addcolumn)
