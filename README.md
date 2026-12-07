# Цифровий маршрут правового пошуку та верифікації (ІПП № 20, НАВС)

Автономний інтерактивний навігатор (v1.2) із модулем перевірки індексу ЄДРСР та бекенд-скриптами щоденного оновлення відкритих даних Державної судової адміністрації України.

## 1. Швидка публікація на GitHub Pages (без сервера)
1. Створіть публічний репозиторій на GitHub і завантажте вміст цього архіву (зберігаючи структуру папок `data/`, `backend/`, `.github/`).
2. Відкрийте **Settings → Pages** → оберіть гілку `main` та папку `/ (root)` → натисніть **Save**.
3. Навігатор відкриється за адресою `https://<ваш-логін>.github.io/<назва-репозиторію>/`.

## 2. Налаштування щоденного автооновлення індексу через GitHub Actions
1. Відкрийте сторінку відкритих даних ДСАУ: https://court.gov.ua/opendata/ та скопіюйте пряме посилання на поточний архів `edrsr_data_2026.zip`.
2. У репозиторії GitHub перейдіть у **Settings → Secrets and variables → Actions → Variables** і додайте змінну `EDRSR_ZIP_URL` із цим посиланням.
3. Workflow `.github/workflows/daily_edrsr_update.yml` щодня о 06:00 за Києвом оновлюватиме файл `data/edrsr_sc_index.json`, який навігатор підхоплює автоматично.

## 3. Локальний запуск повноцінного FastAPI-бекенда (для всього річного архіву ЄДРСР)
```bash
pip install -r backend/requirements.txt
EDRSR_ZIP_URL="<посилання-на-edrsr_data_2026.zip>" python backend/update_edrsr_index.py
uvicorn backend.api_server:app --reload --port 8000
```
Перевірка роботи API: `http://localhost:8000/api/check?query=903/602/24`
