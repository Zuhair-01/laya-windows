"""Export a Laya checkpoint (PyTorch/safetensors) to ONNX for Windows-native inference.

Usage:
    python onnx_export.py --model convaiinnovations/laya-multilingual --out models/laya-multilingual.onnx
"""
import argparse
from pathlib import Path

import torch
from transformers import AutoModel, AutoTokenizer


def export(model_id: str, out_path: str, seq_len: int = 128, opset: int = 18) -> None:
    tokenizer = AutoTokenizer.from_pretrained(model_id)
    model = AutoModel.from_pretrained(model_id)
    model.eval()

    dummy = tokenizer(
        "dummy input for graph tracing",
        return_tensors="pt",
        padding="max_length",
        truncation=True,
        max_length=seq_len,
    )

    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)

    torch.onnx.export(
        model,
        (dummy["input_ids"], dummy["attention_mask"]),
        str(out),
        input_names=["input_ids", "attention_mask"],
        output_names=["last_hidden_state"],
        dynamic_axes={
            "input_ids": {0: "batch", 1: "seq"},
            "attention_mask": {0: "batch", 1: "seq"},
            "last_hidden_state": {0: "batch", 1: "seq"},
        },
        opset_version=opset,
    )
    tokenizer.save_pretrained(out.parent / "tokenizer")
    print(f"Exported encoder to {out}")
    print("NOTE: the RL decision head (choice/score/noul projection) must be exported")
    print("separately from the checkpoint's rl_agent_config.json — see convert_head.py.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="convaiinnovations/laya-multilingual")
    ap.add_argument("--out", default="models/laya-multilingual.onnx")
    ap.add_argument("--seq-len", type=int, default=128)
    args = ap.parse_args()
    export(args.model, args.out, args.seq_len)
