<p align="center">
  <img src="assets/banner.svg" alt="Laya Windows" width="100%" />
</p>

<h1 align="center">Laya Windows</h1>
<p align="center"><b>토큰 생성 없는 타입 기반 결정 모델 — macOS 전용 Core ML에서 ONNX Runtime + DirectML로 이식하여 모든 Windows PC에서 실행 가능.</b></p>
<p align="center">영문 전체 문서: <a href="README.md">README.md</a></p>

---

## 프로젝트 배경

[`laya-coreml`](https://github.com/mizorewww/laya-coreml)은 [Laya](https://github.com/NandhaKishorM/laya)
모델을 Apple Neural Engine으로 이식한 프로젝트로, macOS + Apple Silicon에서만 동작합니다.
**Laya Windows**는 동일한 아이디어를 **ONNX Runtime + DirectML**로 이식하여, CUDA 없이도
**모든 DirectX 12 GPU**(NVIDIA, AMD, Intel)에서 실행되며, 아랍어 전용 평가 벤치마크도
포함합니다.

TypeSafe의 상용 모델 [Jev](https://typesafe.ai/)(동일한 "System One" 타입 결정 카테고리)에
대한 오픈소스·셀프호스팅 대안입니다.

이 모델은 임의의 텍스트/JSON 상태에 대해 단 한 번의 forward pass로 타입 지정 질문
(`choice`, `score`, `noul`)에 보정된 확률값으로 답합니다 — 텍스트 생성이 없으므로 환각도
발생하지 않습니다.

## 설치

```bash
git clone https://github.com/Zuhair-01/laya-windows
cd laya-windows
pip install -r requirements.txt
python onnx_export.py --model convaiinnovations/laya-multilingual --out models/laya-multilingual.onnx
python demo/triage_demo.py
```

전체 비교표와 프로젝트 현황은 [README.md](README.md)를 참고하세요.

---

<sub>키워드: Laya Windows, Windows용 Core ML 대안, ONNX Runtime DirectML, 오픈소스 타입 결정
모델, Jev 오픈소스 대안, 로컬 텍스트 분류, 오프라인 고객지원 티켓 분류.</sub>
