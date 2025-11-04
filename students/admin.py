from django.contrib import admin
from .models import News

@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('title', 'group')   # какие поля показывать в списке
    search_fields = ('title', 'group')  # возможность искать по этим полям
