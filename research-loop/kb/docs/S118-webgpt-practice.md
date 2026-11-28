---
id: S118-webgpt-practice
question_id: S118
domain: semiconductor-processes
source: webgpt-practice
title: 웨이퍼 면내 계측의 표본 위치와 결함 누락
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_METROLOGY 행의 공정 모델·실측 연결 한계
---
# S118 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S118 보완 연구 — 샘플 계측점 기반 웨이퍼 맵 재구성: 현장 실무 · 표준 · 벤더

- 조사일: 2026-11-29
- 대상: TAKT의 전공정 계측 및 후공정 전달용 이산시간 관측 모델.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S118/webgpt.md (master에서 GitHub 플러그인으로 읽음, blob 74e4a686f41a4dfb46a393d954197663bf715453). 이미 다룬 GP/크리깅 문헌, NIST HfO₂ 2025, hBN 자료, F50 및 합성 사례는 반복 조사하지 않고 이번에는 신규 표준, 장비 매뉴얼, 공급자 사례, 측정 추적성 자료를 중심으로 보완한다.
- 판정: **관측·균일도 계산·계측 레시피 모델 구조 채택 권고 / 독립 MSA와 품목별 공간 계수 교정 필수 / 실제 고밀도 블라인드 검증 미완료**.
- 표기: [확립] 공식 표준의 공개 적용 범위 또는 검증 가능한 수학 관계, [관행/사례] 특정 공급자·현장 사례에서 확인된 방식, [미확립] 범용 성능·계수 전이성 등의 증거 불충분, [제안] 본 연구에서 도출한 구현·판정 계약. not found는 이번 조사에서 근거를 얻지 못했다는 뜻이다. 유료 표준 본문을 구매하지 않았으므로 공개 Scope만으로 조항 완전 준수 여부를 판정하지 않는다.

## 0. 실무 관점에서 질문에 대한 결론

이번 관점의 권장 축약 모델은 **측정 레시피 + 면적 대표 저차 추세(방사형/방향성) + 교정된 잔차 보간 + 결함 검사 별도 채널 + 측정시스템 상태**이다. 기존 보고서의 방사 회귀/GP 구조를 폐기할 필요는 없다. 그러나 실제 계측기는 단순히 정답장을 일정한 노이즈로 샘플링하는 장치가 아니며, 표준이 정의하는 측정 대상, 위치·정렬, 제외영역, 계측기 교정, 샘플 통계 및 판정 권한을 모사해야 한다.

새로 확인한 핵심 근거는 다음과 같다.

- [확립] SEMI MF1618-1110 (Reapproved 0322)은 박막 물성의 웨이퍼 내 균일도에 대한 사이트 패턴과 통계 처리의 공통 틀이다. 성막뿐 아니라 식각 후 물성에도 적용할 수 있는 범위이지만, 구체적인 계측기 동작 및 합격/불합격 기준을 제공하지 않는다. https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers
- [확립] SEMI MF81은 벌크 실리콘 비저항의 방사형 변동에 대해 네 종류의 샘플 계획을 두고, 방위각·결정 길이 방향 변동이 섞일 위험을 명시한다. 단일 사이트 배치의 범용성을 부정하는 산업 표준 차원의 근거다. https://store-us.semi.org/products/mf008100-semi-mf81-test-method-for-measuring-radial-resistivity-variation-on-silicon-wafers
- [관행] Tempress의 공정 인수 매뉴얼은 지름별 5/9점과 edge exclusion 및 균일도 산식을 지정한다. BOIN의 상용 맵 소프트웨어 사례는 121점 산화막 맵을 180° 회전하여 계측계 이상을 확인한다. TEA Systems의 Weir 매뉴얼은 방사/직교 다항식 및 계수 검정을 구현한다. https://nfc.arizona.edu/sites/default/files/2022-02/m220_383_02_process_manual.pdf ; https://www.boin-gmbh.com/pdf/ApplNote1-Selftest.pdf ; https://www.teasystems.com/UserArea/Literature/Manuals/WeirManualPW.pdf
- [관행/실험] 삼성전자 계측 R&D의 Park et al. (2024)은 실제 6단계 SiO₂ 기준 시편을 RC-2로 316점 측정한 맵을 공개했다. 이는 기존 보고서의 HfO₂와 다른 검증 후보이며, 완만한 맵뿐 아니라 경계에서 보간이 실패하는 사례를 설계할 수 있다. 다만 raw 316점 및 점별 불확도는 not found. https://doi.org/10.1038/s41377-024-01469-3
- [미확립] 모든 제품에 동일한 5/9점, 일정 보간 반경, 1 nm 오차, 한 개의 국부 결함 크기 기준을 쓰도록 요구하는 표준 또는 벤더의 독립 검증: not found. 다음 단계를 밟기 위해 현장 측정 계약을 먼저 만든다.

## 1. (a) 공정 경계: 무엇을 측정하고 무엇을 제조하지 않는가

### 1.1 계측 대상별 서로 다른 프로파일

[제안] 한 개의 wafer-map-reconstruction 엔진에 연속 스칼라 추정기만 공통으로 제공하고, measurand별 어댑터로 계측 장비·범위·오차를 교체한다.

| 측정 대상 | 입력/출력 단위 | 해당하는 표준·현장 근거 | 금지하는 전용 |
|---|---|---|---|
| 막 두께, 굴절률 | nm, 무차원 | MF1618의 균일도 평가 및 MF576의 절연막 타원편광법: https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers ; https://store-us.semi.org/products/mf057600-semi-mf576-test-method-for-measurement-of-insulator-thickness-and-refractive-index-on-silicon-substrates-by-ellipsometry | 막 두께 정밀도를 CD 정밀도로 사용하지 않음 |
| 벌크 비저항, 막 시트저항 | Ω·cm, Ω/□ | MF81, MF1529: https://store-us.semi.org/products/mf008100-semi-mf81-test-method-for-measuring-radial-resistivity-variation-on-silicon-wafers ; https://store-us.semi.org/products/mf152900-semi-mf1529-test-method-for-sheet-resistance-uniformity-evaluation-by-in-line-four-point-probe-with-the-dual-configuration-procedure | bulk와 film 및 probe의 edge 보정 혼용 금지 |
| 기판 두께, 평탄도, edge roll-off | µm 또는 nm(정의한 물리량별) | SEMI M49, M67, M77: https://store-us.semi.org/products/m04900-semi-m49-guide-for-specifying-geometry-measurement-systems-for-silicon-wafers-for-the-130-nm-to-16-nm-technology-generations ; https://store-us.semi.org/products/m06700-semi-m67-test-method-for-determining-wafer-near-edge-geometry-from-a-measured-thickness-data-array-using-the-esfqr-esfqd-and-esbir-metrics ; https://store-us.semi.org/products/m07700-semi-m77-test-method-for-determining-wafer-near-edge-geometry-using-roll-off-amount-roa | 기판 geometry 기준을 patterned CD에 전용하지 않음 |
| overlay, focus, CD | nm; overlay는 방향별 성분 | ASML YieldStar 및 SK hynix/KLA 사례: https://www.asml.com/en/technology/lithography-principles/measuring-accuracy ; https://semiengineering.com/in-cell-overlay-metrology-by-using-optical-metrology-tool/ | 서로 다른 target, field 또는 layer의 값을 같은 물리량으로 합치지 않음 |
| 국소 산란체, 결함 | 개수, 크기 bin, 위치 mm | SEMI M50/M52: https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; https://store-us.semi.org/products/m05200-semi-m52-guide-for-specifying-scanning-surface-inspection-systems-for-silicon-wafers-for-the-130-nm-to-11-nm-technology-generations | 연속 두께장 보간으로 결함의 존재/부재를 판정하지 않음 |
| die 전기검사 bin/pass/fail | 범주, die 좌표 | SEMI E142-0225 (assembly/packaging 및 test map 교환): https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping | 미검사 die를 정상 bin으로 변환하지 않음 |

SEMI M49-0526의 공개 범위에는 130~3 nm 세대의 기판 geometry 계측기 요구사항이 있다. 다만 patterned/SOI 웨이퍼는 제외하며 16 nm보다 작은 기술 세대의 성능시험용 웨이퍼 특성은 고객과 공급자 간 합의를 요구한다. 여기서 3 nm는 기술 세대 명칭이지 맵의 측정 분해능이나 계측 오차가 아니다. https://store-us.semi.org/products/m04900-semi-m49-guide-for-specifying-geometry-measurement-systems-for-silicon-wafers-for-the-130-nm-to-16-nm-technology-generations

[제안] ENTER 시 wafer_id, lot_id, chamber_id, layer/feature_id, upstream recipe/version, measurand, 좌표계, 실제 물리장과 계측 레시피를 참조한다. EXIT 시 실측 배열, 재구성 배열, 불확도, 검사 범위, 판정 및 재검사 주문을 전달한다. 일반적인 비파괴 스냅샷의 경우 재구성 행위 자체는 재료 상태를 바꾸지 않는다. 검사에 의해 손상될 수 있는 target은 별도 adapter로 기록한다. 근거 사례: SK hynix/KLA는 after-etch CD-SEM의 패턴 영향과 광학 대체 측정의 차이를 설명한다. https://semiengineering.com/in-cell-overlay-metrology-by-using-optical-metrology-tool/

### 1.2 레시피가 정하는 위치, 간격, 제외영역

[확립] MF1618의 공개 범위는 웨이퍼 크기, 요구 공간 분해능, 정보량에 따라 측정점 수를 결정하되 패턴·좌표 선정·통계 계산 방식을 일관되게 유지하도록 한다. 같은 표준은 cell마다 여러 측정을 하는 site flatness의 분석 및 공정 품질 판정은 다루지 않는다. https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers

[확립] SEMI M1-0924는 polished prime silicon 기판의 규격이며 그 두께·TTV·bow·warp 규격은 특정 후면막/열처리 전의 기판에 적용된다. M17-1110 (Reapproved 1121)은 fixed quality area에 약 1000개 동일면적 셀(각 약 0.1%)을 두는 표면 결함 정량용 격자를 설명한다. M17의 셀은 개념적 면적 구분이며 1000곳의 점 측정이나 연속 전면 스캔을 의미하지 않는다. https://store-us.semi.org/products/m00100-semi-m1-specification-for-polished-single-crystal-silicon-wafers ; https://store-us.semi.org/products/m01700-semi-m17-guide-for-a-universal-wafer-grid

[관행] Amtech/Tempress Systems, Process Manual M220.383.02 (2004-01), §3.4.1, Table 3-2/3-3, Figure 3-4: 공정 인수시험의 기본 배치 사례. 표의 수치를 공정별 별도 지정이 없을 때의 해당 매뉴얼 기본값으로 읽는다. https://nfc.arizona.edu/sites/default/files/2022-02/m220_383_02_process_manual.pdf

| 지름 mm | 제외 폭 mm | 기본 사이트 수 | 가정 원판 면적률 (본 보고서 계산) |
|---:|---:|---:|---:|
| 76.2 | 4 | 5 | 80.1% |
| 100 | 5 | 5 | 81.0% |
| 125 | 5 | 5 | 84.6% |
| 150 | 6 | 5 | 84.6% |
| 200 | 9 | 9 | 82.8% |
| 300 | 9 | 9 | 88.4% |

면적률은 ((D/2−e)/(D/2))²×100%로 계산한 유효 원판/명목 원판이다. 실제 측정 면적률은 아니다. Fig. 3-4의 5/9점은 중심과 십자축 배치 예시이며 9점은 5점에 중간 축점이 추가된 형상이다. 정확한 mm 좌표와 이동 경로는 not found. 2004년 장비의 예를 오늘날 300 mm 생산라인의 표준값으로 고정하면 안 된다.

[관행] BOIN Metrology Self Test의 사례는 지름 200 mm, edge exclusion 5 mm, 원형 배치 121점의 산화막 타원편광 맵이다. Tempress의 200 mm 인수시험 9점·9 mm와 다르다. https://www.boin-gmbh.com/pdf/ApplNote1-Selftest.pdf

[제안/기하 정의] 장비 원시좌표 (X,Y) [mm]를 웨이퍼 좌표 s=(x,y) [mm]로 변환할 때 translation t [mm], 회전 R(θ) 및 필요 시 명시적 reflection을 기록한다. θ [rad]. nominal pitch와 실제 점 좌표를 분리하고, 원형 마스크를 다음과 같이 관리한다.

$$a=D/2-e,\qquad \Omega=\{s:\|s\|\le a\}\setminus M,\qquad A_Q=\int_\Omega dA.$$

D, e, a [mm], M은 notch, edge mark, exclusion 또는 장비 접근 불가 영역, A_Q [mm²]. 계측 spot F_i의 중심과 유효 footprint를 분리한다. r_i+b≤a는 원형 spot 반경 b [mm]에 대한 단순 경계 검사이며 실제 장비가 지정한 접근 마스크가 우선한다.

$$d_i=\min_{j\ne i}\|s_i-s_j\|,\qquad H=\max_{s\in\Omega}\min_{i}\|s-s_i\|.$$

d_i, H [mm]. 배치 간격을 n 하나로 표현하지 않고 d_i의 최소·중앙·최대, ring 반경, 각도, Cartesian pitch, H를 함께 기록한다. 정규 직교 격자의 내부 한 셀에서 H=√(Δx²+Δy²)/2이지만 원판 가장자리에서 점을 제외하면 다시 계산해야 한다. 위 식은 기하적 정의이며 SEMI의 성능 합격 기준으로 주장하지 않는다. 패턴 선택 및 좌표계 근거: https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers ; https://boin-gmbh.com/wafermap_features.html

### 1.3 검사율의 분모와 공정 단위

[관행] João Cortez, Critical Manufacturing, Advanced MES Capabilities for Semiconductor Front-End Manufacturing, white paper, p.14 Fig. 10은 lot sampling과 wafer sampling을 분리한다. 시간 또는 카운터로 lot을 고르며 예시로 제품별 10 lot 중 1 lot, 장비별 4시간마다 1 lot을 들고, 직전 공정의 chamber별 wafer 1개를 고르는 경우도 소개한다. 이는 MES 설정 예이지 실제 fab 공통 규격이 아니다. https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf

[제안] 다음 분모를 구분해야 실제 공정 흐름의 관측 비용과 coverage를 재현할 수 있다.

| 지표 | 산식 | 분모·단위 |
|---|---|---|
| lot 추출률 | N_selected_lot/N_eligible_lot | 동일 시간창, 제품·공정 context의 eligible lot 수 |
| wafer 추출률 | N_measured_wafer/N_eligible_wafer | 계측 단계의 대상 wafer 수, chamber별도 집계 |
| site 검사율 | n_valid/N_planned_candidate | 사전에 고정한 후보 위치의 고유 개수 |
| die 검사율 | n_measured_die/N_eligible_die | 고유 die 수; partial die 및 제외조건 명시 |
| quality area 비율 | A_Q/A_nominal | nominal wafer 면적 [mm²] |
| 실제 footprint 면적률 | area(Ω∩∪F_i)/A_Q | 유효 품질영역 [mm²], 중복 footprint는 합집합 |
| full-scan coverage | A_valid_scan/A_Q | 스캔 센서 실제 유효 통과 면적 |
| 표시 맵 채움률 | N_rendered/N_grid | 표시 격자 수, 검사율이 아님 |

모두 무차원이고 % 표현은 ×100. 결측을 보간하여 site 검사율이 늘어나서는 안 된다. 측정 실패, 반복 측정, 결함 때문에 무효화한 점은 구분한다. 예를 들어 삼성전자 사례의 316점 reference에서 미리 정한 9점을 공개한다면 사이트 비율은 9/316≈2.85%이고 평가용 미공개점은 307개이다(제안 계산, 실제 그 사례가 9점 subsampling을 했다는 뜻은 아님). 근거: https://doi.org/10.1038/s41377-024-01469-3 ; https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf

## 2. 표준·지침 카탈로그: 무엇까지 근거가 되는가

| 발행처 / 버전(조사 당시 공개 페이지) | 적용 범위 | 적용 한계와 출처 |
|---|---|---|
| SEMI MF1618-1110 (Reapproved 0322) | 막 두께·조성·시트저항 등의 WIW 균일도 계획 | 구체적인 측정·품질판정 및 lot 간 변동 기준은 아님. https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers |
| SEMI MF81-1105 (Reapproved 1221) | Cz/FZ 실리콘의 방사형 비저항 변동 | 네 가지 계획; 방위각·축 방향 변동과 혼동 위험. https://store-us.semi.org/products/mf008100-semi-mf81-test-method-for-measuring-radial-resistivity-variation-on-silicon-wafers |
| SEMI MF576-0812 (Reapproved 1023) | 절연막 두께·굴절률의 단색광 타원편광 | 비흡수막·불투명 기판 및 알려진 광학상수 등 조건. https://store-us.semi.org/products/mf057600-semi-mf576-test-method-for-measurement-of-insulator-thickness-and-refractive-index-on-silicon-substrates-by-ellipsometry |
| SEMI MF1529-0923 | dual-configuration 4-point probe 시트저항 균일도 | 원형 도전층 주변부의 세 probe separation 제외. https://store-us.semi.org/products/mf152900-semi-mf1529-test-method-for-sheet-resistance-uniformity-evaluation-by-in-line-four-point-probe-with-the-dual-configuration-procedure |
| SEMI M67-0720 | ESFQR/ESFQD/ESBIR near-edge geometry 계산 | 의도적으로 제외한 각도를 빼고 edge 형상 정량화; 박막 두께 보간 성능 기준 아님. https://store-us.semi.org/products/m06700-semi-m67-test-method-for-determining-wafer-near-edge-geometry-from-a-measured-thickness-data-array-using-the-esfqr-esfqd-and-esbir-metrics |
| SEMI M77-1015 (Reapproved 0421) | edge roll-off amount, ROA | center-referenced 및 edge-referenced 좌표 허용; 높이 데이터 획득 자체는 범위 밖. https://store-us.semi.org/products/m07700-semi-m77-test-method-for-determining-wafer-near-edge-geometry-using-roll-off-amount-roa |
| SEMI M49-0526 / M52-0525 | 기판 형상 및 bare wafer 표면 스캐너의 장비 요구사항 | patterned wafer에 직접 적용하지 않음; 기술세대 명칭을 검출 크기·정밀도로 해석 금지. https://store-us.semi.org/products/m04900-semi-m49-guide-for-specifying-geometry-measurement-systems-for-silicon-wafers-for-the-130-nm-to-16-nm-technology-generations ; https://store-us.semi.org/products/m05200-semi-m52-guide-for-specifying-scanning-surface-inspection-systems-for-silicon-wafers-for-the-130-nm-to-11-nm-technology-generations |
| SEMI M50-0923 | LLS 크기에 따른 capture/false count rate; unload/reload 여부 분리 | 산란체 검출 장비용; 일반 두께 맵의 recall 공식이라고 주장하지 않음. https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method |
| SEMI E89-0707 (Reapproved 0313) | MSA: 반복, reload, 시간, bias, linearity, stability, matching, P/T | **Inactive**. SEMI 공개 설명상 사용 가능하지만 최신 active 의무 기준인 것처럼 인용 금지. https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa |
| ISO 5725-2:2025 (3판) | 정규화된 실험으로 연속 측정법의 반복·재현 정밀도 산정 | 균형 실험과 동질성 등의 가정; 위치 재구성 정확도의 보편 한계 아님. https://www.iso.org/standard/90054.html |
| ILAC G8:09/2019 | ISO/IEC 17025:2017의 conformity decision rule 관련 지침 | 제품 허용치나 보간 RMSE 수치를 자체 설정하지 않음. https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |
| SEMI E142-0225 | substrate map 저장·보고·교환, wafer/frame/strip/tray, 조립/패키징/시험 | 데이터 전송 규격은 재구성의 정확도 인증이 아님. https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping |

[not found] 이 질문의 연속 웨이퍼 품질장 reconstruction에 대하여 보편 공간 계수, 범용 합격 RMSE, 통일된 사이트 간격을 규정하는 IEC·VDA·VDI·SAE·ISO 규격. ASTM의 역사적 F84/F1529는 NIST SP 260-131의 관련 측정법에 등장하지만 현행 판정은 해당 SEMI 방법의 발행처 자료로 확인한다. ASTM 현행 전문 및 상호 등가성: not found. https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication260-131.pdf

## 3. (b) 지배식과 실제 벤더 방식

### 3.1 계측기 좌표 오차와 재료의 방사형 추세를 분리

[제안] 각 틱에서 다음 관측 연산자를 사용한다. 예시는 막 두께 [nm]이다.

$$y_i=\mathcal{M}_{F_i}\big[h_w(s_i,t_i)\big]+b_0(t_i)+b_{stage}(R_\theta s_i+t)+b_{recipe}(z_i)+\epsilon_i.$$

h_w: wafer 물리장 [nm]; \(\mathcal M\): spot·광학모델 등의 계측 함수 [nm]; y_i: 읽기 [nm]; t_i [s]; b_0: 공통 drift [nm]; b_stage: 장비 위치 의존 오차 [nm]; b_recipe: stack/target/z_i 등 recipe 조건의 오차 [nm]; ε_i: 반복오차 [nm]. 선형 footprint 평균 \(\mathcal{M}[h]=\int W_i(s)h(s)dA\), W_i [mm⁻²] 및 적분 1은 축약 가정이다. 비선형 optical fit에는 해당 관측 함수를 별도로 사용한다.

[관행] BOIN Application Note 1의 두 번 측정 후 회전 차분은 재료 특성과 장비 좌표 의존 성분의 분리에 유용하다. 고정된 웨이퍼가 180° 회전한 뒤 원래 좌표로 정렬되었다면, footprint와 시간 조건이 같다는 가정에서:

$$\begin{aligned}
y_A(s)&=h(s)+b(s)+\epsilon_A(s),\\
y_{B'}(s)&=h(s)+b(-s)+\epsilon_B(s),\\
\Delta(s)&=y_{B'}(s)-y_A(s)=b(-s)-b(s)+\epsilon_B-\epsilon_A.
\end{aligned}$$

Δ [nm]. b(s)의 짝대칭 성분과 공통 오프셋은 차분에서 없어지므로 회전 시험은 절대 교정 또는 방사형 장비 bias의 부재를 보장하지 않는다. 이는 상기 관측 가정에서의 본 보고서 유도다. BOIN의 실제 설명: https://www.boin-gmbh.com/pdf/ApplNote1-Selftest.pdf

### 3.2 벤더가 사용하는 추세와 잔차 분해

[관행] TEA Systems, Weir PW Process Optimization User's Manual (발행연도 not found), 인쇄 p.7–9, 식 (4)–(5), Model Implementation: wafer 중심 기반 반경/각도 혹은 직교 고차 다항식을 구현하며 원시값·fitted·residual을 분리해 보여준다. 최대 6차 모델을 포함하고, 선택 옵션으로 계수 절댓값이 추정오차의 3배 미만일 때 해당 계수를 0으로 두고 재적합하는 기능을 기술한다. 이는 벤더의 제어용 구현이며 독립적인 성능 보증이나 SEMI 권장 차수가 아니다. https://www.teasystems.com/UserArea/Literature/Manuals/WeirManualPW.pdf

[제안] 소수 점에서 위 고차항을 무작정 구현하는 대신 기존 연구의 저차 회귀를 유지한다. 반경과 방향을 정규화하고, 표준 계측 계획·MSA를 검증 가능한 전제로 추가한다.

$$\rho_i=\|s_i\|/a,\qquad \phi_i=(1,\rho_i^2,x_i/a,y_i/a)^\top,\qquad \hat h(s)=\phi(s)^\top\hat\beta+\hat g(s).$$

β [nm] 각 성분은 intercept, 방사 edge-center 차이, x/y 방향 추세이다. \(\hat g\) [nm]는 dense calibration에서 이득이 입증된 잔차 모델(초기 0, 이후 제한 IDW 또는 기존 GP). 실제 결함 d(s) [nm]를 추정기와 별도로 둔다. 설계행렬 Φ의 행은 φ_i^T; 독립 계측분산 \(u_i^2\) [nm²]일 때 W=diag(1/u_i²) [nm⁻²]로 다음 최소화 문제를 푼다.

$$\hat\beta=\arg\min_\beta (y-\Phi\beta)^\top W(y-\Phi\beta),\qquad \operatorname{rank}(\Phi)=4.$$

공유 bias는 공분산을 사용하고 역행렬 직접 계산보다는 QR/SVD로 rank 확인. 계수의 불확도에 비해 작으면 제거 후보로 삼을 수 있으나, 3σ 규칙을 학습·검증 계약으로 먼저 고정한다. 동일 반경에서만 측정하거나 중심·반경·방위각 정보가 부족하면 해당 항을 식별할 수 없다. 벤더 근거: https://www.teasystems.com/UserArea/Literature/Manuals/WeirManualPW.pdf ; 방사형 측정의 한계: https://store-us.semi.org/products/mf008100-semi-mf81-test-method-for-measuring-radial-resistivity-variation-on-silicon-wafers

[관행] BOIN WAFERMAP은 맵 회전, 이동, 다른 grid 사이 연산, radial zone 평균, spot 보간을 지원한다. 공개 기능 목록에서 특정 interpolation kernel·하이퍼파라미터·오차 한계는 not found. https://boin-gmbh.com/wafermap_features.html

따라서 [제안] 비교 기준으로 잔차 IDW를 단순 구현할 수 있다.

$$\hat g(s)=\frac{\sum_{i\in S_s}w_i(s)r_i}{\sum_{i\in S_s}w_i(s)},\quad r_i=y_i-\phi_i^\top\hat\beta,\quad w_i(s)=\left(\|s-s_i\|/L\right)^{-p}.$$

L [mm]은 거리 정규화 길이, p 무차원 양수, r_i [nm]. S_s는 사전 고정 지원 반경 내 유효 실측점, weight는 무차원. 동일 좌표 처리, zero denominator, 지원점 부족, mask 경계는 별도 분기한다. p 및 지원 반경의 양산 검증된 범위: not found. 본 연구의 transparent baseline이지 BOIN 내부 알고리즘을 복제했다고 주장하지 않는다.

### 3.3 방사 드리프트와 국부 결함의 현장 지표 편향

[확립/수학 유도] 유효 원판에 추가 마스크가 없고 점관측으로 h=β₀+β_rρ²+β_x x/a+β_y y/a+d(s)인 경우 영역 평균은 다음과 같다.

$$\mu_A=\beta_0+\beta_r/2+\frac{1}{A_Q}\int_\Omega d(s)dA.$$

가중 샘플 평균 \(\hat\mu=\sum_i v_i y_i\), Σv_i=1, v_i≥0이면, 교정 bias가 제거되고 잡음 평균 0일 때:

$$B=E[\hat\mu]-\mu_A=\beta_r\left(\sum_i v_i\rho_i^2-\tfrac12\right)+\beta_x\sum_i v_i x_i/a+\beta_y\sum_i v_i y_i/a+\sum_i v_i d(s_i)-\frac{\int_\Omega d(s)dA}{A_Q}.$$

모든 B 항 [nm]. 비원형 마스크에서는 1/2, 0, 0 대신 실제 품질영역 면적 모멘트를 쓴다. 위 항등식은 회귀·면적 적분의 유도이며 MF81이 이 방정식을 규정한다는 뜻이 아니다. 표준에 실제 명시된 것은 방위각과 축방향 variation의 혼동 경고 및 복수 샘플 계획이다. https://store-us.semi.org/products/mf008100-semi-mf81-test-method-for-measuring-radial-resistivity-variation-on-silicon-wafers

[제안] Tempress 그림과 유사하게 5점은 center+4개의 축방향 외곽점, 9점은 여기에 4개의 중간점이라고 가정한다. 바깥 반경 q=0.9, 중간 q/2로 **임의** 설정하면 5점의 평균 ρ²는 4q²/5=0.648, 9점은 5q²/9=0.45이다. β_r=10 nm의 합성 예에서 단순 샘플 평균 bias는 +1.48 nm 및 −0.50 nm. 실제 매뉴얼 mm 위치와 실제 공정 β_r는 not found. 이 계산은 사이트 수만 늘리면 항상 평균 편향의 부호나 크기가 개선된다는 가정이 틀릴 수 있음을 보여 준다. Tempress 배치 근거: https://nfc.arizona.edu/sites/default/files/2022-02/m220_383_02_process_manual.pdf

[확립/수학 유도] 국부 이상을 면적 A_d [mm²] 안에서 일정 진폭 A [nm]로 나타낸 계단함수로 놓으면, 이상 영역이 spot을 포함하는 샘플에서 k개 hit(동일 가중, 이상 경계에 걸친 spot 무시), 샘플 평균에 미치는 bias는

$$B_d=A(k/n-A_d/A_Q).$$

표본에서 전혀 보이지 않으면 k=0이므로 평균은 실제 평균에서 \(-A A_d/A_Q\) 만큼 벗어난다. 더 중요한 문제는 극값/결함 존재 여부가 관측상 동일하게 보일 수 있다는 점이다. 예를 들어 A=20 nm, A_d/A_Q=0.001의 합성 이상이 모두 미측정이면 평균 bias −0.02 nm인 동시에 국부 최대 오차는 20 nm일 수 있다. 평균 RMSE·균일도만 좋다고 결함 부재를 보장하지 못한다. 면적률 0.1%는 M17의 셀 크기를 참고한 합성 설정이며 실제 결함 빈도는 아니다. https://store-us.semi.org/products/m01700-semi-m17-guide-for-a-universal-wafer-grid

[관행] BOIN Application Note 3은 200 mm 산화막의 edge particle 문제 사례에서 site 삭제·표시·보간을 지원하는 작업 흐름을 제시한다. 해당 설명에서 삭제한 점이 실제 재료 이상인지 오측정인지 통계만으로 구별할 수 있다고 보장하지 않는다. TAKT에서는 raw, invalid(reason), interpolated를 각각 남기고 실제 결함이면 raw 신호와 결함을 보존한다. https://www.boin-gmbh.com/pdf/ApplNote3-Editing.pdf

### 3.4 실제 장비 인수시험이 쓰는 균일도 산식

[관행] Amtech/Tempress 2004 매뉴얼 §3.4.1.2, Fig.3-5는 half-range/mean 방식으로 point-to-point, wafer-to-wafer, run-to-run을 구분한다. 백분율 표기로 다음과 같이 정리한다.

$$U_{PP}=100\frac{y_{\max}-y_{\min}}{2\bar y},\quad \bar y=\frac1n\sum_i y_i.$$
$$U_{WW}=100\frac{\max_w\bar y_w-\min_w\bar y_w}{2(\sum_w\bar y_w/N_w)},\qquad U_{RR}=100\frac{\max_r\bar y_r-\min_r\bar y_r}{2(\sum_r\bar y_r/N_r)}.$$

y_i 및 평균 [nm] 또는 원래 Å 등 동일 물리단위; N_w는 해당 load의 wafer 수, N_r은 run 수, \(\bar y_r\)는 해당 run/load 평균. U [%]. 양의 물리량과 0이 아닌 분모 조건. 1σ/mean, 3σ/mean 및 peak-to-peak/mean(위의 두 배)과 혼용하지 않는다. 표본 균일도 \(U_{PP,S}\)는 full-reference \(U_{PP,T}\)와 별도. 출처: https://nfc.arizona.edu/sites/default/files/2022-02/m220_383_02_process_manual.pdf

매뉴얼 Fig.3-5의 wafer 1은 5점에서 표시 평균 4064 Å, 균일도 약 0.5%. 제시값에서 최대 4077 Å, 최소 4040 Å이므로 U≈0.455%이고 표시 반올림과 맞는다(본 보고서 계산). 여기서 0.5%는 예제의 샘플 결과이지 허용오차 또는 참조 불확도가 아니다. **현장 메트릭 검산**에는 사용할 수 있으나 dense map reconstruction 검증은 아니다.

### 3.5 계측시스템 분석(MSA)과 반복성의 별도 계수

[확립] SEMI E89의 공개 설명은 factorial experiment/ANOVA로 반복·loading·시간 변화 등 랜덤 효과와 bias/linearity/matching을 분리하는 방법을 다룬다. 현재 Inactive이며 ISO 5725-2:2025의 균형 실험 원칙을 별도로 확인한다. https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa ; https://www.iso.org/standard/90054.html

[제안] 동일 reference wafer의 동일 위치에서 다음 시험을 교차 설계한다. 장비별 실제 반복 수와 허용 P/T는 승인된 측정 계약으로 정한다.

1. static: chuck에 둔 상태에서 동일 위치 m회, short-term noise.
2. dynamic: unload/reload 후 재정렬, 위치 오차·chuck 영향.
3. rotation: 0°, 180° 동일 site, 장비 좌표의 odd systematic effect.
4. day/tool/recipe: 여러 일자 및 장비, 계측 타깃의 stack 조건 동일 유지.
5. traceability: 별도 인증 wafer/표준물질과 비교해 절대 bias와 불확도 평가.

$$s_{rep}^2=\frac{\sum_i\sum_j(y_{ij}-\bar y_i)^2}{\sum_i(m_i-1)}.$$

y_{ij} [nm], j는 동일 조건 반복, m_i는 반복 횟수, s_rep [nm]. 위치별 true variation을 제거하고 계산한다. 독립 random effects 가정에서 단일 읽기 재현 분산 \(s_{MS}^2=s_{rep}^2+s_{reload}^2+s_{day}^2+s_{tool}^2\) [nm²]. 교정 uncertainty, 위치 및 stack 효과를 추가로 고려한다. 반복 분산과 보정된 bias의 uncertainty를 섞지 않는다. P/T의 이 보고서 정의는 \(P/T=6s_{MS}/(USL-LSL)\)이며 6σ convention을 명시한다(무차원). 다른 convention을 택한 경우 분자와 분모를 기록한다. 특정 10% 등 고정 합격값을 모든 wafer 계측에 적용하는 근거: not found. ISO의 적용 대상은 연속 측정법이며 이 식을 wafer 모델 정확도 표준으로 해석하지 않는다.

[관행/수치] BOIN 200 mm oxide wafer의 121점 180° 시험에서 표시 평균은 두 맵 모두 6.8 nm, 등록한 차분 맵은 최대 +0.28 nm 및 최소 −0.24 nm, 표시 range 0.53 nm이다(표시값 반올림 차이 포함). 업체는 chuck misalignment 또는 이물 가능성을 제시하지만 원인을 입증하지 않았다. 평균이 같아도 위치별 차이가 존재하는 사례다. 이 수치를 반복표준편차 σ_rep=0.28 nm로 사용하면 안 된다. 차분에는 재로딩·위치 오차·장비 bias가 섞이고 원시 반복 기록이 공개되지 않았다. https://www.boin-gmbh.com/pdf/ApplNote1-Selftest.pdf

## 4. (c) 공개 수치와 작동 영역 — 범용 공간 계수와 구별

| 출처/측정 조건 | 공개 수치 | 무엇에 쓸 수 있는가 / 한계 |
|---|---|---|
| Tempress, M220.383.02 (2004), §3.4 | 76.2~300 mm에 4~9 mm edge exclusion, 5/9점; §3.4.2.2 dry oxidation 시험은 nominal 500 Å, 1000°C, 60 min, bare Si, ellipsometer | 해당 매뉴얼 인수시험 레시피. 실제 공정 history/허용 계수 아님. https://nfc.arizona.edu/sites/default/files/2022-02/m220_383_02_process_manual.pdf |
| BOIN Metrology Self Test, 연도 not found | 200 mm, e=5 mm, 121점; 평균 6.8 nm, 회전차분 −0.24~+0.28 nm | 측정계 이상 스트레스 예시; σ_rep/교정 불확도 아님. https://www.boin-gmbh.com/pdf/ApplNote1-Selftest.pdf |
| SEMI MF81-1105 (2021 재승인) | 지름 ≥15 mm, 두께 < 평균 probe spacing의 1/2; MF84에서 시험된 범위 p-type 0.0008~2000 Ω·cm, n-type 0.0008~6000 Ω·cm | bulk resistivity adapter applicability. 방사형 β의 수치 범위 아님. https://store-us.semi.org/products/mf008100-semi-mf81-test-method-for-measuring-radial-resistivity-variation-on-silicon-wafers |
| SEMI MF1529-0923 | edge 제외: 3 probe separations | 4-point probe geometry 조건; 박막 광학 edge 폭에 전용 금지. https://store-us.semi.org/products/mf152900-semi-mf1529-test-method-for-sheet-resistance-uniformity-evaluation-by-in-line-four-point-probe-with-the-dual-configuration-procedure |
| SEMI MF576-0812 (2023 재승인), graphical method | 546.1 또는 632.8 nm 광원, 입사각 70°±0.1° | 특정 계산 절차의 파장과 각도; 현대 broadband/OCD 장비 전체 범위 아님. https://store-us.semi.org/products/mf057600-semi-mf576-test-method-for-measurement-of-insulator-thickness-and-refractive-index-on-silicon-substrates-by-ellipsometry |
| Park et al., Samsung Electronics, Light: Science & Applications 13, 122 (2024), Methods/Fig.8 | RC-2 파장 210~2500 nm, footprint 200×500 µm, pitch 4.5 mm, 316점 | 실제 기준 시편 맵의 측정 설정, mapping uncertainty not found. https://doi.org/10.1038/s41377-024-01469-3 |
| TEA Systems Weir PW, 매뉴얼 p.7–9 | 최대 6차 공간모델; 옵션 계수 3σ gate | 구현 기능; 실제 β 범위, 독립 map prediction RMSE not found. https://www.teasystems.com/UserArea/Literature/Manuals/WeirManualPW.pdf |
| NIST SRM 2541, certificate 2004-01-06, Table 1a/1b | 23°C 보정; center Rs expanded U=0.00016 Ω, 5/10 mm ring Rs U=0.00018 Ω, center bulk resistivity U=0.000011 Ω·cm, k=2 | 표준물질 특정 batch의 인증불확도. 현장 읽기 noise 또는 맵 전체 RMSE 아님. https://tsapps.nist.gov/srmext/certificates/archives/2541.pdf |

### 4.1 공개 측정 보정 계수의 구체적 예: NIST의 실리콘 비저항 SRM

James R. Ehrstein, M. Carroll Croarkin (1997, 개정판 1999), NIST SP 260-131, 260-131e2. 100 mm SRM 2541~2547 인증 절차, §2~5, 식 (1)~(3), Table 3. 원 보고서 https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication260-131.pdf ; 개정판 https://doi.org/10.6028/NIST.SP.260-131e2 ; https://www.nist.gov/publications/standard-reference-materials-certification-100-mm-diameter-silicon-resistivity-srms

[확립/해당 인증계] dual-configuration 4-point probe에서 두 전압/전류 비 R_a, R_b [Ω]의 비 z=R_a/R_b [무차원]에 대해 기하 보정 근사식은

$$K_a=-14.696+25.173z-7.872z^2.$$

K_a [무차원]. 본 수치는 NIST SP 260-131 식 (3)에 수록된 보정식이며 해당 방법의 정의/조건에 종속된다. \(\rho_v=R_s t\) [Ω·cm]은 균일한 bulk 두께 t [cm]와 시트저항 R_s [Ω/□]의 관계이다. NIST의 실제 인증 계산에는 온도 및 두께/spacing 보정도 포함된다. 23°C 기준으로 온도 T [°C]를 보정하는 1차 근사 \(F_T\simeq 1+C_T(23-T)\) (근접 온도, 선형 근사)에서 C_T [°C⁻¹]의 Table 3 값:

| nominal bulk resistivity Ω·cm | C_T °C⁻¹ |
|---:|---:|
| 0.01 | 0.0031 |
| 0.1 | 0.0041 |
| 1 | 0.0071 |
| 10 | 0.0082 |
| 25 | 0.0083 |
| 100 | 0.0083 |
| 200 | 0.0083 |

출처: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication260-131.pdf (Table 3; 개별 wafer의 정확한 계수는 인증서 참조). 이 수치는 실무에서 독립적으로 관리되는 계측기/측정법 계수의 실제 사례로 의미가 있다. **공간 추세 β_r 또는 spatial kernel ℓ의 범위와는 전혀 다르다.** 온도 범위 밖이나 다른 재료에 그대로 전용하지 않는다.

### 4.2 모델의 계수 레지스트리와 독립 취득법

[제안] 현장에서는 측정 설정/성능 숫자와 실제 공정 공간 패턴을 동시에 획득해야 한다. 벤더 장비 사양만으로 물리장을 결정하지 않는다.

| 계수 | 단위 | 독립 취득법 | 공개 범위 판정 |
|---|---|---|---|
| e, pitch, footprint | mm | 실제 레시피·좌표 로그, 장비 검증 | 위 표의 조건부 사례 있음; 범용값 not found |
| σ_rep, σ_reload, σ_day, σ_tool | nm 또는 measurand 단위 | E89/ISO 기반 반복·reload·일자 실험 | 121점 비교 사례 및 SRM 인증 U 존재; 우리 계측의 분산성분 not found |
| b_0, b_stage, b_recipe | nm | 독립 인증 wafer, 회전 및 stack 일치 시험 | 특정 맵 차분은 있음; 일반 b(s) 계수 not found |
| β_r, β_x, β_y | nm | 별도 dense calibration wafer에서 회귀, 제품/chamber별 분포 | 범용/300 mm post-etch 실측 범위 not found |
| σ_g, ℓ_x, ℓ_y 또는 IDW p | nm, mm, 무차원 | 정상 calibration residual variogram/holdout, 측정분산 별도 제거 | 실무 표준·벤더에 공개된 전이 가능한 범위 not found |
| A_d, A, 검출 확률 | mm², nm, 0~1 | 별도 결함 기준 시편과 검사/리뷰, 크기별 hit/miss | 실제 공정의 결함 공동분포 not found |
| 시간계수, scan durations | s, nm/s 등 | 장비 move/read/log, 시작/종료 시각 | 해당 설비 실제 전체 cycle time과 drift 계수 not found |

근거: https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa ; https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers ; https://www.boin-gmbh.com/pdf/ApplNote1-Selftest.pdf ; https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method

### 4.3 실패 모드와 대응

| 적용 영역 밖 조건 | 실무 대응 |
|---|---|
| 측정기·stack·target가 달라짐 | 동일 measurand와 계측 연산자 확인, MSA 재실시. MF576 범위 및 SK hynix/KLA 사례: https://store-us.semi.org/products/mf057600-semi-mf576-test-method-for-measurement-of-insulator-thickness-and-refractive-index-on-silicon-substrates-by-ellipsometry ; https://semiengineering.com/in-cell-overlay-metrology-by-using-optical-metrology-tool/ |
| edge exclusion을 바꾸거나 wafer notch 방향 오류 | 비교 마스크 및 좌표 변환을 다시 등록, 별도 edge geometry profile. https://store-us.semi.org/products/m07700-semi-m77-test-method-for-determining-wafer-near-edge-geometry-using-roll-off-amount-roa |
| 공간 기저 rank 부족 또는 high-order 과적합 | 최소 모델 또는 추가 측정; 추정오차 기반 계수 gating은 벤더 기능이지 범용 검정 아님. https://www.teasystems.com/UserArea/Literature/Manuals/WeirManualPW.pdf |
| spot보다 작은 결함, 큰 미측정 간격 | 국부 결함 검사 별도 사용, UNKNOWN 영역 표시. bare wafer 검출 지침 참고: https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method |
| 회전 시 맵이 바뀌거나 reference bias 증가 | tool drift 및 reload 점검; 웨이퍼 추세 계수를 업데이트하기 전에 측정계 검증. https://www.boin-gmbh.com/pdf/ApplNote1-Selftest.pdf |
| invalid site가 실제 결함 위치와 일치 | 자동 삭제 후 정상판정 금지, 이유 코드·원시값 유지. https://www.boin-gmbh.com/pdf/ApplNote3-Editing.pdf |

[제안] 결함 capture를 나타낼 때 별도 truth가 있는 결함 instance 집합 D_ref의 크기 bin마다 \(CR=TP/(TP+FN)\), false positives는 FP/wafer 또는 FP/mm² 등 지정 분모로 보고한다. 매칭 거리 mm와 동일 결함의 중복 검출 처리 사전 지정. 분모가 0이면 undefined. 이것은 TAKT 검증 계약이며 M50의 전문에 있는 exact CR/FCR 계산식이라고 주장하지 않는다. M50의 구체 계산 조항: not found(공개 초록만 열람). https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method

## 5. (d) 새로 확인한 공개 reference wafer와 sparse 평가 가능성

### 5.1 삼성전자 R&D: 316점의 단계형 박막 표준 시편

Park, Jangryul; Choi, Youngsun; Kwon, Soonyang; Lee, Youngjun; Kim, Jiwoong; Kim, Jae-joon; Lee, Jihye; Ahn, Jeongho; Kwak, Hidong; Yang, Yusin; Jo, Taeyong; Lee, Myungjun; Kim, Kwangrak (2024), Microsphere-assisted hyperspectral imaging: super-resolution, non-destructive metrology for semiconductor devices, Light: Science & Applications 13, 122. 전 저자 소속 삼성전자 계측/공정개발 R&D로 표시된다. 이 논문을 신규 학술 알고리즘 리뷰가 아닌 실제 산업 계측 기준시편 실험으로 채택한다. https://www.nature.com/articles/s41377-024-01469-3 ; https://doi.org/10.1038/s41377-024-01469-3

| 항목 | 실제 공개 내용 |
|---|---|
| 시편 | 4 inch Si wafer, SiO₂ 여섯 두께 영역 |
| 제조사 표기 | #1~#6: 494.4, 392.1, 288.3, 187.2, 83.1, 3 nm; 제조사가 보증한 정사각형 영역만 해당 |
| 계측 장비 | J.A. Woollam RC-2; 210~2500 nm, 200×500 µm 측정면적 |
| dense 기준 | Fig.8(c), x/y 4.5 mm pitch, 316개 실제 측정점 |
| 영역 정보 | Fig.8(a), (b): step region 및 인증 구역 위치 그림 |
| 별도 교차측정 | Table 1 및 Fig.4: #3/#4/#6의 RC-2 값 298.7/199.9/3.5 nm; 새 방법 결과 292.1/201.0/6.0 nm |
| raw 표·각 점의 uncertainty | 316점 x,y,z 원시 테이블, 반복측정 및 점별 불확도, 기준서의 exact serial 및 보증 U: not found |
| documented sparse mask | RC-2 316점 중 공개된 동일 장비 sparse subset의 전체 좌표·수치: not found. Fig.4의 3개 지정 영역은 별도 비교 계측이며 316점의 동일 위치 subset이라고 단정하지 않음 |

원자료 위치: 논문 Methods, Film thickness measurement by the conventional ellipsometer, Fig.8(c), Fig.8(a,b), Table 1 및 Fig.4. https://www.nature.com/articles/s41377-024-01469-3

[제안/해석] 이 시편은 자연스러운 식각의 방사 드리프트 모델이 아니라 불연속 영역에서 smooth reconstruction이 어디까지 깨지는지 볼 수 있는 stress test다. 제조사 nominal과 실제 RC-2 값의 차이에는 시편 상태 및 측정계 요인이 포함될 수 있으므로 차이를 σ_rep로 쓰지 않는다. 실제 좌표와 값이 담긴 파일 확보 전에는 그림의 색을 수치 truth로 쓰지 않는다. 기준 시편의 구역 레이아웃을 입력에 제공하는 arm과 제공하지 않는 arm을 분리한다.

### 5.2 BOIN의 121점 동일 시편 A/B' 비교

BOIN GmbH, WAFERMAP Application Note 1, Metrology Self Test (발행연도 not found): https://www.boin-gmbh.com/pdf/ApplNote1-Selftest.pdf

200 mm 산화막 웨이퍼에서 121점, 5 mm edge exclusion을 쓰며 동일 시편을 회전한 맵과 원래 맵을 비교한다. 도판 위치는 Figures: A, B, B' 및 Mathematical Operations C, D이다. 재측정 전후 맵의 차이가 실제 현장 점검 지표가 된다는 직접 사례다. 121점의 x,y,h 원시표, 장비 모델, optical fit 설정, 독립적인 점별 uncertainty 및 원시 sparse subset은 not found. 도판은 정성/요약 수치 검산 후보로 남긴다.

### 5.3 NIST SRM 2541: 좌표 및 불확도는 있지만 공개 개별값이 없는 경우

NIST Certificate of Analysis, SRM 2541, Certification Batch #2, issue 2004-01-06, p.2 Table 1a/1b 및 Table 2: https://tsapps.nist.gov/srmext/certificates/archives/2541.pdf

NIST의 절차는 지름 100 mm Cz p-type Si 기준물질의 center를 30° 회전하며 6회, 반경 5 mm와 10 mm를 각 60° 간격으로 6회씩 읽는다(총 18회; 고유 위치 13개). §2.3, Fig.1, NIST SP 260-131: https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication260-131.pdf

공개 인증서의 Table 1a/1b에는 23°C로 보정한 단위, 위치·각도(±3°) 및 expanded uncertainty가 있다. 그러나 웹에서 p.2의 표를 이미지로 확인한 결과 **serial number와 개별 실제 certified value 칸은 공란**이다. 이 파일을 실제 값이 제공된 raw dense data로 계산해서는 안 된다. 인증서 조건의 center 및 ring 불확도는 §4의 표에 정리했다.

[제안] 실물과 unit-specific 인증서를 확보하면 r≤10 mm의 제한적 radial/azimuth transfer 검증에 쓸 수 있다. 예를 들어 center 평균 및 5 mm ring을 제공하고 10 mm ring 6점을 hold out하는 시험. 단 이는 바깥 영역 외삽이며 전체 100 mm wafer의 dense reconstruction 검증이 아니다. 인증서 자체도 해당 SRM을 두께 표준으로 사용하지 말 것을 명시한다. 실제 serial별 값 확보: not found.

### 5.4 보조 reference와 업체 문서

| 자료 | 확보 수준 | 검증에 사용할 수 없는 이유 |
|---|---|---|
| Q. Wang, U. Griesmann, R. S. Polvani (2005), ASPE Summer Topical Meeting, NIST, Interferometric Thickness Calibration of 300mm Silicon Wafers | 1550 nm IR interferometer로 저도핑 기판 두께 맵 및 굴절률 고려 설명, NIST 공개 공간 이미지 | 원시 픽셀/좌표별 두께와 점별 인증 불확도, sparse 비교 not found; 막 두께/CD reference 아님. https://www.nist.gov/publications/interferometric-thickness-calibration-300mm-silicon-wafers ; https://www.nist.gov/news-events/news/2005/07/new-infrared-tool-measures-silicon-wafer-thickness |
| M. T. Stocker, R. M. Silver, R. Attota, J. S. Jun (2007), NIST SP 260-165, Calibrated Overlay Wafer Standard | SRM 5000 200 mm, 5 frame-in-frame 및 5 bar-in-bar 인증 target, traceability 방법 | overlay target 기준이며 dense full wafer map 및 해당 인증 wafer 개별 data not found. https://www.nist.gov/publications/calibrated-overlay-wafer-standard ; https://doi.org/10.6028/NIST.SP.260-165 |
| BOIN WAFERMAP Free Trial 3.73 | 벤더의 공개 설치 프로그램 | trial은 저장/내보내기 제한; 예제 wafer raw의 출처 및 불확도 not found. https://www.boin-gmbh.com/wafermap_download.html |
| KLA bare-wafer geometry 제품 소개 | MicroSense 등의 full wafer geometry map 및 SEMI metrics 지원 | 실제 고객 raw/교정 성적서 not found. https://www.filmetrics.com/products/wafer-manufacturing/wafer-metrology |

**증거 판정**: 이전 보고서의 NIST HfO₂·hBN 외에 실제 산업 측정의 그림과 좌표계/불확도 인증 구조를 더 찾았다. 그러나 이번 관점의 신규 자료 중 같은 wafer에서 공개 dense table, 공개 sparse subset 좌표·값, 독립적인 point uncertainty가 함께 충족되는 데이터는 **not found**. 따라서 실제 nm 단위 held-out 오차가 있는 것으로 서술하지 않는다.

## 6. (e) 실무형 held-out 판정 계약

### 6.1 P1 — 산업 표준 시편의 공개 그림을 실제 검증 세트로 승격

[제안] Park et al.의 316점 자료를 확보하는 경우 적용할 사전 등록 절차. 논문은 316점 측정 및 시편 영역을 실제로 기술하지만 아래 subsample/holdout은 본 연구의 신규 설계이고 아직 실행되지 않았다. https://doi.org/10.1038/s41377-024-01469-3

| 항목 | 고정할 내용 |
|---|---|
| 입력 history | 4 inch Si/6 thickness SiO₂ 기준 시편, 실제 제조/보관 이력, tool RC-2, 210~2500 nm, 200×500 µm footprint, x/y pitch 4.5 mm; 실제 증착 history/날짜/교정 세부 기록 not found |
| raw | Fig.8(c)의 316개 원시 좌표 및 thickness [nm] 요청. 좌표 원점·방위·wafer mask·invalid flags·파일 SHA256 기록 |
| 측정 불확도 | 같은 tool/site의 static 반복, reload 반복, 교정 및 reference artifact 보증 구역의 uncertainty. 미확보 시 INDETERMINATE |
| calibration | 다른 기준 시편 또는 다른 독립 정상 wafer에서 MSA 및 β/kernel 차수·파라미터 결정. test 316점 두께값을 사용하지 않음 |
| 사이트 계획 | 좌표만으로 중심점에 가장 가까운 유효점부터 9점 선택; 매번 이미 선택된 점까지 최소 거리가 가장 큰 점 선택(maximin). 동률은 x,y,원래 row ID 오름차순. 동일 mask에서 25점·56점·121점까지 중첩 확장하는 팔(비교용 제안 수) |
| 추가 팔 | 중심/축 중간/외곽점이 있는 실제 fab recipe를 별도 고정. 한 개 영역을 통째로 제외한 spatial-block arm은 smooth interpolation 외삽 실패 시험 |
| 모델 | raw sparse summary, 4항 WLS, WLS+IDW, WLS+기존 보고서 GP; 같은 입력 mask, 공통 장비 MSA 사용. 구역 레이아웃 제공 여부를 arm별로 고정 |
| 예측 observable | 입력에 없는 reference 위치의 RC-2 equivalent thickness [nm] 및 구역별 bias/극값, sampled uniformity, prediction uncertainty [nm] |
| 실행 순서 | coordinate-only mask/hash 고정→tolerance 승인→일부 y 공개→prediction/version/hash 저장→나머지 y 공개→채점 |
| 현재 상태 | 원시 데이터 및 uncertainty 확보 전. 9점이면 이론상 307 평가점(모든 316점 유효 가정); 실제 valid count, 사이트 좌표 및 RMSE: not found |

불연속 경계의 위험을 평가하기 위해 제조사 보증 사각형과 구역 경계의 거리도 기록한다. reference footprint가 경계에 걸치면 구역 nominal과 점 측정값을 섞지 않는다. 경계 구역 제외를 결과 보고 후 임의로 확대하지 않는다. 같은 316점의 공개 그림을 본 상태에서 결과를 조정하면 진정한 blind 시험이 아니므로 실제 values를 독립 담당자가 봉인하고 별도 시편을 추가하는 것이 바람직하다.

### 6.2 P2 — 실제 공정 정상/드리프트/결함 qualification wafer

[제안] TAKT post-etch의 실제 target에 맞춘 독립 현장 검증 계약. 실제 CD 또는 두께를 선택하고 다른 물리량으로 전이하지 않는다.

| 단계 | 사전 입력 |
|---|---|
| training | 알려진 제품/layer/chamber에서 정상 dense wafers, 독립 MSA; recipe 및 측정 조건 고정 |
| held-out 정상 | 새로운 wafer/lot, 동일 chamber와 recipe; 기존 calibration에 포함하지 않음 |
| held-out 방사 drift | engineering change나 공정 drift가 별도 기록으로 확인된 wafer; setpoint 및 event timestamp, 실제 dense map과 별도 확인 |
| held-out 국부 결함 | reference inspection 또는 별도 review로 결함 위치·크기가 확인된 wafer, 정상 대비 다른 원인; 데이터 없음이면 synthetic-only로 명시 |
| 시간 | wafer 출입·load·align·move·settle·read·unload event 로그; 물리 s 기준과 tick duration 고정 |
| 관측·출력 | raw sparse measurement, unmeasured site 예측 [nm], uncertainty, 실제 inspected fraction, 보간/미관측 flag |
| 비교 | 동일 wafer·동일 실제 site 목록, 정상/드리프트/국부 결함 각각 성능과 비용, reference uncertainty 동결 |
| 결과 | 실제 TAKT용 독립 dense wafer, 장비 MSA, tolerance 승인: not found |

실무 근거: SEMI MF1618의 균일도 평가 범위 https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers ; SEMI E89/ISO 5725-2 https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa ; https://www.iso.org/standard/90054.html ; 검출계의 독립 성능 https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method

### 6.3 채점 지표, 판정 허용치 및 guard band

[제안] reference point 집합 T, 입력 site S⊂T, held-out 집합 J=T∖S, m=|J|. \(e_i=\hat y_i-y_i^{ref}\) [nm]은 동일 footprint·measurand에서 비교한다.

$$B=\frac1m\sum_{i\in J}e_i,\qquad RMSE=\sqrt{\frac1m\sum_{i\in J}e_i^2},\qquad E_\infty=\max_{i\in J}|e_i|.$$

각 단위 [nm]. grid 분포가 비균일하면 별도 면적가중 점수 \(\sqrt{\sum v_i e_i^2}\) [nm], v_i≥0, Σv_i=1을 계산한다. m=0이면 점수 undefined. U_PP 오차는 %p, 범위 오차는 nm, 결함 instance recall은 % 또는 0~1. display map pixel을 검사 위치 분모로 세지 않는다. 차이의 불확도는 \(\mathrm{Var}(e)=u_{\hat y}^2+u_{ref}^2-2\mathrm{Cov}(\hat y,y_{ref})\) [nm²]; 동일 장비 공유 오차 여부에 따라 공분산을 처리한다.

[확립] ILAC G8:09/2019는 사양 적합성 진술 시 decision rule을 다루는 지침이다. 모델 검증에 아래 보수적인 판정식을 적용하는 것은 본 연구 제안이지 G8에서 정한 특정 RMSE 기준이 아니다. https://ilac.org/latest_ilac_news/revised-ilac-g8-published/

[제안] downstream 품질 소유자가 사양 [LSL, USL]과 위험예산을 정한 후 결과를 열기 전에 아래 수치를 고정한다.

- τ_RMSE, τ_bias, τ_max [nm]: map error 예산. 각각 별도 통과해야 한다.
- τ_U [%p]: full-reference와 재구성의 균일도 지표 오차 상한; 공식 및 분모를 동결한다.
- 최소 defect recall, 허용 false positives/wafer, 검사 cycle time 예산 및 out-of-domain 처리.
- reference uncertainty 및 허용된 오판 위험에 기반한 guard band. 장비 MSA를 먼저 수행한다.

예시(전적으로 가정한 계약, 양산 표준 아님): 제품 규격 폭 4 nm, half-width 2 nm에서 map error에 25% 배정하면 τ_RMSE=0.5 nm. reference 차이의 불확도 예산을 추가로 정한다. 제품의 점별 OK 판정을 하려면 예를 들어 \(\hat h_i-U_i\ge LSL,\ \hat h_i+U_i\le USL\)일 때에만 OK로 하는 보수적 규칙을 쓸 수 있다. U_i [nm]는 선택한 포함위험에 해당하는 확대불확도이며 재구성 추정오차와 계측 불확도의 중복 여부를 평가한다. 겹치면 UNKNOWN 또는 추가 계측. 개별 95% interval을 모든 site 동시 95% 보증으로 선언하지 않는다.

모델 검증에서 reference 오차의 동시 상한 \(U_i^{ref}\)가 성립하는 사건에 대해서는 삼각부등식으로

$$RMSE_{true}\le RMSE_{obs}+\sqrt{\frac1m\sum_{i\in J}(U_i^{ref})^2}.$$

이 상계가 사전 τ_RMSE 이내일 때 보수적 합격을 부여하는 선택지가 있다. 해당 상한을 확보하지 못하면 수학적 상계의 전제가 성립하지 않는다. reference uncertainty를 계산할 수 없는 P1·P2는 INDETERMINATE이며 채점 후 tolerance를 늘리지 않는다. 표준의 보편 τ 및 actual factory product tolerance: not found.

### 6.4 장비·통계 계산용 별도 검산

[제안] (i) Tempress Fig.3-5의 P/P, W/W 산술 예제를 파서/metric unit test로 이용하되 calibration evidence로 세지 않는다. (ii) BOIN 121점 회전 예의 평균은 유사하지만 위치 차분이 존재한다는 정성 검증을 instrument coordinate fault 주입 시험으로 모사한다. (iii) NIST SRM의 certificate에 기재된 U 및 단위를 ingest하는 parser는 빈 serial/value를 검출하고 검증을 중지해야 한다. 출처: https://nfc.arizona.edu/sites/default/files/2022-02/m220_383_02_process_manual.pdf ; https://www.boin-gmbh.com/pdf/ApplNote1-Selftest.pdf ; https://tsapps.nist.gov/srmext/certificates/archives/2541.pdf

위 예제의 숫자를 이미 본 상태에서 계산하는 시험은 unit test이지 독립 held-out accuracy test가 아니다. 위 테스트들은 이번 조사에서 프로그램으로 실행하지 않았다.

## 7. 산업 운영과 학술 방법 사이의 간극

### 7.1 실무는 사이트 최적화 이전에 계측 단계 선택을 한다

[관행] Critical Manufacturing의 MES 지침은 lot과 wafer 선택을 생산 흐름과 연동한다. SK hynix/KLA, Honggoo Lee et al. (2018), Semiconductor Engineering/KLA whitepaper, In-Cell Overlay Metrology By Using Optical Metrology Tool은 1x nm DRAM 사례에서 ADI/after litho의 빈번한 sampling(매 lot 또는 몇 lot마다)과 AEI/after etch의 bias 보정용 저빈도 sampling(예: 몇 주마다)을 구별했다. 광학과 CD-SEM 대체 가능성도 특정 target 및 DOE에서 비교했다. 이는 해당 제조 사례이며 현재 모든 fab의 정책은 아니다. https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf ; https://semiengineering.com/in-cell-overlay-metrology-by-using-optical-metrology-tool/

[관행] ASML YieldStar 공개 문서는 wafer상의 지정 target을 측정해 lithography에 피드백하는 운영과 post-etch in-device 고밀도 측정 가능성을 설명한다. YieldStar 1385의 실제 고객 recipe site 수·정확도 분포·시간 로그는 not found. https://www.asml.com/en/technology/lithography-principles/measuring-accuracy ; https://www.asml.com/en/en/products/metrology-and-inspection-systems/yieldstar-1385

[제안] TAKT에서 다음 네 가지 레버를 분리한다: lot 선택, wafer 선택, site 선택, 계측/검출 기술 선택. ADI의 과거 wafer 추정 맵을 다른 layer나 AEI에서 실제 관측으로 사용하지 않는다. 비용은 각 의사결정에서 측정 자원 사용시간과 재측정·대기, missed defect risk를 별도 추적한다.

### 7.2 이산시간 이벤트 구현

[제안] 동일 측정량·같은 wafer snapshot을 전제로 다음 이벤트를 적용한다.

| 이벤트 | 입력/저장 | 완료 처리 |
|---|---|---|
| select_lot/wafer | 제품/chamber/time sampling rule version | skip 이유와 eligible 분모 저장 |
| enter/load/align | wafer coordinate transform, tool calibration ID | 정렬 상태 및 offset |
| plan_sites | target/site list, mask, footprint, ordering | 계획 버전 고정 |
| measure_site | tool time, raw value, quality flags | 유효값/실패/반복 측정 저장 |
| reconstruct | 실제 측정된 값만, β/보간 version | measured, estimated, unknown 별도 배열 |
| decide/review | 제품 사양, uncertainty, guard band | accept, reject, unknown, resample |
| exit/save/restore | scan index, input history, bias state, RNG state, raw log | 재실행 시 이미 읽은 오차를 재추출하지 않음 |

물리 계측 소요시간 제안식 \(T=t_{load}+t_{align}+\sum_i(t_{move,i}+t_{settle,i}+t_{read,i})+t_{compute}+t_{unload}\) [s]. 대기시간은 queue ledger에 별도 기록한다. Δt [s]에서 올림 방식이면 완료 tick은 \(\lceil T/\Delta t\rceil\) (시작 tick 기준)이고 실제 물리 시간 T와 양자화된 시간 차이를 함께 기록한다. 실제 장비별 시간 계수는 instrument logs에서 취득한다. 위 식 자체는 구현 정의이며 벤더의 고정 처리시간이 아니다. MES sampling 근거: https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf

### 7.3 단순 모델과 고급 모델의 평가 기준

| 주제 | 기존 수학 모델 중심 관점 | 현장 관점에서 추가하는 제약 |
|---|---|---|
| 목적 | 최소 표본/예측 오차 | 불량 유출 및 false alarm, cycle time, 장비 자원, 교정 추적성 |
| 지도 | 완전한 reconstruction | 원시/추정/검출/unknown 분리 및 mask version |
| noise | 추정 분산 또는 nugget | 독립 repeat/reload/day/tool MSA, bias, rotation 시험 |
| 계수 | training fit의 성능 | 제품·chamber·target·recipe 조건부, 교정 wafer와 held-out 분리 |
| acceptance | 예측 RMSE 비교 | 동일 물리 단위와 사전 spec/uncertainty/decision rule |
| defect | 공간 상관 residual | 별도 검출계의 capture/false count, site sampling 한계 |

근거: https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa ; https://www.boin-gmbh.com/pdf/ApplNote1-Selftest.pdf ; https://www.teasystems.com/UserArea/Literature/Manuals/WeirManualPW.pdf ; https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/

## 8. 증거 분류 및 작업 한계

| 분류 | 판정 |
|---|---|
| 확립 | MF1618의 적용 범위, MF81의 방사·방위각 혼동, MF1529의 주변부 제한, M17의 equal-area 개념, MSA·교정·결정규칙, 기하/통계 항등식 |
| 관행/사례 | Tempress 5/9점 인수시험, BOIN 121점 회전 self-test와 raw 편집, Weir의 추세 계수 fitting, SK hynix/KLA의 ADI/AEI, 삼성전자 316점 기준 시편 |
| 미확립 | 특정 벤더 기능의 일반적인 우월성, 특정 고차항/3σ 규칙의 모든 공정 최적성, 5/9/121점의 결함 미검출 보증, 특정 장비 사양의 공정 전이 |
| not found | 신규 자료에서 dense raw+documented sparse subset+점별 uncertainty가 모두 있는 공개 검증 세트, 독립 측정한 300 mm post-etch β/ℓ/A_d 등의 범위, 정확한 장비별 실제 TAKT sampling pitch 및 운영창, 본 제품 합격 tolerance |
| 조사 한계 | 기존 보고서 전체 내용을 GitHub에서 조회하고 일부 긴 출력은 구간·URL 목록을 재조회. SEMI/ISO는 공개 Scope이며 유료 전문 미확보. 주요 vendor PDF는 본문을 열고 페이지 screenshot도 요청했으나 여러 문서에서 cache miss가 발생하여 추출된 텍스트/표를 사용했다. NIST SRM 2541 p.2는 screenshot 성공으로 빈 개별값을 직접 확인. 원시 316점 다운로드·계수 적합·현장 held-out 실행은 하지 않았다. Tempress 정확한 사이트 좌표 및 BOIN/Weir 자료의 정확한 발행연도는 not found. Deep Research 미사용. |
| 설계 선택 | 동일 물리량 snapshot의 4항 회귀 및 독립 MSA를 초기 기준으로 하고, IDW 비교와 점별 UNKNOWN을 신규 제안했다. P1의 9/25/56/121점 팔, P2의 qualification 계획, 예시 τ 및 guard band는 사전 계약 후보로서 산업 표준이나 독립 실측 결과가 아니다. |

실무 관점의 채택 상태는 OBSERVATION_MODEL_PROPOSED / CALIBRATION_REQUIRED / HELDOUT_PENDING이다. 시험 통과를 나타내는 상태는 실제 데이터와 판정서가 존재할 때만 부여한다.

## 9. 이 관점 때문에 우리 사례에서 바꿀 사항 → 근거 URL

| ID | 우리 사례에서 달라지는 권고 | 근거 URL |
|---|---|---|
| S118-P01 | 박막 uniformity 프로파일의 우선 표준을 MF1618로 지정하고 구체 계측법을 물리량별 분리 | https://store-us.semi.org/products/mf161800-semi-mf1618-practice-for-determination-of-uniformity-of-thin-films-on-silicon-wafers ; https://store-us.semi.org/products/mf057600-semi-mf576-test-method-for-measurement-of-insulator-thickness-and-refractive-index-on-silicon-substrates-by-ellipsometry |
| S118-P02 | 5/9점은 인수시험 recipe 후보, 121점은 점검 recipe 후보로 관리하며 edge·실제 좌표·관측률의 분모를 각각 저장 | https://nfc.arizona.edu/sites/default/files/2022-02/m220_383_02_process_manual.pdf ; https://www.boin-gmbh.com/pdf/ApplNote1-Selftest.pdf ; https://store-us.semi.org/products/m01700-semi-m17-guide-for-a-universal-wafer-grid |
| S118-P03 | 장비 좌표/재료 좌표와 radial/azimuth 성분 분리, 회전 self-test 및 low-order fit의 rank 검증 | https://store-us.semi.org/products/mf008100-semi-mf81-test-method-for-measuring-radial-resistivity-variation-on-silicon-wafers ; https://www.boin-gmbh.com/pdf/ApplNote1-Selftest.pdf ; https://www.teasystems.com/UserArea/Literature/Manuals/WeirManualPW.pdf |
| S118-P04 | 계측기 repeat/reload/time/tool/bias를 독립 MSA로 측정. E89 Inactive 명시, ISO 5725-2:2025와 traceability 적용 | https://store-us.semi.org/products/e08900-semi-e89-guide-for-measurement-system-analysis-msa ; https://www.iso.org/standard/90054.html ; https://tsapps.nist.gov/srmext/certificates/archives/2541.pdf |
| S118-P05 | U_PP, U_WW, U_RR와 dense map 오차의 산식을 구별, 양산 사양 미확보 시 합격하지 않음 | https://nfc.arizona.edu/sites/default/files/2022-02/m220_383_02_process_manual.pdf ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |
| S118-P06 | 결함 검출을 별도 채널로 관리하고 invalid/삭제/보간점의 provenance 및 unknown을 보존 | https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; https://www.boin-gmbh.com/pdf/ApplNote3-Editing.pdf |
| S118-P07 | 삼성전자 316점 step wafer를 신규 edge/discontinuity stress-test 후보로 등록, raw/uncertainty를 확보하기 전에는 미검증 | https://doi.org/10.1038/s41377-024-01469-3 ; https://www.nature.com/articles/s41377-024-01469-3 |
| S118-P08 | NIST SRM의 certificate 실제값 공란을 검출하고 물리량·유효 반경을 제한, probe/온도 보정 계수와 공간 계수 분리 | https://tsapps.nist.gov/srmext/certificates/archives/2541.pdf ; https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication260-131.pdf |
| S118-P09 | lot/wafer/site/기술 선택을 다른 이벤트와 비용으로 처리, ADI/AEI 데이터를 함부로 혼용하지 않음 | https://www.criticalmanufacturing.com/wp-content/uploads/2024/09/Advanced-MES-Capabilities-for-Semiconductor.pdf ; https://semiengineering.com/in-cell-overlay-metrology-by-using-optical-metrology-tool/ ; https://www.asml.com/en/technology/lithography-principles/measuring-accuracy |
| S118-P10 | held-out의 좌표 mask, 결과, 허용치, uncertainty 및 판정 규칙을 순서대로 봉인; substrate map 교환과 검증 성적을 분리 | https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping |
