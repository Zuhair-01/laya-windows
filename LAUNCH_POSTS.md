# Launch posts — draft, not yet published

Nothing here has been posted. Requires Rube MCP + Reddit OAuth connected (reddit-automation
skill) before any of this can actually go out. Review and edit before approving a send.

No performance numbers are claimed anywhere below — the bench run hasn't landed real numbers
yet. Once it does, these can be updated with real figures, not before.

---

## r/LocalLLaMA

**Title:** Ported Laya (the "typed decision" model, non-generative classifier) off Apple-only Core ML onto Windows/DirectML

**Body:**
Wanted a small local classifier model that doesn't hallucinate for routing/triage work, and
kept running into the same wall: the only accelerated build of Laya (a non-generative
typed-decision model that answers `choice`/`score`/`yes-no` in one forward pass) is
`laya-coreml`, and it's Apple Silicon only. No Windows path.

So I ported it: ONNX Runtime + DirectML, runs on any DX12 GPU (NVIDIA/AMD/Intel), no CUDA
needed. Also added an Arabic evaluation benchmark since the original never tested
non-English.

Repo: https://github.com/Zuhair-01/laya-windows
Live results page (updates as real benchmark runs land, no hardcoded numbers): https://zuhair-01.github.io/laya-windows/

Status is in the README as-is. Encoder's ported, the RL decision-head still falls back to
CPU/PyTorch while I finish that piece (issue #1). If you hit this same Mac-only wall, a star
helps others find it, and PRs on the decision-head port are genuinely welcome.

---

## r/MachineLearning

**Title:** [P] Windows/DirectML port of Laya, a non-autoregressive "typed decision" model (open alternative to TypeSafe's Jev)

**Body:**
Laya (from Convai Innovations) and TypeSafe's Jev are both in a category some are calling
"System One models". Instead of generating text, they answer typed questions (categorical
choice, ordinal score, boolean) in a single forward pass with calibrated probabilities.
Jev is closed and API-only; Laya is open-weight, but the only accelerated port
(`laya-coreml`) only runs on Apple Neural Engine.

Wrote a Windows port using ONNX Runtime + DirectML instead, so it's usable on any DX12 GPU.
Included a benchmark harness (department routing, urgency scoring, refund-intent detection,
Arabic + English) since I wanted real numbers before making any claims. Results publish to
a live page as they land, not hardcoded into the README.

https://github.com/Zuhair-01/laya-windows

Curious if anyone's compared non-generative classifiers like this against fine-tuned BERT
heads for similar triage tasks — that's the actual open question I haven't settled, would
value input more than stars here.

---

## r/opensource

**Title:** Made the Apple-only Core ML AI decision model buildable on Windows (Apache-2.0)

**Body:**
Kept seeing this pattern: a genuinely useful open-weight AI project, gated behind Apple
Silicon because the only accelerated port targets Core ML. `laya-coreml` (a non-generative
typed-decision model) was one of these — solid project, Mac/Apple Silicon only.

Ported the same idea to ONNX Runtime + DirectML so it runs on regular Windows hardware.
Apache-2.0, same license lineage as upstream, full attribution in NOTICE.

Also added translated READMEs (10 languages) and a live benchmark results page since I
wanted the numbers to be checkable, not just claimed.

https://github.com/Zuhair-01/laya-windows

Open to PRs. The decision-head ONNX port (still falls back to CPU) is the main thing left,
tracked in issue #1. If this saves you the same Mac-only wall I hit, a star helps the next
person searching find it.

---

## r/selfhosted

**Title:** Self-hosted alternative to TypeSafe's Jev (typed-decision AI), runs on your own Windows GPU

**Body:**
Routing/triage tasks (which support ticket goes where, is this urgent, is this a refund
request) are exactly the kind of thing people end up sending to a paid LLM API: per-token
cost, data leaves the box, for a decision that's really just "pick one of four categories."

TypeSafe's Jev productized this pattern as a commercial API. This is the self-hosted route:
open weights (Laya, from Convai Innovations), running via ONNX Runtime + DirectML on
Windows, any DX12 GPU. No cloud dependency, nothing leaves your network.

https://github.com/Zuhair-01/laya-windows

---

## r/Windows

**Title:** An open-source AI model that actually targets Windows natively (DirectML), not just "runs on Windows via WSL"

**Body:**
Most local-AI projects target Mac (Core ML) or Linux/CUDA first and Windows support is an
afterthought. This one flips that. It's a Windows-first port of an open decision-making AI
model, using DirectML (built into Windows, works on any GPU vendor) instead of requiring
CUDA or a Mac.

https://github.com/Zuhair-01/laya-windows

---

## r/programming

**Title:** Porting an Apple Neural Engine model to Windows: ONNX Runtime + DirectML instead of Core ML

**Body:**
Technical writeup-adjacent: `laya-coreml` ports a typed-decision AI model to Apple's Neural
Engine. I wrote the equivalent for Windows: ONNX export of the encoder, a DirectML execution
provider (GPU-vendor-agnostic, unlike CUDA), and dynamic int8 quantization via onnxruntime.
Repo includes the export/quantize scripts if that's useful as a reference for porting other
HF models off Core ML onto Windows.

https://github.com/Zuhair-01/laya-windows

---

## Hacker News — Show HN

**Title:** Show HN: Laya Windows – open-source, self-hosted alternative to TypeSafe's Jev

**Body:**
Jev (TypeSafe, launched last week) is a commercial "System One" model. Instead of
generating text, it answers typed questions (choice/score/yes-no) with calibrated
probabilities in one forward pass. Same category as Laya, an open-weight model from Convai
Innovations, whose only existing accelerated port (`laya-coreml`) is Apple Silicon only.

I ported it to Windows: ONNX Runtime + DirectML (works on any DX12 GPU, no CUDA needed),
plus a benchmark harness so any accuracy/latency claims are checkable, not just stated.
Results publish to a live page as real runs land.

https://github.com/Zuhair-01/laya-windows

Still open: the RL decision-head currently falls back to CPU/PyTorch rather than running
fully on DirectML. Documented as open work, not hidden.

---

## Arabic communities (r/arabs, dev.to, local forums)

**Title (EN):** Built the first Arabic-tested port of an open "typed decision" AI model for Windows

**Title (AR):** أول نسخة تدعم العربية رسميًا من نموذج قرارات الذكاء الاصطناعي المفتوح المصدر — لويندوز

**Body (AR):**
معظم أدوات الذكاء الاصطناعي المحلية إما تحتاج ماك أو ما بتدعم العربية أصلاً بشكل موثّق.
هاد المشروع: نسخة ويندوز من نموذج Laya (نموذج "قرارات نوعية" بدون توليد نص، يعني ما في
هلوسة) مع بنش مارك مخصص للعربية للتأكد إنه فعلاً شغال منيح، مش بس بيدعي هيك.

https://github.com/Zuhair-01/laya-windows
النسخة العربية الكاملة: https://github.com/Zuhair-01/laya-windows/blob/main/README.ar.md
