#!/usr/bin/env python3
"""
Complete all remaining Romanian translations
"""
import re

# All remaining Romanian translations
translations = {
    # Privacy Policy sections
    "Directly provided data": "Date furnizate direct",
    "Data generated/provided by third parties": "Date generate/furnizate de terți",
    "Support/customer relations": "Suport/relații cu clienții",
    "Website administration and provision of informational content.": "Administrarea site-ului și furnizarea conținutului informativ.",
    "Contractual and customer relationship data": "Date contractuale și relația cu clienții",
    "Financial-accounting documents": "Documente financiar-contabile",
    "Upon expiration of deadlines, data is deleted or securely anonymized.": "La expirarea termenelor, datele sunt șterse sau anonimizate în siguranță.",
    "POLICY MODIFICATIONS": "MODIFICĂRI ALE POLITICII",
    "Operator": "Operator",
    "Website": "Site web",

    # Form fields
    "I accept the": "Accept",

    # Homepage/General
    "At ENERGIQ, innovation and reliability meet precision and passion.": "La ENERGIQ, inovația și fiabilitatea se întâlnesc cu precizia și pasiunea.",
    "Find answers to the most common questions about our services": "Găsiți răspunsuri la cele mai frecvente întrebări despre serviciile noastre",
    "Didn't find your answer?": "Nu ați găsit răspunsul?",
    "Energy storage systems (batteries, smart inverters, management)": "Sisteme de stocare a energiei (baterii, invertoare inteligente, management)",
    "All our technicians are ANRE authorized and internationally certified": "Toți tehnicienii noștri sunt autorizați ANRE și certificați internațional",

    # URL slugs
    "terms-and-conditions/": "termeni-si-conditii/",
    "privacy-policy/": "politica-de-confidentialitate/",

    # Additional Privacy Policy content
    "WHAT DATA DO WE COLLECT?": "CE DATE COLECTĂM?",
    "LEGAL BASES FOR PROCESSING": "TEMEIURI LEGALE PENTRU PRELUCRARE",
    "PURPOSES OF PROCESSING": "SCOPURILE PRELUCRĂRII",
    "ONLINE PAYMENTS (IF ACTIVE)": "PLĂȚI ONLINE (DACĂ SUNT ACTIVE)",
    "DATA SHARING": "PARTAJAREA DATELOR",
    "INTERNATIONAL TRANSFERS": "TRANSFERURI INTERNAȚIONALE",
    "DATA RETENTION": "PĂSTRAREA DATELOR",
    "DATA SECURITY": "SECURITATEA DATELOR",
    "YOUR RIGHTS": "DREPTURILE DUMNEAVOASTRĂ",
    "CHILDREN": "COPII",
    "AUTOMATED DECISIONS": "DECIZII AUTOMATIZATE",
    "EXTERNAL LINKS": "LINK-URI EXTERNE",
    "CONTACT": "CONTACT",

    # More content
    "Falls back to featured image if empty. Recommended: 1200x630 pixels": "Dacă este gol, se va utiliza imaginea evidențiată. Recomandat: 1200x630 pixeli",

    # Services page
    "Our Services": "Serviciile Noastre",
    "Electrical Design": "Proiectare Electrică",
    "Industrial Automation": "Automatizări Industriale",
    "Renewable Energy": "Energie Regenerabilă",
    "Energy Audit": "Audit Energetic",
    "Maintenance": "Mentenanță",
    "Consulting": "Consultanță",

    # Contact page
    "Contact Us": "Contactați-ne",
    "Get in Touch": "Intrați în Legătură",
    "Send Message": "Trimite Mesaj",
    "Your Name": "Numele Dumneavoastră",
    "Your Email": "Email-ul Dumneavoastră",
    "Subject": "Subiect",
    "Message": "Mesaj",
    "Phone": "Telefon",
    "Address": "Adresă",

    # Footer
    "All rights reserved": "Toate drepturile rezervate",
    "Privacy Policy": "Politica de Confidențialitate",
    "Terms and Conditions": "Termeni și Condiții",
    "Cookie Policy": "Politica de Cookie-uri",

    # Navigation
    "Home": "Acasă",
    "About": "Despre",
    "Services": "Servicii",
    "Projects": "Proiecte",
    "Blog": "Blog",
    "FAQ": "Întrebări Frecvente",

    # Common phrases
    "Read More": "Citește Mai Mult",
    "Learn More": "Află Mai Mult",
    "View All": "Vezi Tot",
    "Back": "Înapoi",
    "Next": "Următorul",
    "Previous": "Anterior",
    "Submit": "Trimite",
    "Search": "Căutare",
    "Close": "Închide",
    "Open": "Deschide",
    "Loading": "Se încarcă",
    "Error": "Eroare",
    "Success": "Succes",
    "Warning": "Avertisment",

    # About page
    "About Us": "Despre Noi",
    "Our Team": "Echipa Noastră",
    "Our Mission": "Misiunea Noastră",
    "Our Vision": "Viziunea Noastră",
    "Our Values": "Valorile Noastre",

    # Projects
    "Our Projects": "Proiectele Noastre",
    "Featured Projects": "Proiecte Evidențiate",
    "View Project": "Vezi Proiect",

    # Blog
    "Latest Posts": "Ultimele Postări",
    "Categories": "Categorii",
    "Tags": "Etichete",
    "Share": "Distribuie",
    "Comments": "Comentarii",
    "Leave a Comment": "Lasă un Comentariu",

    # Forms
    "Required": "Obligatoriu",
    "Optional": "Opțional",
    "Please fill in all required fields": "Vă rugăm să completați toate câmpurile obligatorii",
    "Thank you for your message": "Vă mulțumim pentru mesaj",
    "We will get back to you soon": "Vă vom contacta în curând",

    # Errors
    "Page not found": "Pagina nu a fost găsită",
    "Something went wrong": "Ceva nu a funcționat corect",
    "Please try again later": "Vă rugăm să încercați din nou mai târziu",
}

def normalize_text(text):
    """Normalize text by removing extra whitespace and newlines"""
    return ' '.join(text.split())

# Read the PO file
with open('/var/www/energiq/locale/ro/LC_MESSAGES/django.po', 'r', encoding='utf-8') as f:
    content = f.read()

# Split into entries
entries = re.split(r'\n\n(?=#:|msgid)', content)

updated_count = 0
new_entries = []

for i, entry in enumerate(entries):
    # Extract msgid content (handling multiline)
    msgid_match = re.search(r'msgid\s+"((?:[^"\\]|\\.)*)"', entry)

    if msgid_match:
        # Reconstruct full msgid from all quoted parts
        msgid_parts = re.findall(r'"((?:[^"\\]|\\.)*)"', entry.split('msgstr')[0])
        if msgid_parts:
            full_msgid = ''.join(msgid_parts).replace('\\"', '"').replace('\\n', '\n')
            normalized_msgid = normalize_text(full_msgid)

            # Check if we have a translation
            for eng, ro in translations.items():
                if normalize_text(eng) == normalized_msgid:
                    # Check if msgstr is empty
                    if re.search(r'msgstr\s+""\s*$', entry) or (entry.count('msgstr') == 1 and 'msgstr ""' in entry):
                        # Check there's no content after msgstr ""
                        parts = entry.split('msgstr ""')
                        if len(parts) == 2 and (parts[1].strip() == '' or not parts[1].strip().startswith('"')):
                            # Replace with translation
                            escaped_ro = ro.replace('\\', '\\\\').replace('"', '\\"')
                            entry = entry.replace('msgstr ""', f'msgstr "{escaped_ro}"', 1)
                            updated_count += 1
                            break

    new_entries.append(entry)

# Reconstruct file
new_content = '\n\n'.join(new_entries)

# Write back
with open('/var/www/energiq/locale/ro/LC_MESSAGES/django.po', 'w', encoding='utf-8') as f:
    f.write(new_content)

print(f'Updated {updated_count} Romanian translations')
