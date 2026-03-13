"""
Context processors for the core app.
"""
import requests
from django.conf import settings
from django.core.cache import cache
from django.utils.translation import get_language

from .models import SeoPage


def phone_number_by_country(request):
    """
    Determine the appropriate phone number based on user's IP address.

    Returns phone number for:
    - Moldova: +373 79 19 89 79
    - Romania: +40 750 286 928
    - Other countries: +373 79 19 89 79 (default)
    """
    # Phone numbers configuration
    PHONE_NUMBERS = {
        'MD': {
            'display': '+373 79 19 89 79',
            'tel': '+373791989799',
            'flag': '\U0001f1f2\U0001f1e9',
            'country': 'Moldova'
        },
        'RO': {
            'display': '+40 750 286 928',
            'tel': '+40750286928',
            'flag': '\U0001f1f7\U0001f1f4',
            'country': 'România'
        },
        'default': {
            'display': '+373 79 19 89 79',
            'tel': '+373791989799',
            'flag': '\U0001f1f2\U0001f1e9',
            'country': 'Moldova'
        }
    }

    # Get user's IP address
    def get_client_ip(request):
        """Extract client IP from request headers."""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0].strip()
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip

    ip_address = get_client_ip(request)

    # Check if country is already cached
    cache_key = f'country_code_{ip_address}'
    country_code = cache.get(cache_key)

    if country_code is None:
        # Determine country from IP using ip-api.com (free, no API key required)
        try:
            # Don't make API calls for local IPs
            if ip_address in ['127.0.0.1', 'localhost', None] or ip_address.startswith('192.168.'):
                country_code = 'default'
            else:
                response = requests.get(
                    f'http://ip-api.com/json/{ip_address}',
                    timeout=2
                )
                if response.status_code == 200:
                    data = response.json()
                    if data.get('status') == 'success':
                        country_code = data.get('countryCode', 'default')
                    else:
                        country_code = 'default'
                else:
                    country_code = 'default'

            # Cache the result for 24 hours
            cache.set(cache_key, country_code, 86400)
        except Exception:
            # If anything fails, use default (Moldova)
            country_code = 'default'

    # Get phone number for country
    phone_data = PHONE_NUMBERS.get(country_code, PHONE_NUMBERS['default'])

    return {
        'phone_number': phone_data['display'],
        'phone_tel': phone_data['tel'],
        'phone_flag': phone_data['flag'],
        'phone_country': phone_data['country'],
        'user_country_code': country_code if country_code != 'default' else 'MD'
    }


def seo_context(request):
    """
    Provide SEO metadata to templates.

    Tries to find SeoPage for the current view and provides:
    - meta_title, meta_description
    - og_title, og_description, og_image
    - canonical_url, robots, schema_type
    """
    # Get the current view name from resolver
    if hasattr(request, 'resolver_match') and request.resolver_match:
        view_name = request.resolver_match.view_name
        # Remove namespace prefix for lookup (e.g., 'core:index' -> 'index')
        if ':' in view_name:
            page_key = view_name.split(':')[1]
        else:
            page_key = view_name
    else:
        page_key = None

    # Default SEO values
    seo_data = {
        'seo': None,
        'meta_title': 'ENERGIQ - Soluții energetice de înaltă precizie',
        'meta_description': 'Soluții energetice de înaltă precizie - Proiectare 3D, instalare, automatizare și mentenanță pentru România și Moldova',
        'og_title': '',
        'og_description': '',
        'og_image': None,
        'canonical_url': '',
        'robots': 'index, follow',
        'schema_type': 'WebPage',
        'current_language': get_language(),
        'available_languages': settings.LANGUAGES,
    }

    # Try to get SeoPage for this view
    if page_key:
        try:
            seo_page = SeoPage.objects.get(page_key=page_key)
            seo_data.update({
                'seo': seo_page,
                'meta_title': seo_page.meta_title,
                'meta_description': seo_page.meta_description,
                'og_title': seo_page.get_og_title(),
                'og_description': seo_page.get_og_description(),
                'og_image': seo_page.og_image,
                'canonical_url': seo_page.canonical_url,
                'robots': seo_page.robots,
                'schema_type': seo_page.schema_type,
            })
        except SeoPage.DoesNotExist:
            pass

    return seo_data


def i18n_context(request):
    """
    Provide internationalization context to templates.
    """
    return {
        'LANGUAGES': settings.LANGUAGES,
        'LANGUAGE_CODE': get_language(),
        'DEFAULT_LANGUAGE': settings.LANGUAGE_CODE,
    }
