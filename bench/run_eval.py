import json, time, sys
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

def eval_checkpoint(name, model_id):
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

if __name__ == "__main__":
    targets = sys.argv[1:] or ["multilingual"]
    catalog = {
        "multilingual": ("laya-multilingual", "convaiinnovations/laya-multilingual"),
        "english": ("laya", "convaiinnovations/laya"),
    }
    for t in targets:
        name, mid = catalog[t]
        eval_checkpoint(name, mid)
