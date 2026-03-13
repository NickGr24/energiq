"""
Middleware for adding caching headers to static files
"""
from django.utils.cache import patch_cache_control


class StaticFilesCacheMiddleware:
    """
    Add cache control headers to static files for better performance
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        # Add cache headers for static and media files
        if request.path.startswith('/static/') or request.path.startswith('/media/'):
            # Cache static files for 1 year (recommended for production)
            # Images, videos, fonts
            if any(request.path.endswith(ext) for ext in [
                '.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.ico',
                '.mp4', '.webm', '.mov',
                '.woff', '.woff2', '.ttf', '.eot',
                '.css', '.js'
            ]):
                # 1 year cache for immutable assets
                patch_cache_control(
                    response,
                    public=True,
                    max_age=31536000,  # 1 year
                    immutable=True
                )

        return response
