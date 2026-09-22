<p align="center">
  <img src="assets/banner.svg" alt="Laya Windows" width="100%" />
</p>

<h1 align="center">Laya Windows</h1>
<p align="center"><b>Typisierte Entscheidungen, null generierte Tokens — von macOS-only Core ML auf ONNX Runtime + DirectML portiert, läuft auf jedem Windows-PC.</b></p>
<p align="center">Vollständige Doku auf Englisch: <a href="README.md">README.md</a></p>

---

## Warum dieses Projekt existiert

[`laya-coreml`](https://github.com/mizorewww/laya-coreml) portiert das
[Laya](https://github.com/NandhaKishorM/laya)-Modell auf die Apple Neural Engine — nur
macOS + Apple Silicon. **Laya Windows** portiert dieselbe Idee auf **ONNX Runtime +
DirectML**, läuft also auf **jeder DirectX-12-GPU** (NVIDIA, AMD, Intel) ohne CUDA, plus
einer eigenen Benchmark-Suite für Arabisch.

Es ist die Open-Source-, selbstgehostete Alternative zum kommerziellen
[Jev](https://typesafe.ai/)-Modell von TypeSafe (gleiche "System One"-Kategorie
typisierter Entscheidungen).

Das Modell beantwortet typisierte Fragen (`choice`, `score`, `noul`) zu beliebigem Text
oder JSON-Zustand in einem einzigen Forward-Pass — keine Textgenerierung, also auch keine
Halluzinationen möglich.

## Installation

```bash
git clone https://github.com/Zuhair-01/laya-windows
cd laya-windows
pip install -r requirements.txt
python onnx_export.py --model convaiinnovations/laya-multilingual --out models/laya-multilingual.onnx
python demo/triage_demo.py
```

Vollständige Vergleichstabelle und Projektstatus in [README.md](README.md).

---

<sub>Keywords: Laya Windows, Core ML Alternative für Windows, ONNX Runtime DirectML,
Open-Source-Modell für typisierte Entscheidungen, Open-Source-Alternative zu Jev, lokale
Textklassifikation, Offline-Support-Ticket-Triage.</sub>
