# OSINT Catalog Project — Тести та покриття

Умови
- Python 3.10+ (в цьому проєкті використовується venv у `.venv`)
- Віртуальне оточення активоване або використовуйте шлях до `.venv` пояснений нижче

Коротко про команди

1) Встановлення залежностей (якщо ще не встановлені):

```powershell
# Використайте ваш venv-пайтон (шлях в проекті):
python -m pip install -r requirements.txt
```

2) Запуск усіх тестів (users та targets):

```powershell
# Запуск pytest для обох директорій
pytest users/ targets/ -v
```

3) Запуск тестів з виміром покриття та генерацією HTML-звіту:

```powershell
# Встановити coverage (один раз)
python -m pip install coverage

# Запустити тести під coverage та зберегти дані
coverage run -m pytest users/ targets/ -q


# Вивести текстовий звіт у консоль
coverage report -m

# Згенерувати HTML-звіт (папка coverage_html)
coverage html -d coverage_html
```

4) Відкрити HTML-звіт (локально):

- Відкрийте `coverage_html/index.html` у браузері

Примітки
- Якщо ви використовуєте інший шлях до Python/venv — замініть шлях на ваш.
- Якщо потрібні тільки тести з однієї папки, замініть `users/ targets/` на потрібний шлях (наприклад, `pytest users/ -v`).
- Залишено два непрацюючі тести як приклади некоректної роботи програми.
