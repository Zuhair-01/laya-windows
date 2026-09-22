<p align="center">
  <img src="assets/banner.svg" alt="Laya Windows" width="100%" />
</p>

<h1 align="center">Laya Windows</h1>
<p align="center"><b>型付き意思決定、トークン生成ゼロ — macOS専用のCore MLからONNX Runtime + DirectMLへ移植し、あらゆるWindows PCで動作。</b></p>
<p align="center">英語版の完全なドキュメント: <a href="README.md">README.md</a></p>

---

## このプロジェクトの目的

[`laya-coreml`](https://github.com/mizorewww/laya-coreml) は [Laya](https://github.com/NandhaKishorM/laya)
モデルをApple Neural Engine上に移植したもので、macOS + Apple Siliconでしか動作しません。
**Laya Windows** は同じ考え方を **ONNX Runtime + DirectML** に移植し、CUDAなしで
**あらゆるDirectX 12対応GPU**（NVIDIA、AMD、Intel）上で動作します。アラビア語専用の
評価ベンチマークも同梱しています。

TypeSafe社の商用モデル [Jev](https://typesafe.ai/)（同じ「System One」型意思決定カテゴリ）の
オープンソース・セルフホスト版とも言えます。

このモデルはテキストやJSON状態に対して型付きの質問（`choice`、`score`、`noul`）に、
1回のフォワードパスで較正済み確率を返します — テキスト生成がないため、ハルシネーションも
発生しません。

## インストール

```bash
git clone https://github.com/Zuhair-01/laya-windows
cd laya-windows
pip install -r requirements.txt
python onnx_export.py --model convaiinnovations/laya-multilingual --out models/laya-multilingual.onnx
python demo/triage_demo.py
```

比較表とプロジェクトの現状は [README.md](README.md) を参照してください。

---

<sub>キーワード: Laya Windows, Windows向けCore ML代替, ONNX Runtime DirectML, オープンソース型付き
意思決定モデル, Jevのオープンソース代替, ローカルテキスト分類, オフラインサポートチケット振り分け。</sub>
