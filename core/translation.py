"""
Model translation configuration for the core app.
Registers model fields for translation via django-modeltranslation.
"""
from modeltranslation.translator import translator, TranslationOptions
from .models import SeoPage, Testimonial, TeamMember, Project


class SeoPageTranslationOptions(TranslationOptions):
    """
    Defines which SeoPage fields should be translated.
    django-modeltranslation will create additional database columns:
    - meta_title_ro, meta_title_ru, meta_title_en
    - meta_description_ro, meta_description_ru, meta_description_en
    - og_title_ro, og_title_ru, og_title_en
    - og_description_ro, og_description_ru, og_description_en
    """
    fields = ('meta_title', 'meta_description', 'og_title', 'og_description')
    required_languages = ('ro',)  # Romanian is required, others optional


class TestimonialTranslationOptions(TranslationOptions):
    """Translatable fields for Testimonial model."""
    fields = ('author_role', 'company_type', 'quote')
    required_languages = ('ro',)


class TeamMemberTranslationOptions(TranslationOptions):
    """Translatable fields for TeamMember model."""
    fields = ('name', 'role', 'specialization')
    required_languages = ('ro',)


class ProjectTranslationOptions(TranslationOptions):
    """Translatable fields for Project model."""
    fields = (
        'title', 'context', 'objectives', 'solution',
        'kpi1_label', 'kpi2_label', 'kpi3_label', 'timeline'
    )
    required_languages = ('ro',)


translator.register(SeoPage, SeoPageTranslationOptions)
translator.register(Testimonial, TestimonialTranslationOptions)
translator.register(TeamMember, TeamMemberTranslationOptions)
translator.register(Project, ProjectTranslationOptions)
