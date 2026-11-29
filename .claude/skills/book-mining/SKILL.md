---
name: book-mining
description: How to search books, PDFs, OCR text and indexes (owner's Google Drive library + local SQLite FTS index + open archives) and extract passages with full bibliographic data and verified page numbers. Use for any historical book search.
---
# التنقيب في الكتب

## الأدوات (بالترتيب)
| الخطوة | الأداة | ملاحظة |
|---|---|---|
| 1. هل الكتاب مفهرس؟ | `python3 tools/research/search.py ... --db $RDB` | `RDB` = ملف الفهرس (انظر «الفهرس» أدناه) |
| 2. إيجاد كتاب في Drive | `mcp__Google_Drive__search_files` بـ `mimeType = 'application/pdf' and fullText contains '...'` | المكتبة في المجلد `1I4gFxOlIqOSaMKQpdx3oWEWjHbG9r5Tm` (انظر `research/sources.md`) |
| 3. تنزيله | `mcp__Google_Drive__download_file_content` ← يُحفظ ملف PDF في `tool-results/`، فانقله إلى `$SCRATCH/lib/` | لا تقرأ الملف إلى السياق |
| 4. فهرسته | `python3 tools/research/index.py <pdf> --db $RDB --title "<العنوان — المؤلف>" --source-id <driveId>` | OCR تلقائي للصفحات المصوّرة (≈9 ث/صفحة). لكتاب كامل شغّله في الخلفية، أو استخرج نطاق الصفحات المطلوب أولًا |
| 5. البحث | `search.py 'تهجئة1|تهجئة2' 'كلمة2' --ctx 400` | `|` = بدائل، والمصطلحات المتعددة = AND |
| 6. التحقق | `python3 tools/research/page_image.py <pdf> <N> --crop top` ثم Read للصورة | إلزامي للأرقام والتواريخ والأعلام |
| بديل سريع | `mcp__Google_Drive__read_file_content` | نص بلا أرقام صفحات وقد يكون ناقصًا: للاستكشاف فقط، لا للاستشهاد |
| أرشيفات مفتوحة | Firecrawl: `firecrawl_scrape` لـ archive.org (advancedsearch و`/stream/<id>/<id>_djvu.txt`)، `firecrawl_search`، Exa، Parallel | انظر `research/sources.md` |

## الفهرس
- `SCRATCH` = مجلد scratchpad الخاص بالجلسة، و`RDB=$SCRATCH/research.db`. الحاوية مؤقتة، فإذا ضاع الفهرس أعد فهرسة الكتاب المطلوب فقط.
- المتطلبات: `pymupdf`، `pytesseract`، `tesseract-ocr-ara`. إن لم تكن مثبتة: `pip install pymupdf pytesseract && apt-get install -y tesseract-ocr tesseract-ocr-ara`.

## الكلمات المفتاحية للنصوص العربية وOCR
- التطبيع آلي (أ/إ/آ←ا، ى←ي، ة←ه، حذف التشكيل والتطويل). أضف يدويًا البدائل التي لا يغطيها التطبيع:
  - الأسماء الأعجمية: القرمانلي/القره مانلي/قرمانلي، درغوت/طرغود/Turgut، مراد آغا.
  - المقطع المشترك: ابحث بالجذر الأقصر (مثل `قنصل` بدل `القنصل البريطاني`).
  - أخطاء OCR الشائعة: ى↔ي، ة↔ه، اختفاء النقاط (ب/ت/ث/ن/ي)، الفصل داخل الكلمة، وتحويل الأرقام الهندية إلى حروف لاتينية مثل `VAY`.
- لا تبحث عن الأرقام في نص OCR؛ ابحث عن الكلمات المحيطة بها ثم تحقّق بصريًا.

## بطاقة المصدر (إلزامية لكل كتاب يُستشهد به)
العنوان | المؤلف | المحقق/المترجم | الناشر/المدينة | سنة الطبعة | الجزء/المجلد | معرّف Drive أو الرابط | **ما لم يُعثر عليه يُكتب «غير مذكور في النسخة»**. تؤخذ البيانات من صفحة العنوان والصفحات الأولى بعد التحقق البصري، لا من اسم الملف (أسماء ملفات Noor-Book ليست بيانات نشر).

## استخراج المقطع
- انقل المقطع كاملًا بالقدر الذي يحفظ سياقه (الجملة السابقة واللاحقة).
- صيغة الإحالة: `[المؤلف، العنوان، ج؟، ص المطبوعة M (PDF ص N)، OCR/نص/تحقق بصري]`.
