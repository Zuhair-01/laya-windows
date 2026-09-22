# Contributing

Small, focused PRs preferred.

- **Bench results**: ran `python bench/run_eval.py` on your own GPU/CPU? Open a PR adding
  your numbers (hardware, provider, latency, accuracy) to `bench/results.json` — this is
  the highest-value contribution right now, real hardware diversity beats one machine's
  numbers.
- **Decision-head ONNX port**: see issue #1 — porting the RL projection head
  (`rl_agent_api.py` upstream) to run fully on DirectML instead of falling back to CPU.
- **Arabic dialect coverage**: `bench/eval_set.json` currently covers Syrian/Levantine
  phrasing. PRs adding Gulf, Egyptian, or MSA-heavy examples with labels welcome.
- Bug reports: include your GPU, driver version, and `python -c "import onnxruntime; print(onnxruntime.get_available_providers())"` output.
