# EnergiQ Favicons

Созданы два варианта фавиконов на основе оригинального логотипа компании.

## 🔌 Вариант 1: IQ (используется по умолчанию) ⚡
Показывает "IQ" часть логотипа с молнией и зеленым хвостиком на зеленом фоне

**Особенности:**
- Молния сверху над буквой I
- Черная буква I
- Черная буква Q с зеленым градиентным хвостиком
- Зеленый фон (#82CB15)
- **Закругленные углы (20% от размера)** для современного вида

**Файлы:**
- `favicon-iq-16.png` - 672 bytes
- `favicon-iq-32.png` - 1.6KB
- `favicon-iq-48.png` - 2.5KB
- `favicon-iq-180.png` - 10.4KB (Apple Touch Icon)
- `favicon-iq-192.png` - 11KB (Android)
- `favicon-iq-512.png` - 31.5KB (высокое разрешение)
- `site-iq.webmanifest` - Web App Manifest

## ⚡ Вариант 2: E
Показывает только букву "E" из "ENERG" части логотипа на зеленом фоне

**Особенности:**
- Белая буква E
- Зеленый фон (#82CB15)
- Минималистичный дизайн
- **Закругленные углы (20% от размера)** для современного вида

**Файлы:**
- `favicon-e-16.png` - 334 bytes
- `favicon-e-32.png` - 550 bytes
- `favicon-e-48.png` - 712 bytes
- `favicon-e-180.png` - 1.6KB (Apple Touch Icon)
- `favicon-e-192.png` - 1.8KB (Android)
- `favicon-e-512.png` - 4.3KB (высокое разрешение)
- `site-e.webmanifest` - Web App Manifest

## 🔄 Как переключить на вариант E:

В файле `core/templates/base.html` замените:

```html
<!-- Favicons - IQ variant (default) -->
<link rel="icon" type="image/png" sizes="32x32" href="{% static 'favicon/favicon-iq-32.png' %}">
<link rel="icon" type="image/png" sizes="16x16" href="{% static 'favicon/favicon-iq-16.png' %}">
<link rel="apple-touch-icon" sizes="180x180" href="{% static 'favicon/favicon-iq-180.png' %}">
<link rel="manifest" href="{% static 'favicon/site-iq.webmanifest' %}">
```

На:

```html
<!-- Favicons - E variant -->
<link rel="icon" type="image/png" sizes="32x32" href="{% static 'favicon/favicon-e-32.png' %}">
<link rel="icon" type="image/png" sizes="16x16" href="{% static 'favicon/favicon-e-16.png' %}">
<link rel="apple-touch-icon" sizes="180x180" href="{% static 'favicon/favicon-e-180.png' %}">
<link rel="manifest" href="{% static 'favicon/site-e.webmanifest' %}">
```

## 🎨 Цвета бренда:
- Основной зеленый: `#82CB15`
- Темный фон: `#171717`

## 📊 Сравнение размеров (с закругленными углами):

| Размер | IQ | E | Разница |
|--------|-----|---|---------|
| 16x16  | 672 bytes | 334 bytes | E на 50% меньше |
| 32x32  | 1.6KB | 550 bytes | E на 66% меньше |
| 192x192 | 11KB | 1.8KB | E на 84% меньше |
| 512x512 | 31.5KB | 4.3KB | E на 86% меньше |

**Рекомендация:** IQ вариант более узнаваем благодаря молнии и уникальной форме Q, но E вариант значительно меньше по размеру. Закругленные углы добавляют современный и дружелюбный вид обоим вариантам.
