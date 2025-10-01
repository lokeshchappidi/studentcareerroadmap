from django.contrib import admin

from .models import Blog, Category

class BlogAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('title',)}
    list_display = ('title', 'category', 'author', 'status', 'is_featured')
    search_fields = ('id', 'title', 'category__category_name', 'status')
    list_editable = ('is_featured',)
    fields = ('title', 'slug', 'category', 'author', 'featured_image', 
              'short_description', 'blog_body', 'quick_facts', 'status', 'is_featured')  # Add quick_facts here


admin.site.register(Category)
admin.site.register(Blog,BlogAdmin)