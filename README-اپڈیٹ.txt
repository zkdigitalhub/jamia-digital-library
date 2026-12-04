جامعہ ڈیجیٹل لائبریری — حتمی اپڈیٹ V5

اہم خصوصیات
- پہلی بار کھلتے ہی Internet Archive کے اردو کتابی metadata اور دستیاب عوامی ریکارڈ لوڈ کیے جاتے ہیں۔
- سرچ میں Internet Archive، Google Books، Open Library اور GitHub public repositories کے PDF files تلاش ہوتے ہیں۔
- GitHub repository کا URL کارڈ/انٹرفیس میں نہیں دکھایا جاتا؛ کارڈ پر PDF کا مطالعہ/اوپن ایکشن دکھتا ہے۔
- کتب، مصنفین اور کیٹیگریز کی مکمل فہرستیں الگ اور searchable، نام پر ٹیپ سے فلٹر۔
- مجموعی کتابی ریکارڈ، منفرد مصنفین اور کیٹیگریز کی تعداد live loaded catalogue کے مطابق۔
- موبائل responsive layout، Noto Sans Arabic + Noto Naskh Arabic، voice search، جلد وار لنکس، fullscreen reader، favorites اور offline PDF ذخیرہ۔

GitHub پر فائلیں
1. index.html کو Root میں replace کریں۔
2. sw.js کو Root میں replace کریں۔
3. books.json اور categories.json کو Root میں برقرار رکھیں۔
4. manifest.webmanifest اور تینوں icon files موجود رکھیں۔
5. Hard refresh کریں یا Chrome میں Site settings > Storage > Clear data کے بعد دوبارہ کھولیں۔

تکنیکی وضاحت
- Internet Archive Advanced Search API کتابوں کا metadata فراہم کرتا ہے؛ ہر نتیجے کے لیے PDF یا مکمل رسائی دستیاب ہونا یقینی نہیں۔
- Google Books/Open Library کے کچھ records صرف metadata یا provider reader تک محدود ہوتے ہیں۔
- GitHub integration public repository search API اور recursive Git trees سے PDF فائلیں تلاش کرتا ہے؛ GitHub rate limits لاگو ہو سکتی ہیں۔
- آف لائن PDF download صرف اسی صورت کام کرتا ہے جب اصل ہوسٹ cross-origin fetch/CORS کی اجازت دے۔
- وائس سرچ کے لیے browser SpeechRecognition اور microphone permission درکار ہے۔
- Noto Sans Arabic Google Fonts سے load ہوتا ہے؛ آف لائن ہونے پر device fallback font استعمال ہوگا۔
- کسی تیسرے فریق کی کتاب کو دوبارہ تقسیم کرنے سے پہلے اس کے copyright/licence کی جانچ ضروری ہے۔
