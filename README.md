
# 🛡️ CAPTCHA Generator | تولیدکننده کپچا

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)
![Project](https://img.shields.io/badge/Project-CAPTCHA%20Generator-success)
![Languages](https://img.shields.io/badge/Language-English%20%7C%20Persian-orange)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen)

**A Python project for generating random image and audio CAPTCHAs.**

پروژه‌ای با پایتون برای تولید کپچاهای تصادفی تصویری و صوتی.

---

## 📌 About | درباره پروژه

**English**

CAPTCHA Generator is a simple Python project that generates two types of CAPTCHAs: image-based and audio-based.

It uses the `captcha` library to create CAPTCHA files and the `random` module to generate random verification codes.

**فارسی**

این پروژه یک برنامه ساده با زبان پایتون است که دو نوع کپچای تصویری و صوتی تولید می‌کند.

در این پروژه از کتابخانه `captcha` برای ساخت فایل‌های کپچا و از ماژول `random` برای تولید کدهای تصادفی استفاده شده است.

## ✨ Features | امکانات

- 🖼️ Random image CAPTCHA generation
- 🔊 Random audio CAPTCHA generation
- 🔢 Random verification code generation
- 🚫 Excluding similar-looking characters from image codes
- 💾 Saving CAPTCHA files in PNG and WAV formats

**امکانات:**

- تولید کپچای تصویری تصادفی
- تولید کپچای صوتی تصادفی
- ساخت کدهای تأیید تصادفی
- حذف کاراکترهای مشابه از کپچای تصویری
- ذخیره فایل‌ها با فرمت PNG و WAV

## 🛠️ Technologies | تکنولوژی‌ها

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Random | Random code generation |
| captcha | Image and audio CAPTCHA generation |

## 📦 Installation | نصب

**1. Clone the repository**

```bash
git clone https://github.com/abolfazlyousefi5/CAPTCHA-Generation.git
```

**2. Enter the project directory**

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

The program generates two files:

برنامه دو فایل زیر را تولید می‌کند:

| File | Description |
|---|---|
| `CAPTCHA_1.png` | Image CAPTCHA |
| `CAPTCHA_2.wav` | Audio CAPTCHA |

The generated codes are displayed in the terminal for testing purposes.

کدهای تولیدشده برای آزمایش در ترمینال نمایش داده می‌شوند.

## 📂 Project Structure | ساختار پروژه

```text
CAPTCHA-Generation/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

The CAPTCHA image and audio files are generated automatically after running the program.

فایل‌های تصویری و صوتی کپچا پس از اجرای برنامه به‌صورت خودکار ساخته می‌شوند.

## 🎯 Learning Goals | اهداف آموزشی

This project was created to practice:

- Python modules and imports
- Using external libraries
- Random character generation
- Working with image and audio files
- Saving generated files

**اهداف آموزشی:**

- آشنایی با ماژول‌ها و دستور import
- کار با کتابخانه‌های خارجی
- تولید کاراکترهای تصادفی
- کار با فایل‌های تصویری و صوتی
- ذخیره‌سازی فایل‌ها

## ⚠️ Security Note | نکته امنیتی

This project is intended for educational purposes. Python's standard `random` module is not cryptographically secure. This basic implementation should not be used as the sole security mechanism in production applications.

این پروژه با اهداف آموزشی ساخته شده است. ماژول `random` برای کاربردهای امنیتی رمزنگاری‌شده مناسب نیست و این پیاده‌سازی ساده نباید تنها لایه امنیتی یک برنامه واقعی باشد.

---

## 👨‍💻 Author | توسعه‌دهنده

**Abolfazl Yousefi**

Python Developer | Backend Development Enthusiast

- 🌐 Website: https://abolfazl-yousefi.is-a.dev
- 🐙 GitHub: https://github.com/abolfazlyousefi5

---

**Made with ❤️ and Python by Abolfazl Yousefi**

ساخته‌شده با ❤️ و پایتون
