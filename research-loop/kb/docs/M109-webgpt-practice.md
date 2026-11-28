---
id: M109-webgpt-practice
question_id: M109
domain: manufacturing-processes
source: webgpt-practice
title: 4단 압연의 패스별 하중과 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — FOUR_HIGH_ROLLING 행의 공정 모델·실측 연결 한계
---
# M109 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M109 연구 보고서 — 현장 실무·표준·벤더 관점에서 본 다단 열간 스트립 압연의 두께와 하중 모델

- 조사일: 2026-11-29
- 범위: 제철소 열간 평판 스트립 압연의 대표 두께, 총 압연 분리력, 패스 사이 온도 및 유틸리티. 냉간 압연, 포일, 배터리 전극 캘린더링, 분말 압밀, 고무/도료 닙은 별도의 재료법칙과 검증범위를 필요로 하는 후속 대상이다.
- 조사 방식: 일반 채팅에서 GitHub 기존 보고서 읽기 및 공개 웹 검색. Deep Research 미사용.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M109/webgpt.md (읽은 blob SHA 782290cf2e5a64e7f234a38109718ffbf83a38d4). 기존 보고서의 Sims·Hitchcock·슬래브 모델·Zhao/Yao/Munther/Zambrano 데이터 조사 전체를 다시 쓰지 않고, 본문에서는 산업의 제어 방식, 계측기 사양, 계약 공차, 산업 파트너 공동 실험과 운전 장부를 추가한다. 수식 연결에 꼭 필요한 일부 원전을 중복 인용한다.
- 표시: **[확립]** 물리법칙·정의·공인 표준의 확인된 범위; **[관행]** 산업 사례 또는 벤더가 실제로 제공하는 방식(전 산업의 보편 관행이라는 뜻은 아님); **[조건부]** 특정 실험·설비·가정에 국한; **[제안]** 우리 엔진용 선택, 수치 설계 또는 검증 계획; **not found**는 이번 검색에서 요청 수준의 공개 근거를 찾지 못했다는 뜻이다.
- 내부 공통 엔진의 물리 시간, 단위, 상태 소유권, 복원 및 재실행 기능은 02-COMMON-ENGINE-BRIEF.md에 따른 설계 맥락이며 외부 실증 결과가 아니다.

## 0. 핵심 판정: 산업은 단일 압연식을 운전하지 않는다

**[제안] 우선 채택: 계측으로 교정하는 gaugemeter(압연기 탄성 변위식) + 유동응력·롤 접촉 기반 하중 계산 + 재료 이력/열수지 + 별도 AGC(자동 두께 제어) 및 온라인 보정 모듈.** 마찰이 조정 가능한 레버이면 Coulomb–전단한계 모델을 별도로 활성화한다. 물리 계산기, 센서 추정, 제어기, 학습기를 하나의 역산식으로 섞지 않는다.

이유는 실제 열간 압연기의 셋업 계산, 롤 하중 피드백, 두께 모니터, 이송 추적이 서로 다른 역할을 수행하기 때문이다. Kawasaki Steel의 Imae, Nomura, Miyoshi (1997), Kawasaki Steel Technical Report No.37, pp.59–64, §3.2 및 Fig.6–7은 복합 AGC를 보고한다. Primetals는 공정 자동화에서 재료 추적, 열·압력 분포, 하중 보상과 소재 변형저항의 적응 모델을 제공한다고 설명한다. SSAB Raahe와 Oulu 대학의 공동 연구는 셋업과 가상 압연 자동화를 분리하고 실제 산업 하중과 비교했다. https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.37/e37-059-064.pdf ; https://www.primetals.com/en/portfolio/solutions/hot-rolling/automation/hot-strip-mill-automation/ ; https://doi.org/10.1016/j.jmsy.2025.03.018

| 항목 | 실무 관점의 판단 | 근거 URL |
|---|---|---|
| 압연력과 두께 | 조건부 채택. 가압 전 갭·강성·실측 하중·실측 출측 두께를 구별 | https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.37/e37-059-064.pdf ; https://doi.org/10.1016/j.jmsy.2025.03.018 |
| 열간 유동응력 | 강종별 고온 압축/평면변형 시험과 이력 전달, 온라인 보정 계수 별도 | https://dsi-gleeble.github.io/desc_and_specs/plane_strain.html ; https://doi.org/10.1016/j.matdes.2026.115694 |
| 롤 편평화 및 마찰 | Hitchcock은 빠른 근사; 형상·윤활 변경 시 다른 모델이 필요할 수 있음 | https://doi.org/10.1115/1.4043575 ; https://www.jstage.jst.go.jp/article/isijinternational/55/3/55_632/_html/-char/en |
| 실측의 가용성 | 산업 스탠드 하중 공개 사례 있음. 중간 두께를 실제로 측정하지 않는 사례도 있음 | https://doi.org/10.1016/j.jmsy.2025.03.018 |
| 표준의 역할 | 제품 공차·시험기 교정·적합성 판정은 표준으로 정하되 압연 모델 정확도 자체를 보증하지 않음 | https://committee.iso.org/standard/59320.html?browse=ics ; https://www.iso.org/standard/72572.html ; https://www.iso.org/standard/70137.html |
| 물리 검증 상태 | 미승인. 독립 입력·패스별 공동 실측·불확도·미사용 검증 결과를 모두 충족하는 공개 기록 **not found** | https://doi.org/10.1016/j.jmsy.2025.03.018 ; https://doi.org/10.1016/j.matdes.2026.115694 |

## 1. 현장 공정 경계 및 계측 계약 (질문 a)

### 1.1 작업물–설비–센서의 경계

[제안] 동일 코일 또는 시험편의 길이 좌표를 추적하며 한 패스를 입측 측정 위치 → 물림 → 롤 닙 → 하중 해방 후 출측 측정 위치로 정의한다. 다음 스탠드까지의 이송, 로퍼 장력, 분무, 공랭을 별도 구간으로 둔다. 역전압연은 동일 설비 ID라도 패스 방향과 패스 번호가 바뀐다. 재료 온도는 물리 시간으로 업데이트하며 게임 이벤트 시간이나 물류 판의 틱을 접촉시간으로 대신하지 않는다.

[관행] Primetals가 제시하는 핫스트립밀 자동화에는 재료 추적 및 두께·형상 관련 하중 보상이 포함된다. Kawasaki Steel 사례에서는 F4–F7의 X선 두께계와 각 사상 스탠드의 유압 갭 제어를 활용한다. 따라서 모든 공장에서 모든 패스의 실제 두께를 얻을 수 있다고 가정하지 않는다. https://www.primetals.com/en/portfolio/solutions/hot-rolling/automation/hot-strip-mill-automation/ ; https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.37/e37-059-064.pdf

| 변수(전 두께 기준) | 단위 및 실제 측정 경로 | 엔진 데이터 계약(제안) | 출처 |
|---|---|---|---|
| 입측 두께 H, 출측 h | m, 원시 mm; X선/방사선 비접촉 계측, 시험편은 냉각 후 독립 측정 가능 | 동일 소재 위치, 실제/목표/역산 여부, 측정 온도, 중앙 또는 폭 평균 | https://www.thermofisher.com/order/catalog/product/kr/ko/115064 ; https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.37/e37-059-064.pdf |
| 갭 S | m; 위치계와 무부하 환산 영점, HGC 실위치 | 명령 S_cmd, 계측 S_act, 부하 보정 전 기준 S_0, 제어기 역산 두께를 구별 | https://www.acin.tuwien.ac.at/file/publications/cds/pre_post_print/prinz2019.pdf ; https://doi.org/10.1016/j.jmsy.2025.03.018 |
| 힘 F | N; 양측 롤 힘 로드셀 | 구동측 DS·조작측 OS, 영점, 센서 범위, 굽힘/예압 보정 정의. 합산 힘을 양 롤에 대해 두 번 더하지 않음 | https://www.abb.com/global/en/areas/automation/measurement-analytics/force-measurement/roll-force/rollforce-load-cells-pfvl141 |
| 속도 v 및 회전수 n | m/s, rpm; 레이저 실제 표면속도 및 엔코더 | 실제 소재속도와 명목 롤 주변속도, 계산 속도를 분리; 진행 방향·시각·설치 거리 | https://www.polytec.com/en/velocimetry/products/prospeed-lsv-2100-laser-surface-velocimeter |
| 작업롤 R | m; 연삭 및 교체 후 직경 이력 | 실제 무부하 반경, 유효 편평화 반경, 롤 ID 및 조합 | https://doi.org/10.1016/j.jmsy.2025.03.018 |
| 장력 σ_in, σ_out | Pa; 인장력/단면적, 로퍼로 제어 | 추정 장력과 독립 측정 구별, 유효 단면적 기록 | https://doi.org/10.1016/j.jmsy.2025.03.018 |
| 온도 T | K; 방사온도계(표면), 열전대(시험편 내부) | 방사율, 스케일·수막, 위치, 표면/중앙/두께평균 구분 | https://doi.org/10.1016/j.jmsy.2025.03.018 ; https://doi.org/10.1016/j.matdes.2026.115694 |
| 유동응력 σ_eq | Pa; 고온 압축/평면변형 하중–변위–온도 시험 | 강종·로트, 시험 변형률 convention, 변형률속도, 실제 온도, 마찰·배럴링 보정, 이력 | https://anyconnect.gleeble.com/knowledge-center/testing-types/compression ; https://dsi-gleeble.github.io/desc_and_specs/plane_strain.html |
| 물·전력 | m³/s, Pa, K, W, N·m; 유량계, 압력계, 온도, 모터 전력/토크 | 스트립 냉각·롤 냉각·윤활·디스케일링 별도, 순환 유량과 보충수 별도 | https://www.primetals.com/en/portfolio/solutions/hot-rolling/hot-strip-mill/strip-cooling-technology/ ; https://eur-lex.europa.eu/eli/dec_impl/2022/2110/oj/eng |

[확립, 질량보존] 밀도 ρ[kg/m³], 폭 w[m], 소재 길이 l[m], 속도 v[m/s]라면 정상부에서는 다음과 같다. 산화 손실과 폭 퍼짐을 생략한 조건이며, 변할 경우 별도 보존항을 추가해야 한다. 실무 스탠드 사이 질량유량 제어의 적용 사례: https://doi.org/10.1016/j.jmsy.2025.03.018 .

$$
\dot m=\rho_{\rm in} w_{\rm in}H v_{\rm in}
=\rho_{\rm out}w_{\rm out}h v_{\rm out}\quad[\mathrm{kg/s}],
\qquad
m=\rho whl.
$$

$$
v_R=2\pi R n/60,\qquad s_f=\frac{v_{\rm out}-v_R}{v_R},\qquad
r=\frac{H-h}{H}.
$$

선진율 s_f의 분모는 롤 속도, 압하율 r의 분모는 입측 두께. 둘은 무차원. 전후 속도에서 h를 역산했다면 같은 속도 신호로 검증되는 독립 두께가 아니다. 속도계 실제 표면속도 계측 및 이론 참고: https://www.polytec.com/en/velocimetry/products/prospeed-lsv-2100-laser-surface-velocimeter ; https://www.acin.tuwien.ac.at/file/publications/cds/pre_post_print/prinz2019.pdf .

### 1.2 두께계: 제품 사양과 검증 불확도는 다르다

[관행] Thermo Scientific RM 215 HM의 제품 설명은 열간 스트립의 최대 73 mm(강 기준) 두께 범위와 온도·합금 밀도 보정을 안내한다. 데이터시트의 고속 측정 사양은 0.5 ms이다. 실제 측정은 두께 및 프로파일의 계측 경로와 주사 방식에 영향을 받는다. https://www.thermofisher.com/order/catalog/product/kr/ko/115064 ; https://documents.thermofisher.com/TFS-Assets/CAD/Specification-Sheets/RM215HM-2014.pdf

[확립, 단일 에너지·균일 소재라는 이상화] 방사선 투과 두께의 간단한 관측 모형은 다음처럼 쓸 수 있다.

$$
I=I_0\exp[-\mu_m\rho h],\qquad h=-\ln(I/I_0)/(\mu_m\rho).
$$

I, I_0는 동일 적분 시간·검출기 조건의 투과/기준 신호, μ_m[m²/kg]은 질량 감쇠계수. 이 식은 관측 모형의 단순화이지 Thermo 실제 제품 보정 알고리즘의 공개 명세가 아니다. 제조사 설명에서 온도·합금 보정 필요성을 확인할 수 있으며, 실제 다에너지 스펙트럼 교정 계수는 **not found**. https://www.thermofisher.com/order/catalog/product/kr/ko/115064

Thermo SIPRO의 공개 사양은 폭 0.5–2.8 m, 온도 600–1200 °C, 빠른 프로파일 계측 10 ms 및 대표 방사계 잡음 2σ 기준 명목 두께의 ±0.2%(10 ms, 두께·적분 조건에 의존)를 제시한다. 예컨대 3 mm에서 계산한 잡음 항은 ±0.006 mm이다. 이 값은 전체 교정 확장불확도가 아니고 다른 제품이나 장비에 전용할 수도 없다. 실제 패스 측정 시 편향·스케일·기하·드리프트·신호 동기 항까지 확인해야 한다. https://www.thermofisher.com/order/catalog/product/SIPRO

[관행] Polytec ProSpeed LSV-2100은 비접촉 표면속도, 방향 및 정지 상태 검출을 제공하며 명목 범위 최대 ±7700 m/min(약 ±128.3 m/s), 작업거리 최대 3 m, 측정 깊이 최대 200 mm를 안내한다. 이는 제품 구성에 따른 사양이며 실제 압연 라인의 속도 불확도는 **not found**. https://www.polytec.com/en/velocimetry/products/prospeed-lsv-2100-laser-surface-velocimeter

### 1.3 힘: 정격 기준 오차를 측정값 기준 오차로 오인하지 말 것

ABB Pressductor의 PFVL141 계열 사양(제조사 공개 표)은 다음과 같다. 서로 다른 제품 계열의 등급과 성능을 합치지 않는다. https://www.abb.com/global/en/areas/automation/measurement-analytics/force-measurement/roll-force/rollforce-load-cells-pfvl141

| ABB 공개 사양 | 값 | 해석 |
|---|---:|---|
| PFVL141x 정확도 등급 | ±0.5% F_nom | 정격 하중이 분모 |
| 선형성 | ±0.5% F_nom | 정격 하중이 분모 |
| 히스테리시스 | ≤0.2% F_nom | 상승/하강 하중 차이에 관련 |
| 반복성 | ±0.1% F_nom | 반복성 항, 모든 오차와 동일하지 않음 |
| 교정 오차 | 0.1% | 해당 제품표 기준; 불확도 증명서 아님 |
| 보상 온도 | +20~+80 °C | 계측기 온도, 소재 온도 아님 |
| 운전 온도 | −10~+90 °C | 제품 운전 가능 범위 |
| 영점·감도 온도 드리프트 | 각각 ≤±0.01%/°C | 온도 변화에 관한 사양 |
| PFVL141C 정격 종류 | 1.6~60 MN | 센서 선택 범위 |
| PFVL141V 정격 종류 | 0.63~56 MN | 센서 선택 범위 |

[관행] ABB의 중국 압연공장 사례는 54개의 직사각형 셀(3.1–25 MN)과 12개의 원형 셀(3.1/4 MN)을 공급한 것으로 보고한다. 하중이 셀을 지나도록 배치하고 불필요한 측력·비틀림을 피하도록 계측 위치를 정하는 것이 중요하다. 벤더의 개선 효과 주장은 독립 블라인드 모델 검증이 아니다. https://new.abb.com/news/detail/99550/chinese-rolling-mill-improves-productivity-and-cuts-waste-with-abb-load-cells ; https://www.abb.com/global/en/areas/automation/measurement-analytics/force-measurement/roll-force/rollforce-load-cells-pfvl141

[제안] 두 개의 가상 16 MN 정격 셀을 예로 들면 각 ±0.5% F_nom = ±80 kN, 등급의 단순 최악합은 ±160 kN이다. 총 관측 하중이 10 MN일 때는 관측값의 1.6%에 해당한다(산술 예시; 공장 실측 불확도 아님). 등급 내 오차의 분포나 두 셀의 상관성이 확인되지 않으면 정규분포의 독립 표준편차로 간주하여 RSS하지 않는다. 영점/굽힘 보정값 F_bg를 정의한다면 F=F_DS+F_OS−F_bg로 계산하되, 이미 보정된 장비 출력에는 재차 빼지 않는다. 불확도는 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty 및 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty 에 따른 별도의 계측 원장으로 확보한다.

### 1.4 고온 유동응력: 시험기의 실무 조건

[관행] Gleeble의 압축 시험 설명은 고온에서 하중–변위와 온도를 제어하고 기록하는 접근을 안내한다. 평면변형 모듈은 시편과 공구의 기하, 마찰 감소 방법, 끝단의 온도 분포에 관한 제약을 명시한다. 다중 패스 시험과 응력완화 시험도 제공한다. https://anyconnect.gleeble.com/knowledge-center/testing-types/compression ; https://dsi-gleeble.github.io/desc_and_specs/plane_strain.html ; https://2fdsi.gleeble.com/applications/process-simulation

[확립, 균일 단축 변형 및 체적보존 가정] 초기 높이 L_0[m], 현재 높이 L[m], 초기 단면 A_0[m²], 하중 P[N]으로 압축을 양의 크기로 기록하면

$$
\epsilon=\ln(L_0/L),\quad A=A_0 L_0/L,\quad
\sigma_{\rm eq}=P/A,\quad \dot\epsilon=-\dot L/L.
$$

ε[1], ε_dot[s⁻¹], σ_eq[Pa]. 실제 시험에서 배럴링·마찰·온도 구배가 생기면 이 균일 응력 역산은 근사이다. ASTM E209 고온 금속 압축 시험의 범위는 선행 보고서의 근거로 유지하되 표준의 전문 및 개별 시험에 필요한 최신 절차는 이번 조사에서 모두 확보하지 못했다. https://store.astm.org/standards/e209 ; https://dsi-gleeble.github.io/desc_and_specs/plane_strain.html ; https://doi.org/10.1016/j.matdes.2026.115694

ISO 7500-1:2018의 정적 단축 시험기 힘계 검교정 범위와 ISO 9513:2012의 정적 신율계 교정 범위는 실제 기계 계측 품질 관리에 도움이 된다. 그러나 고속 열간 압축 장비의 동적 힘과 온도 제어에 대한 합성 불확도는 따로 확보해야 한다. https://www.iso.org/standard/72572.html ; https://www.iso.org/standard/41619.html

## 2. 표준: 무엇을 표준화하며 무엇을 표준화하지 않는가 (질문 b, c, e)

| 표준·발행기관 | 공개 확인 범위 | 우리 사례에서의 사용/금지 | URL |
|---|---|---|---|
| ISO 16160:2012, ISO | 연속 열간 압연 강판 제품의 치수·형상 허용차 | 최종 제품 계약에서 강종·형상·규격 적용 여부 확인; 모든 중간 패스에 일괄 적용 금지 | https://committee.iso.org/standard/59320.html?browse=ics |
| EN 10051:2024, CEN | 연속 열간 압연 비코팅 강판/스트립의 치수·형상 허용차 | 실제 강종·폭·두께에 맞는 표와 판정 위치 선택 | https://ecommerce.sist.si/catalog/standards/sist/5ca38cbf-de43-4b0e-a18a-69ccd5b34d42/sist-en-10051-2024 |
| ISO 9444-1:2009, ISO | 연속 열간 압연 스테인리스 좁은 스트립(폭 600 mm 미만)의 공차 | 탄소강·광폭 스트립에 이 표를 자동 적용하지 않음 | https://www.iso.org/standard/50338.html |
| ISO 16162, ISO | 냉간 압연 강판 치수·형상 공차 | 열간 스트립과 별도의 제품 규칙 | https://www.iso.org/standard/58018.html |
| ISO 7500-1:2018, ISO | 정적 시험기의 힘 계측 시스템 검교정 | 독립 재료시험 힘 교정, 온라인 고속 압연력 검증 규격과 동일시 금지 | https://www.iso.org/standard/72572.html |
| ISO 9513:2012, ISO | 정적 단축 시험의 신율계 교정 | 변위/변형률 시험의 계측 근거 | https://www.iso.org/standard/41619.html |
| ISO 6892-2:2026, ISO | 금속 고온 인장시험 | 압축·평면변형 유동응력 시험과 구별 | https://www.iso.org/standard/87885.html |
| ASTM E209, ASTM | 금속 고온 압축시험 | 최신 전문·수치 교정 등급 확인은 별도; 선행 보고서의 시험법 참조 | https://store.astm.org/standards/e209 |
| ISO 14253-1:2017, ISO GPS | 치수 측정의 불확도를 고려한 적합성 판정 | 제품 판정에서 가드밴드 사고방식 참고; 모델 오류 예산 표준이 아님 | https://www.iso.org/standard/70137.html |

[확립] EN 10051:2024 공개 미리보기에서 확인된 공차의 일부 예시를 아래에 표시한다. 표가 다르면 같은 명목 두께라도 공차가 다르다. 특정 공장의 주문 계약에 그대로 적용된다는 의미는 아니다. https://ecommerce.sist.si/catalog/standards/sist/5ca38cbf-de43-4b0e-a18a-69ccd5b34d42/sist-en-10051-2024

| 표 | 명목 두께 mm | 폭 mm | 두께 공차 mm |
|---|---|---|---|
| Table 2, EN 10111 저탄소 냉간성형용 | 2.5 초과~3 이하 | ≤1200 | ±0.15 |
| Table 2, 동일 계열 | 2.5 초과~3 이하 | 1200 초과~1500 이하 | ±0.17 |
| Table 3, category A(지정 항복강도 ≤300 MPa) | 2.5 초과~3 이하 | ≤1200 | ±0.20 |

[관행] Salzgitter Flachstahl의 제품 설명은 더 엄격한 허용차를 주문 협의에 따라 최소 ±0.06 mm까지 제시하며, 6 mm 초과 두께에 관한 별도 협의도 안내한다. 판매 조건의 사례이지 전체 강종·폭·온도에 동일한 최소 공차를 보증한다는 뜻이 아니다. https://www.salzgitter-flachstahl.de/en/products/hot-rolled-products/tolerances.html

**not found:** 압연 축약 하중식, 마찰계수, 열간 롤 편평화, 패스마다 허용할 모델 오차를 단일 규범으로 강제하는 ISO/IEC/SEMI/VDA/VDI/ASTM/SAE 표준. 고온 압연력용 현장 전체 시스템의 특정 ISO 교정 등급, 해당 데이터셋별 ISO/ASTM 인증서, 기업의 비공개 AGC 이득은 not found. SEMI나 VDA를 관련성이 없는 공정 방정식의 근거로 채우지 않았다. 표준 전문이 제한된 경우 공개 범위와 확인한 표에 한정한다.

## 3. 실제 AGC를 본떠 분리해야 할 네 가지 기능

### 3.1 Kawasaki Steel 및 Primetals

T. Imae, N. Nomura, S. Miyoshi (1997), Kawasaki Steel Technical Report No.37, pp.59–64(일본어 원 보고 1996년), §3.2: 사상압연에서 고응답 유압 갭 제어와 고응답 구동, BISRA형 mill modulus 제어, 절대 두께 제어, X선 모니터 등을 조합한다. Fig.6–7의 제품 두께 사례에서 ±25 μm 수준의 목표 편차 범위를 볼 수 있다. 이는 해당 코일의 제어 사례이지 센서 불확도나 범용 압연식 정확도가 아니다. Fig.5의 1% 두께 변화 응답 비교에는 장력 변화 약 4 MPa/0.4 s 대 3 MPa/0.2 s, 로퍼 각 변화 약 3°/1.2 s 대 0.3°/0.2 s가 제시된다. 이 수치는 제어 시스템 사례의 응답이며 HGC 단독 시정수가 아니다. https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.37/e37-059-064.pdf

Primetals의 열간 압연 자동화 설명은 실제 하중 편차 보정, 롤 편심 및 프로파일 보상, 공정 데이터 기반 변형저항과 열유속 모델 적응 등의 기능을 포함한다. 전 업체가 같은 알고리즘·이득을 사용한다는 근거는 not found. https://www.primetals.com/en/portfolio/solutions/hot-rolling/automation/hot-strip-mill-automation/

[제안] 구현 경계를 다음처럼 분리한다.

| 기능 | 입력 | 출력 | 검증 누출 방지 |
|---|---|---|---|
| setup/predict | 실제 입측 이력, 독립 교정, 명령값 | 예상 F, 예상 h, 설정할 S | 같은 패스 관측 F,h를 받지 않음 |
| observe | 로드셀, X선, 위치계, 속도, 온도 | F_obs, h_obs, S_act, 센서 품질 | 가상 센서와 현장 실제 센서 표시 분리 |
| control | 직전까지 이용 가능한 관측 및 목표 | 다음 S_cmd, 속도/로퍼 명령 | 실제 전달 지연과 포화, 제어 주기 구현 |
| learn | 승인된 과거 코일의 잔차·품질 | 새 파라미터 버전 | 검증 로트/패스 보류; 계수 업데이트는 별도 시험 |

이 분리는 Kawasaki, Primetals 및 SSAB 사례에서 확인한 기능을 우리 엔진에 번역한 설계안이다. https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.37/e37-059-064.pdf ; https://www.primetals.com/en/portfolio/solutions/hot-rolling/automation/hot-strip-mill-automation/ ; https://doi.org/10.1016/j.jmsy.2025.03.018

### 3.2 압연기 탄성 변위식과 설정 감도

[확립, 기준점 주변 선형화] 압연력 증가에 따라 부하 상태 갭이 열리는 근사는 다음과 같다.

$$
h=h_*+(S-S_*)+(F-F_*)/M.
$$

h,S,h_*,S_* [m], F,F_* [N], M [N/m]은 전체 스탠드 유효 강성. 별표는 별도 측정한 기준점이다. 영점·기준 보정이 확정되면 h=S+F/M으로 단순화할 수 있다. S의 좌표 방향을 반대로 쓰는 설비는 부호를 조정한다. 산업 모델 참조: Prinz et al. (2019), ASME Journal of Manufacturing Science and Engineering 141, 071005, https://doi.org/10.1115/1.4043575 ; https://www.acin.tuwien.ac.at/file/publications/cds/pre_post_print/prinz2019.pdf .

[제안, 위 식에서 유도] 해당 패스의 소성 변형 계산에서 Q=−∂F/∂h>0 [N/m], A=∂F/∂H [N/m], 다른 입력 변화에 따른 하중 변화 δF_ext[N]라면,

$$
\delta F=A\delta H-Q\delta h+\delta F_{\rm ext},
\qquad
\delta h=\frac{M\delta S+A\delta H+\delta F_{\rm ext}}{M+Q},
\qquad
\left.\frac{\partial F}{\partial S}\right|_{H,\rm ext}=-\frac{MQ}{M+Q}.
$$

이것은 제어용 국소 감도이지 압하율 전 영역에 대한 선형 재료법칙이 아니다. 예시로 중국 공개 특허 CN101890433A의 Table 1은 6개 스탠드에서 M=4000 kN/mm(4×10⁹ N/m), Q=950.6~15756.7 kN/mm의 값을 제시한다. F1 및 F6의 해당 표 값을 대입한 국소 갭→두께 감도는 각각 약 0.808, 0.202이다(계산 예). 특허의 표는 특정 설정 사례이며 원문 전체 접근이 제한되었고 독립 강성시험 불확도는 not found. 이를 전 공장의 강성 범위라고 볼 수 없다. https://patents.google.com/patent/CN101890433A/en

[제안] 설비별 힘–위치 교정 곡선을 입수하면, 위의 F/M을 실측 탄성 변위 함수 D_m(F)로 바꿔 h=S+D_m(F)를 사용한다. 기준 롤 조합, 열팽창·마모·기계 영점·예압을 버전으로 관리한다. 독립 M 시험은 실제 설비 유지보수 절차에 따라야 하며 현장 시험의 표준 하중 범위는 not found. 기존 보고서의 수정 gaugemeter 근거: Moon & Yi (1997), Journal of Materials Processing Technology 70, 194–197, https://doi.org/10.1016/S0924-0136(97)02917-8 .

## 4. 하중·롤 편평화·마찰: 실무용 축약식 (질문 b, c)

### 4.1 첫 구현은 작고 명시적인 연립 해

[관행/조건부] Sims의 열간 압연식은 빠른 셋업 계산의 기반 중 하나이다. Hitchcock의 원형 등가 반경 근사는 롤과 소재의 접촉 길이를 수정한다. 두 식의 자세한 유도와 대안은 선행 M109에 이미 있다. 최소 실행 계약만 정리한다. R. B. Sims (1954), Proceedings of the Institution of Mechanical Engineers 168, 191–200, https://doi.org/10.1243/PIME_PROC_1954_168_023_02 ; Prinz et al. (2019), 위 DOI; Gaber, Elnaggar, Abdel Fattah (2022), Journal of Engineering and Applied Science 69, 100, https://doi.org/10.1186/s44147-022-00145-w .

$$
\Delta h=H-h,\quad
R'=R\left[1+\frac{16(1-\nu_R^2)}{\pi E_R}\frac{F}{w\Delta h}\right],\quad
L\simeq\sqrt{R'\Delta h}.
$$

$$
\kappa=\frac{2}{\sqrt{3}}\overline{\sigma}_{\rm eq},\qquad
F_{\rm phys}=wL\left[\kappa Q_p-\frac{\sigma_{\rm in}+\sigma_{\rm out}}{2}\right],
\qquad
h=S+D_m(F).
$$

R,R',L,Δh,w,H,h,S [m]; E_R [Pa], ν_R [1], F [N], σ_eq와 κ 및 장력 [Pa], Q_p [1]은 Sims 기하 압력계수(고착 중심 가정; 상세 식은 Gaber Eq.21–28 및 기존 M109), D_m [m]. 2/√3은 유동응력이 von Mises 등가응력인 경우에만 사용한다. 큰 장력·폭 퍼짐·미소 압하 및 비원형 롤 접촉에는 일반해가 아니다. 롤 편평화로 계산한 접촉 길이와 스탠드의 변위를 중복하여 갭에 추가하지 않는다. https://doi.org/10.1243/PIME_PROC_1954_168_023_02 ; https://doi.org/10.1186/s44147-022-00145-w ; https://www.acin.tuwien.ac.at/file/publications/cds/pre_post_print/prinz2019.pdf

[제안] h 및 F를 같은 연립식의 해로 구한다. F/F_nom 과 R'/R, 양의 압하 Δh, 양의 압력, 중립점 및 수렴 잔차를 기록하고, 무부하·접촉만·물림 실패·미지원 강종을 별도 상태로 반환한다. 스탠드 한계 F_max 또는 모터 토크 한계를 넘으면 수치를 잘라 정상 패스로 위장하지 않는다. 실제 장비의 정격·운전 한계는 장비 원장 입력이며 특정 공장의 공개 값은 not found.

### 4.2 산업 공동 연구의 마찰 모형과 접촉 해

Ilmola, Seppälä, Paananen, Pohjonen, Pyykkönen, Larkiola (2025), Journal of Manufacturing Systems 80, 436–456, §3.4 Eq.29–37은 압력 및 마찰 전단 응력을 계산하여 셋업 하중과 롤 변형을 평가한다. SSAB 실제 설비 비교 사례를 포함한다. https://doi.org/10.1016/j.jmsy.2025.03.018 ; https://oulurepo.oulu.fi/bitstream/handle/10024/55085/nbnfioulu-202504142590.pdf?isAllowed=y&sequence=1

[제안, 평면변형 슬래브 평형으로부터 유도한 소각도 버전] 마찰을 직접 조정하려는 경우 Sims의 압력계수에 임의 μ를 곱하지 말고, 아래와 같이 1차원 경계 적분을 선택한다. x[m]는 출측에서 입측 방향, 실제 소재 진행 방향은 −x, g(x)[m]는 접촉부 전체 두께, p[Pa]는 양의 롤 압력, τ_x[Pa]는 소재에 작용하는 x 방향의 전단, σ_x[Pa]는 양의 인장응력.

$$
g(x)=h+x^2/R',\quad 0\le x\le L,\qquad
p+\sigma_x=\kappa,\quad k=\sigma_{\rm eq}/\sqrt3,
$$

$$
\frac{d(g\sigma_x)}{dx}+p\frac{dg}{dx}+2\tau_x=0,\qquad
\frac{dp}{dx}=\frac{d\kappa}{dx}+\frac{\kappa}{g}\frac{dg}{dx}+\frac{2\tau_x}{g}.
$$

$$
\tau_x=
\begin{cases}
+\min(\mu p,k), &\text{출측 가지}\\
-\min(\mu p,k), &\text{입측 가지}
\end{cases},
\quad
p(0)=\kappa(0)-\sigma_{\rm out},\quad
p(L)=\kappa(L)-\sigma_{\rm in}.
$$

$$
F\simeq w\int_0^L p(x)\,dx.
$$

μ[1]은 Coulomb 마찰계수, k[Pa]는 von Mises 전단항복 크기. 가정: 대칭 롤, 작은 접촉각, 정상부, 대표 평면변형 유동응력, 양 표면의 동일 전단. 중립점에서 두 압력 가지가 일치해야 하며, 일치하지 않거나 물림 실패 또는 역방향 흐름이면 경계 위반으로 처리한다. 식의 부호는 x 좌표 정의와 연계되어 있으므로 다른 논문과 표면적으로 같은 부호를 강제하지 않는다. 이 유도는 위 산업 논문의 마찰 제한 개념과 기존 M109의 슬래브 모델을 구현용으로 정리한 것이며 산업 제어기 소스코드 원문은 아니다. https://doi.org/10.1016/j.jmsy.2025.03.018 ; https://doi.org/10.1243/PIME_PROC_1943_150_025_02

[조건부] Ilmola 연구는 특정 사례에서 작은 압하와 접촉압력 때문에 미끄럼 조건(μp<k)이 유지되는 것으로 계산했고, 롤 편평화는 압력분포로부터 롤 표면 변위를 별도로 계산했다. Fig.25의 중립점 변위 비교는 FE와 셋업 계산끼리의 비교이며 실제 공장 롤 표면 변위는 미확보라고 명시한다. 따라서 Hitchcock 또는 더 정교한 원호 외 변형을 추가한다고 해도 독립 편평화 실측 검증을 통과한 것은 아니다. https://doi.org/10.1016/j.jmsy.2025.03.018

### 4.3 윤활은 마찰계수 하나로 고정하지 않는다

JFE 연구: Matsubara, Hiruta, Kimura (2015), ISIJ International 55(3), 632–636, 본문 §2–4와 윤활유 부착량 그래프. 열간 스테인리스 실험은 산업 윤활 제어에 필요한 구체적 조건을 제공한다. https://www.jstage.jst.go.jp/article/isijinternational/55/3/55_632/_html/-char/en

| 해당 연구의 실험 조건/보고값 | 값 |
|---|---|
| 소재 | 316 스테인리스, 두께 2 mm, 폭 100 mm |
| 롤 | 직경 340 mm, Cr 도금 연마, Ra ≤0.02 μm |
| 속도 | 50 m/min(약 0.833 m/s) |
| 온도 | 973 K(약 700 °C) |
| 압하율 | 약 6.2~6.9%, 분모 입측 두께 |
| 윤활유 점도 | 313 K에서 동점도 110 mm²/s |
| 마찰 역산 기준 | 무윤활 μ=0.35에 대응하도록 변형저항 333 MPa 가정 |
| 윤활 포화 경향 | 부착량 약 150 mg/m²까지 마찰 감소, 이후 변화가 작아짐; 평균 유막 약 0.3 μm 부근의 포화 경향 |

모든 수치는 위 실험에 국한된다. 윤활 부착량의 분모는 해당 실험의 단위 표면적이며, 공장 공급 유량의 분모인 시간과 다르다. 특히 μ=0.35와 333 MPa를 서로 독립 측정값으로 취급할 수 없다. https://www.jstage.jst.go.jp/article/isijinternational/55/3/55_632/_html/-char/en

[조건부] 이 연구에서 사용한 혼합 윤활의 면적 가중 개념은 다음과 같다.

$$
\mu=\alpha\mu_d+(1-\alpha)\mu_b,\qquad 0\le\alpha\le1.
$$

α[1]는 직접 접촉 영역이 차지하는 면적 분율, μ_d와 μ_b[1]는 각각 해당 건식/경계 윤활 조건의 마찰계수이다. 이 구조는 윤활 레버가 포화되는 현상을 넣을 수 있지만, 공급 유량→유막→α의 독립 보정이 없으면 정확한 μ를 예측하지 않는다. 원문의 실험은 직접 부착 윤활이며 실제 에멀션 공급·냉각 조건과 다를 수 있다. https://www.jstage.jst.go.jp/article/isijinternational/55/3/55_632/_html/-char/en

[관행] 실제 Eko Stahl 열간 스트립밀 윤활 시험은 Schrödter et al. (2001, Metallurgical Research & Technology 98, 1033–1044, 온라인 공개 2002), 하중 감소 8~34%를 보고했다. 하중이 감소하면서 에너지 사용 감소에도 기여했다고 설명하지만 모든 조건에서 에너지가 같은 비율로 감소했다는 의미는 아니다. 전체 스탠드별 원시 표와 독립 유막 계수는 공개 확인 not found. https://doi.org/10.1051/metal:2001144 ; https://www.cambridge.org/core/journals/metallurgical-research-and-technology/article/abs/roll-lubrication-trials-at-eko-stahls-hot-strip-mill/07254BBABA027A7CE22A3B82706FB861

Primetals의 work-roll lubrication 시스템은 입측 윤활 및 롤 냉각을 구별하는 실제 장치 구성의 근거다. https://www.primetals.com/en/portfolio/solutions/hot-rolling/hot-strip-mill/work-roll-lubrication-system/

[제안] 윤활 모듈의 입력을 실제 오일 유량/농도/압력·분무 위치·롤 속도·표면 조건으로 하고, 별도 실험에서 부착량 a[kg/m²]와 포화 a_sat를 식별한다. 초기 보간형 α=max(0,1−a/a_sat) 같은 단순 함수는 후보일 뿐이며 JFE의 150 mg/m²를 산업 탄소강의 보편 a_sat로 설정하지 않는다. 식별 시 힘 하나만 맞추지 말고 실제 토크와 독립 소재속도를 함께 비교한다. 관련 물리·벤더 근거: 위 JFE 및 Primetals URL. 실제 강종별 독립 μ–속도–온도–유막 지도와 특정 공장 오일 투입량의 보증범위는 not found.

## 5. 소재 유동응력과 패스 간 냉각 (질문 b, c)

### 5.1 변형 이력과 고온 압축의 운전 창

[확립, 비압축성 평면변형 운동학] 두께 로그 변형과 von Mises 등가 변형률을 구분한다.

$$
\Delta\epsilon_h=\ln(H/h),\qquad
\Delta\epsilon_{\rm eq}=\frac{2}{\sqrt3}\ln(H/h),\qquad
\dot\epsilon_{\rm eq}\simeq\frac{\Delta\epsilon_{\rm eq}}{t_{\rm bite}}.
$$

t_bite[s]는 소재가 롤 접촉부를 통과하는 물리 시간. 평균 속도로 근사하면 t_bite≈L/v_mean. 유동응력 σ_eq[Pa]를 일정 T 및 변형률속도에서 변형률 경로에 따라 평균화하면

$$
\overline{\sigma}_{\rm eq}=
\frac{1}{\Delta\epsilon_{\rm eq}}\int_0^{\Delta\epsilon_{\rm eq}}
 \sigma_{\rm eq}(\epsilon_{\rm acc}+e,\dot\epsilon_{\rm eq},T,\mathrm{grade})\,de.
$$

ε_acc는 앞선 패스에서 남은 등가 변형 이력[1]. 재결정이 있는 경우 그 양을 별도 상태로 전달한다. 이 식은 기존 M109의 평균응력 정의와 SSAB 공동 연구의 열간 압축 및 셋업 계산을 연결한 단순화이다. https://doi.org/10.1016/j.jmsy.2025.03.018 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M109/webgpt.md

Ilmola et al. (2025), §3.2, Table 1, Fig.6: Gleeble 3800의 해당 dual-phase 강종 고온 시험에서 800~1200 °C, 변형률속도 0.01~100 s⁻¹, 변형률 약 0.8까지를 다루었다. 저자들은 사상압연에서 주로 약 5~100 s⁻¹ 및 1050 °C 이하 조건이 관련된다고 설명한다. 느린 0.01 s⁻¹ 및 1100/1200 °C에서 나타나는 동적 재결정은 사용한 모델이 표현하기 어려웠고, 높은 변형률에서는 배럴링의 영향도 언급된다. 이 시험 범위는 모든 강종에 대한 보증범위가 아니다. https://doi.org/10.1016/j.jmsy.2025.03.018 ; https://oulurepo.oulu.fi/bitstream/handle/10024/55085/nbnfioulu-202504142590.pdf?isAllowed=y&sequence=1

[제안] 첫 모델은 개별 강종·로트·시험 경로에서 얻은 곡선을 보간하고, 위 시험 범위를 넘어갈 때 외삽 표시를 강제한다. 시험기의 압축 곡선에 전처리·온도 조건을 함께 보관한다. 임의 강종의 공용 MFS 계수나 미계측 고온 영역의 보증오차는 not found. 재결정의 축약 상태는 다음 후보로 둔다.

$$
\epsilon_{{\rm acc},i+1}=(1-X_{{\rm SRX},i})(\epsilon_{{\rm acc},i}+\Delta\epsilon_i),
\qquad 0\le X_{\rm SRX}\le1.
$$

X_SRX는 해당 패스 후 정적 재결정 분율[1]; Ilmola et al. Eq.23의 잔류 변형 개념에 근거한다. 함수 자체의 파라미터는 재료별 응력완화·조직시험에서 식별한다. Seppälä, Ilmola, Kaijalainen, Larkiola (2026), Materials & Design 263, 115694는 두 강종의 다중패스 압연 및 응력완화 시험으로 재결정과 Nb 석출의 차이를 다룬다. https://doi.org/10.1016/j.jmsy.2025.03.018 ; https://doi.org/10.1016/j.matdes.2026.115694

### 5.2 현장 냉각기: 단일 HTC가 아니라 구간별 열경계

[관행] Primetals의 strip cooling 기술 설명은 냉각 장치 배치와 자동화의 역할을 소개한다. Lechler의 산업 노즐 기술 설명은 롤과 스트립의 열교환 경로 및 표면에 남는 물의 영향을 다룬다. 실제 냉각기의 유량·압력·노즐 위치가 같은 경우에도 강재 표면 상태 및 비등 조건에 따라 유효 열경계가 달라질 수 있다. https://www.primetals.com/en/portfolio/solutions/hot-rolling/hot-strip-mill/strip-cooling-technology/ ; https://www.lechlerusa.com/en/resources/nozzle-insights/heat-in-heat-out ; https://doi.org/10.1016/j.jmsy.2025.03.018

[제안, 단위면적 열수지에서 유도] 평균온도 T[K]를 사용한 패스 사이 축약 모델:

$$
\rho c_p h\frac{dT}{dt}=-\sum_{j=\rm top,bottom}q_j,\qquad
q_j=(1-f_j)\{h_{a,j}(T-T_a)+\varepsilon_j\sigma_{\rm SB}(T^4-T_a^4)\}
+f_j H_{w,j}(T-T_w).
$$

ρ[kg/m³], c_p[J/(kg·K)], h[m], q_j[W/m²], f_j[1]은 표면의 습윤 면적 분율 또는 사전에 정의한 시간분율, h_a,H_w[W/(m²·K)], ε_j[1]은 방사율, T_a,T_w[K] 공기 및 냉각수 온도, σ_SB≈5.670374419×10⁻⁸ W/(m²·K⁴) Stefan–Boltzmann 상수. 이 식은 두께가 일정한 이송 구간의 평균 에너지 보존이며 내부 온도 구배가 크면 표면 T와 평균 T를 구별할 수 없다. 동일 영역 공랭과 분무열을 중복 집계하지 않도록 f_j의 정의를 명시한다. https://physics.nist.gov/cgi-bin/cuu/Value?sigma ; https://doi.org/10.1088/0965-0393/3/4/002 ; https://doi.org/10.1016/j.jmsy.2025.03.018

대류만 있고 양면 계수가 일정한 특별한 경우의 코드 시험 해:

$$
T(t+\Delta t)=T_a+[T(t)-T_a]\exp[-(h_{a,\rm top}+h_{a,\rm bottom})\Delta t/(\rho c_p h)].
$$

Δt[s]는 실제 이송거리/소재속도로부터 구하거나 센서 동기 이력으로 얻는다. 복사·비등·재료물성이 변하는 실제 공정에서는 열수지 수치적분 또는 1D 열전도 모듈을 사용한다. 이는 위 열수지의 수학적 귀결이지 공장의 고정 냉각 곡선이 아니다.

[조건부] Ilmola et al. (2025) §3.3 및 Eq.74–76에서 1D 열전도와 분무의 경험적 HTC를 사용한다. Eq.74의 기본 형식은 표면온도 관련 항의 −2.455승과 물 유속 관련 항의 0.616승을 포함하고, 계수 3.16×10⁹ 및 온도 보정 함수들이 결합된다. 제시된 기준온도는 273, 425, 573, 973 K이다. 그런데 공개본에서 유량 단위 설명에 L/(min·m²)와 L/(s·m²)가 혼재하는 것으로 읽힌다. 따라서 정확한 단위 convention을 원 저자·원 인용식과 대조하기 전에는 이 계수를 소프트웨어 기본값으로 사용하지 않는다. 동일 물리 유량에서 두 수치 convention은 60배 차이가 나며 거듭제곱 항만 보면 약 60^0.616≈12.5배 차이를 만든다. 독립 분무 시험의 교정된 해당 현장 HTC 곡선은 not found. https://doi.org/10.1016/j.jmsy.2025.03.018 ; https://oulurepo.oulu.fi/bitstream/handle/10024/55085/nbnfioulu-202504142590.pdf?isAllowed=y&sequence=1

[제안] 공급 펌프 유량 Q_w[m³/s]와 실제 충돌 면적 A_imp[m²]를 구분하고 j_w=Q_w/A_imp[m/s]로 정의한다. 1 L/(min·m²) = 1/60000 m/s이다. 노즐 유량을 실제 표면 물 유속으로 바꾸려면 분사 손실과 배치를 교정해야 한다. 구간별 독립 측정 열유속 또는 H_w(T_s,j_w,T_w,...) 표를 우선 채택하고, 온도/유량 범위 밖은 unsupported로 표시한다. 롤 접촉 열은 별도의 롤 표면 온도와 H_roll로 모델링한다. https://www.primetals.com/en/portfolio/solutions/hot-rolling/hot-strip-mill/strip-cooling-technology/ ; https://doi.org/10.1016/j.jmsy.2025.03.018

### 5.3 변형 발열, 전력, 물 사용량 장부

[확립, 정의 및 에너지 보존] 변형 일의 열전환을 대표적으로 계산하면

$$
\Delta T_{\rm plastic}\simeq\frac{\beta}{\rho c_p}
\int_{\epsilon_i}^{\epsilon_f}\sigma_{\rm eq}\,d\epsilon,\qquad
E_{\rm shaft}=\int\sum_j M_j(t)\omega_j(t)\,dt .
$$

β[1]는 소성 일의 열변환 분율, M_j[N·m]는 각 구동축 토크, ω_j[rad/s]는 각속도, E_shaft[J]. Ilmola 연구는 β=0.9를 모델 가정으로 사용한다. 독립 열량계로 확인한 대상 강종의 β 범위는 not found. 접촉 냉각 및 마찰 발열은 별개이며 열분배가 필요하다. 압연 분리력은 소재 진행방향 힘이 아니므로 F×v를 압연 전력으로 대체하지 않는다. https://doi.org/10.1016/j.jmsy.2025.03.018 ; https://doi.org/10.1243/PIME_PROC_1954_168_023_02

[제안] 계측 전력의 kg 또는 t당 지표를 별도로 계산한다.

$$
E_{\rm el}=\int P_{\rm el}(t)\,dt,\quad
e_{\rm el}=\frac{E_{\rm el}[\mathrm J]}{3.6\times10^6\,m_{\rm processed}[\mathrm{t}]}
\ [\mathrm{kWh/t}],
\qquad
V_w=\int Q_w(t)\,dt,\quad v_w=V_w/m_{\rm product}[\mathrm{t}].
$$

전기 P_el[W]는 전력계의 실제 경계(구동기 단독/보조 설비 포함)를 명시한다. 재순환 탱크의 gross 유량은 외부 공급/보충수 소비량과 다르다. 냉각 설비의 유체 열수지 Q_heat=ρ_w c_w Q_w(T_return−T_supply)[W]는 해당 유량의 물이 모두 회수되고 측정 경계가 맞는 경우에만 적용한다. 증발·배수·혼합을 무시할 수 없다.

[확립/산업 규제 참고] EU 철금속 가공 BAT 결론, Commission Implementing Decision (EU) 2022/2110, Table 1.22의 열간 압연 코일/판재 rolling 단계 BAT-AEPL은 연간 평균 100~400 MJ/t(에너지 단위 환산 27.8~111.1 kWh/t)이다. 이는 처리 원료 t를 분모로 한 해당 공정의 에너지 지표로 개별 모터 전력이나 단일 패스의 실측값이 아니다. Table 1.1의 코일 재가열 단계는 별도 지표(1200~1500 MJ/t)이다. Table 1.6의 열간 압연 물 소비량 BAT-AEPL은 연간 평균 0.5~5 m³/t이며 제품 t가 분모이고 재사용/재순환 물, 관류 냉각수 등 정의상 제외 항목이 있다. 규제 대상 시설 범위·각 표 각주 및 정의를 적용한다. https://eur-lex.europa.eu/eli/dec_impl/2022/2110/oj/eng ; European Commission JRC, Aries et al. (2022), Best Available Techniques Reference Document for the Ferrous Metals Processing Industry, https://publications.jrc.ec.europa.eu/repository/handle/JRC131649

이 지표는 물리 모델의 검증 기준이 아니라 엔진의 장부 경계가 잘못되었는지 찾는 산업 집계 비교 자료이다. 예컨대 gross 물 분사량을 BAT 순 소비량에 바로 비교하거나 연간 압연 에너지를 F1의 기계 일로 대체하면 분모·경계가 일치하지 않는다. 개별 스탠드별 실제 전기 및 냉각수 유량과 두께의 동시 공개 이력: not found.

## 6. 공개 계수 및 작동 범위: 산업 자료에서 실제 확인된 정도

| 항목 | 공개 값 또는 조건 | 출처·측정/추정 성격 | 작동 범위를 벗어나는 경우 |
|---|---|---|---|
| 스탠드 M | 4000 kN/mm, 특허의 특정 6스탠드 표 | CN101890433A Table 1, 독립 교정 불확도 not found. https://patents.google.com/patent/CN101890433A/en | 롤 조합, 강성 비선형, 영점 변화 시 재교정 |
| 소성 감도 Q | 950.6~15756.7 kN/mm, 같은 표 | 사례별 계산치. https://patents.google.com/patent/CN101890433A/en | 다른 두께/강종으로 상수 전용 금지 |
| μ와 유막 | 무윤활 역산 기준 μ=0.35, 150 mg/m² 포화 경향, 약 0.3 μm 평균 유막 | JFE 특정 316 실험, 973 K, 6.2–6.9% 압하; μ·MFS 독립 측정 아님. https://www.jstage.jst.go.jp/article/isijinternational/55/3/55_632/_html/-char/en | 에멀션, 스케일, 표면 조도, 속도, 강종 변화 |
| μ 민감도 | 0.2~0.5; 파일럿 모델 조정 사례 μ=0.3 | Seppälä et al. (2026) 민감도/피팅이지 직접 계측 범위 아님. https://doi.org/10.1016/j.matdes.2026.115694 | 피팅으로 보정한 온도 오차와 마찰을 분리 못 하는 경우 |
| 고온 압축 | 800~1200 °C, 0.01~100 s⁻¹, 변형률 0.8까지 | Ilmola et al. (2025) Fig.6, Table 1, 해당 dual-phase 강종. https://doi.org/10.1016/j.jmsy.2025.03.018 | 저속·고온 재결정 및 배럴링, 미시험 강종·이력 |
| β | 0.9 | Ilmola 모델 입력 가정. https://doi.org/10.1016/j.jmsy.2025.03.018 | 독립 측정 not found; 민감도 기록 |
| 분무 HTC | 경험식 지수 −2.455, 0.616; 단위 확인 문제 | Ilmola Eq.74, 해당 열경계 모델. https://doi.org/10.1016/j.jmsy.2025.03.018 | 분무 방식·비등 상태·단위 변경, 무단 사용 금지 |
| 롤 탄성 E_R, ν_R | 해당 SSAB 실제 롤 조합의 독립 교정 범위 not found | 강재 롤이라는 재료 명목과 실제 탄성시험은 구별. https://doi.org/10.1016/j.jmsy.2025.03.018 | 큰 탄성 변형, 비원형 접촉, 롤 스택 굽힘 |
| HGC 응답 | 별도 시간상수 not found; Kawasaki 로퍼 사례 0.2~1.2 s 수준 | Fig.5의 시스템 응답이지 위치제어 시정수 아님. https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.37/e37-059-064.pdf | 소재 머리·꼬리, 고속 제어 포화 |
| Δh/R', 폭/두께, 1D 냉각 한계 | 범용 수치 승인 기준 not found | 조건부 근사이며 산업 사례에서 형상·열 구배는 별도 모형. https://doi.org/10.1016/j.jmsy.2025.03.018 ; https://doi.org/10.1016/j.matdes.2026.115694 | 크라운·평탄도·폭 방향 변형, 시험편 측면 냉각 |

### 6.1 학계의 좋은 적합과 공장 현장의 좋은 제어는 같은 목표가 아니다

[조건부] Ilmola 연구의 완전한 가상 사상밀 FE는 제시된 8코어 i9-11900K, 약 62 GB 환경에서 약 3일, 별도 셋업 솔버는 한 코어에서 전 공정 약 1분이라고 보고한다(§6.2). 이는 해당 시뮬레이션 구성의 결과이지 우리 솔버의 속도 측정이 아니다. 정확한 형상/제어 결합과 게임·계획용 반복 실행을 하나의 실행기로 강제하지 말아야 한다는 실무 근거다. https://doi.org/10.1016/j.jmsy.2025.03.018

[조건부] Seppälä et al.의 파일럿 시험은 작은 시험편을 대상으로 하여 산업 스트립과 비교할 때 측면 열손실 및 온도장의 영향을 고려해야 했다. 마찰 조정과 온도 오프셋 조정으로 힘을 개선하더라도 두 계수를 독립적으로 식별했다는 뜻은 아니다. 저자들이 다룬 μ 범위 및 약 −100 °C 온도 보정의 선택은 해당 파일럿 해석의 조건부 결과이다. https://doi.org/10.1016/j.matdes.2026.115694

[제안] 표의 각 값을 prior/default_candidate/calibrated/observed로 구분하고 검증범위의 강종, 두께, 폭, 온도, 속도, 윤활, 압하율, 스탠드 ID까지 기록한다. 공개 벤더 사양과 특허·제철소 시험 사례만으로 calibrated 표시를 부여하지 않는다.

## 7. 공개 패스 데이터: 실제 관측과 설정값의 구분 (질문 d)

### 7.1 SSAB Raahe: 6스탠드 실제 하중, 중간 두께는 목표

Joonas Ilmola, Oskari Seppälä, Joni Paananen, Aarne Pohjonen, Juha Pyykkönen, Jari Larkiola (2025), Modeling of a thermo-mechanically controlled virtual finishing mill process with coupled interactive rolling automation and setup calculations, Journal of Manufacturing Systems 80, 436–456. SSAB Raahe 산업 데이터와 비교. DOI https://doi.org/10.1016/j.jmsy.2025.03.018 ; 공개 원문 https://oulurepo.oulu.fi/bitstream/handle/10024/55085/nbnfioulu-202504142590.pdf?isAllowed=y&sequence=1

**원자료 위치:** Table 3(p.450 부근), Fig.17, Fig.23(p.453), Fig.24(p.454), §6.1–6.2. Table 3의 H/h는 패스 스케줄의 두께이고 §6.2의 Fig.23 두께는 실제 공장 자동화의 목표/추정값이라고 명시한다. Table 2에는 다른 스케줄이 있어 Fig.24와 연결하면 안 된다. 실제 온도 경로도 Table 3에서 계산값(Comp.)으로 표시되어 있다. Fig.24는 산업 실제 하중을 비교한다.

| 스탠드 | 계획 H→h mm (Table 3) | R mm | 입/출측 장력 MPa | 실제 산업 힘 약 MN (Fig.24) | 셋업 계산 힘 약 MN |
|---|---|---:|---|---:|---:|
| F1 | 39.59→28.77 | 348.1 | 0.0 / 5.9 | 23.6 | 20.2 |
| F2 | 28.77→21.80 | 375.2 | 5.9 / 8.0 | 23.6 | 22.5 |
| F3 | 21.80→17.19 | 350.2 | 8.0 / 10.2 | 24.2 | 24.8 |
| F4 | 17.19→14.70 | 345.7 | 10.2 / 11.7 | 17.9 | 18.5 |
| F5 | 14.70→13.17 | 365.7 | 11.7 / 12.3 | 14.4 | 14.6 |
| F6 | 13.17→12.26 | 355.8 | 12.3 / 0.0 (머리부) | 11.1 | 11.8 |

폭은 Table 3 전 패스 1529 mm. 그림의 하중 숫자는 공개 PDF에서 추출된 그래프 표지를 약 0.1 MN로 반올림했다. 원시 로드셀 시계열이 아니다. 그림 스크린샷 확인을 시도했으나 캐시 오류로 실패했으므로 정밀 소수점 수치를 검증 데이터로 사용하지 않는다. 위 전체 표 출처: https://oulurepo.oulu.fi/bitstream/handle/10024/55085/nbnfioulu-202504142590.pdf?isAllowed=y&sequence=1

Fig.23은 보정된 FE 두께를 약 28.94, 22.14, 17.40, 14.78, 13.23, 12.35 mm로 제시한다. 비교값은 목표 두께이지 독립 X선 관측값이 아니다. §6.2 저자 설명은 첫 스탠드 셋업 하중의 과소 예측을 −14.4%라고 보고한다(본문 보고값; 반올림된 Fig.24 값과 계산상 완전히 일치하지 않을 수 있다). 또한 이 사례가 재결정이 느려 FE 모델의 금속학 미구현에 유리하도록 선정되었다고 §6.1에서 설명한다. 그러므로 좋은 후단 하중 일치가 강종·재결정 전 범위에서의 검증을 의미하지 않는다. https://doi.org/10.1016/j.jmsy.2025.03.018

| 데이터 열 | 확보 여부 |
|---|---|
| 각 스탠드 산업 실측 F | 그림 형태 확보 |
| 실제 중간 h/H | **not found**; 논문에서 중간 실측하지 않는다고 명시 |
| 실제 무부하 환산 S(t)·속도/장력 독립 시계열 | not found |
| 실제 롤 편평화 | not found; Fig.25는 계산 간 비교 |
| 로드셀/두께계 개별 교정·확장불확도 | not found |
| 원시 데이터 파일/블라인드 검증 분할 | not found |

이는 실제 생산 데이터를 갖춘 논문이라도 힘–두께의 완전한 공동 검증은 할 수 없음을 보여 주는 직접적인 현장 사례이다.

### 7.2 Oulu/SSAB 협력 파일럿: 2026년 새로운 2/4/6 패스 이력

Oskari Seppälä, Joonas Ilmola, Antti Kaijalainen, Jari Larkiola (2026), Simulating thermo-mechanical and microstructural phenomena in a laboratory-scale hot rolling mill, Materials & Design 263, 115694. DOI https://doi.org/10.1016/j.matdes.2026.115694 ; 원문 https://oulurepo.oulu.fi/bitstream/handle/10024/61048/nbnfioulu-202602231923.pdf?sequence=1 ; 영구 저장소 https://oulurepo.oulu.fi/handle/10024/61048 .

기업 SSAB Europe 및 Business Finland의 협력 연구 지원이 명시되어 있으며, 연구는 2-high 역전 시험 압연과 고온 응력완화를 비교한다. 산업 라인의 양산 검증이 아니라 실제 파일럿 장비의 실험이다. 원자료 위치 §2.1.2, Table 2(명목 두께 스케줄), Table 3(패스별 실험 관측 요약), Fig.14–15 등. 논문 Data availability는 요청에 의해 데이터를 제공한다고 설명한다. 공개 원시 시계열 다운로드는 not found. https://www.sciencedirect.com/science/article/pii/S0264127526002674

다음은 Table 2의 명목 스케줄과 Table 3의 Nb 함유 B 계열 6패스 시험(B4)의 보고된 관측을 연결한 것이다. 명목 스케줄은 실제 게이지 계측으로 승격하지 않는다. 표의 온도는 시험편 내부 열전대 관련 값으로서 두께 평균온도와 동일하다고 가정하지 않는다.

| 패스 | 명목 스케줄 H→h mm | 관측 힘 kN | 온도 °C | 패스 소요 s | 다음 패스/종료까지 시간 s |
|---|---|---:|---:|---:|---:|
| 1 | 40.0→30.5 | 254.6 | 1210 | 0.36 | 15.44 |
| 2 | 30.5→24.4 | 247.3 | 1169 | 0.38 | 13.06 |
| 3 | 24.4→19.5 | 285.3 | 1125 | 0.46 | 13.40 |
| 4 | 19.5→15.6 | 319.9 | 1079 | 0.50 | 13.86 |
| 5 | 15.6→12.5 | 368.7 | 1026 | 0.60 | 15.44 |
| 6 | 12.5→10.0 | 429.8 | 968 | 0.74 | 8.10 (종료 후 냉각 전) |

B4 초기 온도 1210 °C 및 첫 패스 전 시간 28.8 s. 위 값은 공개 PDF 표의 텍스트에서 옮긴 집계 관측이며 패스 평균/피크 등 하중 요약 convention은 원자료 인수 시 다시 확인해야 한다. 원시 시계열 및 기기 교정 불확도는 not found. 출처 Table 2–3: https://oulurepo.oulu.fi/bitstream/handle/10024/61048/nbnfioulu-202602231923.pdf?sequence=1

같은 Table 3의 B2/B3 관측을 추가해 검증 분할 후보를 확보한다. (패스 수가 다른 스케줄이므로 B4와 명목 두께를 그대로 공유한다고 가정하지 말고 Table 2의 해당 이력을 인수한다.)

| 시험 | 실제 힘 kN, 패스 순 | 온도 °C, 패스 순 | 패스 소요 s | 패스 간/종료까지 s |
|---|---|---|---|---|
| B2 (2패스) | 212.4, 232.9 | 1188, 1101 | 0.66, 0.76 | 16.08, 11.00 |
| B3 (4패스) | 204.5, 238.4, 268.6, 325.9 | 1202, 1147, 1085, 1025 | 0.42, 0.52, 0.58, 0.70 | 14.32, 13.34, 13.82, 9.50 |

이들 시험의 첫 패스 전 시간은 B2 23.7 s, B3 20.1 s, 초기 온도 모두 1210 °C로 보고되었다. 강종 B의 Nb 약 0.053 wt%, C 약 0.078 wt%이며 wt%의 분모는 소재 질량이다. 낮은 합금 강종과 섞어 하나의 곡선으로 피팅하지 않는다. https://doi.org/10.1016/j.matdes.2026.115694 ; https://oulurepo.oulu.fi/bitstream/handle/10024/61048/nbnfioulu-202602231923.pdf?sequence=1

**중요한 결손:** 패스마다 독립 출측 두께, 무부하 환산 실제 갭, 하중과 온도 센서의 확장불확도, 동일 소재 위치 원시 신호의 공개 파일: not found. 따라서 위 표는 조건부 하중과 온도 재현 및 재료 이력 모델의 연구 자료이고, 힘–게이지 연성의 독립 승인 데이터는 아니다. 원문 요청 경로가 있으므로 표에 없는 정보를 임의로 채우는 대신 저자 또는 시험소에 요청하는 것이 현장 실무상 우선이다.

### 7.3 기타 산업 자료 및 기존 보고서와의 접점

[조건부] 공개 특허 CN101890433A Table 1은 특정 6스탠드 설정에 M 및 Q, 하중·두께 이력을 제시한다. 검색 색인에서 힘 약 14.65, 13.33, 12.99, 9.49, 8.38, 5.83 MN 및 두께 스케줄 30.18→14.77→8.04→5.04→3.65→2.93→2.56 mm를 확인했다. 전체 원문 접근 제한, 독립 측정 여부 및 교정 불확도 not found. 특허의 설정 표를 독립 실험 데이터라고 표시하지 않는다. https://patents.google.com/patent/CN101890433A/en

[조건부] 1580 mm 열간 라인의 통계 기반 공정 감시 논문, Quality-Related Process Monitoring and Diagnosis of Hot-Rolled Strip Based on Weighted Statistical Feature KPLS (2023), Sensors 23, 6038, Table 5는 F1~F7의 평균 하중 약 24.13, 24.87, 22.13, 14.37, 11.45, 9.19, 7.60 MN 및 평균 롤 속도 1.20, 2.10, 3.53, 5.22, 6.88, 8.30, 9.32 m/s를 제시한다. 이는 변수별 평균이지 동일 코일에서 추적된 원시 패스 이력이 아니다. 해당 표의 롤 갭 및 입측 두께는 실제 계측·추정의 provenance와 무부하 영점 관계를 확인하지 못했다. 개별 센서 불확도 및 저자명 원문 확인은 접근 제한으로 not found. https://doi.org/10.3390/s23136038 ; https://www.mdpi.com/1424-8220/23/13/6038/pdf?version=1688109876

[관행, 기존 자료와의 교차 참조] 선행 보고서는 Zhao et al. (2021), Journal of Materials Processing Technology 288, 116838, Table 1–2의 2스탠드 사례를 이미 제시했다. 37.383→20.271→10.844 mm 및 22,756/22,454 kN을 보고한 자료는 이번에 새로 확보한 SSAB 사례와 달리 두께·힘 재현 후보이지만, 실제 무부하 갭과 독립 재료 계수·센서 불확도를 모두 확보하지 못한 제한이 동일하다. 원문 전체 재조사 대신 기존 보고서에 위임한다. https://doi.org/10.1016/j.jmatprotec.2020.116838 ; https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M109/webgpt.md

### 7.4 데이터 채택 등급

| 자료 | F 실측 | h 실측 | 계측 불확도 | 판정 |
|---|---|---|---|---|
| SSAB Raahe 2025 Table 3/Fig.23–24 | 있음(그림 집계) | 중간 목표/추정만 | not found | 산업 force-only 및 셋업 비교 |
| Oulu 2026 Table 2–3 | 있음(표 요약) | 명목 스케줄 | not found | 파일럿 패스 이력/온도 연구 |
| CN101890433A | 표에 하중 값, 독립 여부 not found | 스케줄 | not found | 설정 감도·범위 사례 |
| Sensors 2023 23,6038 Table 5 | 통계 평균 | 입측 평균, provenance 불확실 | not found | 공장 집계 sanity check |
| Zhao 2021 Table 1–2 (기존) | 있음 | 보고된 두께 | not found | 조건부 힘 재현 |
| 새로운 미사용 코일의 동기화된 F+h+S+v+T+utility | not found | not found | not found | 실측을 새로 확보해야 함 |

출처는 각 자료의 §7.1–7.3에 명시된 DOI 및 표 URL. 신규 공개 원자료를 찾았으나 계측 불확도와 독립적인 갭–두께 동시 검증까지 확보한 것은 아니다.

## 8. 미사용 검증의 현장 계약 (질문 e)

### 8.1 후향적인 공개 재현과 진짜 held-out을 구별

[제안 A: 공개 연구 자료를 이용한 조건부 회귀시험] B2/B3의 전체 시험편 단위로 개발하고, 별도 B4 이력을 회귀 세트로 지정한다. 명목 두께 스케줄, 온도 이력, 실제 패스 소요시간, 재료 곡선·롤 기하·장력·냉각 조건을 모델 입력으로 주고 패스별 force-only 예측을 저장한다. 부족한 실제 속도·갭·독립 유동응력·롤 교정은 not found로 남기며 자료 인수 전에는 가정 실험이다. B4의 하중을 현재 보고서 작성 과정에서 이미 확인했으므로 이를 본 보고서의 블라인드 검증 성과라고 부르지 않는다. 새 구현자에게 독립 평가자가 레퍼런스 출력을 숨겨 재현을 실시할 수 있으나 파라미터 선정에 이미 B4를 활용했다면 진짜 외부 검증은 아니다. https://doi.org/10.1016/j.matdes.2026.115694

[제안 B: 독립 측정 이력이 있는 전향 시험] 새로운 강종 B 또는 명확히 고정된 별도 로트의 파일럿 4패스를 지정한다. 4패스라는 선택은 2026년 Table 3의 B3형 이력을 참고한 시험 계획이지 공장 운전 지시가 아니다. 실제 장비 허용범위 및 작업 안전은 설비 담당자가 결정한다. 목표는 F뿐 아니라 각 패스의 h를 예측하는 것이다. 시험 전 교정된 위치계와 독립 게이지를 준비한다. 입력 이력은 장비 운전 전에 동결하거나 사전 정해진 센서 채널에서 기록하며, 비교 대상 F 및 h는 봉인한다.

| 단계 | 동결/기록할 입력(held-out 코일/시험편) | 보류할 관측 및 비교 |
|---|---|---|
| 준비 | 새 소재 로트의 화학성분, 초기 실제 H0, 폭, 길이, 질량, 초기 평균/표면/중심 T 구분, 사전 소재시험 곡선, 롤 반경·강성 교정, 속도/온도/힘 계측 교정, 모델 및 계수 hash | 초기값 이외의 결과를 모델 개발자에게 제공하지 않음 |
| 패스 1 | 실제 무부하 환산 S_act(t), 실제 회전수 n(t), 입/출측 장력, 입측 시간, 실제 경계 유량/온도 | F1 [kN], h1 [mm], v_out1 [m/s], T_out1 [K] |
| 이송 1 | 실제 경과시간 및 냉각 구간. B3 참고 명목 14.32 s, 실제 기록으로 교체 | 다음 입측 T 및 h는 외부 확인용 |
| 패스 2 | 동일 입력 구조, 소재 상태는 1의 예측 결과 전달 | F2, h2, v_out2, T_out2 |
| 이송 2 | B3 참고 명목 13.34 s, 실제 기록으로 교체 | 독립 온도/두께 비교 |
| 패스 3 | 실제 설정/속도/냉각, 2의 예측 상태 | F3, h3, v_out3, T_out3 |
| 이송 3 | B3 참고 명목 13.82 s, 실제 기록으로 교체 | 독립 온도/두께 비교 |
| 패스 4 및 종료 | 동일 입력 구조, 실제 종료 시각(참고 명목 9.50 s), 예측 상태 전달 | F4, h4, 최종 품질 기준, 실측 물·전력(있을 경우) |

명목 시간의 근거: Seppälä et al. 2026, Table 3, https://doi.org/10.1016/j.matdes.2026.115694 . 새 시험편의 실제 H, S, n, R, M, 냉각 이력은 **not found**(아직 시행하지 않은 설계). 특정 목표 두께나 갭을 관측 대신 입력으로 쓰지 않는다. 자동 제어가 있는 경우 관측 F로 S를 업데이트한 제어 재생과, F 없이 계산하는 open-loop physics를 서로 별도 시험으로 선언한다. 관측된 S_act는 open-loop의 조건 입력으로 허용할 수 있으나, 이미 실제 F가 피드백된 S_act를 쓰면 정책 독립 예측으로 주장하지 않는다. 정책 후보 비교는 제어기를 함께 실행하고 지연된 가상 센서만 사용한다.

### 8.2 오차·분모·가드밴드

[제안] 안정 구간은 소재 위치 기준으로 사전에 결정하고, head/tail transient를 별도 집계한다. 패스마다 샘플 수가 달라도 코일–패스 단위 가중치와 시계열 기준은 미리 정한다.

$$
e_{h,i}=1000(\hat h_i-h^{obs}_i)\ [\mathrm{mm}],
\qquad e_{F,i}=(\hat F_i-F^{obs}_i)/1000\ [\mathrm{kN}],
$$

$$
e_{T,i}=\hat T_i-T^{obs}_i\ [\mathrm K],\qquad
PE_{F,i}=100\,\frac{\hat F_i-F^{obs}_i}{F^{obs}_i}\ [\%].
$$

F는 SI N으로 입력한 총 분리력. PE_F의 분모는 해당 관측 F, 0 또는 공회전의 근소한 F에는 정의하지 않는다.

$$
\operatorname{MAE}_y=\frac1N\sum_i|e_{y,i}|,\quad
\operatorname{RMSE}_y=\sqrt{\frac1N\sum_i e_{y,i}^2},\quad
b_y=\frac1N\sum_i e_{y,i}.
$$

N은 사전 유효 정의에 해당하는 코일–패스 관측 수이며 센서 수천 행을 독립 코일 수로 취급하지 않는다. 위 세 값은 각각 원 오차와 같은 물리 단위. 별도로 max|e|, 외삽률, 미수렴률 및 제외 이유를 보고한다.

[확립, 측정 불확도 전파] 입력 벡터 x의 공분산 Σ_x, 모델 민감도 J, 수치 오차 표준불확도 u_num, 관측 표준불확도 u_obs를 사용한 차이의 간단한 독립항 예시:

$$
u_{\rm diff}^2=J\Sigma_xJ^\mathsf{T}+u_{\rm num}^2+u_{\rm obs}^2,
\qquad U_{\rm diff}=k_{\rm cov}u_{\rm diff}.
$$

모델 입력과 관측의 교정오차가 상관되어 있으면 교차 공분산 항을 포함한다. k_cov는 포함인자이며 무조건 2로 정하지 않는다. 출처 NIST TN 1297 §5–6: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty

[제안] 목적에 따라 허용오차 B_h, B_F, B_T를 관측 공개 전에 승인한다. EN 제품 공차가 직접 모델 오차가 되지는 않는다. 예컨대 §2 EN10051 Table 2의 특정 2.5~3 mm, 폭≤1200 mm 저탄소재 주문 조건에서 ±0.15 mm를 제품 허용차로 선택한 경우, 모델에 그 1/3만 할당하기로 사전 합의하면 B_h=0.05 mm가 된다. 다른 제품이나 중간 패스의 두께에 자동 적용하지 않는다. 예시 force 예산으로 설비 독립 설계 참조 32 MN의 2%를 할당한다고 합의하면 B_F=640 kN이다. 두 배분 비율은 본 보고서가 설명을 위해 선택한 가상 계약이지 산업 표준의 지시가 아니다. 파일럿에서는 실제 계측력 및 공정 용도에 맞는 별도 작은 오차 예산을 정해야 한다. 해당 시설에서 공식 승인한 B_h, B_F, B_T는 not found. https://ecommerce.sist.si/catalog/standards/sist/5ca38cbf-de43-4b0e-a18a-69ccd5b34d42/sist-en-10051-2024 ; https://www.iso.org/standard/70137.html

- [제안] 모든 필수 출력/패스에서 |e|+U_diff≤B이면 합격.
- [제안] 어느 필수 출력에서 |e|−U_diff>B이면 불합격.
- [제안] 중간 영역, 불확도 결손, 공동 실측 결손은 indeterminate. not found를 0 불확도로 대체하지 않는다.

이는 ISO GPS 적합성 판정의 불확도 고려 개념을 참고한 모델 검증 계약이지 ISO 14253-1이 이 정확한 압연 검증식 또는 오류 예산을 규정한다는 주장이 아니다. https://www.iso.org/standard/70137.html

### 8.3 동결 체크와 판정 기록

[제안] (1) 코일/소재 로트/운전일 단위 개발·검증 분할, (2) 파라미터, 코드, 입력 파일, 독립 계측 증명서 hash, (3) 안정부와 시간·위치 매칭, (4) 필수 출력, 오차 단위, 제외 규칙, 목표 허용오차, (5) 결손/포화/외삽을 사전등록한다. 실패 후 마찰·온도·MFS를 수정하면 해당 로트는 개발용으로 전환하고 새로운 미사용 로트로 재시험한다. 기존 데이터와 같은 계측값을 입력/정답에 이중 사용하지 않는다. 검증 계획은 본 보고서가 제안한 엔지니어링 계약이며, 사전등록된 실제 블라인드 결과는 not found.

## 9. TAKT 공통 물리 엔진에 추가할 모듈

[제안] 재료 상태와 제어/관측 상태를 분리한다. 현재 공통 엔진의 단위·상태·복원 규칙에 다음을 맞춘다. 물리 계산기는 실제 롤 접촉 및 패스 사이 냉각의 시간으로 실행하고 전체 공장 게임은 별도 이벤트 시계를 사용한다.

| 모듈 | 입출력 및 핵심 계약 | 개발 우선순위 |
|---|---|---|
| rolling_asset | 롤 세트, 교정 곡선 D_m, S 기준점, 실제 회전수, 정격, 냉각기/윤활 자산 ID | P0 |
| strip_segment | grade/lot, m,l,w,h,T, ε_acc, 방향, 물리 시각, 소재 위치 | P0 |
| rolling_setup | F–h–R' 연립, 독립 MFS 표와 응력 convention, 하중 한계 상태 | P0 |
| rolling_observe | 실제/가상/역산/목표 채널 표시, 센서 교정 불확도, 샘플링·지연·위치 | P0 |
| cooling_segment | 공랭·분무·롤 접촉 구분, 유량 단위, 열수지, 평균/1D 선택 | P1 |
| rolling_friction | 윤활 조건·μp와 k 비교, 중립점, 힘 및 슬립/토크 독립 교정 | P1 |
| rolling_agc | setup과 별개, 지연된 관측, 포화·속도 한계, 레시피 기준점 | P1 |
| rolling_adaptation | 승인 학습 로트만 사용, 별도 보정 버전·로그 | P2 |
| rolling_validation | 계측 불확도, 데이터 provenance, held-out 상태, 사전 오차 예산, 중간 상태 재생 | P0 |

[제안] 벤더의 adaptive setup 개념을 단순 재현할 경우 예를 들어 강종·스탠드별 c_F를 학습 로트에서만

$$
c_{F,\rm new}=(1-\lambda)c_F+\lambda(F^{obs}/F_{\rm phys}),\qquad
F_{\rm pred}=c_F F_{\rm phys},\quad 0\le\lambda\le1
$$

로 업데이트할 수 있다. λ 및 c_F는 무차원. F_phys>0이며 측정 품질·모델 범위가 만족될 때만 수행한다. 실제 벤더 알고리즘이 이 식이라는 의미는 아니다. 동일 패스의 F_obs를 이용해 c_F를 조정한 결과는 예측력 검증에서 제외한다. Priors, 계수 범위, 버전, 업데이트 사유를 기록한다. 관련 기능의 산업 근거 https://www.primetals.com/en/portfolio/solutions/hot-rolling/automation/hot-strip-mill-automation/ ; 구체적 벤더 이득·적응 계수는 not found.

시간 이산화의 단위시험에는 열수지 지수해, 체적/질량 보존, M→∞에서 h→S, E_R→∞에서 R'→R, 힘 셀 정격 기준, 유량 L/min 대 L/s 변환을 넣는다. 두 스탠드 사이를 보간할 때 실제 센서의 시각·소재 좌표를 유지하며 해의 실패를 숨기지 않는다. 합성 관측의 저장/복원 일치는 코드의 수치 검증이지 현장 모델의 정확도 증거가 아니다.

## 10. 조사 한계와 실무 결정

- 원래 M109의 범용 이론 조사는 기존 파일에서 확인했다. 이번에 Kawasaki 기술보고서, ABB·Thermo·Polytec·Gleeble·Primetals 제품/기술 설명, ISO·EN 공차 및 시험 표준의 공개 범위, EU BAT, JFE 윤활 연구, SSAB 협력 2025/2026년 산업·파일럿 자료를 우선 추가했다.
- 공개 표준 전문 일부, 일부 출판사 페이지·특허 전문은 접근 제한이 있었다. PDF 화면 스크린샷을 시도했으나 캐시 오류가 발생한 자료는 텍스트/공개 표 추출에 의존했다. Fig.24 같은 그림은 정밀 수치의 2차 확인이 필요하다. 표준의 실제 적용 강종·제품 계약 및 최신 전문은 시설 담당자가 확인해야 한다.
- 패스별 실제 갭, 입출측 공동 실측 두께, 실제 힘, 속도, 유틸리티 및 각 계측기의 추적 가능한 불확도를 모두 포함하는 원시 공개 파일: not found. 2025 SSAB 사례에서 중간 두께 실측 결손은 저자가 직접 명시한다. 2026 파일럿의 원시 자료는 요청에 의한 제공이다. 실제 신규 held-out 검증 실행 및 승인 결과도 not found.
- 별도 설비 조건이 명시되지 않았으므로 대칭 롤 열간 평판 정상부를 첫 범위로 선택했다. 시험 모듈 P0–P2, 가상 오차 예산, guardband, 적응식, 동결 계획은 이 연구의 제안이다. 기존 사례와 비교하는 수치적 모델 실행은 하지 않았다. 벤더 성능 수치와 물리 검증을 구분했으며, 파일럿의 계수를 바로 양산에 전이하지 않는다.
- 결론: **조건부 구현 가능, 독립 물리 정확도 승인 보류.** 현장형 모델의 성패는 학술식의 복잡도만이 아니라 독립 교정과 실제 계측 경계, 제어·추정의 분리에 달려 있다.

## 11. 이 관점이 우리 사례에서 바꾸는 것 → 근거 URL (최종)

| 권고 ID | 현장 실무·표준·벤더 관점에서 바꾸는 것 | 근거 URL |
|---|---|---|
| P01 | 한 패스에 목표 두께/실제 두께/AGC 추정값/무부하 갭을 별도 채널로 강제 | https://doi.org/10.1016/j.jmsy.2025.03.018 ; https://www.jfe-steel.co.jp/archives/en/ksc_giho/no.37/e37-059-064.pdf |
| P02 | 셋업 하중과 힘 피드백·X선 모니터·적응 모델을 분리, 검증 누출 금지 | https://www.primetals.com/en/portfolio/solutions/hot-rolling/automation/hot-strip-mill-automation/ ; https://doi.org/10.1016/j.jmsy.2025.03.018 |
| P03 | 힘–갭 연립 및 설비별 M 교정, 롤 편평화 중복 금지 | https://doi.org/10.1115/1.4043575 ; https://patents.google.com/patent/CN101890433A/en |
| P04 | 힘 센서 정격 분모·교정·영점·온도 드리프트를 원장으로 관리 | https://www.abb.com/global/en/areas/automation/measurement-analytics/force-measurement/roll-force/rollforce-load-cells-pfvl141 ; https://new.abb.com/news/detail/99550/chinese-rolling-mill-improves-productivity-and-cuts-waste-with-abb-load-cells |
| P05 | X선 두께계의 온도·합금 보정, 독립 표면속도 계측과 지연 관리 | https://www.thermofisher.com/order/catalog/product/kr/ko/115064 ; https://www.thermofisher.com/order/catalog/product/SIPRO ; https://www.polytec.com/en/velocimetry/products/prospeed-lsv-2100-laser-surface-velocimeter |
| P06 | 유동응력의 별도 시험기 교정 및 강종/이력별 보간 | https://www.iso.org/standard/72572.html ; https://www.iso.org/standard/41619.html ; https://dsi-gleeble.github.io/desc_and_specs/plane_strain.html ; https://doi.org/10.1016/j.matdes.2026.115694 |
| P07 | 윤활 레버에는 제한 마찰식과 유막 포화, 힘·속도·토크 공동 검증 | https://www.jstage.jst.go.jp/article/isijinternational/55/3/55_632/_html/-char/en ; https://doi.org/10.1051/metal:2001144 ; https://www.primetals.com/en/portfolio/solutions/hot-rolling/hot-strip-mill/work-roll-lubrication-system/ |
| P08 | 분무 냉각·롤 냉각·공랭 분리, HTC 유량 단위 재검증 | https://doi.org/10.1016/j.jmsy.2025.03.018 ; https://www.primetals.com/en/portfolio/solutions/hot-rolling/hot-strip-mill/strip-cooling-technology/ |
| P09 | BAT 연간 집계와 개별 패스 전기·물 경계 구별 | https://eur-lex.europa.eu/eli/dec_impl/2022/2110/oj/eng ; https://publications.jrc.ec.europa.eu/repository/handle/JRC131649 |
| P10 | 제품 공차는 계약 기준으로 사용하되 중간 패스 모델 정확도와 동일시하지 않음 | https://committee.iso.org/standard/59320.html?browse=ics ; https://ecommerce.sist.si/catalog/standards/sist/5ca38cbf-de43-4b0e-a18a-69ccd5b34d42/sist-en-10051-2024 ; https://www.salzgitter-flachstahl.de/en/products/hot-rolled-products/tolerances.html |
| P11 | 2025 산업 실제 힘과 2026 파일럿 다단 관측을 별도 회귀 자료로 추가하고 중간 두께·불확도 결손을 명시 | https://doi.org/10.1016/j.jmsy.2025.03.018 ; https://oulurepo.oulu.fi/handle/10024/61048 ; https://doi.org/10.1016/j.matdes.2026.115694 |
| P12 | 새 소재 전체 이력의 사전동결, 오차 예산·불확도 가드밴드, 미사용 공동 검증 전 승인 보류 | https://www.iso.org/standard/70137.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
