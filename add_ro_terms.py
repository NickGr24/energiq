#!/usr/bin/env python3
import re

# Romanian translations for Terms and Conditions page
translations = {
    # Section headers
    'COMPANY IDENTIFICATION': 'IDENTIFICAREA COMPANIEI',
    'ACCEPTANCE OF TERMS': 'ACCEPTAREA TERMENILOR',
    'DESCRIPTION OF SERVICES': 'DESCRIEREA SERVICIILOR',
    'PRICES, QUOTES AND DISPLAY ERRORS': 'PREȚURI, OFERTE ȘI ERORI DE AFIȘARE',
    'CONTRACT CONCLUSION': 'ÎNCHEIEREA CONTRACTULUI',
    'PAYMENTS AND SECURITY': 'PLĂȚI ȘI SECURITATE',
    'SCHEDULING, EXECUTION AND RECEPTION OF SERVICES': 'PROGRAMAREA, EXECUTAREA ȘI RECEPȚIA SERVICIILOR',
    'RIGHT OF WITHDRAWAL (CONSUMERS) AND SERVICE PARTICULARITIES': 'DREPTUL DE RETRAGERE (CONSUMATORI) ȘI PARTICULARITĂȚILE SERVICIILOR',
    'INTELLECTUAL PROPERTY': 'PROPRIETATE INTELECTUALĂ',
    'USER ACCOUNTS': 'CONTURI DE UTILIZATOR',
    'ACCEPTABLE USE OF THE WEBSITE': 'UTILIZAREA ACCEPTABILĂ A SITE-ULUI',
    'LIMITATION OF LIABILITY': 'LIMITAREA RĂSPUNDERII',
    'FORCE MAJEURE': 'FORȚĂ MAJORĂ',
    'PRIVACY AND COOKIES': 'CONFIDENȚIALITATE ȘI COOKIE-URI',
    'MODIFICATION OF T&C': 'MODIFICAREA T&C',
    'APPLICABLE LAW AND DISPUTE RESOLUTION': 'LEGEA APLICABILĂ ȘI SOLUȚIONAREA LITIGIILOR',
    'SPECIAL PROVISIONS': 'DISPOZIȚII SPECIALE',
    'RESTRICTIVE MEASURES / EXPORT': 'MĂSURI RESTRICTIVE / EXPORT',
    'LANGUAGE VERSIONS': 'VERSIUNI LINGVISTICE',

    # Contact section
    'Full name:': 'ROI complet:',
    'Administrator:': 'Administrator:',

    # Paragraphs - Section 2
    'Accessing and using the website www.energiq.md implies acceptance of these Terms and Conditions (T&C).': 'Accesarea și utilizarea site-ului www.energiq.md implică acceptarea acestor Termeni și Condiții (T&C).',
    "If we use contact forms, quote requests, appointments or (when available) payment functions, express checking of 'I accept the Terms and Conditions' may be required.": "Dacă utilizăm formulare de contact, cereri de ofertă, programări sau (când sunt disponibile) funcții de plată, poate fi necesară bifarea expresă 'Accept Termenii și Condițiile'.",
    'If you do not agree with the T&C, please do not use the website.': 'Dacă nu sunteți de acord cu T&C, vă rugăm să nu utilizați site-ul.',

    # Section 3
    "The website functions primarily as a 'business card' and presentation portal for the design, installation, maintenance, energy audit, industrial automation and renewable energy solutions services of VOFFLIGHT SRL, as well as, when available, as an interface for quote requests or online payments.": "Site-ul funcționează în principal ca o 'carte de vizită' și portal de prezentare pentru serviciile de proiectare, instalare, mentenanță, audit energetic, automatizări industriale și soluții de energie regenerabilă ale VOFFLIGHT SRL, precum și, când este disponibil, ca interfață pentru cereri de ofertă sau plăți online.",
    'The website can be used by anyone. The conclusion of contracts for services takes place on the basis of offers transmitted by the Company and accepted in writing by the client (order/contract). Online purchases, if activated, can only be made by adults with full legal capacity or by the legal representative.': 'Site-ul poate fi utilizat de oricine. Încheierea contractelor pentru servicii are loc pe baza ofertelor transmise de Companie și acceptate în scris de client (comandă/contract). Achizițiile online, dacă sunt activate, pot fi efectuate numai de adulți cu capacitate juridică deplină sau de reprezentantul legal.',

    # Section 4
    'Services may include, but are not limited to: electrical systems and automation design (including 3D modeling), installation and commissioning, maintenance, energy audit, studies and consulting, photovoltaic/renewable energy solutions, efficiency and consumption optimization.': 'Serviciile pot include, dar nu se limitează la: proiectarea sistemelor electrice și de automatizare (inclusiv modelare 3D), instalare și punere în funcțiune, mentenanță, audit energetic, studii și consultanță, soluții fotovoltaice/energie regenerabilă, eficiență și optimizarea consumului.',
    'Service descriptions, technical specifications, applicable standards, execution stages, estimated deadlines and deliverables are communicated in the offer/contract and may be detailed in technical annexes.': 'Descrierile serviciilor, specificațiile tehnice, standardele aplicabile, etapele de execuție, termenele estimate și livrabilele sunt comunicate în ofertă/contract și pot fi detaliate în anexe tehnice.',
    'We reserve the right to update the website content, portfolio, features and availability of services. The provisions of point 17 apply accordingly.': 'Ne rezervăm dreptul de a actualiza conținutul site-ului, portofoliul, funcționalitățile și disponibilitatea serviciilor. Prevederile punctului 17 se aplică în mod corespunzător.',

    # Section 5
    'Prices displayed on the website (if any) are for informational purposes. The firm offer (quote, deadlines) is transmitted after technical analysis and may include a site visit.': 'Prețurile afișate pe site (dacă există) sunt orientative. Oferta fermă (cotație, termene) este transmisă după analiza tehnică și poate include o vizită la fața locului.',
    'We reserve the right to correct obvious price/description errors. In such cases, we inform you and offer you the option to confirm the corrected offer or to cancel without costs.': 'Ne rezervăm dreptul de a corecta erorile evidente de preț/descriere. În astfel de cazuri, vă informăm și vă oferim opțiunea de a confirma oferta corectată sau de a anula fără costuri.',

    # Section 6
    'Typical steps: quote request, technical evaluation, offer/contract transmission, acceptance, (if applicable) advance payment, execution planning.': 'Pași tipici: cerere de ofertă, evaluare tehnică, transmitere ofertă/contract, acceptare, (dacă este cazul) avans, planificarea execuției.',
    "The contract is considered concluded at the time of written acceptance of the offer/contract; for online payments (if activated), upon payment confirmation you will receive a confirmation on a durable medium (email).": "Contractul este considerat încheiat în momentul acceptării scrise a ofertei/contractului; pentru plăți online (dacă sunt activate), la confirmarea plății veți primi o confirmare pe un suport durabil (email).",

    # Section 7
    "Accepted payment methods (e.g., bank card on the processor's secure page) are displayed at checkout or mentioned in the offer/contract.": "Metodele de plată acceptate (de ex., card bancar pe pagina securizată a procesatorului) sunt afișate la checkout sau menționate în ofertă/contract.",
    'Card data is processed exclusively by the payment processor; the Company does not store or access complete card data.': 'Datele cardului sunt procesate exclusiv de procesatorul de plăți; Compania nu stochează și nu accesează datele complete ale cardului.',
    'For fraud prevention, we may request additional verifications or refuse transactions.': 'Pentru prevenirea fraudei, putem solicita verificări suplimentare sau refuza tranzacții.',

    # Section 8
    'Scheduling of interventions/execution is done by mutual agreement, depending on team availability and technical particularities.': 'Programarea intervențiilor/execuției se face de comun acord, în funcție de disponibilitatea echipei și particularitățile tehnice.',
    'Service reception is done through minutes/intervention report; for projects, testing, commissioning and training stages apply.': 'Recepția serviciilor se face prin proces-verbal/raport de intervenție; pentru proiecte, se aplică etapele de testare, punere în funcțiune și instruire.',
    'For equipment solutions, deadlines may depend on stocks/transport and other factors independent of the Company (customs, suppliers).': 'Pentru soluții cu echipamente, termenele pot depinde de stocuri/transport și alți factori independenți de Companie (vamă, furnizori).',

    # Section 9
    'For services started at the express request of the consumer before the expiry of the legal withdrawal period, they may lose the right of withdrawal proportionally to the service provided, according to legislation.': 'Pentru serviciile începute la cererea expresă a consumatorului înainte de expirarea perioadei legale de retragere, acesta poate pierde dreptul de retragere proporțional cu serviciul prestat, conform legislației.',
    'For products/equipment procured on order, withdrawal exceptions may apply according to law and supplier policies.': 'Pentru produse/echipamente procurate la comandă, se pot aplica excepții de la dreptul de retragere conform legii și politicilor furnizorilor.',

    # Section 10
    'All rights to trademarks, texts, design, photographs, technical materials and website content belong to VOFFLIGHT SRL or partners/licensors.': 'Toate drepturile asupra mărcilor, textelor, designului, fotografiilor, materialelor tehnice și conținutului site-ului aparțin VOFFLIGHT SRL sau partenerilor/licențiatorilor.',
    'Copying/reproduction of website content without the written consent of the rights holders is prohibited.': 'Copierea/reproducerea conținutului site-ului fără acordul scris al deținătorilor de drepturi este interzisă.',

    # Section 11
    'You are responsible for the confidentiality of authentication data and actions from your account.': 'Sunteți responsabil pentru confidențialitatea datelor de autentificare și acțiunile din contul dumneavoastră.',
    'We may suspend/close accounts in case of abuse, fraud or non-compliance with T&C.': 'Putem suspenda/închide conturile în caz de abuz, fraudă sau nerespectarea T&C.',

    # Section 12
    'It is prohibited to use the website for illegal activities, malware distribution, unauthorized access attempts, automatic data collection without consent, or any actions that may affect the integrity/security of services.': 'Este interzisă utilizarea site-ului pentru activități ilegale, distribuirea de malware, încercări de acces neautorizat, colectarea automată de date fără consimțământ sau orice acțiuni care pot afecta integritatea/securitatea serviciilor.',

    # Section 13
    'To the extent permitted by law, our liability for claims related to website use is limited to direct, foreseeable and proven damage; for projects/works, contractual limitations and conditions apply.': 'În măsura permisă de lege, răspunderea noastră pentru pretențiile legate de utilizarea site-ului este limitată la daunele directe, previzibile și dovedite; pentru proiecte/lucrări, se aplică limitările și condițiile contractuale.',
    'We are not liable for indirect losses, loss of opportunity, data/profit losses, interruptions caused by third-party services, suppliers, networks or factors beyond our control.': 'Nu suntem răspunzători pentru pierderi indirecte, pierderea oportunității, pierderi de date/profit, întreruperi cauzate de servicii terțe, furnizori, rețele sau factori în afara controlului nostru.',

    # Section 14
    'Neither party is liable for non-performance in cases of justifiable impediment according to the Civil Code of the Republic of Moldova; the affected party will notify the other party.': 'Nicio parte nu este răspunzătoare pentru neexecutare în cazuri de impediment justificabil conform Codului Civil al Republicii Moldova; partea afectată va notifica cealaltă parte.',

    # Section 15
    'The website may contain links to third-party services (payment pages, external tools). We do not control their content or availability.': 'Site-ul poate conține link-uri către servicii terțe (pagini de plată, instrumente externe). Nu controlăm conținutul sau disponibilitatea acestora.',

    # Section 16
    'Data processing takes place according to the Privacy Policy and Cookie Policy published on the website.': 'Prelucrarea datelor are loc conform Politicii de Confidențialitate și Politicii de Cookie-uri publicate pe site.',
    'When using online payments (if available), certain data may be transmitted to the bank processor, strictly for transaction processing and fraud prevention.': 'La utilizarea plăților online (dacă sunt disponibile), anumite date pot fi transmise procesatorului bancar, strict pentru procesarea tranzacțiilor și prevenirea fraudei.',

    # Section 17
    'We may update the T&C at any time; the version in force is the one published on the website at the time of use.': 'Putem actualiza T&C în orice moment; versiunea în vigoare este cea publicată pe site la momentul utilizării.',
    'For substantial changes concerning ongoing contracts, we will inform by reasonable means (email/account display, if available).': 'Pentru modificări substanțiale privind contractele în curs, vom informa prin mijloace rezonabile (email/afișare în cont, dacă este disponibil).',

    # Section 18
    'This document is governed by the law of the Republic of Moldova.': 'Acest document este guvernat de legislația Republicii Moldova.',
    'Disputes are resolved amicably; otherwise, they are under the jurisdiction of the courts in Chișinău municipality. Consumers may use alternative mechanisms where available.': 'Litigiile se soluționează amiabil; în caz contrar, sunt de competența instanțelor din municipiul Chișinău. Consumatorii pot utiliza mecanisme alternative acolo unde sunt disponibile.',

    # Section 19
    'Automatic renewal of certain services (if subscriptions, monitoring, maintenance exist) is done only with prior consent and with the possibility of stopping before the renewal date.': 'Reînnoirea automată a anumitor servicii (dacă există abonamente, monitorizare, mentenanță) se face numai cu consimțământ prealabil și cu posibilitatea opririi înainte de data reînnoirii.',
    'Upon termination of a subscription, access to included services ceases at the end of the already paid period, unless otherwise provided in the offer.': 'La încetarea unui abonament, accesul la serviciile incluse încetează la sfârșitul perioadei deja plătite, dacă nu se prevede altfel în ofertă.',

    # Section 20
    'Products/services cannot be used for purposes prohibited by applicable sanctions regimes; we reserve the right to block delivery/activation in such situations.': 'Produsele/serviciile nu pot fi utilizate în scopuri interzise de regimurile de sancțiuni aplicabile; ne rezervăm dreptul de a bloca livrarea/activarea în astfel de situații.',

    # Section 21
    'In case of discrepancies between language versions, the Romanian version prevails, unless otherwise indicated.': 'În caz de neconcordanțe între versiunile lingvistice, prevalează versiunea în limba română, dacă nu se indică altfel.',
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

print(f'Romanian T&C translations updated: {updated_count}')
