جامعہ ڈیجیٹل لائبریری — اپڈیٹ V6

نئی اصلاحات
- Internet Archive Advanced Search اب 100 کتابیں فی صفحہ لوڈ کرتا ہے۔
- API کے numFound کے مطابق باقی نتائج دکھانے کے لیے “مزید کتب لوڈ کریں” بٹن شامل ہے۔
- پرانا V5 کیش استعمال نہیں ہوتا؛ V6 کیش الگ ہے۔
- Internet Archive کتاب کھولنے پر پہلے metadata API سے دستیاب PDF فائل تلاش ہوتی ہے۔
- PDF دستیاب ہو تو ایپ کے فل اسکرین ریڈر میں کھلتی ہے۔
- PDF دستیاب نہ ہو تو Internet Archive BookReader اسی ایپ کے ریڈر میں embed ہوتا ہے۔

GitHub پر اپلوڈ
1. https://github.com/zkdigitalhub/jamia-digital-library کھولیں۔
2. main برانچ میں Add file > Upload files منتخب کریں۔
3. ZIP کو Extract کریں۔
4. index.html، sw.js، manifest.webmanifest، icon.svg، icon-192.png اور icon-512.png اپلوڈ/Replace کریں۔
5. books.json اور categories.json اگر موجود ہوں تو برقرار رکھیں۔
6. Commit changes دبائیں۔
7. Settings > Pages میں Deploy from a branch، Branch main، Folder /(root) منتخب رکھیں۔
8. چند منٹ بعد https://zkdigitalhub.github.io/jamia-digital-library/ کھولیں۔
9. پرانا ورژن نظر آئے تو Chrome میں سائٹ کا cache/site data صاف کریں۔

تکنیکی حدود
- Internet Archive کے ریکارڈ بہت زیادہ ہو سکتے ہیں؛ فی صفحہ 100 نتائج آتے ہیں۔ “مزید کتب لوڈ کریں” سے اگلے صفحات حاصل ہوں گے۔
- ہر ریکارڈ میں PDF نہیں ہوتی۔ ایسی کتاب کے لیے سرکاری Internet Archive BookReader embed ہوتا ہے۔
- ادھار، لاگ اِن یا محدود رسائی والی کتابوں پر اصل سروس کی پابندیاں برقرار رہتی ہیں۔
- آف لائن PDF محفوظ کرنا اصل فائل ہوسٹ کی CORS اجازت پر منحصر ہے۔
- یہ پیکج تیار ہے، مگر GitHub پر شائع کرنے کے لیے اوپر کے مراحل مکمل کرنا ہوں گے۔
