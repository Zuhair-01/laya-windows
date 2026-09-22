<p align="center">
  <img src="assets/banner.svg" alt="Laya Windows" width="100%" />
</p>

<h1 align="center">Laya Windows</h1>
<p align="center"><b>基于类型的即时决策模型 —— 从仅支持 macOS 的 Core ML 移植到 ONNX Runtime + DirectML，可在任意 Windows 电脑上运行。</b></p>
<p align="center">Full English docs: <a href="README.md">README.md</a></p>

---

## 项目背景

[`laya-coreml`](https://github.com/mizorewww/laya-coreml) 将 [Laya](https://github.com/NandhaKishorM/laya)
类型决策模型移植到 Apple Neural Engine —— 仅限 macOS + Apple Silicon。**Laya Windows** 将同样的能力
移植到 **ONNX Runtime + DirectML**，可在**任意支持 DirectX 12 的显卡**（NVIDIA、AMD、Intel）上运行，
无需 CUDA，并附带面向阿拉伯语的评测基准。

这是 TypeSafe 商用 [Jev](https://typesafe.ai/) 模型（"System One" 类型决策模型）的开源、可自托管替代方案。

模型本身：对任意文本/JSON 状态一次前向计算即可返回 `choice`（分类）、`score`（评分）、`noul`（是/否）
三类问题的校准概率 —— 没有文本生成，也就没有幻觉风险。

## 安装

```bash
git clone https://github.com/Zuhair-01/laya-windows
cd laya-windows
pip install -r requirements.txt
python onnx_export.py --model convaiinnovations/laya-multilingual --out models/laya-multilingual.onnx
python demo/triage_demo.py
```

完整文档、对比表格与当前状态请见 [README.md](README.md)。

---

<sub>关键词：Laya Windows、Core ML Windows 替代方案、ONNX Runtime DirectML、开源类型决策模型、
Jev 开源替代品、本地文本分类、离线客服工单分类。</sub>
