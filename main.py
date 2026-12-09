
import random
from pathlib import Path

from captcha.image import ImageCaptcha
from gtts import gTTS


# تعیین مسیر اصلی پروژه
# Define the main project directory
base_folder = Path(__file__).parent


# ساخت پوشه‌های جداگانه برای خروجی‌ها
# Create separate folders for generated files
image_folder = base_folder / "image_captcha"
audio_folder = base_folder / "audio_captcha"

image_folder.mkdir(exist_ok=True)
audio_folder.mkdir(exist_ok=True)


# حروف و اعداد انگلیسی برای تولید کپچا
# English letters and digits for CAPTCHA generation
characters = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"


# تولید یک کد تصادفی ۸ کاراکتری
# Generate a random 8-character CAPTCHA code
captcha_text = "".join(random.choices(characters, k=8))


# ایجاد کپچای تصویری
# Create an image CAPTCHA
image = ImageCaptcha(width=500, height=100)


# ذخیره تصویر کپچا در پوشه مخصوص
# Save the CAPTCHA image in its dedicated folder
image_path = image_folder / "CAPTCHA_1.png"
image.write(captcha_text, str(image_path))


# جداسازی کاراکترها برای خواندن تک‌تک آن‌ها
# Separate characters for individual pronunciation
spoken_text = ". ".join(captcha_text)


# تولید صدای انگلیسی با سرعت آهسته‌تر
# Generate English audio at a slower speed
audio = gTTS(
    text=spoken_text,
    lang="en",
    slow=True
)


# ذخیره فایل صوتی در پوشه مخصوص
# Save the audio file in its dedicated folder
audio_path = audio_folder / "CAPTCHA_2.mp3"
audio.save(str(audio_path))


# نمایش کد تولیدشده برای آزمایش
# Display the generated code for testing
print("کد کپچا:", captcha_text)
print("CAPTCHA code:", captcha_text)

print("\nفایل‌ها با موفقیت ساخته شدند!")
print("CAPTCHA files generated successfully!")

print("Image:", image_path)
print("Audio:", audio_path)
