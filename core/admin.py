from django.contrib import admin
from django.utils.html import format_html
from modeltranslation.admin import TabbedTranslationAdmin
from .models import SeoPage, Testimonial, TeamMember, Project


class TranslationAdminMedia:
    """Shared media files for translation admin classes."""
    js = (
        'https://ajax.googleapis.com/ajax/libs/jquery/3.6.0/jquery.min.js',
        'https://ajax.googleapis.com/ajax/libs/jqueryui/1.12.1/jquery-ui.min.js',
        'modeltranslation/js/tabbed_translation_fields.js',
    )
    css = {
        'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
    }


@admin.register(SeoPage)
class SeoPageAdmin(TabbedTranslationAdmin):
    """
    SeoPage admin with translation tabs.
    Allows managing SEO metadata for all static pages.
    """
    list_display = ['page_key', 'meta_title', 'robots', 'updated_at']
    list_filter = ['schema_type', 'robots']
    search_fields = ['page_key', 'meta_title', 'meta_description']
    readonly_fields = ['created_at', 'updated_at']

    fieldsets = (
        ('Page', {
            'fields': ('page_key',)
        }),
        ('Meta Tags', {
            'fields': ('meta_title', 'meta_description'),
            'description': 'Core SEO metadata shown in search results'
        }),
        ('Open Graph (Social Sharing)', {
            'fields': ('og_title', 'og_description', 'og_image'),
            'classes': ('collapse',),
            'description': 'Facebook, LinkedIn, and other social platforms'
        }),
        ('Technical SEO', {
            'fields': ('canonical_url', 'robots', 'schema_type'),
            'classes': ('collapse',),
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    Media = TranslationAdminMedia


@admin.register(Testimonial)
class TestimonialAdmin(TabbedTranslationAdmin):
    """Admin for client testimonials/reviews."""
    list_display = ['author_initials', 'company_type', 'rating_stars', 'is_active', 'order', 'updated_at']
    list_filter = ['is_active', 'rating']
    list_editable = ['is_active', 'order']
    search_fields = ['author_initials', 'company_type', 'quote']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['order', '-created_at']

    fieldsets = (
        ('Author', {
            'fields': ('author_initials', 'author_role', 'company_type')
        }),
        ('Review', {
            'fields': ('quote', 'rating')
        }),
        ('Display Settings', {
            'fields': ('is_active', 'order')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    Media = TranslationAdminMedia

    @admin.display(description='Rating')
    def rating_stars(self, obj):
        """Display rating as stars."""
        stars = '★' * obj.rating + '☆' * (5 - obj.rating)
        return format_html('<span style="color: #f59e0b;">{}</span>', stars)


@admin.register(TeamMember)
class TeamMemberAdmin(TabbedTranslationAdmin):
    """Admin for team members."""
    list_display = ['name', 'role', 'photo_preview', 'is_active', 'order', 'updated_at']
    list_filter = ['is_active']
    list_editable = ['is_active', 'order']
    search_fields = ['name', 'role', 'specialization']
    readonly_fields = ['created_at', 'updated_at', 'photo_preview_large']
    ordering = ['order', 'name']

    fieldsets = (
        ('Personal Info', {
            'fields': ('name', 'photo', 'photo_preview_large')
        }),
        ('Professional Info', {
            'fields': ('role', 'specialization')
        }),
        ('Display Settings', {
            'fields': ('is_active', 'order')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    Media = TranslationAdminMedia

    @admin.display(description='Photo')
    def photo_preview(self, obj):
        """Display small photo thumbnail in list."""
        if obj.photo:
            return format_html(
                '<img src="{}" style="width: 40px; height: 40px; object-fit: cover; border-radius: 50%;">',
                obj.photo.url
            )
        return '-'

    @admin.display(description='Photo Preview')
    def photo_preview_large(self, obj):
        """Display larger photo preview in detail view."""
        if obj.photo:
            return format_html(
                '<img src="{}" style="max-width: 200px; max-height: 200px; object-fit: cover; border-radius: 8px;">',
                obj.photo.url
            )
        return 'No photo uploaded'


@admin.register(Project)
class ProjectAdmin(TabbedTranslationAdmin):
    """Admin for case studies/projects."""
    list_display = ['title', 'category', 'is_active', 'is_featured', 'order', 'updated_at']
    list_filter = ['is_active', 'is_featured', 'category']
    list_editable = ['is_active', 'is_featured', 'order']
    search_fields = ['title', 'context', 'objectives', 'solution']
    readonly_fields = ['created_at', 'updated_at']
    ordering = ['order', '-created_at']

    fieldsets = (
        ('Basic Info', {
            'fields': ('title', 'category')
        }),
        ('Project Details', {
            'fields': ('context', 'objectives', 'solution'),
            'description': 'For solution, enter each bullet point on a new line'
        }),
        ('KPIs', {
            'fields': (
                ('kpi1_value', 'kpi1_label'),
                ('kpi2_value', 'kpi2_label'),
                ('kpi3_value', 'kpi3_label'),
            )
        }),
        ('Timeline', {
            'fields': ('timeline',)
        }),
        ('Media', {
            'fields': ('image', 'video'),
            'description': 'Upload an image or video for the project header'
        }),
        ('Display Settings', {
            'fields': ('is_active', 'is_featured', 'order')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )

    Media = TranslationAdminMedia
