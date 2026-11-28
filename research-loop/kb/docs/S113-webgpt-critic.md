---
id: S113-webgpt-critic
question_id: S113
domain: semiconductor-processes
source: webgpt-critic
title: 웨이퍼 절단 조건과 가장자리 깨짐
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_DICING 행의 공정 모델·실측 연결 한계
---
# S113 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 웨이퍼 다이싱 치핑 축약 모델의 반증 가능성: 반대 증거 · 실패 사례

조사일: 2026-11-29. 대상: TAKT의 웨이퍼 다이싱 단위 공정 및 공통 물리 엔진. 기존 일반 조사본을 master에서 읽었다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S113/webgpt.md). 기존의 미변형 절삭두께, 취성 파괴 스케일, 거리 기반 포아송/Weibull, 테이프 지지 모델의 소개를 되풀이하지 않고, 그 가정이 깨지는 경우와 검증을 반박하는 자료를 찾았다. 기존 보고서에 없는 원문을 우선했다. Deep Research는 사용하지 않았다.

**표기:** [실측]은 해당 시험에서 보고된 관찰, [조건부]는 시험 범위에 한정된 결과 또는 저자 해석, [무효/부재]는 관찰된 차이가 없거나 자료가 확보되지 않은 경우, [제안/유도]는 이번 보고서의 설계 또는 수학적 결과다. not found는 이번 검색에서 발견하지 못한 증거이지 그 현상의 부재를 의미하지 않는다. 아래에 기재한 수치의 실험 범위는 안전한 장비 운전 범위와 동일하지 않다.

## 1. 핵심 판정 — 치핑을 예측하는 것과 다이싱을 검증하는 것은 다르다

기존 후보는 정상적인 단일 재료·단일 패스·고정 공구 상태에서의 국소 모델로 남길 수 있다. 그러나 모든 공정에 걸쳐 절삭부하를 낮추면 치핑이 감소한다는 단조성, 테이프를 강하게 지지하면 언제나 개선된다는 단조성, 하나의 최대 치핑 폭으로 패키지 신뢰성을 계산할 수 있다는 가정은 채택하지 말아야 한다.

| 반증 대상 | 새로 확인한 관측 | 판정 |
|---|---|---|
| 회전수 증가, 이송 감소가 두 면 모두에 유리 | MEMS step-cut에서 하면의 선호 방향이 상면과 반대. [C1] https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf | 범용 단조 모델 기각 |
| 연삭의 외주 입자 모델로 다이싱 부하 설명 가능 | 얇은 블레이드 측면의 절삭력이 무시하기 어려움. 절단 방향에 따른 부하-결손 관계도 다름. [C2] https://doi.org/10.1299/kikaic.65.801 | 측면 접촉과 절단 방향을 분리 |
| 치핑을 줄이면 항상 다이 강도가 증가 | DISCO 비교에서 기존 연삭 손상이 남은 조건은 DBG의 강도 개선이 관찰되지 않음. [C3] https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-03_Silicon%20wafer%20thinning%2C%20the%20singulation%20process%2C%20and%20die%20strength_20160610.pdf | 경쟁 손상 상태 필요 |
| 치핑이 크면 강도가 낮다 | 직접 접합 웨이퍼가 더 큰 전면 치핑에도 더 높은 강도를 보인 사례. [C4] https://doi.org/10.1016/j.jmapro.2020.08.050 | 치핑과 강도 분리 |
| 접착력이 클수록 지지가 좋아 총수율도 개선 | 상면까지 감싼 테이프의 세정·박리 실패와 조건 탈락. [C5] https://doi.org/10.30486/mjee.2024.2001373.1323 | 지지 이득과 제거 실패를 별도 계산 |
| 알려진 물성 K_IC 하나를 바로 삽입하면 독립 검증 완료 | 압입 균열법에 대한 NIST 연구자의 근본적 비판. [C6] https://www.nist.gov/publications/vickers-indentation-fracture-toughness-test | 시험법 적격성 우선 |

**결론:** 최소 모델은 현상별 관측 연산자를 가진, 상태 의존·면별·패스별 모델이어야 한다. 공구 파손/다이 이탈/비관통 등의 실패 상태도 정상 결과와 함께 기록하고, 지원하지 않는 조건에서는 예측을 보류한다. 이 결론은 반례를 만족시키기 위한 설계 권장이지 이 복합 모델의 정확도를 입증한 논문이 있다는 뜻은 아니다.

## 2. 직접 반대 증거: 왜 통상적인 레시피 최적화가 실패하는가

### 2.1 [C1] MEMS step cut — 하면에서는 이송속도 효과가 뒤집힌다

Annina Eklund (2015), *Characterization of Step Cut Chip Dicing Process in MEMS Element Manufacturing*, Aalto University 석사학위논문, Murata Electronics Oy의 가속도 센서 생산 공정 실험. 공개 원문 https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf. §2.1, §2.2.4, §2.3, §3.1–3.2, Table 1–7, 9, Figs. 30–31, 43–47 참조.

실험은 유리층을 포함하는 두께 825 µm의 Si 기반 MEMS 구조에서 진행되었다. Table 1–3: UV 테이프 150 µm, Z1 금속결합 블레이드(외경 58 mm, 두께 0.15 mm), Z2 금속결합(55 mm, 0.10 mm) 또는 니켈결합(56 mm, 0.10 mm). 스크리닝은 feed 4/7 mm/s, 회전수 27,000/35,000 rpm, 첫 절삭 깊이비 0.33/0.75. 테이프 관통 깊이 40 µm. 최적화는 6/7 mm/s, Z2 27,000/30,000 rpm, 첫 절삭 깊이비 0.33/0.50. 단결정 벌크 Si의 단일 블레이드 시험으로 바꿔 읽으면 안 된다. 출처: 위 PDF의 Table 1–6.

[조건부 반증] 상면은 작은 이송·높은 회전·깊은 첫 절삭 쪽을, 하면은 반대 방향을 선호했다. 더 깊은 첫 절삭으로 Z2의 제거량을 줄이면 하면도 개선된다는 연구자의 초기 예상과도 달랐다. 저자는 잔여 재료의 지지력 및 공구의 자생 연마를 가능한 원인으로 제시했다. 메커니즘을 독립적으로 검증한 시험은 not found. §3.2.2. https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf

[실패 사례] 스크리닝 run 2와 4에서 블레이드가 파손되었으나 같은 설정으로 재시험하자 파손이 재발하지 않았다. Table 7에는 재시험의 결과가 실렸다. §3.1. 이 사례는 동일 명령값으로도 실패 위험이 달라질 수 있다는 근거이며, 두 실패를 지운 성공 조건표만으로 안전 경계를 추정할 수 없다는 직접적인 경고다. 확률의 분모(전체 시도·노출 거리), 고장 전 센서 이력과 파손 발생 시각은 not found. https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf

[무효 결과] 최적화의 상면 광학 영상에서는 조건 간 뚜렷한 차이를 판독하지 못해 등급화를 생략했다(§3.2.1, Fig. 43). 이는 통계적 동등성 시험의 통과가 아니다. 또한 §3.2.3에서는 Z2 마모와 이송의 관계가 앞선 결과와 일치하지 않는 작은 차이를 지적했다. 독립 반복 없이 실제 부호가 확정되었다고 해석하지 않는다. https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf

**우리 모델의 반증 조건:** 같은 재료/패스에서 실제로 이송을 올렸을 때 앞면은 악화하지만 뒷면은 개선된다면, 단일 부호 제약 또는 단일 스칼라 품질 함수는 실패다. 결과가 역전되는 것은 상호작용이 필요하다는 뜻이지 모든 블레이드에서 고속 이송이 유리하다는 뜻이 아니다.

### 2.2 [C2] 외주 연삭 이론의 숨은 가정 — 측면 절삭·방향

Toshiharu Miwa, Ichiro Inasaki, Isao Yukawa (1999), *Blade Wear and Wafer Chipping in Dicing Processes*, Transactions of the Japan Society of Mechanical Engineers Series C, 65(630), 801–806. DOI https://doi.org/10.1299/kikaic.65.801 ; 공개 일본어 PDF https://www.jstage.jst.go.jp/article/kikaic1979/65/630/65_630_801/_pdf/-char/en. 원문 PDF 페이지 802–805를 이미지로 확인했다.

Table 1의 단결정 Si 두께 0.43 mm, blade 외경 55.56 mm, 두께 0.02/0.03 mm, feed 10–100 mm/s, 주속 58.2–116.4 m/s, 깊이 0.1–0.4 mm, 물 0.8 L/min. 서로 다른 결합재 등급·입도·농도를 포함한다. 이 실험은 주로 부분 홈의 표면 손상 및 공구 마모 시험이며 테이프 완전 관통의 하면 치핑 보정으로 쓸 수 없다. 출처: 위 PDF Table 1, Fig. 1.

[실측/조건부] Fig. 5는 절삭 깊이가 증가할 때 블레이드 측면의 힘 기여분이 커지는 것을 보여준다. Fig. 9는 up-cut과 down-cut의 정상력-최대 절단폭 관계가 다름을 보여준다. Fig. 7의 L8 요인 분석에서는 설정된 7개 요인의 수준 내에서 공정 조건 A–D가 최대 치핑 폭 변동의 99.3%, 블레이드 요인 E–G는 0.7%를 설명했다. 이 값은 다른 grit/결합재/재료에도 동일한 효과 비율이 적용된다는 뜻이 아니다. L8(2^7)에서 일곱 1자유도 주효과와 절편으로 8개 관측을 설명하면 잔여 자유도가 0이라는 설계상의 계산도 중요하다(추가 반복이나 별도 오차 추정 여부는 원문 해당 분석에서 확인되지 않음). https://www.jstage.jst.go.jp/article/kikaic1979/65/630/65_630_801/_pdf/-char/en

[모델의 반증] 최대 미변형 두께 하나만 같게 만들었다고 측면 접촉 길이, 공구 방향, 전체 절삭력이 동일하다고 판정해서는 안 된다. 원문의 실제 힘 근사식은 4절에서 다룬다.

### 2.3 [C3] 연삭 손상이 남으면 치핑 저감의 이득이 사라진다

DISCO Sales Engineering Department (2016), *Silicon wafer thinning, the singulation process, and die strength*, DISCO Technical Review, February 2016. 장비업체 기술보고서(동료심사 독립 재현과 구분). 원문 https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-03_Silicon%20wafer%20thinning%2C%20the%20singulation%20process%2C%20and%20die%20strength_20160610.pdf.

§3.1의 200 µm Si, #2000/#4800 연삭 및 standard full cut 시험에서 연삭 자국과 하중 방향의 조합에 따라 3점 굽힘 강도가 달라졌다. §3.2에서 약 2 µm를 제거한 CMP와 dry polishing(DP) 사이의 강도 차이를 발견하지 못했고 평균·최대 강도가 크게 개선되지 않았다. §3.3, Fig. 7에서 #2000 연삭면을 유지할 경우 full cut과 dicing before grinding(DBG)의 강도 차이가 없었으나 DP 처리군에서는 DBG가 유리했다. Fig. 3의 현미경 비교 사진에는 100 µm 스케일이 있다. 원시 개별 폭과 개별 하중의 대응표, 동등성 한계와 불확도는 not found. https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-03_Silicon%20wafer%20thinning%2C%20the%20singulation%20process%2C%20and%20die%20strength_20160610.pdf

이것은 치핑이 무의미하다는 증거가 아니라, 다른 손상이 이미 지배하는 상황에서는 치핑 감소가 관심 출력에 영향을 주지 않을 수 있다는 조건부 음성 결과다. 우리 시뮬레이터에서 웨이퍼 연삭 이력 또는 이전 공정에서 형성된 손상은 다이싱 시작 시 초기조건이어야 한다. 다이싱에서 새로 생성된 손상만을 최종 테스트 불량으로 연결하면 원인을 잘못 할당한다.

### 2.4 [C4] 큰 치핑에도 강도가 더 높았던 적층 웨이퍼

Fumihiro Inoue, Arnita Podpod, Lan Peng, Alain Phommahaxay, Kenneth June Rebibis, Akira Uedono, Eric Beyne (2020), *Morphological characterization and mechanical behavior by dicing and thinning on direct bonded Si wafer*, Journal of Manufacturing Processes 58, 811–818. DOI https://doi.org/10.1016/j.jmapro.2020.08.050 ; 출판사 https://www.sciencedirect.com/science/article/pii/S1526612520305624.

[실측] 공개 초록과 본문 발췌에서 단일 웨이퍼와 직접 접합 웨이퍼(상부 Si 5 µm)를 비교했다. Fig. 4의 전면 광학 비교는 총두께 45 µm를 사용했고, 더 큰 전면 치핑이 접합 시편에서 관찰되었다. 단면에서 치핑 시작점은 접합면 자체가 아니라 SiCN–SiO₂ 계면으로 보고되었다. 그럼에도 접합 시편의 다이 강도는 더 높았다. 저자의 응력 완충 설명은 가설이다. 직접 원문 열기에서 403 제한이 있었으므로 출판사 공개 초록/본문 발췌 이상으로 수치 강도나 도표 위치를 단정하지 않는다. https://www.sciencedirect.com/science/article/pii/S1526612520305624

**모델 제한:** 3D 집적/low-k/금속막 등이 있는 웨이퍼에 벌크 Si 계수를 전이하여 치핑, 계면 파손 및 강도를 동시에 예측한다는 주장은 검증되지 않았다. 재료 분류는 Si라는 한 문자열로 충분하지 않다.

### 2.5 [C5] 테이프를 더 많이 붙이는 전략의 실패와 선택 편향

Mohd Syahrin Amri, Ghazali Omar, Mohd Syafiq Mispan, Fuaida Harun, Zaleha Mustafa (2024), *Semiconductor Chipping Improvement via a Full Sandwich Wafer Mounting Technique*, Majlesi Journal of Electrical Engineering 18(1), 145–163. https://doi.org/10.30486/mjee.2024.2001373.1323 ; 공개 PDF https://oiccpress.com/mjee/article/download/5048/2061.

시험은 300 µm 비회로 Si, 6×6 mm 다이, single cut, 40,000 rpm, 30 mm/s 조건으로 설명한다(Table 3). Table 2의 명세를 폭으로 정규화한 값은 아래와 같다. mN/25 mm를 N/m로 바꾸는 배율은 0.04이다.

| 테이프 명세 | 총두께 µm / 접착층 µm | UV 전 N/m | UV 후 N/m | full sandwich 상면 박리 면적 비율 |
|---|---:|---:|---:|---:|
| UV A | 85 / 5 | 196 | 3.2 | 70% (실패) |
| UV B | 85 / 5 | 124 | 1.2 | 100% (통과) |
| Non-UV | 80 / 10 | 37.6 | 해당 없음 | 0% (실패) |

출처: Table 2, Table 6. https://oiccpress.com/mjee/article/download/5048/2061. 수치는 테이프 제품 명세를 변환한 것으로 독립 측정한 정상강성이나 파괴에너지의 범위가 아니다.

[실패] 상면 테이프가 세정으로 제거되지 않은 조건들이 Table 4에 보고되며, 박리 시험의 탈락 조건은 Table 5–6 및 Fig. 18에 있다. UV B도 UV 처리 1회와 2회에서는 각각 50%, 80% 박리에 그쳤고 3회에서 100%였다. 여기서 100%의 분모는 시험의 상면 박리 영역이지 전 생산 다이의 무불량률이 아니다. 또한 Fig. 14는 일정 박리 요건과 균열 검사에 따라 평가를 중단하는 흐름이다. https://oiccpress.com/mjee/article/download/5048/2061

[계측 불일치] §2.3에는 테이프 두께의 30% 절입이라고 설명하지만 Table 3의 Cut Depth 설정은 0.0065 mm이다. 85 µm의 30%는 25.5 µm이며 6.5 µm와 같지 않다. 장비 Z 기준(척/필름/블레이드 원점), 정의 및 실제 깊이 확인이 없으면 모순으로 단정하지도, 두 값을 같은 물리 깊이로 사용하지도 않는다. 정합된 절입 이력은 not found. https://oiccpress.com/mjee/article/download/5048/2061

[비판적 해석] 박리에 성공한 조건의 치핑 면적 감소는 좋은 소식이지만, 탈락 조건의 치핑 분포는 알 수 없다. 구조적 지지 방식과 제품 tape_id도 동시에 바뀌어 있기 때문에 차이를 테이프 탄성률의 단독 효과로 식별하지 못한다. §2.3의 웨이퍼 3장 설명 및 §2.6의 조건당 다이 30개를 보면 다이 수준 반복으로 웨이퍼 수준 독립 반복을 대신할 수 없다. 장비/테이프 lot가 다른 독립 재현은 not found.

## 3. (a) 공정 경계와 입력 계측 — 어느 값이 실제 물리량인가?

이 절의 계약은 제안이다. C1–C5에서 실제로 확인된 실패를 누락시키지 않는 목적이다. 공정 시작은 최초 절삭 접촉 직전, 종료는 최종 다이 분리 후의 지정 검사 시점으로 하되 사전 연삭, 지지, 세정, UV, 테이프 박리 및 픽업을 별도 이벤트로 둔다. C1은 하면 검사 전 테이프 전사, C5는 상면 박리 및 후속 검사로 관측이 달라지는 실제 예다(https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf ; https://oiccpress.com/mjee/article/download/5048/2061).

| 필수 실제 입력 | 잘못된 대체 | 계측/실패 분리 제안과 근거 |
|---|---|---|
| 국소 전체 두께 T(x,y), 각 층 두께 T_l [µm] | 웨이퍼 명목 두께만 | 실측 두께지도, 적층 단면 교정, 패스 경로 좌표 정합. C4의 층 계면 반례: https://doi.org/10.1016/j.jmapro.2020.08.050 |
| 블레이드 외경 D, 실제 폭 b, 노출 e, 끝단 곡률 r_e [mm], 양 측면 상태 | 구매 시점의 명목 grit·직경만 | 절삭 전후 교정된 형상 측정, SEM/홈 단면으로 프로파일 확인, 공구 ID/드레싱 및 누적 절삭거리 기록. C1 §2.3, C2 Fig. 5: https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf ; https://doi.org/10.1299/kikaic.65.801 |
| 실제 n(t) [rpm], v_f(t) [mm/s], 방향, Z(t), pass_id | 레시피 평균, 두 패스를 하나로 합산 | 시간 동기된 encoder/spindle/Z 로그, 실제 진행 방향·가감속·드레싱·절단 순서. C1 및 C2: 위 두 URL |
| 실제 냉각 Q_j(t) [L/min], 노즐별 압력 [Pa], 온도 [°C] | 총 공급량이나 밸브 개도 하나 | 유량계 또는 질량/시간 교정, 노즐 위치·분사 유무, 공급 이상을 별도 상태. C2 Table 1의 물 유량은 해당 장비에서만 확보됨: https://doi.org/10.1299/kikaic.65.801 |
| 실재 테이프 침투 p(t) [µm], 필름/접착층 두께, 접촉/기포, UV 전후 박리력 [N/m] | 장비 화면의 depth 값을 그대로 사용 | Z 기준면을 기록하고 단면으로 검증; 후속 박리/다이 이탈을 별도 이벤트로 계수. C5의 깊이 정의 불일치: https://oiccpress.com/mjee/article/download/5048/2061 |
| 초기 연삭 자국 방향, Ra/Rz [µm], 선행 균열 지도 | 초기 웨이퍼 상태 무결함 고정 | 사전 표면/단면 검사, 이전 공정의 손상 상태 상속. C3 Fig. 5–7: https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-03_Silicon%20wafer%20thinning%2C%20the%20singulation%20process%2C%20and%20die%20strength_20160610.pdf |

정의: 좌표가 위에서 아래로 양의 절삭깊이 a(t)로 환산되었다면 p(t)=a(t)-T(x(t),y(t)). p<0은 미관통, p>0은 테이프 침투에 해당하는 기하학적 정의다(블레이드 형상, 척 변형 및 웨이퍼 변형을 무시한 1차 근사). a 명령값과 실측값은 구분한다. p가 작더라도 끝단 곡률이나 실재 국부 지지 때문에 잔류 립이 있을 수 있으므로 단면 확인으로 분리 판정한다. C1 Fig. 17은 이에 해당하는 설명이다: https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf.

냉각수에 대해서는 공급 장부 V_w=(1/60)∫Σ_j Q_j(t)dt [L]로 기록한다(t는 s). 동일 총수량으로 국부 냉각, 윤활, 칩 배출 상태를 유일하게 결정할 수 있다는 계측 모델은 not found. 노즐별 독립 유량-치핑 분포 계수, 노즐 막힘 임계치, 온도 이력의 독립 보정 범위 역시 not found. 기존 일반 조사본의 직교 DOE 계수도 실제 전달 함수로 승격하지 않는다.

## 4. (b–c) 지배식과 계수: 물리식이 반증되는 위치를 따로 둔다

### 4.1 힘을 계측하는 축약 모형 — 새로운 수치 계수의 후보, 그러나 치핑 계수는 아니다

[C2]의 Eq. (9), (10)–(13), (14)를 다음처럼 정리한다.

$$
F_t=F_{to}+F_{ts},\qquad q_e=\frac{v_f}{v_s}a,\qquad \frac{F_t}{b}=K q_e^{\alpha},\qquad F_n=\lambda_F F_t.
$$

$$
v_s=\frac{\pi D n}{60},\qquad \Delta V_{\rm wear}=w_s F_n\Delta L.
$$

Miwa의 원 논문은 q_e를 Q로 표시한다. 여기서는 냉각수 유량과 구별했다. v_f,v_s는 동일한 속도 단위(예: mm/s), a,b,D,L은 mm, n은 rpm, q_e는 mm, F_t,F_n은 N, F_to는 외주부 접선력, F_ts는 측면 접선력, ΔV_wear는 mm³, w_s는 mm²/N이다. K의 단위는 N/mm^(1+α)이며 단위계를 바꾸면 수치가 변한다. 첫 식은 힘 분해, 두 번째 근사식은 전체 힘의 경험 회귀이지 서로 독립 측정한 외주 및 측면 전달계수가 아니다.

| C2 원문 Eq. (12)–(14) 계수 | down cut | up cut |
|---|---:|---:|
| K (mm, N 기반) | 2.19×10⁶ | 9.86×10⁴ |
| α (무차원) | 1.41 | 1.05 |
| λ_F (무차원) | 1.45 | 2.30 |
| w_s (mm²/N) | 6.14×10⁻⁷ (Fig. 12의 down-cut 계열) | not found |

출처: Miwa et al. (1999), pp. 804–805, Eq. (12)–(14), Figs. 6, 12. https://www.jstage.jst.go.jp/article/kikaic1979/65/630/65_630_801/_pdf/-char/en.

검산 예(이 보고서의 산술, 치핑 실측값 아님): a=0.3 mm, b=0.03 mm, v_f=70 mm/s, v_s=87,300 mm/s라면 q_e≈0.00024055 mm. 위 식을 대입하면 down의 F_t≈0.52 N, F_n≈0.75 N, up의 F_t≈0.47 N, F_n≈1.08 N. 같은 절삭 형상과 상대 속도라도 방향별 분력이 달라진다. 실제 측정된 힘에 대해 먼저 검증해야 하고, Fig. 9의 관계를 고려하면 힘이 같더라도 치핑이 같다고 단정할 수 없다.

이 계수들은 절삭력 시험의 회귀 추정치이며 치핑 영상으로 역추정한 값과는 구분된다. 파라미터의 공분산, 재현성 신뢰구간, 측정 동력계의 표준불확도, 신규 블레이드에 대한 독립 계수 범위는 not found. 서로 다른 방향의 K값 사이를 임의 보간하는 것도 금지한다. 적용 범위는 C2 Table 1과 Fig. 6/12의 실제 조건에 한정한다. 재료·공구·힘 센서 변경 후에는 재측정해야 한다.

### 4.2 파괴인성 입력 — 독립 측정의 이름만으로는 부족하다

George D. Quinn, Richard C. Bradt (2007), *On the Vickers Indentation Fracture Toughness Test*, Journal of the American Ceramic Society 90(3). DOI https://doi.org/10.1111/j.1551-2916.2006.01482.x ; NIST 공개 초록 https://www.nist.gov/publications/vickers-indentation-fracture-toughness-test.

[C6]은 Vickers 압입에서의 복잡한 잔류응력·균열 정지 조건을 표준화된 균열 전파 시험과 동일시하는 것에 반대한다. 표준 참조 재료의 비교 및 기존 결과의 불일치를 근거로 세라믹의 압입 파괴인성법을 신뢰할 수 없는 방법이라고 결론 내렸다. 이것은 저자의 강한 방법론적 결론이고 모든 Si 압입 실험이 무가치하다는 직접 검증은 아니다.

기존 보고서의 d_c ∝ E K_c²/H³ 관계(원식 Bifano, Dow, Scattergood, 1991, https://doi.org/10.1115/1.2899676)를 쓰면, 상대 민감도의 일차 근사는

$$
\frac{\delta d_c}{d_c}\approx \frac{\delta E}{E}+2\frac{\delta K_c}{K_c}-3\frac{\delta H}{H}.
$$

E,H [Pa], K_c [Pa√m], d_c [m]. 같은 E,H에서 K_c를 1/2로 입력하면 임계깊이는 1/4가 된다. 이는 수학적 예시이지 실제 Si 물성 범위가 2배라는 주장도 아니다. 압입법의 체계적 바이어스가 있으면 이 식의 불확도는 단순 반복 표준오차로 해결되지 않는다. 출처: 위 Bifano 식 및 Quinn–Bradt.

권장: K_c에 시험법/방향/시편·균열 형상/검증 범위를 연결하고 모델 입력에 유효성 플래그를 저장한다. 다이싱과 동일한 결정·환경·하중 영역에서 독립 검증된 보편적 유효 K_c, 동적 입자 수준 혼합모드 계수의 범위는 not found.

### 4.3 더 작은 상태 의존 모형: 공구 상태 때문에 단조성이 역전될 수 있다

아래는 C1, C2의 반증을 만족시키기 위한 제안식이며 발표된 Si 치핑 공식이 아니다.

$$
z_{j+1}=\operatorname{clip}_{[0,1]}\!\left[z_j+\Delta L_j\{k_{\rm load}(x_j,p_j)(1-z_j)-k_{\rm sharp}(x_j)z_j\}\right].
$$

$$
\mu_f(x_j,z_j)=\beta_{0,f}+\beta_{F,f}\ln(F_n/F_0)+\beta_{z,f}z_j+\beta_{p,f}\phi(p_j,T_j)+\beta_{r,f}r_j.
$$

z는 공구 막힘/둔화 정도의 무차원 잠재 상태(0–1), ΔL은 새 절삭거리 [mm], k_load,k_sharp는 mm⁻¹, x는 실제 레시피·블레이드·지지의 벡터, p,T는 같은 길이 단위, φ는 지지/잔류 두께의 무차원 특징, r_j는 패스·재료·방향의 범주 또는 무차원 특징, F_0는 양의 기준힘 [N]. μ_f는 예를 들어 log(W_f/W_0)의 위치모수이며 W_0는 양의 기준 폭 [µm]; β는 무차원이다. f는 전면/후면으로 분리한다. z의 상태 적분은 한 스텝이 길어지면 결과가 바뀔 수 있으므로 정상계수 구간에서 해석적 적분을 고려한다.

가령 k_load,k_sharp가 상수이면 z*=k_load/(k_load+k_sharp)이며

$$
z(L+\Delta L)=z^*+[z(L)-z^*]e^{-(k_{\rm load}+k_{\rm sharp})\Delta L}.
$$

두 계수가 모두 0이면 z는 변하지 않는다. k 값의 독립 실측 범위 및 z의 직접 센서는 not found. SEM 형상, 전류의 무부하/부하 분리, 힘 및 블레이드 프로파일을 계측할 수 있을 때만 잠재 상태 모델을 보정한다. 근거: C1의 자생 연마 해석 및 C2의 마모 시험(https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf ; https://doi.org/10.1299/kikaic.65.801).

반대 결론이 가능한 조건을 수학적으로 표현하면 이송 v에 대해

$$
\frac{d\mu_f}{dv}=\frac{\partial\mu_f}{\partial v}+\frac{\partial\mu_f}{\partial z}\frac{dz}{dv}+\frac{\partial\mu_f}{\partial p}\frac{dp}{dv}+\cdots .
$$

직접 하중 효과가 양수여도 공구 자생연마로 z가 감소하고 그 간접항이 충분히 크면 전체 미분은 음수가 된다. 이 분해는 인과계수를 식별한 결과가 아니라 부호 역전의 가능한 구조다. 실제 시뮬레이터에서 부호를 결정하기 전에는 동일 블레이드의 시간 이력 실험이 필요하다.

### 4.4 치핑 분포는 최대값 자료만으로 결정할 수 없다

기존 보고서는 길이당 포아송 발생률 λ 및 조건부 크기분포 F를 후보로 두었다. 본 절은 그 식이 관측으로부터 식별되지 않는다는 반증을 제시한다. Poisson의 정의: https://www.itl.nist.gov/div898/handbook/eda/section3/eda366j.htm (NIST/SEMATECH). 아래는 그 정의에서의 수학적 유도이며 웨이퍼에서 해당 분포를 실증했다는 뜻이 아니다.

검사 길이 L [mm], 실제 사건 발생률 λ [개/mm], 개별 폭 W [µm], 생존함수 S(w)=1-F(w)라 하자. 독립 포아송 사건 가정 아래

$$
P(M\le w)=\exp[-L\lambda S(w)].
$$

최대폭 M의 분포가 알려져도 측정 한계 d 이상의 자료만 있으면 확인되는 것은 λS(w), w≥d라는 곱이다. 모델 A의 발생률이 λ, 모델 B가 2λ이며 B의 사건 중 절반은 검출한계 미만, 나머지 절반은 A와 동일한 크기분포라면, w≥d에서 S_B(w)=S_A(w)/2이다. 따라서 모든 검사 길이에서 관측된 최대 분포와 검출된 사건 수 분포가 동일할 수 있다. 실제 미검출 사건수, 손실 면적 및 후속 균열 위험까지 동일하다는 결론은 나오지 않는다. 완전한 검출과 무치핑 확률 등 추가 정보가 있다면 식별 가능성이 달라지므로 최대값이 어떤 경우에도 무용하다는 주장도 아니다.

두 번째 실패: 조건부 Poisson인데 wafer별 위험 Λ=λL가 서로 다르면(공구·기포·층 상태 등) 주변 분포는 혼합된다.

$$
E[N]=E[\Lambda],\qquad \operatorname{Var}(N)=E[\Lambda]+\operatorname{Var}(\Lambda).
$$

이는 전분산 법칙의 유도. λ 고정 가정은 후항을 버린다. λ가 평균 \bar\lambda, shape k>0인 gamma 분포이면

$$
P(M\le w)=(1+\bar\lambda L S(w)/k)^{-k}.
$$

같은 평균 발생률에서 이 확률은 exp[-\bar\lambda L S(w)] 이상이다(ln(1+x)≤x). 단순 독립 모형은 적어도 한 개 초과할 확률을 과대평가할 수 있지만, 고위험 wafer에 위험이 집중되는 양상을 은폐할 수 있다. 이것은 방향이 항상 과소예측이라는 통상적 설명의 반례이다. k의 웨이퍼 다이싱 독립 측정 범위, 실제 공간 군집계수, 동일 절단 양쪽의 공동분포는 not found.

추천 검정: 같은 물리 길이의 구간으로 나눠 count 평균과 분산, 무결함 비율, 구간 사이 상관, top-bottom 공동 초과확률을 독립 wafer 블록 단위로 평가한다. 자료가 없는 상태에서 Weibull의 k나 lognormal의 σ를 생산 불량률 생성기에 넣지 않는다. 형상·횟수·최대값의 서로 다른 예측을 구분한다.

### 4.5 테이프는 하나의 스프링 상수만으로 표현되지 않는다

기존의 선형 정상방향 지지 근사는 지지체가 전체 면에 부착되어 있는 경우의 후보로 유지한다. 새로운 테이프 시험 C5는 박리력과 지지 기하를 동시에 변화시켰으며, C1의 실험에서는 테이프 종류를 고정했다. 따라서 정상강성 효과와 접착력의 독립 치핑 계수는 not found. 출처 https://oiccpress.com/mjee/article/download/5048/2061 ; https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf.

제안: 부착 마스크 B(x,y,t)∈{0,1} 및 접촉 상태를 넣어, 단순 압축 접촉 근사에서 p_n=B k_n max(u_n,0) [Pa]로 두고 떨어진 영역은 별도의 자유 경계로 처리한다. u_n은 압축을 양으로 정의한 변위 [m], k_n은 N/m³. 접착 인장이나 전단 전달은 이 식으로 표현되지 않는다. 별도 실측 계수가 있으면 점탄성 또는 계면 파손 모델로 교체한다.

박리 지표 P_peel=F_peel/b_t [N/m], 면적 박리율 A_removed/A_attempted [무차원]. P_peel을 k_n[N/m³]으로 환산하는 것은 차원부터 부적합하다. C5 Table 2의 명세는 층 압축탄성률이나 peel 시험의 속도/각도/온도에 대한 독립 계측 자료를 제공하지 않는다. 이 값들을 보편 계수로 채택하지 않는다.

### 4.6 치핑 감소와 다이 강도 증가를 분리하는 가장 작은 반례 모델

3점 굽힘의 명목 파단응력:

$$
\sigma_b=\frac{3P_B L_s}{2b_d h^2}.
$$

P_B 파단하중 [N], L_s 지지 간격 [mm], b_d 시편 폭 [mm], h 두께 [mm], σ_b [MPa=N/mm²]. 이는 DISCO 2016 Eq. (1)과 SEMI G86의 시험 맥락에서 사용하는 명목 응력이지 칩 내부의 국부 최대 응력이 아니다. https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-03_Silicon%20wafer%20thinning%2C%20the%20singulation%20process%2C%20and%20die%20strength_20160610.pdf ; https://store-us.semi.org/products/g08600-semi-g86-test-method-for-measurement-of-chip-die-strength-by-mean-of-3-point-bending.

같은 하중·폭·지지 간격에서 두께 오차의 1차 영향은 δσ_b/σ_b≈-2δh/h이다. SEMI G86-0217(2022 재승인)은 3점 굽힘 시험에 관한 표준이고, 초박형에 대한 cantilever 방법 SEMI G96의 공개 목적 설명은 50 µm 미만에서 3점 굽힘이 쉽지 않은 경우를 언급한다. 서로 다른 하중 모드의 강도값을 동일 관측으로 학습하지 않는다. 표준 전문은 유료이며 공개 적용범위를 확인한 것이다. https://store-us.semi.org/products/g08600-semi-g86-test-method-for-measurement-of-chip-die-strength-by-mean-of-3-point-bending ; https://store-dev2.semi.org/en-jp/products/g09600-semi-g96-test-method-for-measurement-of-chip-die-strength-by-mean-of-cantilever-bending.

경쟁 손상 모형의 예(설계 제안):

$$
a_{\rm eff}=\max(a_{\rm grinding},a_{\rm dicing},a_{\rm other}),\qquad
\sigma_c\approx\frac{K_c}{Y\sqrt{\pi a_{\rm eff}}}.
$$

a_eff와 각 a는 동일 응력장에서의 유효 균열 길이 [m], Y 무차원 형상계수, K_c [Pa√m], σ_c [Pa]. 이 식은 모드 I 선형탄성 파괴의 제한적 스케일을 설명하기 위한 것이며 실제 다이의 잔류응력, 응력구배, 계면·다중균열의 계산식은 아니다. 예를 들어 a_grinding>a_dicing이면 후자의 감소가 max를 바꾸지 않는다. C3의 조건부 무효 결과와 양립할 수 있는 최소 구조일 뿐이다. a_dicing=w(광학 결손폭)라는 식 및 Y의 보편 계수는 not found. C4의 적층 결과는 재료/구조에 따라 K_c, Y 및 실제 응력장이 달라질 수 있다는 경고다. https://doi.org/10.1016/j.jmapro.2020.08.050 ; https://doi.org/10.1016/j.actamat.2006.10.061 (기존 보고서의 edge fracture 참조).

## 5. (d) 공개 현미경 측정과 반증용 데이터 카탈로그

아래는 기존 D1–D5의 반복 나열이 아니라 새 자료의 관측 연산자·실패 상태에 대한 인벤토리다. 원표가 공개된 것과 raw pixel/die-level 배열이 공개된 것은 다르다.

| 데이터·정확한 원문 위치 | 조건과 관측량 | 불확도·재현 제한 |
|---|---|---|
| C1 Eklund 2015, Table 3/4 및 7(본문 p.50), Table 5/6 및 9(p.65), Figs. 30, 43–45 | 스크리닝 및 최적화 조건별 수치/광학 영상, 뒷면 AVI의 die당 네 가장자리 최대폭 합의 웨이퍼 요약 | 카메라 공칭 분해능 약 3 µm, 실험용 AVI의 측정시스템 분석 미실시(§2.2.4). 상면은 0–4 등급; 계측 불확도/원시 전수 다이 값 not found. https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf |
| C2 Miwa et al. 1999, Table 1–2, Fig. 1–2, 5–9, 12, pp.802–805 | 방향별 힘, 최대 절단폭, 마모; Fig. 9의 scatter와 Fig. 12의 힘×길이-부피 | PDF 이미지에서 그래프를 확인했지만 개별 점 원시표·치핑 광학 계측 불확도 not found. https://www.jstage.jst.go.jp/article/kikaic1979/65/630/65_630_801/_pdf/-char/en |
| C3 DISCO 2016, Fig. 3 (PDF 2쪽), Fig. 5–7(§3) | 현미경 비교, 연삭/DBG/DP 조건별 강도 min/mean/max | 100 µm 스케일은 보정 불확도가 아님. paired chip-width/strength 원자료 not found. https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-03_Silicon%20wafer%20thinning%2C%20the%20singulation%20process%2C%20and%20die%20strength_20160610.pdf |
| C4 Inoue et al. 2020, Fig. 4(출판사 공개 본문 발췌) | 45 µm single vs directly bonded 전면 치핑 비교; 강도 반대 사례 | 전체 원문 직접 접근 403; 수치 분포와 계측 불확도 not found. https://www.sciencedirect.com/science/article/pii/S1526612520305624 |
| C5 Amri et al. 2024, Table 2–6, Figs. 13–14, 18–21, 25–26 | Zeiss Axioscope 2 MAT, 50× 면적 측정, ImageJ; 조건당 30 die, die당 면마다 12개 영상 구간; Fig. 19 면적 분포 비교, Fig. 21 SEM | 계측 전 교정 절차 실시를 기술하나 교정 결과와 불확도 not found. 조건별 독립 wafer 반복 부족. 탈락 조건 원시 치핑 not found. https://oiccpress.com/mjee/article/download/5048/2061 |

관측 연산자를 아래처럼 명시한다(정의/설계 제안):

$$
M_{\rm die}=\max_{e=1,\dots,4}\max_{i\in e} w_i,\qquad
Y_{\rm AVI,die}=\sum_{e=1}^{4}\max_{i\in e}w_i,\qquad
Y_{\rm AVI,wafer}=\frac1{N_d}\sum_{d=1}^{N_d}Y_{\rm AVI,die,d}.
$$

w_i는 치핑 폭 [µm], N_d는 측정된 다이 수, e는 다이의 네 가장자리. 검출되지 않은 모서리는 검사된 상태에서만 0으로 기록한다. C1의 AVI 정의 근거: §2.2.4 및 Fig. 25, https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf.

$$
A_{\rm chip}=\sum_{k=1}^{12}A_k\;[\mathrm{mm}^2]
$$

은 C5에서 한 면을 12구간으로 분할한 면적 지표다. 이 합은 구간이 중복되지 않을 때 성립한다. 형상 정보 없이 면적과 최대폭을 1:1로 변환할 수 없다. 출처 Fig. 13, https://oiccpress.com/mjee/article/download/5048/2061.

예를 들어 네 가장자리의 최대폭이 [40,0,0,0] µm인 다이와 [10,10,10,10] µm인 다이는 Y_AVI,die=40 µm로 같으나 M_die는 40과 10 µm로 다르다. 이는 본 보고서가 만든 반례로, 동일 단위라도 관측량이 다르면 적합 점수가 의미를 잃는다는 증명이다.

### 5.1 계측 불확도에서 발생하는 거짓 음성 및 거짓 개선

C1의 0–4 등급은 정량 µm 관측이 아니며 한 관측자가 판정했다. 분해능 수치 또한 불확도 자체가 아니다. C5는 박리 후 검사를 수행한다. 따라서 영상의 평면 기준선, 필름에 가린 부위, UV/전사 전후, 실제 검사 길이, 경계의 누락/중복을 입력과 함께 저장해야 한다. 위 두 PDF의 §2.2.4/§2.3 및 §2.5–2.6에 근거한 제안이다.

C. M. Croarkin (2003), NIST/SEMATECH Engineering Statistics Handbook, Ch. 2, *Measurement Process Characterization*은 반복성, 재현성, 안정성 및 교정/불확도 평가를 별도 다룬다. https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process

제안하는 측정 모델:

$$
y_{i,o,r}=g(D_i;\mathrm{protocol})+b_o+b_{\rm setup}+\epsilon_{i,o,r}.
$$

D_i는 실제 손상 상태, g는 폭/면적/등급별 관측 연산자, b_o는 작업자 또는 알고리즘의 오프셋, b_setup은 배율/조명/장착 조건 오프셋, ε는 반복오차. 폭에 대해서는 전부 µm, 면적에 대해서는 mm²로 별도 적합한다. 서로 다른 관측자의 반복 분할과 별도 재장착을 포함하는 교차 계측을 시행한다. 하나의 이미지 복사본을 여러 번 분석해 실제 웨이퍼 반복 횟수로 세지 않는다.

불확도는 단순 독립 항을 가정하면

$$
u_{\rm meas}^2=u_{\rm scale}^2+u_{\rm segmentation}^2+u_{\rm reference}^2+u_{\rm setup}^2.
$$

모두 해당 관측량 단위. 상관이 있다면 공분산을 포함하며 이미 포함된 항을 중복하지 않는다. 카메라의 공칭 픽셀 스케일, 다이 간 편차, 작업자 재현성, 장비 교정값을 별도 저장한다. NIST 공개 설명과 기존 불확도 가이드 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty 참조. C1–C5 전체에서 완전한 불확도 예산을 갖춘 데이터: not found.

## 6. (e) 실제 공개표의 반증 계산 및 사전등록 홀드아웃

### 6.1 반증 계산: 이송효과 없는 기준 모형과 단조 증가 가정의 비교

C1의 최적화 DOE Table 6(조건)와 Table 9(결과)를 run order로 연결했다. 출처 https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf. 원문에는 8개의 실험 요약이 있으며 아래는 조건별 비교를 위해 재배열한 자료다. y는 네 가장자리 최대폭 합의 웨이퍼 요약(µm)이다. 특정 위치에서 최대폭 하나를 예측하는 자료가 아니다.

| 첫 절삭깊이비 | Z2 rpm | feed 6 mm/s: run / y (µm) | feed 7 mm/s: run / y (µm) | 7−6 (µm) |
|---:|---:|---:|---:|---:|
| 0.33 | 27,000 | 3 / 63.02 | 8 / 57.33 | -5.69 |
| 0.33 | 30,000 | 7 / 63.65 | 1 / 67.61 | +3.96 |
| 0.50 | 27,000 | 4 / 68.69 | 5 / 63.68 | -5.01 |
| 0.50 | 30,000 | 2 / 70.65 | 6 / 59.40 | -11.25 |

차이 평균 -4.4975 µm(4개의 대응된 설정 차이). 세 설정은 높은 feed에서 감소, 한 설정은 증가했다. 비교 웨이퍼가 서로 다르고 설정마다 독립 반복이 없기 때문에 이 4개를 동일 웨이퍼에서 얻은 matched pair라고 표현하지 않는다.

반증용 기준 모형 M0: feed=6의 해당 step/rpm 실측값을 저장하고, feed=7 그룹 전체를 제외한 상태에서 y_hat(7)=y(6)으로 예측한다(이송 민감도 0). 일반적인 물리 주장을 검사하는 M+는 다른 조건이 같을 때 이송에 대해 비감소하는 모형, 즉 y_hat(7)≥y_hat(6)이다. M0는 공개표의 보정군만 읽어 예측한다는 규칙을 적용한 사후 계산이며, 조사 중 이미 결과가 알려져 실제 blind test가 아니다.

M0의 오차 e=y_hat-y [µm]는 +5.69, -3.96, +5.01, +11.25. MAE=6.4775 µm, RMSE≈7.066 µm, Bias=+4.4975 µm(4조건). 동일 설정의 y(6)을 정확한 앵커로 강제하는 비감소 모형 M+는 3개 감소 조건에서 적어도 각각 5.69, 5.01, 11.25 µm를 과대 예측한다. 전체 4조건에 대한 RMSE의 하한은 약 6.783 µm(나머지 한 조건을 정확히 맞춘 낙관적 하한)이다. y(6) 측정오차와 모형의 앵커 오차가 크면 이 하한은 더 이상 그대로 성립하지 않는다.

재현 코드(위 공개 원표 및 본 보고서 계산):

~~~python
from math import sqrt
y6 = [63.02, 63.65, 68.69, 70.65]
y7 = [57.33, 67.61, 63.68, 59.40]
e = [a-b for a,b in zip(y6,y7)]
N = len(e)
print(sum(abs(x) for x in e)/N,
      sqrt(sum(x*x for x in e)/N),sum(e)/N)
print(sqrt(sum(max(x,0)**2 for x in e)/N))
~~~

해석: 현재 자료만으로 M+의 통계적 기각 또는 M0의 합격을 선언할 수 없다. 검교정된 y의 불확도, 독립 웨이퍼 반복, 공구 수명 이력, 사전에 동결된 허용오차가 없기 때문이다. 다만 이 결과는 단조성에 대한 실제 반례이며, 최소한 새 모델의 stress-test로 포함해야 한다.

### 6.2 진정한 신규 홀드아웃 H-critic: 동일 레시피 이력, 상하면 반대 방향 및 공구 수명 검증

목적은 기존의 단조 모델이 실패하는지를 확인하는 것. 다음 숫자는 시험 설계의 명령값이며 실행하거나 안전하다고 인증하지 않았다. C1의 실제 공정 조건을 참고한 별도 MEMS 시험 웨이퍼용 계약으로, TAKT 기본 단결정 Si 레시피와 분리한다. 장비 제조사·시험 담당자가 실제 공구 노출과 층 구조/재료/지지에 맞는 운전 적격성을 확인하지 못하면 시험을 진행하지 않는다. 과거 파손 조건(첫 절삭깊이비 0.75, feed 7)은 정상 검증으로 다시 강제하지 않는다. 출처 https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf.

| 입력 history / 시점 | 사전 동결 제안 |
|---|---|
| 재료 및 geometry | C1 계열의 시험편에 맞춘 825 µm 목표 두께, 층 구조/실제 국소 두께 지도 및 사전 균열, 테이프 목표 150 µm. 실제 동일 재료를 확보하지 못하면 다른 domain으로 표기 |
| 첫 패스 Z1 | 금속결합 blade 목표 D=58 mm, b=0.15 mm, n=35,000 rpm, a_1=0.33×실측 T(x,y). 도입 전 공구·층 접촉 조건 확인 |
| 둘째 패스 Z2 | 금속결합 blade 목표 D=55 mm, b=0.10 mm, n=27,000 rpm, 최종 목표 a_2=T+40 µm, 실제 p를 검사하여 확정 |
| 이송 변화 | A군 6 mm/s, B군 7 mm/s; 각각 신규 60 mm 관측 구간에서 두 패스 정상 이송. 정상 구간당 명목 시간은 A군 10 s, B군 약 8.57 s. 이 값과 길이는 이 보고서의 시험설계값 |
| 시간 이력 | 접촉 전 안정화/유량 기록, Z1 정상 구간, 실제 이동/전환 및 세정 여부, Z2 정상 구간, 이탈 및 세정·UV·검사 시점. 각 패스에서 n(t), v(t), Z(t), Q_j(t), I(t), F(t)의 가능한 실제 로그를 제공 |
| 냉각 및 지지 | C1 공개 문헌의 실제 냉각수 유량 이력 not found. 해당 장비와 블레이드에 적격인 고정 조건을 시험 전에 정하고 실제 기록; 미제공이면 모델 입력 불충족. tape ID/lot, 부착 mask, UV/전사 프로토콜 고정 |
| 공구 이력 | 새 블레이드·기존 사용 블레이드 블록을 분리. 누적 길이/드레싱/끝단 곡률을 측정. 수명 블록별 입력 범위는 제조사 및 calibration 시험으로 동결; 임의 수치 not found |
| 평가 단위 | 서로 다른 wafer/블레이드/테이프 lot에 A,B를 무작위 블록 배정. 동일 웨이퍼의 수많은 다이를 독립 wafer 수로 세지 않음. 파손/미관통/탈락/실험 중단을 전부 기록 |

예측 대상: (1) 동일 검사 길이/기준선의 앞뒤 최대폭 및 Y_AVI,wafer [µm], (2) 별도 개별 폭의 상위 분위수 [µm]와 검출 사건밀도 [개/mm], (3) 공구 마모 [mm³ 또는 µm, 서로 다른 관측량], (4) 완료 실패의 비율 [시도당], (5) A/B 차이 Δ_f [µm]. 개별 사건 자료가 없는 모델에는 (2)를 not calibrated로 남긴다.

실제 수행 순서: 정답 이미지/결과 파일은 독립 계측 담당자가 봉인한다. 입력 이력·기하·공구와 테이프 계측만 제공하여 모델을 실행한 뒤 코드·모델 버전·보정 집합·파라미터·난수·물리 시간 스텝·관측 연산자·판정 계약을 해시로 동결한다. 실패한 시험을 동일 설정 재시도로 덮어쓰지 않는다. H-critic의 결과를 이용한 재적합 이후에는 신규 holdout ID가 필요하다.

추가 대조: 완전히 관통하지 않는 단결정 Si 홈의 힘 검증은 C2 계열의 별도 시험으로 계획한다. 테이프 지지의 효과와 섞지 않는다. 같은 q_e에서 절단 방향 또는 a/b가 다른 조건을 일부 그룹 통째로 제외하여 방향별 힘 [N] 및 최대 절단폭 D_w [µm]를 각각 검증한다. C2의 Fig. 9와 같은 측정 정의를 사전에 맞춘다. 완전한 공개 이력과 독립 블라인드 검증 결과는 not found.

### 6.3 사전에 정할 합격선: 차이를 발견하지 못한 것과 동등한 것은 다르다

목적별 허용오차 δ_y [µm], 허용 부호 오분류 위험, 최소 의미 있는 변화 Δ_min [µm], 허용 실패확률 p_max [시도당]는 제품/공구/검사 담당자가 공개 검증 결과를 열기 전에 선택한다. 공통 산업 합격선 및 이 제품의 실제 허용치: not found. 실측을 본 뒤 M0 RMSE 7.066보다 조금 큰 값을 합격선으로 삼지 않는다.

사전 계약의 한 예(제안):

$$
\mathrm{RMSE}=\sqrt{\frac{1}{N}\sum_{i=1}^N(\hat y_i-y_i)^2},\quad
\mathrm{Bias}=\frac{1}{N}\sum_{i=1}^N(\hat y_i-y_i).
$$

N은 독립 검증 단위의 대응쌍 개수(조건 평균 사용 시 N의 정의를 별도 명시), 두 지표의 단위는 µm. 불확도·반복성에 대해서는 Croarkin, NIST 2003 https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process 참조.

A/B 차이의 wafer 블록 평균을 Δ, 신뢰구간을 [l,u]라 두고, 사전 동등성 한계가 ±Δ_min이면 l>−Δ_min 및 u<Δ_min일 때만 실무상 동등으로 분류하는 규칙을 제안한다. 한쪽 부호가 예측과 반대이고 구간 전체가 사전에 정한 실질 효과 한계를 넘으면 그 방향성 가설을 실패로 판정한다. 두 조건 모두 충족되지 않을 때는 불확실로 남긴다. 부호 및 동등성만 맞아도 절대 크기가 맞는 것은 아니므로 y의 오차 기준도 별도 적용한다.

예를 들어 하나의 집계 관측에서 표준불확도 u_val [µm]과 사전 선택한 coverage factor k_u를 이용해 |e|+k_u u_val≤δ_y이면 보수적 통과, |e|−k_u u_val>δ_y이면 실패, 나머지는 보류. 모델/계측 불확도 정의는 기존 보고서의 NIST TN1297 합성과 일관되게 한다. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty. 이 공식은 산업이 고정한 다이싱 합격 규격이 아니라 제안된 판정 계약이다.

파손 및 탈락이 0건일 때도 참 확률 0이 아니다. 독립 시도 N에서 0건의 단측 신뢰상한은 p_U=1−α^(1/N)이다. 이는 P(N건 중 실패 없음)=(1−p)^N을 풀어 얻은 식이다. 예를 들어 사전에 p_max를 정했다면 N≥ln(α)/ln(1−p_max)인 경우에만 무실패 시험의 상한이 그 값 이하가 된다. 실제 허용 p_max 및 N은 not found. 공구를 공유하는 종속 시험에는 독립 공식 대신 블록 단위 설계를 적용한다.

반복을 설계에 넣지 않으면 모델 독립적인 순수 오차와 lack-of-fit을 분리하기 어렵다. NIST/SEMATECH §4.3.3은 반복과 무작위화의 필요성을 설명한다(https://itl.nist.gov/div898/handbook/pmd/section3/pmd33.htm, 공개 검색 본문 확인, 직접 재열람 제한). Caleb King, Thomas Bzik, Peter Parker (2022), *Estimating pure-error from near replicates in design of experiments*, Journal of Quality Technology 54(1),102–117, https://asq.org/quality-resources/articles/estimating-pure-error-from-near-replicates-in-design-of-experiments?id=f90693f1b6964d8e95e5171260b8890c 은 근접 반복의 실제 설정값 차이가 순수오차 추정을 부풀릴 수 있다는 점을 다룬다(공개 초록). 따라서 설정 재입력과 실재 레시피 반복을 동일시하지 않는다.

## 7. 축약 모델의 실패 처리 — 공통 엔진/TAKT 변경 권장

다음은 새 증거에 근거한 설계 제안이다. 기계 해석을 크게 늘리기 전에 단위/관측량·실패 상태를 제대로 기록하면 반증 가능한 모델이 된다.

1. **Domain gate**: material stack, face, cut direction, pass, blade family, tape topology, tool life, measurement protocol의 조합 단위로 적격 범위를 기록한다. 각 입력의 min/max를 모아 독립 조합 가능한 사각형으로 만들지 않는다. C1, C2, C4.
2. **관측과 물리 분리**: damage geometry/latent crack, observed width, four-edge sum, area, bending strength를 별도 타입으로 저장한다. 광학 치핑 폭만 보정되었으면 면적·강도·최종 전기 불량은 null/uncalibrated. C1, C3–C5.
3. **경쟁 위험**: 절삭 도중 blade break, incomplete cut, die movement 및 후속 tape release failure를 success와 경쟁하는 상태로 둔다. 정상 완료의 조건부 분포를 모든 시도의 분포로 쓰지 않는다. C1, C5.
4. **부하·마모 상태**: 공구 노출/직경뿐 아니라 드레싱, 막힘, 측면 접촉을 저장한다. 계수를 새 공구에서만 적합했으면 수명 전반 예측을 금지한다. C1, C2.
5. **단조성 검정**: 공정이 단일 재료·공구·지지·패스에서 관측으로 확인되기 전에는 앞뒤 치핑의 민감도 부호를 강제하지 않는다. C1.
6. **상태 복원**: 실제 접촉 구간, 기하의 잔여 ligament, 손상/실패의 위치, 공구 상태, UV/박리 단계, 난수 상태를 함께 스냅샷. 같은 물리 입력의 스텝 분할을 달리했을 때 적분된 길이/위험과 관측 출력이 보존되는지 검증. 이는 수치 정확도 시험이지 공정 실측 검증이 아니다.
7. **생산 KPI 연결 금지선**: 치핑에서 다이 강도·조립·전기 테스트 불량으로의 연결은 별도의 독립 데이터/규격이 필요하다. 선행 공정 손상과 경쟁 관계를 보정할 때까지는 조건부 위험 플래그로만 제공. C3, C4.

예를 들어 정상 분리 및 테이프 제거 후 통과할 확률을 다음 조건부 확률로 정의할 수 있다.

$$
P(\mathrm{pass})=P(C)\,P(R\mid C)\,P(Q\mid R,C).
$$

C는 절삭 정상 완료, R은 지지/박리 단계 통과, Q는 사전에 정의한 품질 검사 통과. 각 확률 분모는 전체 시도, C 통과 시도, C와 R을 통과한 시도이다. 독립 가정은 필요 없다. 실패 실험을 삭제한 뒤 마지막 항만 보고하면 첫 두 항의 실패를 누락한다. 이 식은 확률의 곱법칙이며 C1의 재시험과 C5의 박리 실패가 실제 문제의 근거다. https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf ; https://oiccpress.com/mjee/article/download/5048/2061.

**상태 전이의 금지:** 결손폭 w로 제거 체적을 즉시 정하거나 강도 분포를 생성하지 않는다. 실제 형상/단면 및 선행 손상 측정 없이는 치핑 부피와 균열 길이가 결정되지 않는다. 이 제한은 관측 연산자의 비식별성에 따른 것이다.

## 8. 무엇이 확립되었고 무엇이 아닌가

| 분류 | 결과 |
|---|---|
| 확립된 수학/계측 원칙 | 독립 Poisson의 최대값 식과 관측한계에 따른 비식별 예, 조건부 확률 분해, 측정 반복성/재현성 분리. https://www.itl.nist.gov/div898/handbook/eda/section3/eda366j.htm ; https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process |
| 직접 실험의 제한된 반례 | MEMS step-cut의 면별 역전·파손 재시험, 측면 힘, 선행 연삭 손상이 있을 때 DBG 강도 개선 부재, 적층 Si에서 치핑과 강도의 순위 역전, 테이프 박리 실패. C1–C5 원문 |
| 일반 실무/시험 표준 | 3점 굽힘 및 cantilever 시험의 목적 구별. https://store-us.semi.org/products/g08600-semi-g86-test-method-for-measurement-of-chip-die-strength-by-mean-of-3-point-bending ; https://store-dev2.semi.org/en-jp/products/g09600-semi-g96-test-method-for-measurement-of-chip-die-strength-by-mean-of-cantilever-bending |
| 논쟁적 또는 설명 가설 | C1의 자생 연마/잔여 두께, C4의 응력 완충, 압입법을 표준 파괴인성으로 사용하는 타당성. https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf ; https://doi.org/10.1016/j.jmapro.2020.08.050 ; https://doi.org/10.1111/j.1551-2916.2006.01482.x |
| 본 보고서의 새 가설 | 막힘/자생 연마 상태식, gamma 혼합 count 대안, 부착 mask, 실패 상태 경쟁, H-critic. 정량 계수의 독립 검증 not found |
| 형식적 독립 재현 실패 연구 | 동일한 Si blade-dicing 최대폭 또는 사건분포 모형을 다른 연구실에서 사전등록해 반복하고 실패를 보고한 논문: not found. C1의 파손 재시험과 방향별/조건별 반례는 이에 해당하지 않는다. |
| 완전 공개 검증 자료 | per-chip raw 이미지/폭, 검출한계, 장비 이력, 공구·테이프 독립 물성, 계측 불확도, 사전 허용오차와 동결 예측을 모두 갖춘 자료: not found. |
| 산업 공통 계수/범위 | Si 치핑 Weibull/lognormal 모수, 테이프 정상강성-치핑 민감도, 냉각·막힘 전이율, 강도/전기 불량의 보편 변환계수: not found. |

## 9. 원문 목록 및 조사 제약

- C1: Annina Eklund (2015), Aalto University, 석사학위논문. https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf. 전체 PDF의 관련 본문 및 표 확인. PDF screenshot 호출 실패로 이미지의 픽셀 정량화를 수행하지 않았다.
- C2: Toshiharu Miwa, Ichiro Inasaki, Isao Yukawa (1999), Transactions of the Japan Society of Mechanical Engineers Series C 65(630),801–806. https://doi.org/10.1299/kikaic.65.801 ; https://www.jstage.jst.go.jp/article/kikaic1979/65/630/65_630_801/_pdf/-char/en. 페이지 이미지 802–805 직접 확인.
- C3: DISCO Sales Engineering Department (2016), DISCO Technical Review, February. https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-03_Silicon%20wafer%20thinning%2C%20the%20singulation%20process%2C%20and%20die%20strength_20160610.pdf. PDF 텍스트 및 도표 설명 확인, screenshot 재호출 실패.
- C4: Fumihiro Inoue, Arnita Podpod, Lan Peng, Alain Phommahaxay, Kenneth June Rebibis, Akira Uedono, Eric Beyne (2020), Journal of Manufacturing Processes 58,811–818. https://doi.org/10.1016/j.jmapro.2020.08.050 ; https://www.sciencedirect.com/science/article/pii/S1526612520305624. 출판사 검색에 노출된 초록/본문 발췌 확인, 직접 열기 403.
- C5: Mohd Syahrin Amri, Ghazali Omar, Mohd Syafiq Mispan, Fuaida Harun, Zaleha Mustafa (2024), Majlesi Journal of Electrical Engineering 18(1),145–163. https://doi.org/10.30486/mjee.2024.2001373.1323 ; https://oiccpress.com/mjee/article/download/5048/2061. 공개 PDF의 텍스트·표·도표 설명 확인, screenshot 실패.
- C6: George D. Quinn, Richard C. Bradt (2007), Journal of the American Ceramic Society 90(3). https://doi.org/10.1111/j.1551-2916.2006.01482.x ; https://www.nist.gov/publications/vickers-indentation-fracture-toughness-test. NIST 공식 초록 확인.
- C7: C. M. Croarkin (2003), NIST/SEMATECH Engineering Statistics Handbook, Ch. 2. https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process.
- C8: NIST/SEMATECH §4.3.3, General design principles for process modeling. https://itl.nist.gov/div898/handbook/pmd/section3/pmd33.htm. Caleb King, Thomas Bzik, Peter Parker (2022), Journal of Quality Technology 54(1),102–117. https://asq.org/quality-resources/articles/estimating-pure-error-from-near-replicates-in-design-of-experiments?id=f90693f1b6964d8e95e5171260b8890c.
- C9: SEMI G86-0217 (Reapproved 1122), 3-point bending, https://store-us.semi.org/products/g08600-semi-g86-test-method-for-measurement-of-chip-die-strength-by-mean-of-3-point-bending ; SEMI G96 cantilever bending, https://store-dev2.semi.org/en-jp/products/g09600-semi-g96-test-method-for-measurement-of-chip-die-strength-by-mean-of-cantilever-bending. 공개 범위만 확인, 전문 유료.
- 기존 보고서에서 수학/방법론의 연결을 위해 재사용한 자료: Bifano, Dow, Scattergood (1991), Journal of Engineering for Industry, https://doi.org/10.1115/1.2899676 ; Chai, Lawn (2007), Acta Materialia, https://doi.org/10.1016/j.actamat.2006.10.061 ; NIST Poisson https://www.itl.nist.gov/div898/handbook/eda/section3/eda366j.htm ; NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty 및 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty.

조사 방법: Si wafer dicing chipping counterintuitive feed/speed, die strength correlation, step cut, blade wear, tape mounting/peeling failure, indentation fracture toughness criticism, DOE pure error, measurement uncertainty를 검색했다. 기존 S113 일반 조사본의 문헌과 겹치지 않는 연구를 우선 선정했다. MEMS 적층 구조 및 제조사 실험은 범용 벌크 Si 계수의 근거로 승격하지 않았다. C1 공개표의 feed 그룹 계산만 수행했고 실제 실험 및 사전등록 블라인드 검증은 수행하지 않았다. PDF 페이지 이미지 실패와 출판사 접근 제한 때문에 원시 데이터·계측 불확도의 완전한 확인은 불가능했다. 실험 대상 세부와 제품 요구 사양이 주어지지 않아 H-critic의 조건, 모델 구조 및 검증 규칙은 본 연구자의 제안으로 남겼다.

## 10. 이 시각으로 인해 우리 사례에서 바뀌는 것 → 출처 URL

| 변경 권장 | 반대 증거 / 출처 |
|---|---|
| 1. 상·하면과 패스별 민감도 분리, 보편 단조성 금지 | https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf |
| 2. 외주 절삭두께 외에 방향·측면 힘·공구 마모 보조 모델 추가; 계수는 해당 조건에만 | https://doi.org/10.1299/kikaic.65.801 ; https://www.jstage.jst.go.jp/article/kikaic1979/65/630/65_630_801/_pdf/-char/en |
| 3. 물성 시험법과 적격성 저장, 압입 추정치를 독립 K_IC로 자동 승인하지 않음 | https://www.nist.gov/publications/vickers-indentation-fracture-toughness-test ; https://doi.org/10.1111/j.1551-2916.2006.01482.x |
| 4. 블레이드 파손·박리 탈락을 전체 시도 분모에 보존 | https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf ; https://oiccpress.com/mjee/article/download/5048/2061 |
| 5. 테이프 물성·UV 전후·지지 구조·박리 면적을 분리하고 Z 깊이 기준 확인 | https://doi.org/10.30486/mjee.2024.2001373.1323 ; https://oiccpress.com/mjee/article/download/5048/2061 |
| 6. 앞선 연삭/적층 손상 상태를 상속하고 치핑만으로 최종 강도·수율 판정 금지 | https://www.disco.co.jp/eg/solution/technical_review/doc/TR16-03_Silicon%20wafer%20thinning%2C%20the%20singulation%20process%2C%20and%20die%20strength_20160610.pdf ; https://doi.org/10.1016/j.jmapro.2020.08.050 |
| 7. 개별 폭/네 변 최대합/면적/강도는 별도 관측량; 검출한계와 불확도 기록 | https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf ; https://oiccpress.com/mjee/article/download/5048/2061 ; https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process |
| 8. 개별 사건 자료 없으면 분포 모수/불량 위험을 미보정 상태로 둠 | https://www.itl.nist.gov/div898/handbook/eda/section3/eda366j.htm ; https://aaltodoc.aalto.fi/bitstream/123456789/17770/2/master_Eklund_Annina_2015.pdf |
| 9. 독립 wafer/공구 블록의 H-critic, 반복/무작위화, 허용오차 동결 | https://itl.nist.gov/div898/handbook/pmd/section3/pmd33.htm ; https://asq.org/quality-resources/articles/estimating-pure-error-from-near-replicates-in-design-of-experiments?id=f90693f1b6964d8e95e5171260b8890c ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
| 10. 강도 시험 모드·두께·하중 방향을 별도 계약, 전기적 테스트와 혼용 금지 | https://store-us.semi.org/products/g08600-semi-g86-test-method-for-measurement-of-chip-die-strength-by-mean-of-3-point-bending ; https://store-dev2.semi.org/en-jp/products/g09600-semi-g96-test-method-for-measurement-of-chip-die-strength-by-mean-of-cantilever-bending ; https://doi.org/10.1016/j.jmapro.2020.08.050 |
