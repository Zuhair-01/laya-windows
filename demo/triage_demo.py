"""Interactive Arabic/English support-triage demo for Laya Windows.

    python demo/triage_demo.py
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from laya_windows.engine import LayaWindowsEngine  # noqa: E402

SAMPLES = [
    "السلام عليكم، دفعت الاشتراك مرتين بالخطأ، الرجاء استرجاع المبلغ الزائد اليوم",
    "The app keeps crashing when I open the videos, been happening since yesterday",
    "بدي اعرف شو الفرق بين باقة الشهر وباقة السنة",
]


def main() -> None:
    model_dir = Path("models")
    if not any(model_dir.glob("*.onnx")):
        print("No exported model found. Run:")
        print("  python onnx_export.py --model convaiinnovations/laya-multilingual --out models/laya-multilingual.onnx")
        return

    engine = LayaWindowsEngine.from_dir(str(model_dir))
    print(f"Execution provider: {engine.provider}\n")

    for text in SAMPLES:
        vec = engine.embed(text)
        print(f"> {text}")
        print(f"  embedding shape: {vec.shape}\n")

    print("Encoder is running on Windows via ONNX Runtime. Full choice/score/noul")
    print("decision output requires the decision-head port — see README Status section.")


if __name__ == "__main__":
    main()
