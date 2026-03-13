#!/usr/bin/env python3
"""
Script to fill in missing translations in Django .po files.
"""

import re

# Romanian translations dictionary
RO_TRANSLATIONS = {
    # Blog/model related
    "Falls back to featured image if empty. Recommended: 1200x630 pixels": "Folosește imaginea principală dacă este gol. Recomandat: 1200x630 pixeli",
    'E.g., "index, follow" or "noindex, nofollow"': 'Ex.: "index, follow" sau "noindex, nofollow"',
    "Share this article": "Distribuie acest articol",
    "Copy link": "Copiază link",
    "Back to all articles": "Înapoi la toate articolele",
    "Categories": "Categorii",
    "No categories available": "Nu există categorii disponibile",
    "Related articles": "Articole similare",
    "Need help?": "Ai nevoie de ajutor?",
    "Our specialists are ready to help you": "Specialiștii noștri sunt gata să te ajute",
    "Blog & Resources": "Blog & Resurse",
    "Technical articles, practical guides and news from the energy industry": "Articole tehnice, ghiduri practice și noutăți din industria energetică",
    "Read": "Citește",
    "No articles found": "Nu au fost găsite articole",
    "There are no articles in the category": "Nu există articole în categoria",
    "at the moment": "momentan",
    "The blog is being populated with new content.": "Blogul este în curs de completare cu conținut nou.",
    "View all articles": "Vezi toate articolele",
    "Have questions?": "Ai întrebări?",

    # Service pages - Audituri energetice
    "Professional analysis": "Analiză profesională",
    "Audits completed": "Audituri finalizate",
    "Certified": "Certificat",
    "How old is your building?": "Cât de veche este clădirea ta?",
    "Under 10 years": "Sub 10 ani",
    "Over 25 years": "Peste 25 de ani",
    "What type of insulation does the building have?": "Ce tip de izolație are clădirea?",
    "Modern insulation (after 2010)": "Izolație modernă (după 2010)",
    "Partial insulation": "Izolație parțială",
    "No insulation/don\\'t know": "Fără izolație/nu știu",
    "How old is the HVAC equipment?": "Cât de vechi este echipamentul HVAC?",
    "Under 5 years": "Sub 5 ani",
    "Over 15 years": "Peste 15 ani",
    "Do you have a consumption monitoring system?": "Ai un sistem de monitorizare a consumului?",
    "Yes, with real-time analysis": "Da, cu analiză în timp real",
    "Only classic meters": "Doar contoare clasice",
    "I don\\'t monitor": "Nu monitorizez",
    "Medium": "Mediu",
    "Urgent": "Urgent",
    "Quick test: How efficient is your building?": "Test rapid: Cât de eficientă este clădirea ta?",
    "Answer 4 questions and find out the savings potential": "Răspunde la 4 întrebări și află potențialul de economisire",
    "Progress": "Progres",
    "Back": "Înapoi",
    "Next": "Următor",
    "See result": "Vezi rezultatul",
    "Efficiency level": "Nivel de eficiență",
    "Improvement potential": "Potențial de îmbunătățire",
    "Estimated savings/year": "Economii estimate/an",
    "Retake test": "Refă testul",
    "Loss identification": "Identificarea pierderilor",
    "Concrete recommendations": "Recomandări concrete",
    "What the energy audit detects": "Ce detectează auditul energetic",
    "Common problems": "Probleme frecvente",
    "Deficient or degraded thermal insulation": "Izolație termică deficitară sau degradată",
    "Outdated or inefficient HVAC equipment": "Echipament HVAC depășit sau ineficient",
    "Losses in the electrical installation": "Pierderi în instalația electrică",
    "Lack of automation and control": "Lipsa automatizării și controlului",
    "Thermal rehabilitation with high-performance materials": "Reabilitare termică cu materiale de înaltă performanță",
    "Upgrade to A+++ efficiency HVAC systems": "Upgrade la sisteme HVAC cu eficiență A+++",
    "Complete transition to smart LED lighting": "Tranziție completă la iluminat LED inteligent",
    "BMS implementation for centralized control": "Implementare BMS pentru control centralizat",
    "First step to efficiency: the free audit": "Primul pas spre eficiență: auditul gratuit",
    "Fill out the form": "Completează formularul",

    # Automatizare
    "Smart Building": "Clădire Inteligentă",
    "Centralized control for all systems": "Control centralizat pentru toate sistemele",
    "Systems we automate": "Sisteme pe care le automatizăm",
    "We integrate and control all aspects of your building": "Integrăm și controlăm toate aspectele clădirii tale",
    "Intelligent HVAC": "HVAC Inteligent",
    "Smart Lighting": "Iluminat Inteligent",
    "Security": "Securitate",
    "Access control, CCTV and alarms integrated in a single platform": "Control acces, CCTV și alarme integrate într-o singură platformă",
    "Real-time consumption monitoring with automatic optimization": "Monitorizare consum în timp real cu optimizare automată",
    "Audio/Video": "Audio/Video",
    "Integrated conference systems and digital signage": "Sisteme de conferință integrate și digital signage",
    "Blinds & Shading": "Jaluzele și Umbrarire",
    "Automatic solar control for thermal and light comfort": "Control solar automat pentru confort termic și luminos",
    "Building Management System (BMS)": "Sistem de Management al Clădirii (BMS)",
    "Unified dashboard": "Panou de control unificat",
    "All data and controls in a single intuitive interface": "Toate datele și comenzile într-o singură interfață intuitivă",
    "Real-time alerts": "Alerte în timp real",
    "Instant notifications for anomalies or critical events": "Notificări instantanee pentru anomalii sau evenimente critice",
    "Consumption and performance analyses generated periodically": "Analize de consum și performanță generate periodic",
    "Mobile access": "Acces mobil",
    "Control and monitoring from phone or tablet": "Control și monitorizare de pe telefon sau tabletă",
    "BMS Dashboard": "Panou BMS",
    "Centralized control": "Control centralizat",
    "Employee productivity": "Productivitatea angajaților",
    "System uptime": "Timp de funcționare sistem",
    "Ready for the building of the future?": "Pregătit pentru clădirea viitorului?",

    # Energie regenerabila
    "Start your journey": "Începe călătoria",
    "Solar": "Solar",
    "Wind": "Eolian",
    "Storage": "Stocare",
    "Calculate your energy freedom": "Calculează-ți libertatea energetică",
    "Solar Savings Calculator": "Calculator Economii Solare",
    "Find out how much you can save with renewable energy": "Află cât poți economisi cu energie regenerabilă",
    "Current monthly bill": "Factura lunară curentă",
    "System size": "Dimensiune sistem",
    "Investment recovery": "Recuperare investiție",
    "Complete solutions for clean energy": "Soluții complete pentru energie curată",
    "Wind system integration for hybrid and standalone solutions": "Integrare sisteme eoliene pentru soluții hibride și independente",
    "Energy storage systems (batteries, smart inverters, management)": "Sisteme de stocare energie (baterii, invertoare inteligente, management)",
    "Hybrid solutions combining solar, wind and grid backup": "Soluții hibride care combină solar, eolian și backup din rețea",
    "Performance monitoring and real-time dashboards": "Monitorizare performanță și panouri în timp real",
    "Maintenance and warranty support for long-term stability": "Suport de mentenanță și garanție pentru stabilitate pe termen lung",
    "Energy freedom for the next 25 years": "Libertate energetică pentru următorii 25 de ani",

    # Instalare mentenanta
    "Your safety starts with our precision": "Siguranța ta începe cu precizia noastră",
    "Our Work Process": "Procesul Nostru de Lucru",
    "Follow each step of the implementation": "Urmărește fiecare pas al implementării",
    "We collect data about existing systems and your objectives": "Colectăm date despre sistemele existente și obiectivele tale",
    "Design & Engineering": "Proiectare & Inginerie",
    "We create detailed plans and technical specifications": "Creăm planuri detaliate și specificații tehnice",
    "Professional implementation with certified equipment": "Implementare profesională cu echipamente certificate",
    "We verify performance and calibrate the system": "Verificăm performanța și calibrăm sistemul",
    "Training": "Instruire",
    "We train your team for optimal operation": "Instruim echipa ta pentru operare optimă",
    "Continuous monitoring and long-term support": "Monitorizare continuă și suport pe termen lung",
    "Why trust us with your installation?": "De ce să ne încredințezi instalația ta?",
    "All our technicians are ANRE authorized and internationally certified": "Toți tehnicienii noștri sunt autorizați ANRE și certificați internațional",
    "Intervention within maximum 2 hours for emergencies in urban areas": "Intervenție în maximum 2 ore pentru urgențe în zone urbane",
    "Over 15 years of experience in residential and industrial projects": "Peste 15 ani de experiență în proiecte rezidențiale și industriale",
    "Always-on support": "Suport permanent",
    "Dedicated phone line for emergencies": "Linie telefonică dedicată pentru urgențe",
    "Modern equipment for rapid diagnostics": "Echipament modern pentru diagnostic rapid",
    "Spare parts available immediately": "Piese de schimb disponibile imediat",
    "Emergency services": "Servicii de urgență",
    "Schedule a free inspection": "Programează o inspecție gratuită",
    "I want a free inspection": "Vreau o inspecție gratuită",

    # Studii fezabilitate
    "Strategic analysis": "Analiză strategică",
    "What type of energy project are you planning?": "Ce tip de proiect energetic planifici?",
    "Photovoltaic system": "Sistem fotovoltaic",
    "What is the estimated budget for the project?": "Care este bugetul estimat pentru proiect?",
    "Under 50,000 EUR": "Sub 50.000 EUR",
    "50,000 - 200,000 EUR": "50.000 - 200.000 EUR",
    "200,000 - 500,000 EUR": "200.000 - 500.000 EUR",
    "Over 500,000 EUR": "Peste 500.000 EUR",
    "What is the desired implementation timeline?": "Care este termenul dorit de implementare?",
    "What level of technical documentation do you have available?": "Ce nivel de documentație tehnică ai disponibil?",
    "Partial documentation": "Documentație parțială",
    "Basic information only": "Doar informații de bază",
    "High viability": "Viabilitate ridicată",
    "Medium viability": "Viabilitate medie",
    "Request complete study": "Solicită studiu complet",
    "Answer a few questions for a quick estimate": "Răspunde la câteva întrebări pentru o estimare rapidă",
    "of": "din",
    "Included in study": "Inclus în studiu",
    "Risk assessment": "Evaluarea riscurilor",
    "Redo evaluation": "Refă evaluarea",
    "What a complete feasibility study includes": "Ce include un studiu complet de fezabilitate",
    "Financial analysis": "Analiză financiară",
    "Legal compliance": "Conformitate legală",
    "Final recommendations": "Recomandări finale",
    "Clear GO/NO-GO conclusion with justification and recommended next steps": "Concluzie clară GO/NO-GO cu justificare și pași următori recomandați",
    "The development process": "Procesul de elaborare",
    "Data collection": "Colectarea datelor",
    "We gather all relevant information about the project and context": "Adunăm toate informațiile relevante despre proiect și context",
    "We evaluate each technical, financial and operational aspect": "Evaluăm fiecare aspect tehnic, financiar și operațional",
    "Modeling": "Modelare",
    "We create scenarios and simulations for various configurations": "Creăm scenarii și simulări pentru diverse configurații",
    "Report": "Raport",
    "We deliver complete documentation with clear recommendations": "Livrăm documentație completă cu recomandări clare",
    "Safe investments start with solid data": "Investițiile sigure încep cu date solide",
}

# Russian translations dictionary
RU_TRANSLATIONS = {
    # Blog/model related
    "Falls back to featured image if empty. Recommended: 1200x630 pixels": "Используется главное изображение, если пусто. Рекомендуется: 1200x630 пикселей",
    'E.g., "index, follow" or "noindex, nofollow"': 'Напр.: "index, follow" или "noindex, nofollow"',
    "Share this article": "Поделиться статьёй",
    "Copy link": "Копировать ссылку",
    "Back to all articles": "Назад ко всем статьям",
    "Categories": "Категории",
    "No categories available": "Нет доступных категорий",
    "Related articles": "Похожие статьи",
    "Need help?": "Нужна помощь?",
    "Our specialists are ready to help you": "Наши специалисты готовы вам помочь",
    "Blog & Resources": "Блог и Ресурсы",
    "Technical articles, practical guides and news from the energy industry": "Технические статьи, практические руководства и новости энергетической отрасли",
    "Read": "Читать",
    "No articles found": "Статьи не найдены",
    "There are no articles in the category": "Нет статей в категории",
    "at the moment": "на данный момент",
    "The blog is being populated with new content.": "Блог наполняется новым контентом.",
    "View all articles": "Смотреть все статьи",
    "Have questions?": "Есть вопросы?",

    # Service pages - Audituri energetice
    "Professional analysis": "Профессиональный анализ",
    "Audits completed": "Завершённых аудитов",
    "Certified": "Сертифицировано",
    "How old is your building?": "Сколько лет вашему зданию?",
    "Under 10 years": "Менее 10 лет",
    "Over 25 years": "Более 25 лет",
    "What type of insulation does the building have?": "Какой тип изоляции у здания?",
    "Modern insulation (after 2010)": "Современная изоляция (после 2010)",
    "Partial insulation": "Частичная изоляция",
    "No insulation/don\\'t know": "Без изоляции/не знаю",
    "How old is the HVAC equipment?": "Сколько лет оборудованию HVAC?",
    "Under 5 years": "Менее 5 лет",
    "Over 15 years": "Более 15 лет",
    "Do you have a consumption monitoring system?": "Есть ли у вас система мониторинга потребления?",
    "Yes, with real-time analysis": "Да, с анализом в реальном времени",
    "Only classic meters": "Только классические счётчики",
    "I don\\'t monitor": "Не мониторю",
    "Medium": "Средне",
    "Urgent": "Срочно",
    "Quick test: How efficient is your building?": "Быстрый тест: Насколько эффективно ваше здание?",
    "Answer 4 questions and find out the savings potential": "Ответьте на 4 вопроса и узнайте потенциал экономии",
    "Progress": "Прогресс",
    "Back": "Назад",
    "Next": "Далее",
    "See result": "Посмотреть результат",
    "Efficiency level": "Уровень эффективности",
    "Improvement potential": "Потенциал улучшения",
    "Estimated savings/year": "Ожидаемая экономия/год",
    "Retake test": "Пройти тест заново",
    "Loss identification": "Выявление потерь",
    "Concrete recommendations": "Конкретные рекомендации",
    "What the energy audit detects": "Что выявляет энергоаудит",
    "Common problems": "Частые проблемы",
    "Deficient or degraded thermal insulation": "Дефектная или изношенная теплоизоляция",
    "Outdated or inefficient HVAC equipment": "Устаревшее или неэффективное оборудование HVAC",
    "Losses in the electrical installation": "Потери в электроустановке",
    "Lack of automation and control": "Отсутствие автоматизации и контроля",
    "Thermal rehabilitation with high-performance materials": "Тепловая реабилитация с высокоэффективными материалами",
    "Upgrade to A+++ efficiency HVAC systems": "Обновление до систем HVAC с эффективностью A+++",
    "Complete transition to smart LED lighting": "Полный переход на интеллектуальное LED-освещение",
    "BMS implementation for centralized control": "Внедрение BMS для централизованного управления",
    "First step to efficiency: the free audit": "Первый шаг к эффективности: бесплатный аудит",
    "Fill out the form": "Заполните форму",

    # Automatizare
    "Smart Building": "Умное здание",
    "Centralized control for all systems": "Централизованное управление всеми системами",
    "Systems we automate": "Системы, которые мы автоматизируем",
    "We integrate and control all aspects of your building": "Интегрируем и контролируем все аспекты вашего здания",
    "Intelligent HVAC": "Интеллектуальный HVAC",
    "Smart Lighting": "Умное освещение",
    "Security": "Безопасность",
    "Access control, CCTV and alarms integrated in a single platform": "Контроль доступа, видеонаблюдение и сигнализация в единой платформе",
    "Real-time consumption monitoring with automatic optimization": "Мониторинг потребления в реальном времени с автоматической оптимизацией",
    "Audio/Video": "Аудио/Видео",
    "Integrated conference systems and digital signage": "Интегрированные конференц-системы и цифровые табло",
    "Blinds & Shading": "Жалюзи и затенение",
    "Automatic solar control for thermal and light comfort": "Автоматическое управление солнцем для теплового и светового комфорта",
    "Building Management System (BMS)": "Система управления зданием (BMS)",
    "Unified dashboard": "Единая панель управления",
    "All data and controls in a single intuitive interface": "Все данные и элементы управления в едином интуитивном интерфейсе",
    "Real-time alerts": "Оповещения в реальном времени",
    "Instant notifications for anomalies or critical events": "Мгновенные уведомления об аномалиях или критических событиях",
    "Consumption and performance analyses generated periodically": "Периодически генерируемые анализы потребления и производительности",
    "Mobile access": "Мобильный доступ",
    "Control and monitoring from phone or tablet": "Управление и мониторинг с телефона или планшета",
    "BMS Dashboard": "Панель BMS",
    "Centralized control": "Централизованный контроль",
    "Employee productivity": "Продуктивность сотрудников",
    "System uptime": "Время работы системы",
    "Ready for the building of the future?": "Готовы к зданию будущего?",

    # Energie regenerabila
    "Start your journey": "Начните свой путь",
    "Solar": "Солнечная",
    "Wind": "Ветровая",
    "Storage": "Хранение",
    "Calculate your energy freedom": "Рассчитайте свою энергетическую свободу",
    "Solar Savings Calculator": "Калькулятор солнечной экономии",
    "Find out how much you can save with renewable energy": "Узнайте, сколько вы можете сэкономить с возобновляемой энергией",
    "Current monthly bill": "Текущий ежемесячный счёт",
    "System size": "Размер системы",
    "Investment recovery": "Возврат инвестиций",
    "Complete solutions for clean energy": "Комплексные решения для чистой энергии",
    "Wind system integration for hybrid and standalone solutions": "Интеграция ветровых систем для гибридных и автономных решений",
    "Energy storage systems (batteries, smart inverters, management)": "Системы накопления энергии (батареи, умные инверторы, управление)",
    "Hybrid solutions combining solar, wind and grid backup": "Гибридные решения, сочетающие солнечную, ветровую энергию и резерв от сети",
    "Performance monitoring and real-time dashboards": "Мониторинг производительности и панели в реальном времени",
    "Maintenance and warranty support for long-term stability": "Поддержка обслуживания и гарантии для долгосрочной стабильности",
    "Energy freedom for the next 25 years": "Энергетическая свобода на следующие 25 лет",

    # Instalare mentenanta
    "Your safety starts with our precision": "Ваша безопасность начинается с нашей точности",
    "Our Work Process": "Наш рабочий процесс",
    "Follow each step of the implementation": "Следите за каждым шагом реализации",
    "We collect data about existing systems and your objectives": "Собираем данные о существующих системах и ваших целях",
    "Design & Engineering": "Проектирование и инженерия",
    "We create detailed plans and technical specifications": "Создаём детальные планы и технические спецификации",
    "Professional implementation with certified equipment": "Профессиональная реализация с сертифицированным оборудованием",
    "We verify performance and calibrate the system": "Проверяем производительность и калибруем систему",
    "Training": "Обучение",
    "We train your team for optimal operation": "Обучаем вашу команду для оптимальной работы",
    "Continuous monitoring and long-term support": "Непрерывный мониторинг и долгосрочная поддержка",
    "Why trust us with your installation?": "Почему доверить нам вашу установку?",
    "All our technicians are ANRE authorized and internationally certified": "Все наши техники авторизованы ANRE и имеют международные сертификаты",
    "Intervention within maximum 2 hours for emergencies in urban areas": "Вмешательство максимум в течение 2 часов при аварийных ситуациях в городских районах",
    "Over 15 years of experience in residential and industrial projects": "Более 15 лет опыта в жилых и промышленных проектах",
    "Always-on support": "Постоянная поддержка",
    "Dedicated phone line for emergencies": "Выделенная телефонная линия для экстренных случаев",
    "Modern equipment for rapid diagnostics": "Современное оборудование для быстрой диагностики",
    "Spare parts available immediately": "Запасные части доступны сразу",
    "Emergency services": "Аварийные службы",
    "Schedule a free inspection": "Запланируйте бесплатную проверку",
    "I want a free inspection": "Хочу бесплатную проверку",

    # Studii fezabilitate
    "Strategic analysis": "Стратегический анализ",
    "What type of energy project are you planning?": "Какой тип энергетического проекта вы планируете?",
    "Photovoltaic system": "Фотоэлектрическая система",
    "What is the estimated budget for the project?": "Какой предполагаемый бюджет проекта?",
    "Under 50,000 EUR": "До 50 000 EUR",
    "50,000 - 200,000 EUR": "50 000 - 200 000 EUR",
    "200,000 - 500,000 EUR": "200 000 - 500 000 EUR",
    "Over 500,000 EUR": "Свыше 500 000 EUR",
    "What is the desired implementation timeline?": "Какие желаемые сроки реализации?",
    "What level of technical documentation do you have available?": "Какой уровень технической документации у вас есть?",
    "Partial documentation": "Частичная документация",
    "Basic information only": "Только базовая информация",
    "High viability": "Высокая жизнеспособность",
    "Medium viability": "Средняя жизнеспособность",
    "Request complete study": "Запросить полное исследование",
    "Answer a few questions for a quick estimate": "Ответьте на несколько вопросов для быстрой оценки",
    "of": "из",
    "Included in study": "Включено в исследование",
    "Risk assessment": "Оценка рисков",
    "Redo evaluation": "Повторить оценку",
    "What a complete feasibility study includes": "Что включает полное технико-экономическое обоснование",
    "Financial analysis": "Финансовый анализ",
    "Legal compliance": "Юридическое соответствие",
    "Final recommendations": "Итоговые рекомендации",
    "Clear GO/NO-GO conclusion with justification and recommended next steps": "Чёткое заключение GO/NO-GO с обоснованием и рекомендуемыми следующими шагами",
    "The development process": "Процесс разработки",
    "Data collection": "Сбор данных",
    "We gather all relevant information about the project and context": "Собираем всю релевантную информацию о проекте и контексте",
    "We evaluate each technical, financial and operational aspect": "Оцениваем каждый технический, финансовый и операционный аспект",
    "Modeling": "Моделирование",
    "We create scenarios and simulations for various configurations": "Создаём сценарии и симуляции для различных конфигураций",
    "Report": "Отчёт",
    "We deliver complete documentation with clear recommendations": "Предоставляем полную документацию с чёткими рекомендациями",
    "Safe investments start with solid data": "Безопасные инвестиции начинаются с надёжных данных",
}


def fill_translations(input_file, output_file, translations, is_english=False):
    """Fill in missing translations in a .po file."""
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()

    # Pattern to match msgid and msgstr pairs (including multiline)
    pattern = r'(msgid\s+"([^"]*(?:\n"[^"]*)*)")\s*(msgstr\s+"")'

    def replace_translation(match):
        full_msgid = match.group(1)
        msgid_content = match.group(2)

        # Clean up msgid content (remove newlines and combine strings)
        clean_msgid = msgid_content.replace('"\n"', '').strip()

        if is_english:
            # For English, msgstr = msgid
            translation = clean_msgid
        else:
            # Look up translation
            translation = translations.get(clean_msgid, '')

        if translation:
            # Handle multiline translations
            if len(translation) > 70:
                # Split into multiple lines
                words = translation.split(' ')
                lines = []
                current_line = ""
                for word in words:
                    if len(current_line) + len(word) + 1 > 70:
                        lines.append(current_line)
                        current_line = word
                    else:
                        current_line = current_line + " " + word if current_line else word
                if current_line:
                    lines.append(current_line)
                translation = '"\n"'.join(lines)
                return f'{full_msgid}\nmsgstr ""\n"{translation}"'
            else:
                return f'{full_msgid}\nmsgstr "{translation}"'
        else:
            return match.group(0)  # Return unchanged if no translation found

    new_content = re.sub(pattern, replace_translation, content)

    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(new_content)


if __name__ == '__main__':
    base_path = '/home/nikita/Desktop/energiq/locale'

    # Process English file
    en_file = f'{base_path}/en/LC_MESSAGES/django.po'
    fill_translations(en_file, en_file, {}, is_english=True)
    print(f"Processed English file: {en_file}")

    # Process Romanian file
    ro_file = f'{base_path}/ro/LC_MESSAGES/django.po'
    fill_translations(ro_file, ro_file, RO_TRANSLATIONS)
    print(f"Processed Romanian file: {ro_file}")

    # Process Russian file
    ru_file = f'{base_path}/ru/LC_MESSAGES/django.po'
    fill_translations(ru_file, ru_file, RU_TRANSLATIONS)
    print(f"Processed Russian file: {ru_file}")

    print("Done!")
