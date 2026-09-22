"""ONNX Runtime inference engine for Laya on Windows.

Uses DirectML when available (works on any DX12 GPU — NVIDIA, AMD, Intel),
falling back to CPU. This is the Windows-native equivalent of the upstream
Core ML / Apple Neural Engine execution provider.
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np
import onnxruntime as ort
from transformers import AutoTokenizer


def _pick_provider() -> str:
    available = ort.get_available_providers()
    if "DmlExecutionProvider" in available:
        return "DmlExecutionProvider"
    if "CUDAExecutionProvider" in available:
        return "CUDAExecutionProvider"
    return "CPUExecutionProvider"


@dataclass
class LayaWindowsEngine:
    model_path: str
    tokenizer_path: str
    seq_len: int = 128

    def __post_init__(self) -> None:
        provider = _pick_provider()
        self.provider = provider
        self.session = ort.InferenceSession(self.model_path, providers=[provider])
        self.tokenizer = AutoTokenizer.from_pretrained(self.tokenizer_path)

    def embed(self, text: str) -> np.ndarray:
        enc = self.tokenizer(
            text,
            return_tensors="np",
            padding="max_length",
            truncation=True,
            max_length=self.seq_len,
        )
        outputs = self.session.run(
            None,
            {
                "input_ids": enc["input_ids"].astype(np.int64),
                "attention_mask": enc["attention_mask"].astype(np.int64),
            },
        )
        return outputs[0]

    @classmethod
    def from_dir(cls, model_dir: str, seq_len: int = 128) -> "LayaWindowsEngine":
        d = Path(model_dir)
        onnx_files = list(d.glob("*.onnx"))
        if not onnx_files:
            raise FileNotFoundError(f"No .onnx file in {model_dir} — run onnx_export.py first")
        return cls(str(onnx_files[0]), str(d / "tokenizer"), seq_len=seq_len)
