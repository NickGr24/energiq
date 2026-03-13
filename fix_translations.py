#!/usr/bin/env python3
import re

# Fix Romanian PO file
with open('/var/www/energiq/locale/ro/LC_MESSAGES/django.po', 'r', encoding='utf-8') as f:
    content = f.read()

# Dictionary of fixes for Romanian
ro_fixes = {
    # Terms and Conditions
    ('msgid "Terms and Conditions"\nmsgstr ""', 'msgid "Terms and Conditions"\nmsgstr "Termeni și Condiții"'),
    # Technical/analytical data (without colon) - wrongly translated as Director Tehnic
    ('msgid "Technical/analytical data"\nmsgstr "Director Tehnic"', 'msgid "Technical/analytical data"\nmsgstr "Date tehnice/analitice"'),
    # Technical/analytical data: (with colon)
    ('msgid "Technical/analytical data:"\nmsgstr ""', 'msgid "Technical/analytical data:"\nmsgstr "Date tehnice/analitice:"'),
    ('msgid "Technical/analytical data:"\nmsgstr "Director Tehnic"', 'msgid "Technical/analytical data:"\nmsgstr "Date tehnice/analitice:"'),
    # Technical/analytical logs:
    ('msgid "Technical/analytical logs:"\nmsgstr ""', 'msgid "Technical/analytical logs:"\nmsgstr "Jurnale tehnice/analitice:"'),
    ('msgid "Technical/analytical logs:"\nmsgstr "Director Tehnic"', 'msgid "Technical/analytical logs:"\nmsgstr "Jurnale tehnice/analitice:"'),
}

for old, new in ro_fixes:
    if old in content:
        content = content.replace(old, new)
        print(f"RO: Fixed '{old[:50]}...'")

with open('/var/www/energiq/locale/ro/LC_MESSAGES/django.po', 'w', encoding='utf-8') as f:
    f.write(content)

print("Romanian PO file updated")

# Fix Romanian duplicate text
ro_duplicates = [
    ('La expirarea termenelor, datele sunt șterse sau anonimizate în siguranță.La expirarea termenelor, datele se șterg sau se anonimizează în mod sigur.',
     'La expirarea termenelor, datele sunt șterse sau anonimizate în siguranță.'),
]

for old, new in ro_duplicates:
    if old in content:
        content = content.replace(old, new)
        print(f"RO: Fixed duplicate text")

# Save Romanian file again
with open('/var/www/energiq/locale/ro/LC_MESSAGES/django.po', 'w', encoding='utf-8') as f:
    f.write(content)

# Now fix Russian PO file - remove duplicate translations
with open('/var/www/energiq/locale/ru/LC_MESSAGES/django.po', 'r', encoding='utf-8') as f:
    ru_content = f.read()

# Look for duplicated text patterns
duplicates = [
    ('Исполнение правовых обязательств (налогово-бухгалтерских, архивирование).Исполнение правовых обязательств (налогово-бухгалтерских, архивирование).',
     'Исполнение правовых обязательств (налогово-бухгалтерских, архивирование).'),
    ('Мы можем запросить дополнительную информацию для подтверждения вашей личности.Мы можем запросить дополнительную информацию для подтверждения вашей личности.',
     'Мы можем запросить дополнительную информацию для подтверждения вашей личности.'),
]

for old, new in duplicates:
    if old in ru_content:
        ru_content = ru_content.replace(old, new)
        print(f"RU: Fixed duplicate text")

with open('/var/www/energiq/locale/ru/LC_MESSAGES/django.po', 'w', encoding='utf-8') as f:
    f.write(ru_content)

print("Russian PO file updated")
