# Handoff

Updated: 2026-12-16

## Current work

- #156 branch `fix/graph-duplicate-keys`: 그래프 JSON 중복 키 거부 완료. RED 2건, focused 18 passed, 전체 827 passed / coverage 93%, workflow security 4개 및 문서 검사 통과. #155 merged (`89211c1`), consumer #1001 merged (`d1881b2`), 양쪽 CI 통과 확인. #150 운영 대조 증적은 미완료.

- #150: `feature/150-plan-contract`. Existing `version: 1` is the plan wire version; do not add a duplicate schema_version field. New optional neutral graph validation retains consumer ownership of Gradle extraction. Contract: `docs/module-plan-contract.md`.
- Consumer #867: isolated `/tmp/onmaru-150-consumer`, branch `fix/867-toolkit-contract-ref`. Upgrade pinned refs to verified Toolkit `a1f6fdc`; keep existing consumer planner and Gradle drift check. No promotion without same-SHA full-regression evidence.
- #151 P0 merged via #152 (`fb0f669`); #153 input validation merged via #154 (`a1f6fdc`). Latest pre-merge verification: 813 tests, coverage 93%, CI success. Issues remain open pending explicit closure scope.
- Verification: canonical suite 824 passed / 93%, workflow security 4 workflows and live docs passed; additional CLI graph contract focused suite 16 passed. Consumer PR https://github.com/YRootLab/OnMaru-backend/pull/1001, 35 related tests and exact-pin integration 17 passed.
- Prior session history: `docs/work-history/2026-12-16-handoff.md`.
