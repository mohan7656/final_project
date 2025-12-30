from django.contrib import admin
from base.models import Category,Articles

# Register your models
class AdminCategory(admin.ModelAdmin):
    list_display=["category_name"]

class AdminArticles(admin.ModelAdmin):
    list_display=['title','slug','author','category','image','status','is_treanding']
    prepopulated_fields={
        'slug':('title',)
    }
    list_display_links=['slug']


admin.site.register(Category,AdminCategory)
admin.site.register(Articles,AdminArticles)