<p align="center">
  <img src="assets/banner.svg" alt="Laya Windows" width="100%" />
</p>

<h1 align="center">Laya Windows</h1>
<p align="center"><b>Типизированные решения без генерации токенов — портировано с Core ML (только macOS) на ONNX Runtime + DirectML, работает на любом ПК с Windows.</b></p>
<p align="center">Полная документация на английском: <a href="README.md">README.md</a></p>

---

## Зачем это нужно

[`laya-coreml`](https://github.com/mizorewww/laya-coreml) переносит модель
[Laya](https://github.com/NandhaKishorM/laya) на Apple Neural Engine — только macOS +
Apple Silicon. **Laya Windows** переносит ту же идею на **ONNX Runtime + DirectML**,
поэтому она работает на **любом GPU с DirectX 12** (NVIDIA, AMD, Intel) без CUDA, плюс
отдельный бенчмарк для арабского языка.

Это открытая, самостоятельно размещаемая альтернатива коммерческой модели
[Jev](https://typesafe.ai/) от TypeSafe (та же категория "System One").

Модель отвечает на типизированные вопросы (`choice`, `score`, `noul`) по любому тексту или
JSON-состоянию за один проход — без генерации текста и без галлюцинаций.

## Установка

```bash
git clone https://github.com/Zuhair-01/laya-windows
cd laya-windows
pip install -r requirements.txt
python onnx_export.py --model convaiinnovations/laya-multilingual --out models/laya-multilingual.onnx
python demo/triage_demo.py
```

Полная сравнительная таблица и статус проекта — в [README.md](README.md).

---

<sub>Ключевые слова: Laya Windows, альтернатива Core ML для Windows, ONNX Runtime DirectML,
open source модель типизированных решений, open source альтернатива Jev, локальная
классификация текста, офлайн-сортировка тикетов поддержки.</sub>
