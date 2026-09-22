<p align="center">
  <img src="assets/banner.svg" alt="لايا وندوز" width="100%" />
</p>

<h1 align="center">لايا وندوز (Laya Windows)</h1>
<p align="center"><b>قرارات فورية بدون توليد نص — نقل نموذج Laya من Core ML (ماك فقط) إلى ONNX Runtime + DirectML ليعمل على أي جهاز ويندوز.</b></p>
<p align="center">English version: <a href="README.md">README.md</a></p>

---

## لماذا هذا المشروع

مشروع [`laya-coreml`](https://github.com/mizorewww/laya-coreml) ينقل نموذج
[Laya](https://github.com/NandhaKishorM/laya) ليعمل على معالج Apple Neural Engine —
أي على أجهزة ماك فقط. **لايا وندوز** ينقل نفس الفكرة إلى **ONNX Runtime + DirectML**،
فيعمل على **أي بطاقة رسومية تدعم DirectX 12** (NVIDIA أو AMD أو Intel) بدون الحاجة
لـ CUDA، مع دعم كامل ومُختبر للغة العربية.

النموذج نفسه: يُجيب عن أسئلة محددة النوع (`choice` اختيار، `score` تقييم، `noul`
نعم/لا) عبر تمريرة واحدة فقط — بدون توليد نص، فلا يوجد شيء للتحقق منه أو هلوسة محتملة.

## حالات الاستخدام

- فرز رسائل الدعم الفني والعملاء المحتملين حسب القسم والأولوية ونية الاسترجاع، بالعربية
  أو الإنكليزية، بدون استدعاء نموذج لغوي كبير.
- فلتر تصنيف محلي رخيص قبل أي استدعاء لنموذج لغوي، لتقليل التكلفة على القوائم الكبيرة.
- نشر محلي/دون اتصال بالإنترنت، يعمل على جهاز ويندوز عادي.

## التثبيت

```bash
git clone https://github.com/Zuhair-01/laya-windows
cd laya-windows
pip install -r requirements.txt
python onnx_export.py --model convaiinnovations/laya-multilingual --out models/laya-multilingual.onnx
python demo/triage_demo.py
```

راجع [README.md](README.md) للتفاصيل الكاملة، بما فيها جدول المقارنة مع النسخة الأصلية
وحالة المشروع الحالية.

---

<sub>كلمات مفتاحية: لايا وندوز، بديل Core ML لويندوز، تصنيف نص عربي محلي، نموذج قرار
محلي، فرز تذاكر الدعم تلقائيًا بالعربية، تشغيل نموذج Apple Neural Engine على ويندوز.</sub>
