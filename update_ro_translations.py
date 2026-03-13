#!/usr/bin/env python3
import re

# Romanian translations for Privacy Policy
translations = {
    'Effective date': 'Data intrării în vigoare',
    'This policy explains how we process personal data of website visitors, customers and potential customers of VOFFLIGHT SRL, as well as individuals who communicate with us through online forms, email or phone. The policy applies together with the Terms and Conditions available at': 'Această politică explică modul în care prelucrăm datele personale ale vizitatorilor site-ului, clienților și potențialilor clienți ai VOFFLIGHT SRL, precum și ale persoanelor care comunică cu noi prin formulare online, e-mail sau telefon. Politica se aplică împreună cu Termenii și Condițiile disponibile la',
    'Directly provided data:': 'Date furnizate direct:',
    'name, email, phone, company/position, execution/project addresses, billing data, message/quote request content, scheduling preferences.': 'nume, e-mail, telefon, companie/funcție, adrese de execuție/proiect, date de facturare, conținutul mesajului/cererii de ofertă, preferințe de programare.',
    'Third-party generated/provided data:': 'Date generate/furnizate de terți:',
    'if online payments are used, payment identifiers (tokenized) from the bank processor, confirmations and transaction status, anti-fraud verifications.': 'dacă se utilizează plăți online, identificatori de plată (tokenizați) de la procesatorul bancar, confirmări și status al tranzacțiilor, verificări anti-fraudă.',
    'Technical/analytical data:': 'Date tehnice/analitice:',
    'IP addresses, cookie identifiers, browser type/version, device settings, pages visited, usage events (according to cookie settings and consent).': 'adrese IP, identificatori de cookie, tip/versiune browser, setări dispozitiv, pagini vizitate, evenimente de utilizare (conform setărilor de cookie și consimțământului).',
    'Support/customer relations:': 'Suport/relații cu clienții:',
    'request records, support tickets, correspondence, and where applicable, intervention reports/sheets.': 'înregistrări ale solicitărilor, tichete de suport, corespondență și, unde este cazul, rapoarte/fișe de intervenție.',
    'Contract execution or pre-contractual steps (quote requests, technical evaluations, service provision, billing).': 'Executarea contractului sau demersuri precontractuale (solicitări de ofertă, evaluări tehnice, prestarea serviciilor, facturare).',
    'Fulfillment of legal obligations (fiscal-accounting, archiving).': 'Îndeplinirea obligațiilor legale (fiscal-contabile, arhivare).',
    'Legitimate interest (IT security, fraud prevention, service improvement, rights defense).': 'Interesul legitim (securitate IT, prevenirea fraudei, îmbunătățirea serviciilor, apărarea drepturilor).',
    'Consent (email marketing, non-essential cookies, certain analytics/remarketing). You can withdraw your consent at any time.': 'Consimțământul (marketing prin e-mail, cookie-uri neesențiale, anumite analize/remarketing). Puteți retrage consimțământul în orice moment.',
    'Website administration and informational content provision.': 'Administrarea site-ului și furnizarea conținutului informativ.',
    'Quote request management, visit/execution scheduling, contractual and post-sale communication.': 'Gestionarea solicitărilor de ofertă, programarea vizitelor/execuției, comunicarea contractuală și post-vânzare.',
    'Online payment processing (if active) through bank processor and fraud prevention.': 'Procesarea plăților online (dacă este activă) prin procesator bancar și prevenirea fraudei.',
    'Website usage analysis and experience improvement (only with consent for non-essential cookies).': 'Analiza utilizării site-ului și îmbunătățirea experienței (doar cu consimțământ pentru cookie-uri neesențiale).',
    'Direct marketing via email/SMS only with consent.': 'Marketing direct prin e-mail/SMS doar cu consimțământ.',
    "If you use card payment, payment data is collected and processed on the bank processor's secure page. We do not store or access complete card data. We may receive from the processor information regarding transaction status, amount, currency and technical identifiers, exclusively for confirmation, settlement and fraud prevention.": 'Dacă utilizați plata cu cardul, datele de plată sunt colectate și procesate pe pagina securizată a procesatorului bancar. Nu stocăm și nu accesăm datele complete ale cardului. Putem primi de la procesator informații privind statusul tranzacției, suma, moneda și identificatorii tehnici, exclusiv pentru confirmare, decontare și prevenirea fraudei.',
    'IT providers (hosting, maintenance, email, CRM), commercial bank payment processor (if online payments are active), analytics/anti-fraud solution providers, consultants (legal/accounting), public authorities when required by law. We only transmit necessary data, based on contracts and confidentiality and security obligations.': 'Furnizori IT (hosting, mentenanță, e-mail, CRM), procesator de plăți al băncii comerciale (dacă plățile online sunt active), furnizori de soluții de analiză/anti-fraudă, consultanți (juridici/contabili), autorități publice când legea o impune. Transmitem doar datele necesare, pe bază de contracte și obligații de confidențialitate și securitate.',
    'If certain providers operate outside the Republic of Moldova or in states without an equivalent level of protection, we will ensure adequate safeguards (standard contractual clauses or other recognized mechanisms) and will indicate these transfers in the Cookie Policy/relevant section.': 'Dacă anumiți furnizori operează în afara Republicii Moldova sau în state fără un nivel echivalent de protecție, vom asigura garanții adecvate (clauze contractuale standard sau alte mecanisme recunoscute) și vom indica aceste transferuri în Politica de Cookie-uri/secțiunea relevantă.',
    'Contractual and customer relationship data:': 'Date contractuale și relația cu clienții:',
    'for the duration of the contractual relationship and a subsequent period necessary for establishing, exercising or defending a right in court.': 'pe durata relației contractuale și o perioadă ulterioară necesară stabilirii, exercitării sau apărării unui drept în justiție.',
    'Financial-accounting documents:': 'Documente financiar-contabile:',
    'according to applicable legislation.': 'conform legislației aplicabile.',
    'Technical/analytical logs:': 'Jurnale tehnice/analitice:',
    'according to operational cycles and cookie settings (reduced term for IP/ID where possible).': 'conform ciclurilor operaționale și setărilor de cookie (termen redus pentru IP/ID acolo unde este posibil).',
    'Upon expiration of terms, data is deleted or securely anonymized.': 'La expirarea termenelor, datele sunt șterse sau anonimizate în siguranță.',
    'We apply appropriate technical and organizational measures (access control, encryption in transit, data limitation, backup policies, periodic reviews). Although we make reasonable efforts, no system can guarantee absolute security.': 'Aplicăm măsuri tehnice și organizatorice adecvate (control acces, criptare în tranzit, limitarea datelor, politici de backup, revizuiri periodice). Deși depunem eforturi rezonabile, niciun sistem nu poate garanta securitate absolută.',
    'You have the right to access, rectify, delete (under legal conditions), restrict, object to processing, data portability (where applicable), as well as the right not to be subject to a decision based solely on automated processing, including profiling, if it produces similar legal effects.': 'Aveți dreptul de acces, rectificare, ștergere (în condițiile legii), restricționare, opoziție la prelucrare, portabilitatea datelor (unde este aplicabil), precum și dreptul de a nu face obiectul unei decizii bazate exclusiv pe prelucrarea automată, inclusiv crearea de profiluri, dacă aceasta produce efecte juridice similare.',
    'You can withdraw your consent at any time, without affecting the legality of processing carried out before withdrawal.': 'Puteți retrage consimțământul în orice moment, fără a afecta legalitatea prelucrării efectuate înainte de retragere.',
    'You can file a complaint with the National Center for Personal Data Protection of the Republic of Moldova.': 'Puteți depune o plângere la Centrul Național pentru Protecția Datelor cu Caracter Personal al Republicii Moldova.',
    'To exercise your rights, contact us at': 'Pentru exercitarea drepturilor, contactați-ne la',
    'or at': 'sau la',
    'We may request additional information to confirm your identity.': 'Putem solicita informații suplimentare pentru confirmarea identității.',
    "Our services are primarily aimed at adults. We do not intentionally process minors' data for marketing purposes. If you have reason to believe that we have collected a minor's data without the consent of the legal representative, please contact us for deletion.": 'Serviciile noastre se adresează în principal adulților. Nu prelucrăm intenționat date ale minorilor în scopuri de marketing. Dacă aveți motive să credeți că am colectat datele unui minor fără consimțământul reprezentantului legal, vă rugăm să ne contactați pentru ștergere.',
    'We do not make decisions with legal or similar effects based solely on automated processing. We may use aggregate/statistical analysis to improve services, without producing individual legal effects.': 'Nu luăm decizii cu efecte juridice sau similare bazate exclusiv pe prelucrarea automată. Putem utiliza analize agregate/statistice pentru îmbunătățirea serviciilor, fără a produce efecte juridice individuale.',
    'The website may include links to external services (for example, bank payment page, analytics solutions). We do not control their policies; please consult the privacy policies of the respective providers.': 'Site-ul poate include link-uri către servicii externe (de exemplu, pagina de plată a băncii, soluții de analiză). Nu controlăm politicile acestora; vă rugăm să consultați politicile de confidențialitate ale furnizorilor respectivi.',
    'We may periodically update this policy to reflect legislative or operational changes. The current version is available at': 'Putem actualiza periodic această politică pentru a reflecta modificările legislative sau operaționale. Versiunea curentă este disponibilă la',
    'If changes are substantial, we will notify users through reasonable means (for example, banner or email, where applicable).': 'Dacă modificările sunt substanțiale, vom notifica utilizatorii prin mijloace rezonabile (de exemplu, banner sau e-mail, unde este aplicabil).',
    'Operator:': 'Operator:',
    'Address': 'Adresă',
    'Tax ID:': 'Cod fiscal:',
    'Email': 'E-mail',
    'Phone': 'Telefon',
    'Website:': 'Site web:',
}

# Read current PO file
with open('/var/www/energiq/locale/ro/LC_MESSAGES/django.po', 'r', encoding='utf-8') as f:
    lines = f.readlines()

updated_count = 0

# Process line by line
i = 0
while i < len(lines):
    line = lines[i]
    if line.startswith('msgid "'):
        # Extract msgid
        msgid_match = re.match(r'msgid "(.*)"', line)
        if msgid_match:
            msgid = msgid_match.group(1)
            # Unescape
            msgid_unescaped = msgid.replace('\\"', '"')

            # Check if we have a translation for this
            if msgid_unescaped in translations:
                # Check if next line is empty msgstr
                if i + 1 < len(lines) and lines[i + 1].strip() == 'msgstr ""':
                    # Replace with our translation
                    translation = translations[msgid_unescaped]
                    escaped_translation = translation.replace('"', '\\"')
                    lines[i + 1] = f'msgstr "{escaped_translation}"\n'
                    updated_count += 1
    i += 1

# Write back
with open('/var/www/energiq/locale/ro/LC_MESSAGES/django.po', 'w', encoding='utf-8') as f:
    f.writelines(lines)

print(f'Romanian translations updated: {updated_count}')
