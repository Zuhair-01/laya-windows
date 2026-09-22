<p align="center">
  <img src="assets/banner.svg" alt="Laya Windows" width="100%" />
</p>

<h1 align="center">Laya Windows</h1>
<p align="center"><b>टाइप्ड निर्णय, शून्य जनरेटेड टोकन — केवल macOS वाले Core ML से ONNX Runtime + DirectML में पोर्ट किया गया, अब किसी भी Windows PC पर चलता है।</b></p>
<p align="center">पूर्ण अंग्रेज़ी दस्तावेज़: <a href="README.md">README.md</a></p>

---

## यह प्रोजेक्ट क्यों

[`laya-coreml`](https://github.com/mizorewww/laya-coreml), [Laya](https://github.com/NandhaKishorM/laya)
मॉडल को Apple Neural Engine पर चलाता है — केवल macOS + Apple Silicon। **Laya Windows** उसी विचार को
**ONNX Runtime + DirectML** पर पोर्ट करता है, जिससे यह **किसी भी DirectX 12 GPU** (NVIDIA, AMD, Intel)
पर बिना CUDA के चलता है, साथ ही अरबी भाषा के लिए एक समर्पित बेंचमार्क भी शामिल है।

यह TypeSafe के व्यावसायिक [Jev](https://typesafe.ai/) मॉडल (वही "System One" टाइप्ड-डिसीज़न श्रेणी) का
ओपन-सोर्स, सेल्फ़-होस्टेड विकल्प है।

मॉडल किसी भी टेक्स्ट/JSON स्टेट पर एक ही फॉरवर्ड पास में टाइप्ड सवालों (`choice`, `score`, `noul`) के
कैलिब्रेटेड प्रायिकता जवाब देता है — कोई टेक्स्ट जनरेशन नहीं, इसलिए कोई हैलुसिनेशन संभव नहीं।

## इंस्टॉल करें

```bash
git clone https://github.com/Zuhair-01/laya-windows
cd laya-windows
pip install -r requirements.txt
python onnx_export.py --model convaiinnovations/laya-multilingual --out models/laya-multilingual.onnx
python demo/triage_demo.py
```

पूरी तुलना तालिका और प्रोजेक्ट स्टेटस के लिए देखें [README.md](README.md)।

---

<sub>कीवर्ड: Laya Windows, Windows के लिए Core ML विकल्प, ONNX Runtime DirectML, ओपन-सोर्स टाइप्ड
डिसीज़न मॉडल, Jev का ओपन-सोर्स विकल्प, लोकल टेक्स्ट क्लासिफिकेशन, ऑफ़लाइन सपोर्ट टिकट ट्राइएज।</sub>
