<p align="center">
  <img src="assets/banner.svg" alt="Laya Windows" width="100%" />
</p>

<h1 align="center">Laya Windows</h1>
<p align="center"><b>Decisões tipadas, zero tokens gerados — portado do Core ML (somente macOS) para ONNX Runtime + DirectML, rodando em qualquer PC Windows.</b></p>
<p align="center">Documentação completa em inglês: <a href="README.md">README.md</a></p>

---

## Por que este projeto existe

O [`laya-coreml`](https://github.com/mizorewww/laya-coreml) porta o modelo
[Laya](https://github.com/NandhaKishorM/laya) para o Neural Engine da Apple — somente
macOS + Apple Silicon. O **Laya Windows** porta a mesma ideia para **ONNX Runtime +
DirectML**, rodando em **qualquer GPU DirectX 12** (NVIDIA, AMD, Intel) sem exigir CUDA,
além de um benchmark dedicado em árabe.

É a alternativa open source e auto-hospedada ao modelo comercial [Jev](https://typesafe.ai/)
da TypeSafe (mesma categoria "System One" de decisões tipadas).

O modelo responde perguntas tipadas (`choice`, `score`, `noul`) sobre qualquer texto ou
estado JSON em uma única passagem — sem geração de texto, sem alucinação possível.

## Instalação

```bash
git clone https://github.com/Zuhair-01/laya-windows
cd laya-windows
pip install -r requirements.txt
python onnx_export.py --model convaiinnovations/laya-multilingual --out models/laya-multilingual.onnx
python demo/triage_demo.py
```

Tabela comparativa completa e status do projeto em [README.md](README.md).

---

<sub>Palavras-chave: Laya Windows, alternativa ao Core ML no Windows, ONNX Runtime DirectML,
modelo de decisão tipada open source, alternativa open source ao Jev, classificação de texto
local, triagem offline de tickets de suporte.</sub>
