from django.db import models
from django.utils.translation import gettext_lazy as _


class SeoPage(models.Model):
    """
    SEO metadata for static pages.
    Each page_key corresponds to a view name (e.g., 'index', 'contact').
    Translations are handled by django-modeltranslation.
    """
    PAGE_CHOICES = [
        ('index', _('Home')),
        ('contact', _('Contact')),
        ('servicii', _('Services')),
        ('proiectare_3d', _('3D Design')),
        ('instalare_mentenanta', _('Installation & Maintenance')),
        ('energie_regenerabila', _('Renewable Energy')),
        ('audituri_energetice', _('Energy Audits')),
        ('automatizare', _('Automation')),
        ('studii_fezabilitate', _('Feasibility Studies')),
        ('proiecte', _('Projects')),
        ('despre_noi', _('About Us')),
        ('blog_list', _('Blog')),
    ]

    SCHEMA_TYPE_CHOICES = [
        ('WebPage', 'WebPage'),
        ('AboutPage', 'AboutPage'),
        ('ContactPage', 'ContactPage'),
        ('CollectionPage', 'CollectionPage'),
        ('FAQPage', 'FAQPage'),
        ('Service', 'Service'),
        ('Organization', 'Organization'),
    ]

    page_key = models.CharField(
        max_length=50,
        unique=True,
        choices=PAGE_CHOICES,
        verbose_name=_('Page')
    )

    # Core SEO fields (will be translated)
    meta_title = models.CharField(
        max_length=70,
        verbose_name=_('Meta Title'),
        help_text=_('Recommended: 50-60 characters')
    )
    meta_description = models.TextField(
        max_length=160,
        verbose_name=_('Meta Description'),
        help_text=_('Recommended: 150-160 characters')
    )

    # Open Graph fields (will be translated)
    og_title = models.CharField(
        max_length=95,
        blank=True,
        verbose_name=_('OG Title'),
        help_text=_('Falls back to meta_title if empty')
    )
    og_description = models.TextField(
        max_length=300,
        blank=True,
        verbose_name=_('OG Description'),
        help_text=_('Falls back to meta_description if empty')
    )
    og_image = models.ImageField(
        upload_to='seo/og/',
        blank=True,
        null=True,
        verbose_name=_('OG Image'),
        help_text=_('Recommended: 1200x630 pixels')
    )

    # Technical SEO fields
    canonical_url = models.URLField(
        blank=True,
        verbose_name=_('Canonical URL'),
        help_text=_('Leave empty to use current page URL')
    )
    robots = models.CharField(
        max_length=50,
        default='index, follow',
        verbose_name=_('Robots'),
        help_text=_('E.g., "index, follow" or "noindex, nofollow"')
    )
    schema_type = models.CharField(
        max_length=50,
        default='WebPage',
        choices=SCHEMA_TYPE_CHOICES,
        verbose_name=_('Schema Type')
    )

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _('SEO Page')
        verbose_name_plural = _('SEO Pages')
        ordering = ['page_key']

    def __str__(self):
        return f"SEO: {self.get_page_key_display()}"

    def get_og_title(self):
        """Return og_title or fallback to meta_title."""
        return self.og_title or self.meta_title

    def get_og_description(self):
        """Return og_description or fallback to meta_description."""
        return self.og_description or self.meta_description


class Testimonial(models.Model):
    """
    Client testimonials/reviews displayed on the homepage.
    """
    author_initials = models.CharField(
        max_length=10,
        verbose_name=_('Author Initials'),
        help_text=_('E.g., "M.A." or "R.P."')
    )
    author_role = models.CharField(
        max_length=100,
        verbose_name=_('Author Role'),
        help_text=_('E.g., "Operations Director"')
    )
    company_type = models.CharField(
        max_length=100,
        verbose_name=_('Company Type'),
        help_text=_('E.g., "Industrial company"')
    )
    quote = models.TextField(
        verbose_name=_('Quote'),
        help_text=_('The testimonial text')
    )
    rating = models.PositiveSmallIntegerField(
        default=5,
        verbose_name=_('Rating'),
        help_text=_('Rating from 1 to 5 stars')
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name=_('Active'),
        help_text=_('Only active testimonials are displayed')
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name=_('Order'),
        help_text=_('Display order (lower numbers first)')
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _('Testimonial')
        verbose_name_plural = _('Testimonials')
        ordering = ['order', '-created_at']

    def __str__(self):
        return f"{self.author_initials} - {self.company_type}"


class TeamMember(models.Model):
    """
    Team members displayed on the About Us page.
    """
    name = models.CharField(
        max_length=100,
        verbose_name=_('Name')
    )
    role = models.CharField(
        max_length=100,
        verbose_name=_('Role'),
        help_text=_('E.g., "Technical Director"')
    )
    specialization = models.CharField(
        max_length=200,
        verbose_name=_('Specialization'),
        help_text=_('E.g., "3D Design and Automation"')
    )
    photo = models.ImageField(
        upload_to='team/',
        blank=True,
        null=True,
        verbose_name=_('Photo'),
        help_text=_('Recommended: 400x400 pixels, square')
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name=_('Active')
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name=_('Order')
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _('Team Member')
        verbose_name_plural = _('Team Members')
        ordering = ['order', 'name']

    def __str__(self):
        return f"{self.name} - {self.role}"


class Project(models.Model):
    """
    Case studies / projects displayed on the Projects page.
    """
    CATEGORY_CHOICES = [
        ('industrial', _('Industrial')),
        ('hospitality', _('Hospitality')),
        ('logistics', _('Logistics & Warehousing')),
        ('residential', _('Residential')),
        ('commercial', _('Commercial')),
        ('renewable', _('Renewable Energy')),
    ]

    title = models.CharField(
        max_length=200,
        verbose_name=_('Title')
    )
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        verbose_name=_('Category')
    )
    context = models.TextField(
        verbose_name=_('Context'),
        help_text=_('Description of the initial situation')
    )
    objectives = models.TextField(
        verbose_name=_('Objectives'),
        help_text=_('What the client wanted to achieve')
    )
    solution = models.TextField(
        verbose_name=_('Implemented Solution'),
        help_text=_('Bullet points of what was done (one per line)')
    )

    # KPIs - up to 3 metrics
    kpi1_value = models.CharField(
        max_length=20,
        verbose_name=_('KPI 1 Value'),
        help_text=_('E.g., "-32%" or "58K€"')
    )
    kpi1_label = models.CharField(
        max_length=50,
        verbose_name=_('KPI 1 Label'),
        help_text=_('E.g., "Consumption reduction"')
    )
    kpi2_value = models.CharField(
        max_length=20,
        verbose_name=_('KPI 2 Value')
    )
    kpi2_label = models.CharField(
        max_length=50,
        verbose_name=_('KPI 2 Label')
    )
    kpi3_value = models.CharField(
        max_length=20,
        verbose_name=_('KPI 3 Value')
    )
    kpi3_label = models.CharField(
        max_length=50,
        verbose_name=_('KPI 3 Label')
    )

    timeline = models.CharField(
        max_length=50,
        verbose_name=_('Timeline'),
        help_text=_('E.g., "6 months"')
    )

    # Media
    image = models.ImageField(
        upload_to='projects/',
        blank=True,
        null=True,
        verbose_name=_('Image'),
        help_text=_('Project image (optional if video is provided)')
    )
    video = models.FileField(
        upload_to='projects/videos/',
        blank=True,
        null=True,
        verbose_name=_('Video'),
        help_text=_('Background video (WebM or MP4)')
    )

    # Display settings
    is_active = models.BooleanField(
        default=True,
        verbose_name=_('Active')
    )
    is_featured = models.BooleanField(
        default=False,
        verbose_name=_('Featured'),
        help_text=_('Show on homepage')
    )
    order = models.PositiveIntegerField(
        default=0,
        verbose_name=_('Order')
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _('Project')
        verbose_name_plural = _('Projects')
        ordering = ['order', '-created_at']

    def __str__(self):
        return self.title

    def get_solution_list(self):
        """Return solution as a list of bullet points."""
        return [line.strip() for line in self.solution.split('\n') if line.strip()]
