"""
Custom template tags for internationalization and language switching.
"""
from django import template
from django.conf import settings
from django.urls import translate_url as django_translate_url
from django.utils.translation import get_language

register = template.Library()

# Language metadata: flags, native names
LANGUAGE_META = {
    'ro': {'flag': '🇷🇴', 'name': 'Română', 'name_en': 'Romanian'},
    'ru': {'flag': '🇷🇺', 'name': 'Русский', 'name_en': 'Russian'},
    'en': {'flag': '🇬🇧', 'name': 'English', 'name_en': 'English'},
}


@register.simple_tag(takes_context=True)
def translate_current_url(context, lang_code):
    """
    Translate the current URL to a different language.

    Usage:
        {% translate_current_url 'en' %}
    Returns:
        /en/services/ (if current URL is /ro/servicii/)
    """
    request = context.get('request')
    if not request:
        return ''

    path = request.get_full_path()
    return django_translate_url(path, lang_code)


@register.simple_tag(takes_context=True)
def get_alternate_urls(context):
    """
    Get a dictionary of alternate URLs for all languages.
    Used for hreflang tags and language switcher.

    Usage:
        {% get_alternate_urls as alternate_urls %}
        {% for code, data in alternate_urls.items %}
            <link rel="alternate" hreflang="{{ code }}" href="{{ data.url }}">
        {% endfor %}

    Returns:
        {
            'ro': {'url': '/ro/servicii/', 'name': 'Română', 'flag': '🇷🇴', 'current': True},
            'ru': {'url': '/ru/uslugi/', 'name': 'Русский', 'flag': '🇷🇺', 'current': False},
            'en': {'url': '/en/services/', 'name': 'English', 'flag': '🇬🇧', 'current': False},
        }
    """
    request = context.get('request')
    if not request:
        return {}

    path = request.get_full_path()
    current_lang = get_language()

    alternate_urls = {}
    for lang_code, lang_name in settings.LANGUAGES:
        meta = LANGUAGE_META.get(lang_code, {'flag': '', 'name': lang_name})
        alternate_urls[lang_code] = {
            'url': django_translate_url(path, lang_code),
            'name': meta['name'],
            'flag': meta['flag'],
            'current': lang_code == current_lang,
        }

    return alternate_urls


@register.simple_tag
def get_current_language():
    """
    Get the current active language code.

    Usage:
        {% get_current_language as LANGUAGE_CODE %}
    """
    return get_language()


@register.simple_tag
def get_language_info(lang_code):
    """
    Get metadata for a specific language.

    Usage:
        {% get_language_info 'ro' as lang_info %}
        {{ lang_info.flag }} {{ lang_info.name }}
    """
    return LANGUAGE_META.get(lang_code, {'flag': '', 'name': lang_code})


@register.simple_tag(takes_context=True)
def get_absolute_url(context, path=''):
    """
    Get the absolute URL for a path.

    Usage:
        {% get_absolute_url '/ro/contact/' as absolute_url %}
    """
    request = context.get('request')
    if not request:
        return path

    if path.startswith('http'):
        return path

    return request.build_absolute_uri(path)


@register.inclusion_tag('partials/hreflang_tags.html', takes_context=True)
def render_hreflang_tags(context):
    """
    Render hreflang link tags for all languages.

    Usage:
        {% render_hreflang_tags %}
    """
    request = context.get('request')
    if not request:
        return {'alternate_urls': {}, 'request': None}

    path = request.get_full_path()
    current_lang = get_language()

    alternate_urls = {}
    for lang_code, lang_name in settings.LANGUAGES:
        translated_path = django_translate_url(path, lang_code)
        alternate_urls[lang_code] = request.build_absolute_uri(translated_path)

    return {
        'alternate_urls': alternate_urls,
        'default_lang': settings.LANGUAGE_CODE,
        'request': request,
    }
