<p align="center">
  <img src="assets/banner.svg" alt="Laya Windows" width="100%" />
</p>

<h1 align="center">Laya Windows</h1>
<p align="center"><b>Decisiones tipadas, cero tokens generados — portado desde Core ML (solo macOS) a ONNX Runtime + DirectML, para que funcione en cualquier PC con Windows.</b></p>
<p align="center">Documentación completa en inglés: <a href="README.md">README.md</a></p>

---

## Por qué existe

[`laya-coreml`](https://github.com/mizorewww/laya-coreml) porta el modelo
[Laya](https://github.com/NandhaKishorM/laya) al Neural Engine de Apple — solo macOS +
Apple Silicon. **Laya Windows** porta la misma idea a **ONNX Runtime + DirectML**, así
funciona en **cualquier GPU con DirectX 12** (NVIDIA, AMD, Intel) sin necesitar CUDA,
más un banco de pruebas dedicado en árabe.

Es la alternativa de código abierto y autoalojada al modelo comercial [Jev](https://typesafe.ai/)
de TypeSafe (misma categoría "System One" de decisiones tipadas).

El modelo responde preguntas tipadas (`choice`, `score`, `noul`) sobre cualquier texto o
estado JSON en una sola pasada — sin generación de texto, sin nada que alucinar.

## Instalación

```bash
git clone https://github.com/Zuhair-01/laya-windows
cd laya-windows
pip install -r requirements.txt
python onnx_export.py --model convaiinnovations/laya-multilingual --out models/laya-multilingual.onnx
python demo/triage_demo.py
```

Tabla comparativa completa y estado del proyecto en [README.md](README.md).

---

<sub>Palabras clave: Laya Windows, alternativa a Core ML en Windows, ONNX Runtime DirectML,
modelo de decisiones tipadas de código abierto, alternativa open source a Jev, clasificación
de texto local, triaje de tickets de soporte sin conexión.</sub>
