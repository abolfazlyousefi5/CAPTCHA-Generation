
import random

from captcha.image import ImageCaptcha
from captcha.audio import AudioCaptcha


# حروف و اعداد کپچای تصویری؛ کاراکترهای مشابه حذف شده‌اند
# Characters and digits for image CAPTCHA; similar-looking characters are removed
image_characters = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"


# تولید یک کد تصادفی ۸ کاراکتری برای کپچای تصویری
# Generate a random 8-character code for the image CAPTCHA
image_text = "".join(random.choices(image_characters, k=8))


# ایجاد کپچای تصویری با ابعاد مشخص
# Create an image CAPTCHA with specified dimensions
image = ImageCaptcha(width=500, height=100)


# ذخیره تصویر کپچا در فایل PNG
# Save the CAPTCHA image as a PNG file
image.write(image_text, "CAPTCHA_1.png")


# تولید یک کد تصادفی سه‌رقمی برای کپچای صوتی
# Generate a random three-digit code for the audio CAPTCHA
audio_text = "".join(random.choices("0123456789", k=3))


# ایجاد کپچای صوتی
# Create an audio CAPTCHA
audio = AudioCaptcha()


# ذخیره کپچای صوتی در فایل WAV
# Save the audio CAPTCHA as a WAV file
audio.write(audio_text, "CAPTCHA_2.wav")


# نمایش کدهای تولیدشده در ترمینال برای آزمایش
# Display the generated codes in the terminal for testing
print("کد کپچای تصویری:", image_text)
print("Image CAPTCHA code:", image_text)

print("کد کپچای صوتی:", audio_text)
print("Audio CAPTCHA code:", audio_text)

print("فایل‌ها با موفقیت ساخته شدند!")
print("Files were successfully generated!")
print("Generated files: CAPTCHA_1.png and CAPTCHA_2.wav")
