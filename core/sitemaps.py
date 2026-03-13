"""
Sitemaps configuration for SEO.
Generates sitemap.xml with URLs for all languages.
"""
from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from blog.models import BlogPost


class StaticViewSitemap(Sitemap):
    """
    Sitemap for static pages.
    Setting i18n=True generates URLs for all configured languages.
    """
    priority = 0.8
    changefreq = 'monthly'
    i18n = True  # Generate URLs for all languages

    def items(self):
        """Return list of static page names."""
        return [
            'core:index',
            'core:contact',
            'core:servicii',
            'core:proiectare_3d',
            'core:instalare_mentenanta',
            'core:energie_regenerabila',
            'core:audituri_energetice',
            'core:automatizare',
            'core:studii_fezabilitate',
            'core:proiecte',
            'core:despre_noi',
        ]

    def location(self, item):
        """Return URL for each page."""
        return reverse(item)

    def priority(self, item):
        """Return priority based on page importance."""
        priorities = {
            'core:index': 1.0,
            'core:servicii': 0.9,
            'core:contact': 0.8,
        }
        return priorities.get(item, 0.7)


class BlogPostSitemap(Sitemap):
    """
    Sitemap for blog posts.
    """
    changefreq = 'weekly'
    priority = 0.6
    i18n = True  # Generate URLs for all languages

    def items(self):
        """Return published blog posts."""
        return BlogPost.objects.filter(published=True)

    def lastmod(self, obj):
        """Return last modification date."""
        return obj.updated_at

    def location(self, obj):
        """Return URL for each blog post."""
        return obj.get_absolute_url()
