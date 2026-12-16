> 2026-12-16 상태: P0는 #152, 입력 타입 검증은 #154로 develop에 반영됐습니다. #150에서 기존 version 1 계약과 중립 그래프 검증을 정비합니다. 아래 표의 미등록 경로/타입 문제 설명은 수정 전 근거입니다.

# 구조 개선 실행안

검토일: 2026-12-15. 기준: 로컬 develop d46ef03, GitHub 조회 시 열린 Issue #150, 열린 PR 0개. 추적: #151. P0 구현은 `fix/151-unknown-path-fallback`에서 진행하며 나머지는 후속 개선 계획이다.

## 우선순위와 완료 기준

| 순서 | 개선 | 근거 | 완료 기준 |
|---|---|---|---|
| P0 | 혼합 미등록 경로에서 전체 테스트 선택 | catalog/planner.py는 selected가 비어 있을 때만 unknown-path 처리. src/a/main.py + unregistered/config.yml 재현에서 full_suite=False | 각 변경 경로의 매칭을 검사. 하나라도 미등록이면 전체 실행. 단독/혼합/always-full/역의존 회귀 검증 |
| P1 | 계획 JSON 계약 버전 고정 (#150) | consumer가 reason/full_suite/modules를 직접 소비 중 | schema_version 도입 및 호환 정책 문서화. consumer fixture로 기존/신규 계약 검증. 양쪽 전환 전 breaking change 금지 |
| P1 | 카탈로그 입력 타입 엄격화 | load_catalog에서 paths 문자열을 tuple로 변환하며 version=True도 1과 동등 취급 | 문자열 배열, 비어 있지 않은 문자열 id/command/profile, bool 아닌 정수 version 검증. 잘못된 입력은 일관된 ValueError |
| P1 | 카탈로그와 Gradle 그래프 드리프트 검증 (#150) | Issue에 persistence-jdbc 의존 누락의 실제 사례 기록 | Gradle 추출은 consumer 소유 유지. toolkit은 중립 그래프 검증 계약 검토. 누락 모듈/edge 실패 fixture와 consumer CI 증적 확보 |
| P1 | shadow에서 required로 승격하는 기준 확정 (#150) | Issue의 실제 PR 관찰 및 승격 판단이 미완료 | full suite와 선택 계획을 동일 SHA로 비교해 누락 0건 확인. 관찰 기간/표본 수/담당자/rollback을 문서화한 후 별도 승인으로 승격 |
| P2 | 작업 기록과 과거 평가 문서 정합성 | handoff에 이미 merged된 #129~#137의 진행중 설명 잔존. 기존 gap review는 코드 없는 상태를 전제 | handoff는 현재 작업만 남기고 과거는 이력 문서로 이동. gap review에 역사적 평가임을 표시하고 현재 증거로 별도 갱신 |
| P2 | 의존성 감사 실패의 후속 처리 | ci.yml pip-audit가 continue-on-error | 신규/기존 취약점 및 감사 도구 장애를 구분하고 담당자/처리기한 정의. 차단 전 경고 운영 결과 확인 |

## 실행 순서

1. #151에서 혼합 경로 누락을 먼저 수정한다. 미등록 경로를 무시하는 기능은 추가하지 않는다.
2. #150에서 책임 경계와 JSON 버전을 합의한다. ignored_paths는 문서 레인 선택과 중복되므로 실제 필요가 입증된 뒤 추가한다.
3. 카탈로그 입력 검증과 consumer drift 검사를 연결한다. toolkit에 Gradle 파서를 복제하지 않는다.
4. consumer shadow 증적을 축적하고 고정 ref 갱신 및 required 승격을 별도 변경으로 진행한다.
5. 기록 정합성과 감사 운영 정책을 정비한다.

## 검증 범위

현재 planner 문제는 로컬 Python 호출로 재현했다. 라이브 consumer 실행, Cloud 수집 및 shadow 승격은 이번 검토에서 검증하지 않았다. GitHub Issue의 closed 상태는 모든 운영 통합이 검증되었다는 뜻으로 해석하지 않는다. 생성 보고서와 ADR 인덱스는 수정하지 않았다.
