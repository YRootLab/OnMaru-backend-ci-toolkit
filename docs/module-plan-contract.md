# module-plan version 1 계약

관련 Issue: #150. 출력 버전 필드는 기존 `version: 1`을 유지한다. `schema_version` 별칭은 추가하지 않는다. consumer는 version이 정수 1인지 확인한 뒤 소비하고 알 수 없는 필드는 무시한다. 미지원 버전이나 CLI 비정상 종료 시 선택 실행을 하지 않고 consumer의 전체 테스트 정책으로 fallback한다.

출력: `version`(1), `full_suite`(boolean), `reason`(문자열), `modules`(ID 오름차순 배열). 모듈은 `id`, `paths`, `depends_on`, `test_command`, `resource_profile`을 포함한다. 명령 문자열을 shell eval로 실행하지 않는다.

reason: `unknown-diff`(변경 경로 없음), `always-full-path`(공통 경로, 최우선), `unknown-path`(하나라도 미등록), `affected`(등록 경로와 역방향 의존성). 앞의 세 가지는 전체 모듈을 반환한다. 순수 문서 변경의 레인 제외는 consumer가 담당한다. toolkit은 임의 ignored_paths를 도입하지 않는다.

`--validate-against-graph graph.json`은 계획 출력 전에 카탈로그와 추출 그래프의 전체 모듈 ID 및 직접 의존 집합을 비교한다. 그래프는 `{"version":1,"modules":{"api":["core"],"core":[]}}` 형식이다. 중복 JSON 키는 마지막 값으로 덮어쓰지 않고 거부한다. 잘못된 입력·누락·추가 edge는 stderr 진단 및 exit 2, stdout 없음으로 거부한다. Gradle settings/build 해석, 동적 의존 추출 한계와 그래프 최신성은 consumer 책임이다. toolkit에 Gradle 파서를 복제하지 않는다. consumer의 기존 Gradle drift 검사를 유지하며 중립 그래프 옵션은 다른 build system에도 사용할 수 있다.

기존 필드 삭제·타입/의미 변경은 새 major contract version과 consumer 전환이 필요하다. 추가 필드는 호환 가능하되 fixture와 문서를 함께 갱신한다. 기존 CLI exact JSON fixture가 version 1 wire contract를 고정한다.

## 운영 승격 판단

2026-12-16 확인한 backend develop은 자체 `compile-affected-plan.mjs`로 선택 테스트를 실행한다. 과거 shadow job을 그대로 승격하는 계획은 현재 상태와 맞지 않는다. Toolkit 변경만으로 required check/branch protection을 변경하지 않는다.

새 툴킷 planner를 실행 경로에 도입하기 전 같은 SHA의 full regression과 선택 계획을 비교한다. 최소 10개 Java 변경 PR에서 직접/역의존 변경, 삭제·rename, 공통 설정, 미등록 경로를 포함하고 mismatch 0건 및 full regression 실패/flake 악화 없음이 필요하다. 최소 1건이라도 누락이면 전체 실행으로 rollback한다. 이 표본은 정책상 최소 기준이며 통계적 성능 목표 달성 증거를 대신하지 않는다. 담당은 consumer CI 유지보수자다. 신규 required 승격은 이 증적 검토 후 별도 결정한다.
