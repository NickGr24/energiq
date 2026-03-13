from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from django.utils.translation import gettext_lazy as _


class Tag(models.Model):
    """
    Blog tag with translatable name.
    """
    name = models.CharField(max_length=100, unique=True, verbose_name=_('Name'))
    slug = models.SlugField(max_length=100, unique=True, blank=True)

    class Meta:
        ordering = ['name']
        verbose_name = _('Tag')
        verbose_name_plural = _('Tags')

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class BlogPost(models.Model):
    """
    Blog post with translatable fields and SEO metadata.
    Translations are handled by django-modeltranslation.
    """
    # Content fields (will be translated)
    title = models.CharField(max_length=200, verbose_name=_('Title'))
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    excerpt = models.TextField(max_length=500, verbose_name=_('Excerpt'))
    content = models.TextField(verbose_name=_('Content'))

    # Media
    image = models.ImageField(
        upload_to='blog/',
        blank=True,
        null=True,
        verbose_name=_('Featured Image')
    )

    # Relations
    tags = models.ManyToManyField(
        Tag,
        blank=True,
        related_name='posts',
        verbose_name=_('Tags')
    )
    author = models.CharField(max_length=100, default='ENERGIQ', verbose_name=_('Author'))

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Status
    published = models.BooleanField(default=False, verbose_name=_('Published'))

    # SEO fields (will be translated)
    meta_title = models.CharField(
        max_length=70,
        blank=True,
        verbose_name=_('Meta Title'),
        help_text=_('Falls back to post title if empty. Recommended: 50-60 characters')
    )
    meta_description = models.TextField(
        max_length=160,
        blank=True,
        verbose_name=_('Meta Description'),
        help_text=_('Falls back to excerpt if empty. Recommended: 150-160 characters')
    )
    og_image = models.ImageField(
        upload_to='blog/og/',
        blank=True,
        null=True,
        verbose_name=_('OG Image'),
        help_text=_('Falls back to featured image if empty. Recommended: 1200x630 pixels')
    )
    robots = models.CharField(
        max_length=50,
        default='index, follow',
        verbose_name=_('Robots'),
        help_text=_('E.g., "index, follow" or "noindex, nofollow"')
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = _('Article')
        verbose_name_plural = _('Articles')

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('blog:detail', kwargs={'slug': self.slug})

    def get_meta_title(self):
        """Return meta_title or fallback to title."""
        return self.meta_title or self.title

    def get_meta_description(self):
        """Return meta_description or fallback to excerpt."""
        return self.meta_description or self.excerpt[:160]

    def get_og_image(self):
        """Return og_image or fallback to featured image."""
        return self.og_image or self.image
