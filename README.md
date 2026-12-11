# ⚫ 오목 ⚪ (SW 개발도구 및 환경 기말 프로젝트)

15×15 오목 게임 (콘솔 + Streamlit 웹 앱) — **기본 미션 ①② + 심화 A + 심화 B (100점) + 클린 아키텍처/MVC 리팩토링**

- **배포 URL**: https://sw-omockgit.streamlit.app
- **GitHub 저장소**: https://github.com/cjm-korea/sw-omock

## 실행 방법

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## 클린 아키텍처 + MVC 구조

```text
sw-omock/
├── omok/
│   ├── domain/
│   │   ├── rules.py             # 순수 오목 도메인 규칙 (외부 의존성 없음)
│   │   └── model.py             # OmokModel (게임 상태 보관)
│   ├── controller/
│   │   └── game_controller.py   # OmokController (유스케이스·규칙 조율)
│   └── view/
│       ├── console_view.py      # 콘솔 입출력 및 보드 포맷팅
│       └── streamlit_view.py    # Streamlit 웹 UI 렌더링 + 모바일 CSS
├── omok_utils.py                # 기존 블록 1~12 하위 호환 퍼사드
├── app.py                       # Streamlit 웹 진입점 (Composition Root)
├── omok_main.py                 # 콘솔 진입점 (Composition Root)
└── requirements.txt             # streamlit
```

## 구현 기능 (v2.1)
- **기본 틀 (`v1.0`)**: 시작 화면(흑·백 선공 선택), 15×15 버튼 판, 승패·무승부 판정, 전적 누적(`[새 게임]`) 및 초기화(`[처음으로 돌아가기]`), 게임 규칙 표시, 모바일 CSS
- **기본 미션 ① (`last-move`)**: 마지막 수 빨간 버튼(`type='primary'`) 강조 및 좌표/총 수 표시
- **기본 미션 ② (`undo`)**: `[무르기]` 버튼 (마지막 한 수 되돌리기 및 차례 복원, 종료/착수 전 비활성화)
- **심화 A (`rule-split`)**: 흑·백 분리 규칙 (흑 정확히 5목·3-3/장목 금지, 백 5목 이상·3-3 허용)
- **심화 B (`forbidden-mark`)**: 흑 차례 3-3·장목 금지 자리 `❌` 표시 및 클릭 비활성화 (백 차례 미표시)
- **리팩토링 (`refactor-mvc`, `v2.1`)**: Clean Architecture + MVC 패턴으로 Domain / Model / Controller / View 계층 분리
