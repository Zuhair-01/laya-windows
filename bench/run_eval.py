import json, platform, sys, time
from datetime import date, timezone

import laya

QUESTIONS = {
    "department": {
        "type": "choice",
        "instructions": "Which department should handle this request?",
        "criteria": {
            "billing": "invoices, payments, refunds, duplicate charges",
            "technical": "bugs, login issues, app crashes, errors",
            "sales": "pricing, plans, discounts, new subscriptions",
            "other": "everything else, thanks, feedback",
        },
    },
    "urgency": {
        "type": "score",
        "instructions": "How urgent is this request?",
        "criteria": ["not urgent", "soon", "critical / cancel threat / blocking issue"],
    },
    "refund_requested": {
        "type": "noul",
        "instructions": "Does the user explicitly request a refund?",
    },
}
URGENCY_MAP = {"not_urgent": 0, "soon": 1, "urgent": 2}

with open("eval_set.json", encoding="utf-8") as f:
    data = json.load(f)

def hardware_label():
    try:
        import onnxruntime as ort
        provider = ort.get_available_providers()[0]
    except Exception:
        provider = "pytorch-cpu"
    return f"{platform.system()} / {provider}"


def eval_checkpoint(name, model_id, rows_out):
    print(f"\n=== {name} ({model_id}) ===")
    agent = laya.load(model_id)
    correct_dept = correct_urg = correct_refund = 0
    lang_stats = {}
    total_time = 0.0
    for row in data:
        t0 = time.perf_counter()
        result = agent.predict(row["text"], QUESTIONS)
        dt = time.perf_counter() - t0
        total_time += dt

        pred_dept = result["answers"]["department"]["choice"]
        pred_urg_raw = result["answers"]["urgency"]
        pred_refund = result["answers"]["refund_requested"]["noul"] if "noul" in result["answers"]["refund_requested"] else result["answers"]["refund_requested"].get("value")

        dept_ok = pred_dept == row["label_department"]
        # score answer format may be ordinal index or label; handle both
        pred_urg_idx = pred_urg_raw.get("score", pred_urg_raw) if isinstance(pred_urg_raw, dict) else pred_urg_raw
        urg_ok = None
        try:
            urg_ok = int(round(float(pred_urg_idx))) == URGENCY_MAP[row["label_urgency"]]
        except Exception:
            urg_ok = False
        refund_ok = bool(pred_refund) == row["label_refund"]

        correct_dept += dept_ok
        correct_urg += urg_ok
        correct_refund += refund_ok

        st = lang_stats.setdefault(row["lang"], {"n": 0, "dept": 0, "urg": 0, "refund": 0})
        st["n"] += 1
        st["dept"] += dept_ok
        st["urg"] += urg_ok
        st["refund"] += refund_ok

        flag = "OK " if dept_ok else "X  "
        print(f"{flag}[{row['lang']}] id={row['id']:>2} dept:{pred_dept:<10}(want {row['label_department']:<10}) urg_raw={pred_urg_raw} refund={pred_refund}")

    n = len(data)
    print(f"\n--- {name} summary ---")
    print(f"department acc: {correct_dept}/{n} = {correct_dept/n:.0%}")
    print(f"urgency acc:    {correct_urg}/{n} = {correct_urg/n:.0%}")
    print(f"refund acc:     {correct_refund}/{n} = {correct_refund/n:.0%}")
    print(f"avg latency:    {total_time/n*1000:.1f} ms/decision (all 3 questions)")
    for lg, st in lang_stats.items():
        print(f"  [{lg}] n={st['n']} dept={st['dept']}/{st['n']} urg={st['urg']}/{st['n']} refund={st['refund']}/{st['n']}")

    hw = hardware_label()
    today = date.today().isoformat()
    ms = round(total_time / n * 1000, 1)
    rows_out.append({"checkpoint": name, "lang": "all", "metric": "department_acc", "value": f"{correct_dept}/{n}", "pass": correct_dept / n >= 0.8, "n": n, "hardware": hw, "date": today})
    rows_out.append({"checkpoint": name, "lang": "all", "metric": "urgency_acc", "value": f"{correct_urg}/{n}", "pass": correct_urg / n >= 0.8, "n": n, "hardware": hw, "date": today})
    rows_out.append({"checkpoint": name, "lang": "all", "metric": "refund_acc", "value": f"{correct_refund}/{n}", "pass": correct_refund / n >= 0.8, "n": n, "hardware": hw, "date": today})
    rows_out.append({"checkpoint": name, "lang": "all", "metric": "latency_ms_per_decision", "value": ms, "pass": ms < 200, "n": n, "hardware": hw, "date": today})
    for lg, st in lang_stats.items():
        rows_out.append({"checkpoint": name, "lang": lg, "metric": "department_acc", "value": f"{st['dept']}/{st['n']}", "pass": st["dept"] / st["n"] >= 0.8, "n": st["n"], "hardware": hw, "date": today})


if __name__ == "__main__":
    targets = sys.argv[1:] or ["multilingual"]
    catalog = {
        "multilingual": ("laya-multilingual", "convaiinnovations/laya-multilingual"),
        "english": ("laya", "convaiinnovations/laya"),
    }
    rows_out = []
    for t in targets:
        name, mid = catalog[t]
        eval_checkpoint(name, mid, rows_out)

    from pathlib import Path
    out_path = Path(__file__).resolve().parent.parent / "docs" / "results.json"
    existing = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else []
    existing.extend(rows_out)
    out_path.write_text(json.dumps(existing, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nWrote {len(rows_out)} rows to {out_path}")
