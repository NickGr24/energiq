from django.urls import path
from django.utils.translation import gettext_lazy as _
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.index, name='index'),
    path(_('contact/'), views.contact, name='contact'),
    path(_('services/'), views.servicii, name='servicii'),
    path(_('services/3d-design/'), views.proiectare_3d, name='proiectare_3d'),
    path(_('services/installation-maintenance/'), views.instalare_mentenanta, name='instalare_mentenanta'),
    path(_('services/renewable-energy/'), views.energie_regenerabila, name='energie_regenerabila'),
    path(_('services/energy-audits/'), views.audituri_energetice, name='audituri_energetice'),
    path(_('services/automation/'), views.automatizare, name='automatizare'),
    path(_('services/feasibility-studies/'), views.studii_fezabilitate, name='studii_fezabilitate'),
    path(_('projects/'), views.proiecte, name='proiecte'),
    path(_('about-us/'), views.despre_noi, name='despre_noi'),
    path(_('privacy-policy/'), views.privacy_policy, name='privacy_policy'),
    path(_('terms-and-conditions/'), views.terms_conditions, name='terms_conditions'),
]
