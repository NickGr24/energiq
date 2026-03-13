"""
Model translation configuration for the blog app.
Registers BlogPost and Tag fields for translation via django-modeltranslation.
"""
from modeltranslation.translator import translator, TranslationOptions
from .models import BlogPost, Tag


class BlogPostTranslationOptions(TranslationOptions):
    """
    Defines which BlogPost fields should be translated.
    django-modeltranslation will create additional database columns:
    - title_ro, title_ru, title_en
    - slug_ro, slug_ru, slug_en
    - excerpt_ro, excerpt_ru, excerpt_en
    - content_ro, content_ru, content_en
    - meta_title_ro, meta_title_ru, meta_title_en
    - meta_description_ro, meta_description_ru, meta_description_en
    """
    fields = ('title', 'slug', 'excerpt', 'content', 'meta_title', 'meta_description')
    required_languages = ('ro',)  # Romanian is required, others optional


class TagTranslationOptions(TranslationOptions):
    """
    Defines which Tag fields should be translated.
    """
    fields = ('name',)
    required_languages = ('ro',)


translator.register(BlogPost, BlogPostTranslationOptions)
translator.register(Tag, TagTranslationOptions)
