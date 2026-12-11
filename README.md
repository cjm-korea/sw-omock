# ⚫ 오목 ⚪ (SW 개발도구 및 환경 기말 프로젝트)

15×15 오목 게임 (콘솔 + Streamlit 웹 앱)

## 실행 방법

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## 파일 구성
- `omok_utils.py`: 오목 게임 규칙 및 판정 로직
- `omok_main.py`: 콘솔 버전 오목 게임
- `app.py`: Streamlit 웹 버전 오목 게임
- `requirements.txt`: 의존성 패키지 (`streamlit`)

## 게임 규칙 (v1.0 기본 틀)
- 15×15 판에 흑과 백이 번갈아 한 개씩 돌을 놓는다.
- 가로 · 세로 · 대각선으로 5개를 먼저 이으면 승리한다.
- 흑 · 백 모두 3-3 금지: 한 번에 열린 3을 두 줄 만드는 자리에는 둘 수 없다.
- `[새 게임]`: 전적 유지, 먼저 둘 돌 다시 선택
- `[처음으로 돌아가기]`: 전적 0승부터 다시 시작

