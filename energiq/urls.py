from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.conf.urls.i18n import i18n_patterns
from django.contrib.sitemaps.views import sitemap
from django.utils.translation import gettext_lazy as _
from django.views.generic import RedirectView

from core.sitemaps import StaticViewSitemap, BlogPostSitemap
from core.views import robots_txt

sitemaps = {
    'static': StaticViewSitemap,
    'blog': BlogPostSitemap,
}

# Non-i18n patterns (admin, sitemap, robots.txt, language switch)
urlpatterns = [
    path('', RedirectView.as_view(url='/ro/', permanent=False)),  # Redirect root to Romanian
    path('admin/', admin.site.urls),
    path('robots.txt', robots_txt, name='robots_txt'),
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('i18n/', include('django.conf.urls.i18n')),  # For set_language view
]

# i18n patterns with language prefix (/ro/, /ru/, /en/)
urlpatterns += i18n_patterns(
    path('', include('core.urls')),
    path(_('blog/'), include('blog.urls')),
    prefix_default_language=True,  # Include /ro/ prefix even for default language
)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
