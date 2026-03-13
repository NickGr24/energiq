from django.shortcuts import render
from django.http import HttpResponse, JsonResponse
from django.views.decorators.cache import cache_control
from django.views.decorators.http import require_http_methods
from django.core.mail import send_mail
from django.conf import settings
import logging

logger = logging.getLogger(__name__)


@cache_control(max_age=86400)  # Cache for 24 hours
def robots_txt(request):
    """
    Generates robots.txt dynamically.
    Allows all crawlers to index all public pages,
    blocks admin and other internal paths.
    """
    lines = [
        "User-agent: *",
        "Allow: /",
        "",
        "# Block admin and internal paths",
        "Disallow: /admin/",
        "Disallow: /i18n/",
        "",
        "# Sitemap location",
        f"Sitemap: {request.scheme}://{request.get_host()}/sitemap.xml",
    ]
    return HttpResponse("\n".join(lines), content_type="text/plain")


def index(request):
    from .models import Testimonial
    testimonials = Testimonial.objects.filter(is_active=True)[:6]
    return render(request, 'pages/index.html', {'testimonials': testimonials})


@require_http_methods(["GET", "POST"])
def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        phone = request.POST.get('phone_complete', '').strip()
        email = request.POST.get('email', '').strip()
        message = request.POST.get('message', '').strip()

        # Basic validation
        if not all([name, phone, email, message]):
            return JsonResponse({
                'success': False,
                'error': 'Toate câmpurile sunt obligatorii.'
            }, status=400)

        # Compose email
        subject = f'[ENERGIQ] Cerere nouă de la {name}'
        email_body = f"""
Cerere nouă de contact de pe site-ul ENERGIQ:

Nume: {name}
Telefon: {phone}
Email: {email}

Mesaj:
{message}
        """.strip()

        try:
            send_mail(
                subject=subject,
                message=email_body,
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[settings.CONTACT_EMAIL],
                fail_silently=False,
            )
            logger.info(f'Contact form submitted: {name} <{email}>')
            return JsonResponse({'success': True})
        except Exception as e:
            logger.error(f'Failed to send contact email: {e}')
            return JsonResponse({
                'success': False,
                'error': 'A apărut o eroare la trimitere. Vă rugăm încercați din nou.'
            }, status=500)

    return render(request, 'pages/contact.html')


def servicii(request):
    return render(request, 'pages/servicii.html')


def proiectare_3d(request):
    return render(request, 'servicii/proiectare-3d.html')


def instalare_mentenanta(request):
    return render(request, 'servicii/instalare-mentenanta.html')


def energie_regenerabila(request):
    from django.utils.translation import gettext as _

    faqs = [
        {
            "question": _("How much does a photovoltaic system for a house cost?"),
            "answer": _("The cost varies depending on consumption and size. For an average house, systems start from 5,000-8,000 EUR for 5kW. We offer free consultation to calculate exactly which system suits you.")
        },
        {
            "question": _("How long does it take to recover the investment?"),
            "answer": _("On average, a photovoltaic system pays for itself in 4-7 years, depending on your consumption and energy tariffs. After this period, the energy produced is practically free for the next 20+ years.")
        },
        {
            "question": _("What warranty do solar panels have?"),
            "answer": _("The premium solar panels we install come with a 25-year performance warranty (min. 80% efficiency). Inverters have a 5-10 year warranty. We also offer a 5-year installation warranty.")
        },
        {
            "question": _("Can I sell excess energy to the grid?"),
            "answer": _("Yes! In Moldova and Romania there are net metering systems that allow you to sell excess energy back to the grid, further reducing your monthly costs.")
        },
        {
            "question": _("Do panels work in winter or cloudy weather?"),
            "answer": _("Yes, solar panels work even in diffuse light conditions. Production is lower in winter, but modern systems are optimized for the climate in Moldova and Romania.")
        },
    ]

    return render(request, 'servicii/energie-regenerabila.html', {'faq_items': faqs})


def audituri_energetice(request):
    return render(request, 'servicii/audituri-energetice.html')


def automatizare(request):
    return render(request, 'servicii/automatizare.html')


def studii_fezabilitate(request):
    return render(request, 'servicii/studii-fezabilitate.html')


def proiecte(request):
    from .models import Project
    projects = Project.objects.filter(is_active=True)
    return render(request, 'pages/proiecte.html', {'projects': projects})


def despre_noi(request):
    from .models import TeamMember
    team_members = TeamMember.objects.filter(is_active=True)
    return render(request, 'pages/despre-noi.html', {'team_members': team_members})


def privacy_policy(request):
    return render(request, 'pages/privacy-policy.html')


def terms_conditions(request):
    return render(request, 'pages/terms-conditions.html')
