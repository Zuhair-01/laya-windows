"""Dynamic int8 quantization of the exported ONNX encoder — the Windows equivalent
of the upstream repo's Core ML W8 palette variant, using onnxruntime's built-in
quantizer instead of Apple's compression toolchain.

Usage:
    python quantize.py --in models/laya-multilingual.onnx --out models/laya-multilingual.int8.onnx
"""
import argparse

from onnxruntime.quantization import QuantType, quantize_dynamic


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--in", dest="inp", required=True)
    ap.add_argument("--out", dest="out", required=True)
    args = ap.parse_args()

    quantize_dynamic(
        model_input=args.inp,
        model_output=args.out,
        weight_type=QuantType.QInt8,
    )
    print(f"Quantized model written to {args.out}")


if __name__ == "__main__":
    main()
