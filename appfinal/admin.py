from django.contrib import admin
from appfinal.models import category,Articles

class categoryAdmin(admin.ModelAdmin):
    list_display=['category_name','created_at','Updated_at']  
    list_display_links=['category_name'] 

class ArticlesAdmin(admin.ModelAdmin):
    list_display=['title','author','Category','Updated_at','Status','is_trending'] 
    prepopulated_fields={
        'slug':('title',)
    }
admin.site.register(category,categoryAdmin)
admin.site.register(Articles,ArticlesAdmin)