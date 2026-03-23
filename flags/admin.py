from django.contrib import admin
from .models import Keyword, ContentItem, Flag
# Register your models here.


@admin.register(Keyword)
class KeywordAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']
    search_fields = ['name']

@admin.register(ContentItem)
class ContentItemAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'source', 'last_updated']
    search_fields = ['title', 'source']

@admin.register(Flag)
class FlagAdmin(admin.ModelAdmin):
    list_display = ['id', 'keyword', 'content_item', 'score', 'status', 'reviewed_at']
    list_filter = ['status']

'''
#### KeywordAdmin

list_display  → shows id and name as columns
search_fields → search bar to find keywords by name


#### ContentItemAdmin

list_display  → shows id, title, source, last_updated
search_fields → search by title or source name

#### FlagAdmin

list_display   → shows all important fields in one view
search_fields  → search by keyword name or content title
readonly_fields→ prevents accidental editing of timestamps
'''