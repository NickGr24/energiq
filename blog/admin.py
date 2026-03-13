from django.contrib import admin
from modeltranslation.admin import TranslationAdmin, TabbedTranslationAdmin
from .models import Tag, BlogPost


@admin.register(Tag)
class TagAdmin(TabbedTranslationAdmin):
    """Tag admin with translation tabs."""
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']

    class Media:
        js = (
            'https://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js',
            'https://ajax.googleapis.com/ajax/libs/jqueryui/1.12.1/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }


@admin.register(BlogPost)
class BlogPostAdmin(TabbedTranslationAdmin):
    """
    BlogPost admin with translation tabs and SEO fields.
    """
    list_display = ['title', 'author', 'created_at', 'published']
    list_filter = ['published', 'created_at', 'tags']
    search_fields = ['title', 'excerpt', 'content']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']
    date_hierarchy = 'created_at'
    ordering = ['-created_at']
    list_editable = ['published']

    fieldsets = (
        (None, {
            'fields': ('title', 'slug', 'author', 'published')
        }),
        ('Content', {
            'fields': ('excerpt', 'content', 'image', 'tags'),
            'classes': ('wide',)
        }),
        ('SEO', {
            'fields': ('meta_title', 'meta_description', 'og_image', 'robots'),
            'classes': ('collapse',),
            'description': 'Search engine optimization settings'
        }),
    )

    class Media:
        js = (
            'https://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js',
            'https://ajax.googleapis.com/ajax/libs/jqueryui/1.12.1/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }
