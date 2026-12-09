# 🛡️ CAPTCHA Generation | تولید کپچا

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Project](https://img.shields.io/badge/Project-CAPTCHA%20Generator-success)
![Languages](https://img.shields.io/badge/Language-English%20%7C%20Persian-orange)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

**A Python project for generating random image and audio CAPTCHAs.**

پروژه‌ای با پایتون برای تولید کپچاهای تصادفی تصویری و صوتی.

---

## 📌 About the Project | درباره پروژه

**English**

CAPTCHA Generation is a Python project that creates image and audio CAPTCHAs using a single randomly generated verification code.

The image displays the generated code, while the audio version reads the exact same characters individually in English.

**فارسی**

این پروژه با زبان پایتون برای تولید کپچاهای تصویری و صوتی طراحی شده است.

در این برنامه فقط یک کد تصادفی تولید می‌شود؛ همان کد در تصویر نمایش داده شده و در فایل صوتی نیز کاراکتر به کاراکتر به زبان انگلیسی خوانده می‌شود.

## ✨ Features | امکانات

- 🖼️ Random image CAPTCHA generation
- 🔊 Audio CAPTCHA with individual character pronunciation
- 🔄 One shared code for both image and audio
- 🔢 Random English letters and digits
- 🚫 Excluding similar-looking characters
- 💾 Separate folders for generated files
- 🎧 MP3 audio output

**امکانات به زبان فارسی:**

- تولید کپچای تصویری تصادفی
- تولید کپچای صوتی با خواندن تک‌تک کاراکترها
- استفاده از یک کد مشترک برای تصویر و صوت
- تولید حروف و اعداد انگلیسی تصادفی
- حذف کاراکترهای مشابه
- ذخیره خروجی‌ها در پوشه‌های جداگانه
- تولید فایل صوتی با فرمت MP3

## 🛠️ Technologies | تکنولوژی‌ها

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Random | Random code generation |
| CAPTCHA | Image CAPTCHA generation |
| gTTS | Text-to-speech conversion |
| Pathlib | File and folder management |

## 📦 Installation | نصب و راه‌اندازی

**1. Clone the repository**

```bash
git clone https://github.com/abolfazlyousefi5/CAPTCHA-Generation.git
```

**2. Navigate to the project directory**

```bash
cd CAPTCHA-Generation
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

## ▶️ Usage | نحوه اجرا

Run the following command:

```bash
python main.py
```

After execution, the program automatically generates an image CAPTCHA and its matching audio version.

پس از اجرای برنامه، یک کپچای تصویری و نسخه صوتی دقیقاً مطابق با همان کد تولید می‌شود.

## 🖼️ Generated Files | فایل‌های تولیدشده

| File | Description |
|---|---|
| `CAPTCHA_1.png` | Image CAPTCHA |
| `CAPTCHA_2.mp3` | Audio CAPTCHA |

## 📂 Project Structure | ساختار پروژه

```text
CAPTCHA-Generation/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── image_captcha/
│   └── CAPTCHA_1.png
│
└── audio_captcha/
    └── CAPTCHA_2.mp3
```

The output folders and files are generated automatically when the program runs.

پوشه‌ها و فایل‌های خروجی هنگام اجرای برنامه به‌صورت خودکار ساخته می‌شوند.

## 🎯 Learning Goals | اهداف آموزشی

This project was created to practice:

- Python modules and imports
- External library installation and usage
- Random character generation
- Image and audio processing
- Text-to-speech conversion
- File and folder management using pathlib

**اهداف آموزشی:**

- آشنایی با ماژول‌ها و دستور import
- نصب و استفاده از کتابخانه‌های خارجی
- تولید کاراکترهای تصادفی
- پردازش فایل‌های تصویری و صوتی
- تبدیل متن به گفتار
- مدیریت فایل‌ها و پوشه‌ها با pathlib

## ⚠️ Requirements & Security | پیش‌نیازها و امنیت

- Python 3.8 or newer.
- An active internet connection is required for gTTS audio generation.
- The standard Python `random` module is not cryptographically secure.
- This project is intended for educational purposes and should not be used as a standalone production security solution.

**پیش‌نیازها و نکات امنیتی:**

- پایتون نسخه 3.8 یا بالاتر.
- برای تولید صدای gTTS اتصال اینترنت لازم است.
- ماژول استاندارد `random` امنیت رمزنگاری‌شده ندارد.
- این پروژه با اهداف آموزشی ساخته شده و به‌تنهایی برای تأمین امنیت یک سامانه واقعی مناسب نیست.

---

## 👨‍💻 Author | توسعه‌دهنده

**Abolfazl Yousefi**

Python Developer | Backend Development Enthusiast

- 🌐 Website: https://abolfazl-yousefi.is-a.dev
- 🐙 GitHub: https://github.com/abolfazlyousefi5

---

**Made with ❤️ and Python by Abolfazl Yousefi**

ساخته‌شده با ❤️ و پایتون
