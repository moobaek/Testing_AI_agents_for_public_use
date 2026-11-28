---
id: D104-astra
question_id: D104
domain: development-management
source: astra
title: 호출 경로가 누락된 개발 도구의 사용률 추정
origin: platform_all/factory_automation_mvp_web/claude/vcca-root-diagnosis-discovery-apply-2-20261110.md — 직접 파일을 읽는 경로가 중계 기록에 집계되지 않음
---
# D104 · 호출 경로가 누락된 개발 도구의 사용률 추정
- 조사: gpt-6.2-astra(high) · 2026-11-28 11:11 KST
- 질문 문서: queue/D104-tool-usage-observability.md

## 요약

[확립] 기록할 확률을 아는 호출은 역확률로 가중할 수 있다. 직접 파일을 읽는 경로가 수집기에 전혀 들어오지 않으면 이 보정만으로 전체 사용률을 식별할 수 없다.[1,2]  
[관행·제안] 도구를 쓸 기회가 있었던 작업을 분모로 잡고, 독립적으로 확인한 사용·미사용·미확인의 세 수를 함께 제시한다. 폐기 기준을 가로지르는 범위가 나오면 독립 관찰을 늘린다.[1,2,4]

## (a) 어느 시점에 무엇을 결정하는가

[관행·제안] 릴리스 검토 시점에 그 이전의 고정 관찰창을 닫는다. 단위는 ‘작업 × 도구 버전’ 한 쌍이다. 작업 명세상 그 도구가 제공되고 접근 권한이 있었는지를 먼저 정해 기회 집합 E를 만든다. 도구 자체의 로그로 E를 만들면 한 번도 호출하지 않은 작업을 분모에서 잃는다.[2,4]

[관행·제안] 목표량은 U=ΣᵢYᵢ/N이다. N=|E|는 적격 작업 수, Yᵢ는 해당 작업에서 중계 호출 또는 직접 읽기로 지정 기능을 한 번 이상 사용하면 1인 지표다. 단위는 사용 작업/적격 작업이다. 재시도 세 번은 한 작업이고, 내용이 같은 파일을 단순 인덱싱한 행위까지 사용으로 볼지는 관찰 전에 고정한다. 호출 빈도(호출/작업)는 별도의 목표량이다.[1,2]

[관행·제안] 결정에 쓸 수 있는 정보는 그때까지의 작업 등록부, 채널 가용 시간, 샘플러 설정 이력과 수집 마감까지 도착한 로그로 한정한다. 독립 작업 관찰은 평가용으로 봉인한다. 지연 도착을 누락과 구별할 마감 규칙도 기록한다.[1,3,4]

## (b) 표집·누락·선택 보존을 구별하는 계산

| 상황 | 추정과 적용 조건 |
|---|---|
| [확립] 포함확률을 아는 표본 | 모집단 작업 중 작업 i를 확률 πᵢ>0으로 독립 감사하고 사용 여부 Yᵢ를 완전히 확인하면 호르비츠–톰프슨(Horvitz–Thompson) 방식으로 Û=(1/N)Σ감사 Yᵢ/πᵢ를 쓴다. N은 등록부의 고정값이다. 층별 감사율이 다르면 각 작업의 πᵢ를 적용한다.[1,2] |
| [확립] 표집 단위가 추적 한 건 | OpenTelemetry의 보정 건수(adjusted count)는 유효 표집확률의 역수다. 서로 독립적으로 표집되는 한 작업의 호출 m개를 각각 pⱼ로 보존하면 그 작업을 적어도 한 번 볼 확률은 1−∏ⱼ(1−pⱼ)다. 한 추적에 속해 함께 뽑히는 스팬(span)에 이 독립식을 쓰거나 스팬 보정 합계를 사용자 수로 읽으면 단위가 달라진다.[1] |
| [확립·도출] 채널 전체 누락 | A개 작업은 사용 확인, B개는 독립적으로 미사용 확인, M=N−A−B개는 미확인이라 놓는다. 오분류가 없다면 A/N ≤ U ≤ (A+M)/N이다. 미확인 중 사용 비율 q를 가정한 민감도 곡선은 U(q)=(A+qM)/N, 0≤q≤1이다. 이 범위는 신뢰구간과 의미가 다르다.[1,2] |
| [관행·제안] 오류·지연 기준에 따른 선택 보존 | 정책·채널·버전별로 나누고 정상·빠른 호출도 양의 확률로 남기는 감사 표본을 별도로 둔다. 특정 부류만 결정적으로 보존하면 나머지의 π=0이다. 남은 로그에 단일 배수를 곱해 사라진 부류를 복원할 근거가 없다.[1,2] |

## (c) 보고된 수치와 전이 조건

[확립·측정] Google의 Dapper(2010) 초기 운영 정책은 후보 추적 1,024개당 평균 1개를 뽑았다. 논문은 고처리량 서비스에서의 경험으로 범위를 한정한다. 이는 사용률도, 저빈도 개발 도구에 권장되는 표집률도 아니다.[3]

[확립·계산 예] 독립 표집확률을 1/1,024로 가정하면 실제 호출이 10건이어도 하나도 보이지 않을 확률은 (1−1/1,024)¹⁰ ≈ 99.03%다. 전제는 10개의 독립 추적과 누락 없는 수집기다. 동일 추적 안의 하위 호출 열 건에는 적용할 수 없다.[1,3]

[논쟁·근거 공백] 개발 도구의 보편적 폐기 임계 사용률과 직접 읽기 비율의 전이 가능한 실측 범위는 찾지 못함. 드문 필수 작업의 가치는 사용 빈도에서 바로 정해지지 않으므로 다음 절의 기준은 검산용 선택이다.[2,3]

## (d) 공개 검증 재료

[관행] OpenTelemetry Demo의 공개 시험은 프런트엔드로 결제를 유도한 뒤 Jaeger·Prometheus·OpenSearch에 신호가 도착했는지 확인한다. 요청을 일으키는 쪽과 백엔드 조회가 분리되어 있어 독립 관찰을 설계할 출발점이다. 준비 요청은 최선 노력 방식이므로 구성된 요청 횟수 자체를 성공한 사용 횟수로 세지 않는다.[4]

[관행] 공개 코드의 라이선스는 Apache-2.0이다. 특정 리비전을 고정하고 실행기 쪽에서 요청 키·시각·실행 결과를 기록한 뒤 수집기 표본과 매칭하는 것이 재현안이다. 실제 개발 작업의 직접 읽기까지 독립 관찰한 정답과 표집된 접근 로그를 작업별로 결합해 배포한 자료는 찾지 못함.[4,5]

## (e) 폐기 결정이 뒤집히는 지점

[관행·재현 예] 비교 기준은 ‘중계에 보인 작업/N이 τ 미만이면 폐기’다. 대안은 상한이 τ 미만일 때만 폐기, 하한이 τ 이상이면 유지, 나머지는 감사 대기로 둔다. 다음은 공개 실측과 구별한 합성 보류 사례다. τ=10%로 고정하고 이전 릴리스에서 정한 규칙을 새 릴리스의 적격 작업 100개에 그대로 적용한다.[1,2,4]

| 독립 감사 직전 관측 | 기준선 | 민감도와 독립 정답 대조 |
|---|---|---|
| A=6, B=74, M=20개 | 6/100=6%이므로 폐기 | 가능한 사용률은 6~26%다. q=(10−6)/20=0.20이면 유지선에 닿는다. 독립 정답에서 미확인 20개 중 5개가 직접 사용이라면 실제 11/100이고 기준선의 폐기는 오류다. 제안 규칙은 감사 대기 후 유지한다.[1,2,4] |

[관행·반증] 실제 검증에서는 조정에 사용하지 않은 팀·기간을 통째로 남기고, 작업 ID별 독립 관찰을 먼저 잠근다. 그 뒤 직접 채널 제거, 확률 표집, 선택 보존을 각각 재생한다. 독립 정답상 유지 도구 중 잘못 폐기한 비율, 전체 도구 중 감사 대기 비율, 추가 관찰 작업 수를 함께 낸다. 정답이 제시한 범위 밖이면 분모·라벨·중복 제거 중 하나가 틀렸다. 모두 대기로 보내 얻은 낮은 오류율은 운영 개선의 증거로 세지 않는다.[1,2,4]

## 출처

[1] OpenTelemetry Authors · TraceState: Probability Sampling · 상시 규격, 발행연도 확인 못 함 · https://opentelemetry.io/docs/specs/otel/trace/tracestate-probability-sampling/  
[2] The R Journal · The R package NonProbEst for estimation in non-probability surveys · 2020 · https://journal.r-project.org/articles/RJ-2020-015/  
[3] Benjamin H. Sigelman 외 · Dapper, a Large-Scale Distributed Systems Tracing Infrastructure · 2010 · https://raw.githubusercontent.com/papers-we-love/papers-we-love/master/distributed_systems/dapper-a-large-scale-distributed-tracing-infrastructure.pdf  
[4] OpenTelemetry Authors · Telemetry Sanity Tests · 갱신형, 발행연도 확인 못 함 · https://raw.githubusercontent.com/open-telemetry/opentelemetry-demo/main/test/telemetry/README.md  
[5] OpenTelemetry Demo · Apache License, Version 2.0 · 라이선스 2004 · https://raw.githubusercontent.com/open-telemetry/opentelemetry-demo/main/LICENSE

## 우리 경우의 권고

| 권고 | 근거 출처 |
|---|---|
| [관행] 적격 작업 등록부에서 분모를 고정하고 작업 감사와 호출 표집을 구분한다. | [1](https://opentelemetry.io/docs/specs/otel/trace/tracestate-probability-sampling/), [2](https://journal.r-project.org/articles/RJ-2020-015/) |
| [관행] 직접 경로가 보이지 않는 도구는 폐기를 뒤집을 최소 추가 사용 작업 수를 표시한다. | [1](https://opentelemetry.io/docs/specs/otel/trace/tracestate-probability-sampling/), [2](https://journal.r-project.org/articles/RJ-2020-015/) |
| [관행] 봉인된 실행기 기록과 샘플러 결과를 작업 ID로 대조하고 잘못 폐기한 비율과 감사 비용을 같이 공개한다. | [3](https://raw.githubusercontent.com/papers-we-love/papers-we-love/master/distributed_systems/dapper-a-large-scale-distributed-tracing-infrastructure.pdf), [4](https://raw.githubusercontent.com/open-telemetry/opentelemetry-demo/main/test/telemetry/README.md) |
