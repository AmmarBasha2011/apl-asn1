Last updated: 2026-12-04

# مكتبة asn1 للغة APL

مكتبة asn1 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `asn1`.

## التثبيت

```
عمار مكتبة تحميل asn1
```

أو من داخل مشروعك:

```apl
استورد asn1
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `asn1`، فلازم تكون متسطبة:

```
pip install asn1
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 32، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `اسن_1_كور_أرقام` | `asn1.core.Numbers` | دالة |
| `اسن_1_كور_أنواع` | `asn1.core.Types` | دالة |
| `اسن_1_كور_إلى_بايتات_2_ك` | `asn1.core.to_bytes_2c` | دالة |
| `اسن_1_كور_إلى_صحيح_2_ك` | `asn1.core.to_int_2c` | دالة |
| `اسن_1_كور_اسن_1_ينوم` | `asn1.core.Asn1Enum` | دالة |
| `اسن_1_كور_اقرأ_أعلام` | `asn1.core.ReadFlags` | دالة |
| `اسن_1_كور_تاج` | `asn1.core.Tag` | دالة |
| `اسن_1_كور_خطأ` | `asn1.core.Error` | دالة |
| `اسن_1_كور_ديكودير` | `asn1.core.Decoder` | دالة |
| `اسن_1_كور_ديكودير_اطّلع` | `asn1.core.Decoder.peek` | دالة |
| `اسن_1_كور_ديكودير_اقرأ` | `asn1.core.Decoder.read` | دالة |
| `اسن_1_كور_ديكودير_بدء` | `asn1.core.Decoder.start` | دالة |
| `اسن_1_كور_ديكودير_ليف` | `asn1.core.Decoder.leave` | دالة |
| `اسن_1_كور_ديكودير_ينتير` | `asn1.core.Decoder.enter` | دالة |
| `اسن_1_كور_ديكودير_يوف` | `asn1.core.Decoder.eof` | دالة |
| `اسن_1_كور_شيفت_بيتس_يمين` | `asn1.core.shift_bits_right` | دالة |
| `اسن_1_كور_كلاسيس` | `asn1.core.Classes` | دالة |
| `اسن_1_كور_هل_بوسيتيف_ينفينيتي` | `asn1.core.is_positive_infinity` | دالة |
| `اسن_1_كور_هل_نان` | `asn1.core.is_nan` | دالة |
| `اسن_1_كور_هل_نيجاتيف_زيرو` | `asn1.core.is_negative_zero` | دالة |
| `اسن_1_كور_هل_نيجاتيف_ينفينيتي` | `asn1.core.is_negative_infinity` | دالة |
| `اسن_1_كور_هل_يتيرابل` | `asn1.core.is_iterable` | دالة |
| `اسن_1_كور_ينكودير` | `asn1.core.Encoder` | دالة |
| `اسن_1_كور_ينكودير_اكتب` | `asn1.core.Encoder.write` | دالة |
| `اسن_1_كور_ينكودير_اوتبوت` | `asn1.core.Encoder.output` | دالة |
| `اسن_1_كور_ينكودير_بدء` | `asn1.core.Encoder.start` | دالة |
| `اسن_1_كور_ينكودير_تسلسل` | `asn1.core.Encoder.sequence` | دالة |
| `اسن_1_كور_ينكودير_ضبط` | `asn1.core.Encoder.set` | دالة |
| `اسن_1_كور_ينكودير_كونستروكت` | `asn1.core.Encoder.construct` | دالة |
| `اسن_1_كور_ينكودير_ليف` | `asn1.core.Encoder.leave` | دالة |
| `اسن_1_كور_ينكودير_ينتير` | `asn1.core.Encoder.enter` | دالة |
| `اسن_1_كور_ينكودينج` | `asn1.core.Encoding` | دالة |
| `اسن_1_كور_ينديفينيت_FORM` | `asn1.core.INDEFINITE_FORM` | ثابت |
| `اسن_1_كور_ينكودينج_CER` | `asn1.core.Encoding.CER` | ثابت |
| `اسن_1_كور_ينكودينج_DER` | `asn1.core.Encoding.DER` | ثابت |
