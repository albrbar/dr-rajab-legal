# سجل المصادر والأدوات — الباحث التاريخي
آخر فحص: 2026-11-29. الحالة: ✅ يعمل · ⚠️ يعمل بقيود · ❌ غير متاح.

## 1. الأدوات والموصلات
| المصدر | الحالة | الاستخدام | القيود |
|---|---|---|---|
| Google Drive (`search_files`، `download_file_content`) | ✅ | مكتبة صاحب الحساب: البحث بالعنوان أو بالنص، والتنزيل إلى القرص | `read_file_content` نص بلا أرقام صفحات: للاستكشاف فقط |
| فهرس محلي `tools/research/` (PyMuPDF + Tesseract ara + SQLite FTS5) | ✅ (اختُبر على كتاب ناجي) | بحث لكل صفحة مع تطبيع عربي وOCR | ≈9 ث/صفحة OCR؛ الأرقام الهندية تتشوّه ← تحقّق بصري إلزامي؛ الحاوية مؤقتة |
| `page_image.py` + Read | ✅ | التحقق البصري من الأرقام والأسماء ورقم الصفحة المطبوع | — |
| Firecrawl `firecrawl_scrape` | ✅ | archive.org (البحث والنص الكامل djvu.txt)، وأي صفحة أرشيف عامة | بالرصيد (1 لكل صفحة) |
| Firecrawl `firecrawl_search` / Exa / Parallel | ✅ | اكتشاف المصادر والدراسات | للاكتشاف، والاستشهاد يكون من الصفحة نفسها |
| `web-fetch` agent / TinyFish | ✅ | قراءة صفحات وتصفح تفاعلي للفهارس | — |
| Hugging Face Spaces | ⚠️ | OCR بديل للمخطوطات والخط اليدوي (Tesseract ضعيف فيها) | حسب توفر الـ Space |
| curl مباشر من الحاوية | ❌ | archive.org وgallica وshamela وqdl وhathitrust محجوبة بسياسة الشبكة | استخدم Firecrawl، أو أضف النطاقات للبيئة |
| BOA (الأرشيف العثماني) / TNA / الأرشيف الدبلوماسي الفرنسي | ❌ | لا API ولا موصل؛ الوصول بتسجيل حساب بشري | البديل: الوثائق المنشورة في كتب المكتبة (حبلص مثلًا) |

## 2. مكتبة Drive (المجلد `1I4gFxOlIqOSaMKQpdx3oWEWjHbG9r5Tm`)
المكررات حُذفت من القائمة (المعرّف المذكور هو المعتمد). بيانات النشر **لم تُتحقق** بعد: تُستخرج من صفحة العنوان عند أول استعمال.

| العنوان (كما في اسم الملف) | Drive ID | ملاحظة |
|---|---|---|
| تاريخ طرابلس الغرب — محمود ناجي | 1dx0FqY7b_dr3PE2t2DkwuwS_DrOR2bZ0 | 248 ص، مصوّر بالكامل (OCR) |
| تاريخ طرابلس الغرب (3) | 1kdZBkFUQy4PH4ueFWZadxNYZuDYyWLKv | |
| أبحاث في تاريخ ولاية طرابلس… من خلال الوثائق العثمانية — فاروق حبلص | 1G-fobhKD5uJi84vfxbRCz-sHVHD4YwKp | وثائق عثمانية منشورة |
| ليبيا في العهد العثماني الثاني 1835–1911 | 1BaFrAm8TaMkagP4FPFgRsZYJnbZqGXvo | |
| التطور السياسي والاجتماعي في ليبيا 1835–1882 | 1mDKt9erkzFJ256RX0eag1AxRrIh5OUs3 | |
| تاريخ الدولة العثمانية (1) / (2) | 1M7l2T8RnieGdbG8rYma6Vu0ARHqqaeyq / 1djUoi390E4yrpQK8_8ICDr-X3hoTXkv0 | ملف «(3)» صفحة واحدة فقط (ناقص) |
| التحفة النابلسية في الرحلة الطرابلسية | 1JBLWCLSVqLiKbPhLoXupJIRoETRxzf-f | رحلة: مصدر معاصر |
| رحلة عبد الغني النابلسي | 1by345hChK0yIr3jvq0tD6QQty3c6MTHg | |
| المنازل المحاسنية في الرحلة الطرابلسية — ابن محاسن (ت 1053هـ) | 1YagCXkMDWAV8VtzayFDvlaz3P3JjTmyR | رحلة: مصدر معاصر |
| من المزارات بطرابلس الغرب | 1KUkOCGJLw_skaZb4fbN-X8bh7yCEhp_4 | |
| طرابلس الغرب رسالة | 1FKicsoWN-uou9LxY9M3oDFLo05Kcs377 | |
| الجمهورية الطرابلسية (2) / (3) | 1zhYidv1gE9iO2Elh-4fHoXmm_jlF458w / 13qFfOH60RIx0iDtoCFvwUbUQ6X-nmW9I | |
| قراءات في الجمهورية الطرابلسية | 1Bv_hbGRCqN7BiiPWLz2-bM4vtae7548z | |
| دور فرسان مالطا في طرابلس الغرب (= A. P. Vella، مقالة إنجليزية، Melita Historica 6(4) 1975، ص362–381) | 1ynsvuAYbrgZdUOcvJng-lhLDK1j52sdZ | دراسة؛ أصلها Bosio |
| سكان ليبيا ج2 برقة | 1ejvQ-xiwM3kQS7_SGDDWKZJXWMXRhvr3 | |
| سكان ليبيا الجزء الثاني | 1-dgshAsjtAGYtPWLne92iiEnYtvC9KYo | |
| عهدي | 1W6PxMwgw0rHhtX_6gy_HHPkoRRChdYWo | |
| كورغلوا في الأناضول | 1e95-Pc3eDK-mhP2zxwFbv0aultpnACLe | |
| Trablusgarp'ta Kuloğulları Teşkilatının Lağvedilmesi Meselesi | 1ah0MLtEouqTtqo0GUdxAyx7NPFiHCqw4 | تركي، دراسة |
| Trablusgarplı Bir Devlet Adamı Hassune D. | 1fa-qaSd08ylXfJKxS8ssqETvFB3r0HbS | تركي، دراسة |
| OTAM sayı 52 | 1aEgFGYYjAJBvbdZxgwJeKmhQ419TwW4g | مجلة تركية |
| 114-ErcumentTopuz | 1SupaJfvFtNR1Ae1YwsNZJu_LpuOsvT3C | |
| tur.pdf | 16NkqxN5YcxfYgtMwcKlb1elT3OP8vK79 | يحتاج فحص |
| Tesi dottorato — Chiara Pagano | 1xoeg2yi5zSaGfQBESTU8DTsekKcI4xSF | أطروحة إيطالية |
| البوقالة الطرابلسية | 1Uh7tkYfbui0X1i3yoKfWIW__65HlA3Qf | تراث |
| شجرة كوارغلية مصراتة (.md / .html) | 1i0O7swBpaLJZ0KYTDAKWxy64X5pjf2G1 | مادة غير منشورة: تُعامل كرواية محلية لا كمصدر |
| DOC-20251005-WA0036 / DOC-20250924-WA0035 / DS_1758748633022 | 1hTXtx_tcVOx9UY3uzcRFKca8KKqJ8u36 … | مجهولة العنوان: تحتاج فحص |

مجلدات فرعية: «مشروع درغوت باشا» (1Vd5pQyaoFpdkLQL9EALu5PIcgfpe53rB)، «أرشيف فيلم درغوت باشا» (1AhW2vvw16q2B5aj0N9_DcCnku6jjWQBm)، «قصص أبطال الكراغلة» (1YLDffm3Elm5XV6aocSAnm0y97k7rhZv2)، «درغوت باشا — الحلقة الأولى» (10-tUEtSQNiOPsUNwrGERh5g1Gl0qOF7y). هذه **مواد إنتاج**، لا مصادر تاريخية.

## 3. أرشيفات مفتوحة (عبر Firecrawl)
| الأرشيف | طريقة الوصول | مناسب لـ |
|---|---|---|
| Internet Archive | `archive.org/advancedsearch.php?q=...&output=json` ← `archive.org/stream/<id>/<id>_djvu.txt` | رحلات أوروبية (Tully، Lyon، Della Cella، Rohlfs)، حوليات |
| Gallica (BnF) | `gallica.bnf.fr/services/engine/search/sru?...` | تقارير وصحف فرنسية، رحلات |
| HathiTrust | `babel.hathitrust.org/cgi/ls?q1=...` | كتب القرن الـ19 بالنص الكامل |
| Qatar Digital Library | `qdl.qa` | وثائق بريطانية (India Office) تخص البحر المتوسط والخليج |
| المكتبة الشاملة | `shamela.ws` | التراث العربي المطبوع (نص بصفحات المطبوع) |
| ويكي مصدر | `ar.wikisource.org` | نصوص معاهدات وفرمانات منشورة (تحقق من مصدر النسخة) |
