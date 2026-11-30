# Pulse | Emotion Analysis

Pulse is a bilingual (Arabic and English) Flask app for analyzing emotions in text using OpenAI. The interface switches between English and Arabic, including RTL/LTR layout. The API key is read by the server only and is never sent to the browser.

تطبيق Flask ثنائي اللغة (العربية والإنجليزية) لتحليل مشاعر النصوص باستخدام OpenAI. يُقرأ مفتاح API على الخادم فقط ولا يُرسل إلى المتصفح.

## التشغيل محليًا

1. انسخ الملف النموذجي إلى `.env`:

   ```powershell
   Copy-Item .env.example .env
   ```

2. افتح `.env` واستبدل `your_openai_api_key_here` بمفتاح API الخاص بك من منصة OpenAI.
3. ثبّت الحزم:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. شغّل الخادم:

   ```powershell
   python server.py
   ```

5. افتح <http://127.0.0.1:5000>.

يمكن تغيير النموذج عبر `OPENAI_MODEL` في `.env`، والقيمة الافتراضية هي `gpt-4o-mini`.
تحتاج واجهة OpenAI API إلى اتصال إنترنت وحساب API مع فوترة مفعّلة؛ اشتراك ChatGPT
لا يتضمن تلقائيًا رصيد API. لا تشارك ملف `.env` أو مفتاحك، ولا تضع المفتاح في ملفات
الواجهة الأمامية.

## API

أرسل طلب `POST` إلى `/emotionDetector` مع نص بصيغة JSON:

```json
{"text": "I am glad this happened"}
```

الاستجابة تتضمن درجة من 0 إلى 1 لكل من الغضب والاشمئزاز والخوف والسعادة والحزن،
إضافة إلى `dominant_emotion`. الحد الأقصى لطول النص هو 2000 حرف.

## الاختبارات

```powershell
python test_emotion_detection.py
```
