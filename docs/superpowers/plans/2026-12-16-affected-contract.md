# Affected plan 계약 정비 실행 계획

Goal: #150의 기존 version 1 출력 계약과 그래프 검증 경계를 고정하고 consumer 고정 ref를 갱신한다.

- [x] toolkit: `version: 1` 계약 문서와 fixture 유지. `--validate-against-graph`로 중립 JSON 그래프의 모듈/의존성 일치를 검증한다. Gradle 추출은 consumer 소유다.
- [x] 정상/누락/추가 edge 및 잘못된 JSON 회귀 테스트 후 전체 verify_toolkit.sh 실행.
- [x] consumer: 별도 worktree에서 기존 Gradle drift 검사 실행, workflow ref 갱신과 참조 검사 수행, PR 생성.
- [x] 운영: 최근 CI job 증적 확인. 실제 full-suite와 선택 실행 동등성 증거가 없으면 승격하지 않고 필요한 관찰 기준을 기록한다.
- [x] 작업 기록: 현재 handoff를 이력과 분리하고 개선안 완료 항목 갱신. 두 저장소 PR에 검증 결과 기록.

운영 증적 한계: 동일 SHA full regression 대조 표본은 아직 확보되지 않아 required 승격은 보류한다. 관찰 기준·rollback을 계약과 consumer 문서에 기록했다.
