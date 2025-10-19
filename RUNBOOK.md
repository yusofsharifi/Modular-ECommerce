# راهنمای اجرا و نصب پروژه فروشگاه مدولار

---

## ۱. پیش‌نیازهای سرور

- **سیستم‌عامل:** Ubuntu 22.04 (پیشنهادی)
- **نصب Docker و Docker Compose:**
  ```sh
  sudo apt update
  sudo apt install -y docker.io docker-compose
  sudo systemctl enable --now docker
  ```
- **نصب Python 3.11+** (در صورت نیاز اجرای بدون Docker):
  ```sh
  sudo apt install -y python3 python3-pip
  ```

- **درگاه‌های مورد نیاز:**
  - PostgreSQL
  - Redis
  - (اختیاری) MinIO/S3 برای بکاپ و آپلود

---

## ۲. ساخت و راه‌اندازی با Docker Compose

1. **کلون کردن پروژه:**
   ```sh
   git clone https://github.com/yusofsharifiit-sv/modular-ecommerce.git
   cd modular-ecommerce
   ```

2. **تنظیم فایل env:**
   - یک کپی از `.env.example` بسازید و مقادیر لازم را تنظیم کنید:
     ```sh
     cp backend/.env.example backend/.env
     # مقادیر را با ویرایشگر متن ویرایش کنید
     ```

3. **ساخت و اجرا:**
   ```sh
   docker compose up -d --build
   ```

4. **بررسی سرویس‌ها:**
   ```sh
   docker compose ps
   # بررسی لاگ‌ها
   docker compose logs -f backend
   ```

---

## ۳. اجرای دستی (بدون Docker)

### نصب پیش‌نیازها:
```sh
cd backend
pip install -r requirements.txt
```

### مقداردهی env:
- فایل `.env` را طبق توضیحات بالا بسازید و مقادیر را تنظیم کنید.

### اجرای سرویس‌ها:
```sh
# اجرای backend
uvicorn app.main:app --host 0.0.0.0 --port 8000

# اجرای celery worker
celery -A app.tasks.tasks worker --loglevel=info

# اجرای celery beat (برای jobهای زمان‌بندی‌شده)
celery -A app.tasks.tasks beat --loglevel=info
```

---

## ۴. پیش‌نیازهای فرانت‌اند

### نصب Node.js (در صورت اجرای بدون Docker)
```sh
sudo apt install -y nodejs npm
cd frontend
npm install
npm run build
npm run preview
```

---

## ۵. راه‌اندازی Nginx و SSL

- فایل نمونه کانفیگ nginx را در `docker/nginx.conf` قرار دهید.
- برای فعال‌سازی SSL با certbot:
  ```sh
  sudo apt install -y certbot python3-certbot-nginx
  sudo certbot --nginx -d yourdomain.com
  ```

---

## ۶. اجرای تست‌ها و بررسی سلامت

```sh
make test
curl http://localhost:8000/health
```

---

## ۷. دستورات ضروری (با Makefile)

| دستور        | توضیح                 |
|--------------|-----------------------|
| make test    | اجرای تست‌ها          |
| make lint    | بررسی کد و فرمت       |
| make deploy  | اجرای سرویس‌ها (Docker)|
| make backup  | گرفتن بکاپ دیتابیس    |

---

## ۸. نکات امنیتی و مراقبت

- دسترسی root را محدود کنید.
- پورت‌های سرویس‌ها را فقط برای frontend و nginx باز بگذارید.
- رمز عبور و کلیدهای حساس را در محیط امن نگه دارید.

---

## ۹. ریکاوری و بکاپ

- بکاپ خودکار روزانه فعال است. فایل‌های بکاپ در `/backups` و یا S3 ذخیره می‌شوند.
- برای ریکاوری:
  ```sh
  curl -X POST http://localhost:8000/admin/backup/restore/{backup_id}
  ```

---

## ۱۰. لاگ و مانیتورینگ

- لاگ‌ها در `./logs/app.log` ذخیره می‌شوند.
- مانیتورینگ خطاها با Sentry و سلامت سرویس‌ها با `/health` و Docker healthcheck انجام می‌شود.

---

## ۱۱. اجرای مجدد یا بروزرسانی

- برای بروزرسانی نسخه برنامه:
  ```sh
  git pull
  docker compose build
  docker compose up -d
  ```

---

## ۱۲. دسترسی به پنل مدیریت

- آدرس: `https://yourdomain.com/admin`
- ورود با نام کاربری و رمز ادمین (در زمان ساخت در دیتابیس ثبت شود)

---

**لذت ببرید! اگر به مشکل خوردید، لاگ‌ها و health endpoint را بررسی کنید و یا پیام دهید.**