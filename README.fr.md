<p align="center">
  <img src="assets/banner.svg" alt="Laya Windows" width="100%" />
</p>

<h1 align="center">Laya Windows</h1>
<p align="center"><b>Décisions typées, zéro token généré — porté de Core ML (macOS uniquement) vers ONNX Runtime + DirectML, fonctionne sur n'importe quel PC Windows.</b></p>
<p align="center">Documentation complète en anglais : <a href="README.md">README.md</a></p>

---

## Pourquoi ce projet existe

[`laya-coreml`](https://github.com/mizorewww/laya-coreml) porte le modèle
[Laya](https://github.com/NandhaKishorM/laya) sur le Neural Engine d'Apple — macOS +
Apple Silicon uniquement. **Laya Windows** porte la même idée sur **ONNX Runtime +
DirectML**, fonctionnant donc sur **tout GPU DirectX 12** (NVIDIA, AMD, Intel) sans CUDA,
avec en plus une suite de benchmarks dédiée à l'arabe.

C'est l'alternative open source, auto-hébergée, au modèle commercial
[Jev](https://typesafe.ai/) de TypeSafe (même catégorie de décisions typées
"System One").

Le modèle répond à des questions typées (`choice`, `score`, `noul`) sur n'importe quel
texte ou état JSON en une seule passe — pas de génération de texte, donc pas
d'hallucination possible.

## Installation

```bash
git clone https://github.com/Zuhair-01/laya-windows
cd laya-windows
pip install -r requirements.txt
python onnx_export.py --model convaiinnovations/laya-multilingual --out models/laya-multilingual.onnx
python demo/triage_demo.py
```

Tableau comparatif complet et statut du projet dans [README.md](README.md).

---

<sub>Mots-clés : Laya Windows, alternative à Core ML pour Windows, ONNX Runtime DirectML,
modèle de décisions typées open source, alternative open source à Jev, classification de
texte locale, tri hors-ligne de tickets de support.</sub>
