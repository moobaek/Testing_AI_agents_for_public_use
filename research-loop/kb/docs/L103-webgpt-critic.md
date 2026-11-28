---
id: L103-webgpt-critic
question_id: L103
domain: dispatch-loading
source: webgpt-critic
title: 고박에 필요한 마찰·가속도 가정
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 고박 레버의 물리 근거
---
# L103 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 화물 구속 마진의 반증 연구 — 정적 합격이 실제 안전을 보장하지 않는 조건

조사일: 2026-11-29. 대상: TAKT 지역 제조 물류 시뮬레이터. 관점: 반대 증거, 실패 사례, 영가설 및 전이 실패. **판정: 정적 구속 마진은 채택할 수 있지만, 검증된 운송 안전 확률 또는 실제 이동량으로 승격해서는 안 된다.**

## 0. 기존 조사와 차별점, 증거 등급 및 한계

기존 L103 일반 조사(webgpt.md)를 master에서 직접 읽었다(조회 blob SHA 81223ecd9cac4815c9627133ea594faf6bf48944). 기존 보고서는 CTU Code, EN 12195-1, MariTerm 경사 시험, GDV/TIS 종이 롤 시험 및 정적 힘·모멘트 마진에 집중했다. 본 보고서는 그 방법을 재설명하는 대신 어디에서 깨지는지를 찾는다. 기존 조사 URL: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/L103/webgpt.md

주요 추가 근거는 캐나다 CCMTA의 원시험 보고서 2·5·7·18, 프랑스 INRS의 철강 코일 보고서 NS304, 미국 FMCSA 규정, 영국 DVSA의 다중 배송 적재 지침, 실제 사고 조사 및 최근 마찰 연구다. 기존 TIS 자료는 단위 검토 및 논쟁의 대조에 한정해 재사용한다.

증거 분류:

- **확립(규범)**: 특정 관할·판본의 규정 내용. 물리적 무사고의 보장은 아니다.
- **확립(관측)**: 명시된 시험 구성에서 관찰된 결과. 다른 조건으로 전이되는지는 별도 문제다.
- **일반 관행**: 규제기관의 점검·작업 지침. 시험으로 검증한 보편 정량계수와 구별한다.
- **논쟁/제한적 근거**: 모델 기반 제안, 제한된 시험, 상충하는 결과, 가정 의존성이 큰 해석.
- **제안/합성 검증**: TAKT에 대한 본 보고서의 설계 및 계산. 실측이나 인증 기준으로 표현하지 않는다.

가정: 프로젝트의 물류 시간 단위는 30초이고 물류 사건과 제동의 물리 시간은 분리한다. 화물·트레일러·트랙터의 데이터는 별개지만 접촉·제동 효과는 조합 상태에 종속된다. 실제 TAKT 코드, 차량별 인증서, 실측 운행·계류 원자료는 본 조사에서 제공되지 않았으므로 구현 현황이나 현장 합격을 주장하지 않는다. 공개 보고서의 표와 본문을 웹에서 조회했다. PDF 페이지 이미지 호출은 캐시 오류로 실패했으므로, 확인 가능한 추출 본문·표와 출판기관의 요약에 의존했다. OCR 또는 읽히지 않는 표의 수치를 추정하지 않았다. Wiley와 SAE 일부 원문은 접근 오류가 발생해 초록에서 확인 가능한 범위로 제한했다. 문헌 탐색은 체계적 문헌고찰 전체를 대체하지 않으며 정식 다기관 재현 실패 논문은 not found.

## 1. (a) 판정 대상부터 틀릴 수 있다 — 단일 화물 점수의 반례

### 1.1 관측 단위와 의사결정 시점

**제안:** 한 관측 단위는 (stop ID, 출발 전 적재 상태 revision, tractor ID, trailer ID, freight ID 또는 연결 화물군 ID, 시험 방향/사건, 판정 기준 버전)이다. 완전 적재 상태에서 계산한 안전 여유를 차량의 영구 속성으로 캐시하지 않는다. 시간창을 만족하는 경로라도 하역 전 안정성, 구속 해제 중 안정성, 하역 후 재고정 및 출발 전 검사 중 하나가 실패하면 경로는 물리적으로 불가능할 수 있다.

영국 DVSA는 배송 중 일부를 제거·추가할 때 총중량, 개별 축하중, 구속 및 안정성 변화를 고려하라고 명시한다. 총중량이 감소하더라도 특정 축이 과적될 수 있다(diminishing load effect). XL 차체도 부분 적재 시 틈을 메우거나 추가 구속이 필요하다는 지침이 있다. 이는 적재량 감소와 안전 여유 증가를 같은 것으로 취급하는 모델에 대한 직접적인 반례다. **확립(지침)/일반 관행**, DVSA, 2023, Securing loads on HGVs and goods vehicles, §§2, 5. https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars

| 정보 소유자 | 출발 판단에 사용 가능한 정보 | 추정하거나 누락하면 생기는 실패 |
|---|---|---|
| Freight | 실제 질량·무게중심 범위·형상·강성·접촉재·포장·고정점 | 높은 CoG, 압축/침하, 내부 층간 미끄럼, 코일 구름 누락 |
| Trailer | 바닥 위치별 재질·습윤/오염, 차체·고정점 용량 및 상태, 차축·킹핀 좌표, 유격 | 차체 등급만 보고 벽 저항 인정, 공유 앵커 이중 사용 |
| Tractor/combination | 연결 상태, 제동·현가 조건, 운행 조건의 가속도 범위 | 트랙터의 한 가속도 숫자를 모든 트레일러 위치에 적용 |
| Stop/action | 실제 제거/추가 화물, 임시 지지, 벨트 해제/재설치, 점검 결과, 작업시간 | 도착 상태를 출발에 재사용, 재고정 비용·시간 누락 |
| Evidence | 센서 위치, 단위, 시험 방향, 기준 판본, 측정 조건, 시점, provenance | 사건 이후 얻은 이동량·최대 장력을 사전 입력으로 쓰는 데이터 누수 |

표는 본 연구의 모델링 제안이다. 근거: 차체·앵커 상태와 구조 강도에 관한 HSE 지침 https://www.hse.gov.uk/WORKPLACETRANSPORT/vehicles/securingloads.htm ; 다중 배송 지침 위 DVSA URL; 센서 위치에 따라 가속도가 달라지는 Gnap et al. (2021), Sensors 21(8), 2881, https://doi.org/10.3390/s21082881 ; 여러 접촉이 있는 실제 화물의 이력 의존성을 지적한 Lemerle & Bruant (2013), INRS NS304, https://www.inrs.fr/dam/inrs/Publication/NOETUDE-P2013-120-01.pdf

출발 시점에는 미래의 실제 노면 진동, 제동파형, 접촉력과 이동 결과를 알 수 없다. 실측된 사건은 사후 재현 입력으로만 사용하고 출발 결정은 설계 시나리오/사전에 정한 불확실성 범위로 판단한다(제안). 입력이 없으면 unknown을 반환하며, unknown을 pass로 처리하는 운영 정책은 허용하지 않는 것을 권고한다.

### 1.2 질량이 줄어도 축하중·구속 마진이 나빠질 수 있다

준정적 2지지점 모델의 유도(본 보고서): 킹핀 위치 x=0, 트레일러 축군 위치 x=L, 화물 및 트레일러 자체 중량 W_i[N]가 위치 x_i[m]에서 작용한다고 하자.

$$R_A=\sum_i W_i x_i/L,\qquad R_K=\sum_i W_i-R_A.$$

R_A, R_K는 축군 및 킹핀 수직반력[N], L은 지지점 간 거리[m]. x_i가 0~L 밖에 있을 수 있다는 점에 주의한다. x_i>L인 화물을 제거하면 킹핀에 대한 음의 반력 기여를 없애므로 총중량은 줄면서 킹핀 하중은 커질 수 있다. 예: L=8 m, x=10 m인 화물 1,000 kg을 하역하면 총중량 변화 -9.81 kN, R_A 변화 -12.2625 kN, R_K 변화 +2.4525 kN이다. 이는 합성 예시이며 실제 축하중은 트랙터·킹핀·축 위치와 차량 자체 중량을 포함해 계산해야 한다. 규제 근거: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics

한편 화물 A를 제거하면서 A가 B에 제공하던 blocking contact를 삭제하지 않으면 B가 물리적으로 지지되지 않아도 모델은 통과시킨다. 반대로 A를 제거하고 B를 재고정했다면 새 앵커·새 접촉으로 B가 더 안정해질 수 있다. 후자의 반례도 포함해야 한다. 구속 및 배송별 출발 시간의 동시 갱신이 필요하다. 근거: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars

## 2. (b) 표준 및 물리식에 숨은 가정

### 2.1 관할권을 하나의 0.8g 숫자로 압축하는 오류

| 기준 | 앞/뒤/측방 가속도 또는 등가중량 비율(무차원) | 의미 및 주의 |
|---|---|---|
| EU Directive 2014/47/EU Annex III | 0.8 / 0.5 / 0.5 | 도로 점검 원칙, tipping 별도 방지 |
| 미국 49 CFR §393.102(a)(1), 2025 CFR 판 | 0.8 / 0.5 / 0.5 | 방향별로 독립 적용되는 파단강도 기준 |
| 미국 §393.102(a)(2) | 0.435 / 0.5 / 0.25 | 방향별 WLL(working load limit) 기준. 파단 기준과 다름 |
| 미국 §393.102(b) | 비완전 containment 화물: 하향력 최소 중량의 0.20 | 별도의 수직 이동 방지 조건 |
| 영국 DVSA §2 | 1.0 / 0.5 / 0.5 | 일반 도로 운행에 대한 지침의 전방 요구가 EU 0.8과 다름 |

출처(확립된 규범/지침; 미국은 조회한 2025 연례 CFR 판): https://www.legislation.gov.uk/eudr/2014/47/annex/III/adopted?view=plain ; https://www.govinfo.gov/content/pkg/CFR-2025-title49-vol5/xhtml/CFR-2025-title49-vol5-sec393-102.html ; https://www.law.cornell.edu/cfr/text/49/393.102 ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics

따라서 Spartanburg와 Leipzig에서 동일한 가속도 숫자와 장비 용량 종류로 판정하면 법적 의미가 달라질 수 있다. 한국·일본 판에 적용할 구체적 현행 법적 수치 및 해당 현지 차량 인증서: not found(본 관점 조사에서 확인하지 못함). 규정의 독립 방향 시험을 모든 최대 가속도의 동시 발생이라고 읽어서도 안 된다. 물리적 복합 가속도 스트레스 시험과 법규 판정은 별개다.

뉴질랜드 NZTA Truck Loading Code Appendix C는 비구름 강체 화물에 단순식을 제시하면서 다수 개별화물, 벌크 및 구름 화물은 다른 계산이 필요하다고 명시한다. 앞 방향 설계가속도를 약 10 m/s²로 사용한다. 이는 정적 단순식의 적용범위를 스스로 제한하는 권위 있는 예다. https://www.nzta.govt.nz/driving-skills/learn-to-drive/roadcode/heavy-vehicle-road-code/the-truck-loading-code/appendices/appendix-c-determination-of-load-security-by-calculation-or-by-experimentation

### 2.2 정적 마진과 실제 힘평형 잔차의 구별

아래 식은 표준 원문의 복제가 아니라 물리적으로 해석 가능한 TAKT용 축약 모델의 유도다. 차량 바닥 기준 x=전방, y=좌측, z=위. 국소 바닥의 관성계 가속도 a_b, 중력벡터 g_vec, 화물 질량 m[kg], 상대가속도 a_rel[m/s²]를 정의한다. 회전·노면 경사 효과를 우선 제외한 평탄한 국소 좌표의 식:

$$m\mathbf a_{\rm rel}=m(\mathbf g_{\rm vec}-\mathbf a_b)+\sum_j\mathbf f_j+\sum_i T_i\hat{\mathbf u}_i.$$

f_j는 접촉 반력[N], T_i는 벨트 각 가지의 실제 장력[N], u_i는 화물 접점에서 앵커 쪽으로 향하는 단위벡터. 바닥의 z 가속도 a_bz가 위쪽 양수이고 접촉이 유지되는 단순 경우:

$$N=m(g+a_{bz})+\sum_i T_i\sin\alpha_i,\qquad \|\mathbf f_{\parallel}\|\le\mu_s N,\quad N\ge0.$$

g=9.81 m/s²는 계산에 쓰는 중력가속도, α_i는 수평면과 각 가지 사이의 각, μ_s는 정지 마찰계수. 위 식은 각 벨트 수직분력이 아래로 향하고 화물이 바닥에 붙어 있는 경우에 한한다. 계산상 N이 음수가 되면 접촉 상실 여부를 판단해야 하며 음의 마찰력/인장 바닥반력을 인정하면 안 된다. 구속재가 위쪽으로 당기거나 여러 접촉면이 있는 경우 벡터식으로 계산한다.

평탄면, 특정 방향 e_d에서 요구 관성력 D_d=m|a_d|[N], 그 방향에 반대되는 독립적인 실제 가용 구속력 C_d[N]에 대해 capacity margin R_cap=C_d-D_d. 그러나 실제 측정력으로 계산한 운동방정식 잔차는

$$\mathbf r_F(t)=m(\mathbf g_{\rm vec}-\mathbf a_b(t))+\sum_j\mathbf f_j(t)+\sum_i T_i(t)\hat{\mathbf u}_i(t)-m\mathbf a_{\rm rel}(t).$$

둘의 차이: R_cap>0은 주어진 가정에서 여유가 있다는 뜻이고, r_F≈0은 측정 운동과 힘의 일치다. 정지 마찰은 필요한 만큼만 발생하므로 정지 화물에서 실제 마찰력을 언제나 μ_s N으로 넣고 r_F≈0을 요구하면 잘못이다. 실제 힘을 측정하지 않고 힘의 가능한 범위만 검사했다면 r_F를 실측 검증했다고 보고할 수 없다.

복합 전후·횡 요구에 대한 등방성 마찰원의 단순 반례: μN=0.6mg, x와 y 각각 0.5mg라면 각 방향 검사만 하면 +0.1mg 여유지만 동시 요구는 sqrt(0.5²+0.5²)mg≈0.7071mg이므로 잔차 -0.1071mg이다. 이는 실제 제동 중 동시 최고값이 언제나 발생한다는 주장이 아닌, 독립 판정과 공동 판정이 다른 합성 반례다. 반대로 동시 최대값을 무조건 적용하면 실제 상관관계를 무시해 과도한 거절을 만들 수 있다. 접촉별 할당이 서로 양립해야 하며 같은 마찰 용량을 두 방향에서 중복 사용하면 안 된다.

자료 근거: CCMTA Report 2, Rakheja, Sauvé & Juras (1997), https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf ; CTU Code의 마찰·직접 구속 구분 https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23102044/2%2BPacking%2Band%2Bsecuring%2Bmaterials ; 실제 다접촉 문제의 불확정성 INRS NS304 §3 https://www.inrs.fr/dam/inrs/Publication/NOETUDE-P2013-120-01.pdf

### 2.3 전도·구름과 구속재의 방향: LC를 처음부터 더하는 오류

높이 h[m]의 무게중심, 전도축까지 수평거리 b[m]인 단일 강체의 단순 축 기준 마진(유도)은

$$R_{\rm tip}=m(g+a_{bz})b-m|a_d|h+\sum_i M_{i,\rm stab}-\sum_i M_{i,\rm destab}.$$

R_tip의 단위는 N·m, M_i는 실제 구속력의 축에 대한 모멘트[N·m]. N 단위의 sliding residual과 N·m 단위의 tipping residual을 직접 더하지 않는다. 굴러갈 수 있는 코일에서 지지축은 바닥/쐐기 모서리/이웃 코일 접점으로 바뀌므로 직육면체 footprint로 계산한 b가 의미 없을 수 있다. 비대칭 구속에서는 각각의 모멘트 부호가 달라진다. 연결 화물의 접촉은 압축력만 전달할 수 있으며 틈이 있으면 아직 저항하지 않는다. 예컨대 단순 유격 δ_j[m]인 벽은 접근량 x_j≤δ_j에서 저항 0이고, δ_j 이후에만 강성 k_j[N/m]에 따른 반력이 생기는 모델로 표현할 수 있다. 강도 상한 초과는 별도 파손 상태로 취급한다.

장력의 간단한 하위 모델은 T_i=max(0,T_{i0}+k_i(ℓ_i-ℓ_{i0}))이고, 적용 범위는 탄성·비파손 상태다. ℓ_i와 ℓ_i0는 실제 및 기준 길이[m], k_i는 강성[N/m], T_i0는 측정하거나 인증된 초기장력[N]. 파단·슬립·훅 이탈·소성 변형은 이 식 밖의 사건이다. LC나 WLL은 용량이지 모든 순간 가용 힘이 아니다. 힘과 모멘트의 공통 접촉 해가 필요하며, 개별 항목별 최댓값을 단순 합산하면 물리적으로 불가능한 공동 해가 나올 수 있다.

**관측된 반례:** Billing (TRID 서지상 1998, CCMTA Report 9, Effect of Cargo Movement on Tension in Tiedowns)은 횡방향으로 걸친 구속재가 초기 종·횡 이동에 대한 직접 저항을 거의 제공하지 않으며 이동 후에도 큰 저항을 제공하지 않는다고 보고했다. 실제로 마찰 기여가 주요하다는 연구 결과이지 벨트가 무용하다는 뜻은 아니다. TRID의 연구 초록 https://trid.trb.org/View/504458 ; 공개 보고서 PDF(텍스트/이미지 확인 실패) https://www.ccmta.ca/web/default/files/PDF/Report_9.pdf . Report 18의 후속 종합 설명은 형상·방향에 따라 구속재가 미끄러져 장력이 풀릴 수 있는 경우와 같은 화물의 방향을 반대로 놓으면 구속되는 시험을 기록한다. Billing & Couture (1997), CCMTA Report 18, §5.7, https://www.ccmta.ca/web/default/files/PDF/Report_18.pdf

**반대 방향의 오류:** 단순 정적식의 부족분이 있다고 해서 실제 화물이 반드시 이탈하는 것은 아니다. 구속재의 탄성, 이동 후 발생하는 직접 힘, 안전한 범위의 변형이 운동을 제한할 수 있다. TIS 자체도 이 효과를 설명하면서 실제 이동이 전혀 없음을 요구하는 설계와 제한적인 이동을 허용하는 설계의 경제적 차이를 지적한다. 다만 그 효과의 보편성에 대해서는 유보한다. https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/

### 2.4 동일한 장력이라는 가정이 실제로 실패

Mercer & Billing (1997), Ontario Ministry of Transportation, CCMTA Report 5, Effect of Cargo and Tiedown Characteristics on Equalization of Tension in the Spans of Tiedowns. 단단한 화물, 변형 가능한 화물, 체인/웨빙 및 여러 모서리에서 실제 주행 시험을 수행했다. 한쪽에서 조인 구속재 양측 장력이 주행으로 같아진다는 가정은 시험에서 성립하지 않았다. 변형 가능한 적재물은 초기 조임이 작으면 주행 중 압축되어 느슨해졌고, 일부 목재 모서리는 집중 하중에 손상되어 장력이 소실되었다. 중앙에서 조인 시험은 양측 균등화와 장력 유지가 상대적으로 나았다. **확립(해당 시험의 관측)**. https://www.ccmta.ca/web/default/files/PDF/Report_5.pdf

따라서 정적식 N=mg+2Tsinα에서 2T는 실제 양쪽이 T인 경우만 해당한다. 합성 시험: 한쪽 2 kN, 다른 쪽 0.5 kN, 두 각이 60°라면 수직분력 합은 2.165 kN이지만 양측을 2 kN으로 가정하면 3.464 kN이다. 정상력 과대평가 1.299 kN; μ=0.5라면 마찰 용량을 약 0.650 kN 과대평가한다. 이 숫자는 실험 보고서의 실측값이 아니라 그 반례를 재현할 수 있게 만든 독립 단위 시험이다. 근거: 위 Report 5.

## 3. (c) 마찰계수의 수치 범위: 평균·최솟값·정지/미끄럼 및 압력

### 3.1 독립적인 북미 실물 마찰 측정

Billing & Lam (1997), Ontario Ministry of Transportation, CCMTA Report 7, Friction Coefficients Between Typical Cargo and Truck Decks, 표 2·3. 건조, 물, 기름, 모래 및 고무 매트 조건을 비교했다. 아래 수치는 공개 표의 일부(전체 표 복제가 아님)이며 모두 무차원 계수, 앞 숫자는 정지/뒤 숫자는 지속 미끄럼의 힘/정상하중 비율이다.

| 접촉 조합 | 깨끗한 건조면 정지/미끄럼 | 기름 조건 정지/미끄럼 | 물 조건 정지/미끄럼 |
|---|---:|---:|---:|
| 평활 참나무 deck–steel | 0.50 / 0.46 | 0.28 / 0.15 | not found (해당 표 공란) |
| 평활 참나무 deck–plastic skid | 0.20 / 0.16 | 0.18 / 0.11 | not found |
| 평활 참나무 deck–rubber | 0.70 / 0.64 | 0.49 / 0.30 | not found |
| 평활 참나무 deck–paper | 0.32 / 0.27 | 0.28 / 0.14 | not found |
| 평활 참나무 deck–concrete | 0.36 / 0.41 | not found | 0.77 / 0.50 |
| 거친 참나무 deck–plastic skid | 0.25 / 0.20 | 0.20 / 0.12 | not found |

출처: https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf (1997년 4월, §4, Tables 2–3). 고무 매트 삽입과 rubber 자체 skid는 서로 다른 구성이다. 평활 참나무–concrete의 깨끗한 조건에서는 보고 표가 미끄럼 0.41 > 정지 0.36이다. 이를 보편적인 마찰 법칙 위반의 확증으로 해석하지 않는다. 반복·산포·표면 변형이 섞인 실험 추정량이므로 정지계수 ≥ 미끄럼계수를 데이터에 강제하여 원자료를 고치는 것도 피해야 한다. 원자료의 세부 측정 불확도는 별도 확인이 필요하다.

Report 7 초록의 건조 정지 마찰 범위 하한은 0.13인 반면 Report 18 §4.4 종합에는 정지 0.18~0.71 및 미끄럼 0.13~0.68이라고 제시된다. 서로 다른 보고서의 서술상 하한 차이를 발견했으며 원시 관측 전체를 재분석해 해소하지 못했다(not found). 따라서 전체 범위를 하나의 대표값으로 채택하지 않고, 위처럼 출처와 조건이 확실한 개별 표의 값만 fixture로 삼는다. https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_18.pdf

수분은 항상 미끄럽게 한다는 가정도 틀린다. 같은 연구에서 연한 면과 물/모래의 상호작용이 마찰을 증가시키는 경우가 관찰됐고, 단단한 면끼리에서는 감소할 수 있었다. 기름은 대체로 저항을 낮췄다. **확립(관측)**, 위 Report 7. 재질 이름 하나가 아니라 상대면, 상태, 미끄럼 모드, 시험법, 하중범위를 저장할 이유다.

### 3.2 진동이 평균값은 유지하고 순간 여유를 없애는 사례

Rakheja, Sauvé & Juras (1997), CONCAVE/Concordia, CCMTA Report 2, Experimental Evaluation of Friction Coefficients of Typical Loads and Trailer Decks under Vertical Vibration. §4.2는 진동 중 미끄럼 힘을 평균·최대·최소로 보고한다. 유효 계수의 정의는 μ_v=F_slide/(mg)이다. **중요: 순간 정상력 N(t)이 아닌 정적 중량 mg가 분모**이므로 순간 정상력 감소까지 포함하는 겉보기 저항비다. 이를 독립적인 재료 마찰계수처럼 저장하고 다시 N(t)를 곱하면 진동 저하를 이중 계산할 수 있다. 시험은 0.1g, 0.25g, 0.5g의 수직 진동 진폭을 사용했고 0.25/0.5g 조건은 최대 12 Hz까지 실험, 본문 그래프는 주로 0~10 Hz, 0.1g는 4 Hz까지 제시한다. 출처: https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf

| 실험 접촉 및 조건 | 기준 대비 관측된 최소 유효 마찰 감소 | 해석 |
|---|---:|---|
| spruce–coarse hardwood, 0.5g 수직 진동, 저/중/고 하중 | 약 60% / 73% / 75% | 평균값은 무진동 기준과 가까울 수 있어도 저항의 골이 깊다 |
| steel pads–coarse hardwood, 0.1g | 21~36% | 같은 진폭에서 하중에 따라 다름 |
| steel pads–coarse hardwood, 0.5g | 63~80% | 4 Hz 근처 접촉 진동 등 특정 조건 |
| steel pads–알루미늄 계열, 중하중, 0.5g, 8 Hz | 접촉 거의 상실한 관측 | 양의 고정 μ만으로 표현 불가 |

출처: Report 2 §4.2 및 Fig. 4.11, §4.2.1.2, https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf . 감소율의 분모는 해당 무진동 기준 계수. 시험의 최소값은 짧게 나타나므로 보편적인 75~80% 감액계수로 만들지 않는다.

Rakheja, Ahmed, Romero & Lozano (2000), SAE International Truck & Bus Meeting & Exposition, paper 2000-01-3510의 출판 초록은 특정 시험에서 진동하 마찰 저항비가 기준의 25%까지 낮아지고, 무작위 진동에서 평균의 75% 미만인 시간이 총 시험시간의 최대 35%였다고 요약한다. 이는 사고율 35%, 운행거리 35% 또는 모든 화물의 35%가 아니다. 위 CCMTA 연구와 연구진이 겹치므로 독립 재현 횟수로 이중 계수하지 않는다. SAE 본문 전체는 접근 불가; 초록 수치만 사용했다. https://doi.org/10.4271/2000-01-3510 ; https://saemobilus.sae.org/papers/experimental-evaluation-friction-coefficients-typical-loads-trailer-decks-vertical-vibration-2000-01-3510

**양방향 반증:** 평균을 사용하면 위험 순간을 놓칠 수 있고, 실험의 순간 최솟값을 전 운행 시간에 적용하면 과도하게 보수적일 수 있다. Report 2의 논의도 평균과 극단 최솟값 어느 하나만으로 지침을 세우기 어렵다고 설명한다. 대신 시간분포와 동시 수평하중, 지속시간, 접촉 이탈 여부를 별도로 기록하자. https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf

### 3.3 하중 압력 효과의 영결과와 상반된 관측

- **영결과에 가까운 관측:** Billing & Lam (1997) Report 7 §4.1의 약 180~2,040 kg 하중 변화에서는 대부분의 마찰 변화가 평균의 10% 미만이었고 일부 압축성 면 외에는 일정한 증가/감소 패턴이 없었다. 저자들은 해당 시험 목적 범위에서 수직 하중 효과가 중요하지 않다고 판단했다. 모든 접촉의 하중 독립성을 증명한 것은 아니다. https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf
- **상반된 관측:** Lépine & Bégin-Drolet (2022), Packaging Technology and Science 35(9), 679–687, On friction measurements and certification of slip-preventing materials for road freight usages. 미끄럼 방지재 3종과 대조조건 1종을 다른 표면·접촉압력에서 비교한 연구의 초록은 시험된 접촉쌍의 60%가 압력의 영향을 받았다고 보고한다. 분모는 연구에서 시험된 접촉쌍 수이며 모집단 전체 화물이나 사고가 아니다. 개별 압력·계수 원자료 및 정확한 접촉쌍 개수는 원문 접근 실패로 not found. https://doi.org/10.1002/pts.2655 ; https://onlinelibrary.wiley.com/doi/full/10.1002/pts.2655
- **실물과 축소의 전이 실패:** Lemerle & Bruant (2013), INRS NS304 §3.3. 동일 재료 조합이라도 1/6 축소 코일–목재 시험에서 정지계수 0.35, 실물 축 방향 시험의 결과로 추론한 하한은 0.55였다. 보고서는 두 규모의 접촉압력 비가 6이며 재질 변형 가능성 등을 논의한다. 축소 실험에서는 고무면을 적용해 0.75를 얻었다. 0.55는 실물에서 직접 측정한 정확한 점추정이 아니라 no-motion 시험의 하한이라는 점이 중요하다. https://www.inrs.fr/dam/inrs/Publication/NOETUDE-P2013-120-01.pdf
- **새 측정 방법:** Géhin, Bégin-Drolet & Lépine (2025), Packaging Technology and Science 38(12), 979–985, Method for Measuring Friction Performance for Tertiary Packaging Under Dynamic Loading Representative of Transport Conditions. 초록상 정상력을 동적으로 변화시키고 견인력을 함께 계측하는 장치를 제안했다. 이 방법이 모든 트레일러에서 기존 표보다 더 정확하다는 독립 검증 및 정량 원자료는 not found. https://doi.org/10.1002/pts.70012

따라서 μ=μ(material)이나 μ=μ(material pair)만을 전역 상수로 고정하지 않는다. 적어도 μ=μ(pair, surface condition, test method, pressure band, slip state)로 버전 관리하고 진동 유효 저항비는 별도 필드에 둔다. 필요한 전이 조건을 제공하지 않은 값은 외삽 금지 또는 민감도 범위로만 사용한다.

## 4. (d) 구속 실패와 공개 검증 자료

### 4.1 기존 철강 운송 절차가 실패한 실제 실험

Lemerle & Bruant (2013), Note scientifique et technique de l'INRS NS304, Sécurisation des procédures d'arrimage de couronnes de fil d'acier, §3.2, Table 2, Fig. 2. 실물 제동시험 12회를 수행했다. Trial 5는 약 1.9 t 코일, 0.7g 감속, 초기 장력 400 daN, 쐐기 및 앞벽과의 초기 간격이 있는 구성이다. 코일이 굴러 앞벽에 충돌했고 벽 충격력의 피크가 3,000 daN(30 kN)이었다. Trial 1~4는 앞벽에 붙인 구성에서 0.7g, 장력 70~550 daN, 측정 벽 반력 500 daN이라는 결과를 보고한다. 전체 지지 접촉력 분포는 정적 방정식만으로 유일하게 결정되지 않았다. **확립(실험)**. 출처: https://www.inrs.fr/dam/inrs/Publication/NOETUDE-P2013-120-01.pdf ; 서지/보고서 안내 https://www.inrs.fr/inrs/recherche/etudes-publications-communications/doc/publication.html?refINRS=NOETUDE%2FP2013-120%2FNS304

교차 구속의 축소 시험 및 후속 실물 시험에서는 다른 결과가 나왔다. §5의 실물 구성은 1.7 t 코일 2개 또는 3개이며 구성별 4회씩 제동했다. 감속은 약 5 m/s²의 구간(1~2초) 후 최대 약 7 m/s²에 이르렀고 상대 이동은 대략 cm 수준, 회전각은 1° 미만으로 보고되었다. 2코일 구성의 앞쪽 벨트 최대 약 600 daN, 다른 쪽은 거의 무장력, 3코일 구성의 앞쪽 최대 약 1,000 daN이었다. 이는 장력을 균등 분담한다는 가정의 반례인 동시에 적절한 구조가 적은 이동으로 구속할 수 있다는 반례다. 단, 저자가 달성하지 못한 1g나 모든 가능한 코일·노면·훅 상태까지 검증한 것은 아니다. https://www.inrs.fr/dam/inrs/Publication/NOETUDE-P2013-120-01.pdf (§5, Figs. 14–15, pp. 19–23)

법규 적합성은 화물 이동 모드를 비롯한 안전 검증 전체와 다르다. 상용 게임에서는 원통을 단순 박스로 대체하지 말고 rolling 가능 여부를 태그하고 복합 접촉 조건이면 별도 검증 또는 unknown을 반환하는 것이 합리적이다. 출처: 위 INRS 자료 및 NZTA Appendix C https://www.nzta.govt.nz/driving-skills/learn-to-drive/roadcode/heavy-vehicle-road-code/the-truck-loading-code/appendices/appendix-c-determination-of-load-security-by-calculation-or-by-experimentation

### 4.2 정적 운행 전 판정뿐 아니라 고정 작업 자체의 위험

WorkSafeBC 사고 조사 요약(사건 2021-05, incident 2021178760016): 중량 컨베이어의 고정 체인을 조이는 과정에서 물체가 움직여 작업자가 심각한 부상을 입었다. 장력 증가 자체가 항상 안정성을 증가시킨다는 가정이 성립하지 않는 실제 작업 사례다. 단일 사건이므로 사고 발생 확률이나 계수로 환산할 수 없다. https://www.worksafebc.com/en/resources/health-safety/incident-investigation-report-summaries/worker-seriously-injured-when-load-shifted

영국 HSE는 구속재 없이도 하역·적재 시 화물 자체가 안정적이어야 하며 불안정한 것은 적합한 틀이나 용기에 넣는 접근을 제시한다. 이동된 화물을 발견하면 안전한 하역 계획을 세우기 전 격리해야 한다. DVSA 역시 이동 후 재구속 전 운행 재개를 금한다. **일반 관행/안전 지침**. https://www.hse.gov.uk/logistics/load-security.htm?v=popup ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/3-what-to-do-if-a-load-becomes-unstable-during-a-journey

### 4.3 가속도 측정: 트랙터 한 센서로 충분하지 않다

Gnap, Jagelčák, Marienka, Frančák & Kostrzewski (2021), Sensors 21(8), 2881, Application of MEMS Sensors for Evaluation of the Dynamics for Cargo Securing on Road Vehicles. 한 모니터링 경로에서 0.5g 초과로 선택된 32개 지점은 모두 세미트레일러 후방 센서에서 기록되었다. 31개는 80 ms 평가창, 1개는 300 ms 횡방향 창에서 0.51g였다. 연구는 80, 300, 1,000 ms 평가창을 비교했다. 분모는 해당 경로의 검출 지점 32개로서 전 세계 트럭 사고율이 아니다. 센서 위치·필터·측정창에 따라 결과가 달라진다는 증거이며, 순간 초과가 곧 법규 위반이나 화물 이동은 아니다. 공개 논문: https://doi.org/10.3390/s21082881 ; https://pubmed.ncbi.nlm.nih.gov/33924081/ . HTML 본문 접근 오류로 출판 초록 및 색인에서 확인 가능한 부분만 사용했다.

Romero, Lozano-Guzmán, Betanzo-Quezada & Arroyo-Contreras (2016), International Journal of Vehicle Performance 2(4), 353–373. 동적 모델에 따른 화물–차량 분리와 노면 조건으로 0.8g 이상의 순간 가속도 가능성을 보고하고 1.1g 기준을 제안했다. **논쟁/제한적 근거**: 저자 모델의 권고일 뿐 현행 의무나 관측으로 입증된 보편 수치가 아니다. 원문 전체 모델의 독립적인 재현 및 현장 검증 데이터는 not found. https://doi.org/10.1504/IJVP.2016.079919 ; https://www.inderscience.com/info/e_inarticle.php?artid=79919

### 4.4 검증 자료 목록 및 접근·재사용 조건

| 자료 / 저자·연도·발행처 | 직접 확인 가능한 관측 | TAKT 사용 한계 및 접근 |
|---|---|---|
| CCMTA #7, Billing & Lam, 1997, Ontario Ministry of Transportation | 조합별 정지·미끄럼, 건조/기름/물 등의 표 | 공개 PDF 본문/표; 보고서 면책 및 저작권, 명시적 공개 데이터 라이선스 not found; https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf |
| CCMTA #2, Rakheja, Sauvé & Juras, 1997, Concordia CONCAVE | 진동 크기·주파수·하중별 마찰 그래프/분포, 일부 시계열 그림 | 공개 PDF 본문; 기계판독 CSV·센서 원자료·재사용 라이선스 not found; https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf |
| CCMTA #5, Mercer & Billing, 1997, Ontario Ministry of Transportation | 비대칭 장력 및 주행 후 장력 유지/손실 | 공개 PDF 본문, ©1997 CCMTA, 오픈 데이터 라이선스 not found; https://www.ccmta.ca/web/default/files/PDF/Report_5.pdf |
| CCMTA #18, Billing & Couture, 1997, CCMTA | 연구 프로그램의 각 구속 방법 및 실패 모드 종합 | 공개 PDF; 원시험과 독립 표본이 아님; https://www.ccmta.ca/web/default/files/PDF/Report_18.pdf |
| INRS NS304, Lemerle & Bruant, 2013 | 실물 및 1/6 시험, 제동력, 장력, 이동, 접촉 계수, 반복성 | 공개 PDF; 완전한 원시 시계열·교정 불확도·오픈 데이터 라이선스 not found; https://www.inrs.fr/dam/inrs/Publication/NOETUDE-P2013-120-01.pdf |
| CCMTA #3, Heidersdorf & Hay, 1997 | 미끄럼 방지재 시험 연구의 존재 | 공개 링크 및 TRID 서지 확인, PDF 이미지/텍스트 판독 실패. 수치 사용하지 않음. https://trid.trb.org/View/541453 ; https://www.ccmta.ca/web/default/files/PDF/Report_3.pdf |
| Shen, 2003, Concordia University 석사논문 | 진동과 동적 마찰 모델, 화물 종방향 이동 분석 | 공개 저장소 PDF 링크, 저작권 보유 명시. 초록 확인; 원자료와 독립 실험 재현 여부 not found; https://spectrum.library.concordia.ca/id/eprint/1939/ |
| Gnap et al., 2021, Sensors | 센서 위치와 시간창에 따른 차이 | 공개 논문/색인, 원시 가속도 CSV not found; https://doi.org/10.3390/s21082881 |
| WorkSafeBC, 사건 2021 | 구속 작업 중 이동 사고 | 공개 사건 요약; 접촉·장력 시간열 및 비교 대조군 not found; https://www.worksafebc.com/en/resources/health-safety/incident-investigation-report-summaries/worker-seriously-injured-when-load-shifted |

CCMTA의 관련 연구 목록은 https://www.ccmta.ca/en/national-safety-code 에서 확인된다. 공개 열람은 오픈 라이선스가 아니므로 논문·보고서 원문/그림/원시 표를 저장소에 통째로 복제하지 말고 출처 링크, 최소한의 필요한 검증값 및 자체 계산만 보존한다. 일반 운행과 각 부분하역 직후에 동일 freight·trailer·tractor를 교차 변경한 실물 원자료, 한국·일본 자동차 부품 랙에 대한 완전한 마찰·구속 동시시험, 차량별 사고분모가 있는 표준 비교 연구, 독립적인 다기관 재현 실패 논문: not found.

## 5. (e) 반증 중심의 재현 비교

### 5.1 기존 보고서 계산의 단위 및 해석 감사

기존 보고서의 TIS 시험은 좋은 시작점이지만 전이 검증으로는 부족하다. TIS 원문 표의 장력 열은 300/250 **kg**로 표시되어 있고 주변 설명은 daN으로 근사해 표현한다. 1 daN=10 N, kgf 계열 힘값은 계산에 채택한 g=9.81을 사용해 1 kgf≈9.81 N으로 처리해야 한다. 기존 보고서가 daN이라고 부르면서 ×9.81을 적용한 표기는 일관되지 않는다. 원문의 표를 kgf 계열로 해석하면 기존 잔차 근사값은 맞는 방향이지만, 단위를 실제 daN으로 입력하면 다른 값이 된다. 정확한 힘 교정 원자료는 not found. 출처: https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ (§1, Swedish trials 2004).

TIS의 Trial 5, 6에서 m=600 kg, α=58.7°, μ_s=0.54, 평균 감속 a=7.14/7.27 m/s², 양측 초기 힘 합 300/250 kg 표기다. R=μ_s(mg+Ssinα)-ma, S[N]는 두 가지 장력 합. 원 표의 kg를 kgf로 해석하면 R≈+252 N/-52 N; 숫자를 daN으로 가정하면 약 +279 N/-30 N. 부호는 둘 다 유지되나 Trial 6의 경계 여유는 작다. TIS 원문 균형에 필요한 μ는 0.510/0.547이다. 6회 모두 한 차량·한 화물 종류의 시험이라 독립 외부 검증으로 인정하기 어렵다. 원문 저자도 소수·단일 조건의 시험을 근거로 수직가속도의 영향이 없다는 일반화를 비판했다. 기존 보고서의 Trial 5/6을 그대로 되풀이하지 않고 아래 신규 자료를 주 검증축으로 사용한다.

### 5.2 신규 공개 자료의 baseline 및 held-out: 마찰만으로는 이동 모드를 설명할 수 없다

대상: INRS NS304 §4.3(축소 2코일 교차 구속), §4.4(3코일 교차 구속), §5(실물). 선택은 본 보고서의 사후 선택이며 아직 봉인된 prospective hold-out은 아니다. 시험이 이미 공개돼 있으므로 이 보고서를 읽은 사람이 정답을 모르는 척하지 않는다. 구현 평가에서는 아래 held-out 입력과 정답을 나누어 저장하고 보정자가 정답을 보지 못하게 한다.

먼저 불완전하지만 계산 가능한 대조 B0: 바닥 접촉만 가정, R_0/m=μg-a (단위 N/kg=m/s²). 구속의 수평/수직 기여, 이웃 화물, 구름 모드를 무시한 의도적인 단순 모델이다. 여기서 μ는 연구가 사용한 해당 축소 목재 또는 고무 조건의 정지계수다. 이를 실제 코일 구름 저항계수라고 주장하지 않으며 B0의 결함을 드러내기 위한 입력이다.

| 시험/역할 | 접촉 및 감속 입력 | R_0/m | 공개 관측 | 판정 |
|---|---|---:|---|---|
| baseline A: 1/6 축소 2코일 교차 구속, §4.3 Fig.9 | 고무 μ=0.75, a=10 m/s² | -2.6425 N/kg | 이동 <10 mm, 구속 유지 | 음의 잔차로 곧바로 이탈 판정하면 false rejection |
| 전이 B: 1/6 축소 3코일, §4.4 Table 3, Fig.11 | 목재 μ=0.35 또는 고무 μ=0.75, a=10 m/s², 각 조건 5회 재구속 반복 | 목재 -6.5665 / 고무 -2.6425 N/kg | 논문 본문: 평균 집합 이동 9 mm 미만, 바닥 부착력 차이가 장력·집합 이동에 미친 영향은 작았음 | 마찰 저하만으로 이동량 증가를 예측할 수 없음 |
| held-out C: 1/6 축소 3코일 횡방향, §4.4 Fig.12 | 목재 μ=0.35, 실측 plateau 약 6 m/s² | -2.5665 N/kg | 미끄러지지 않음; 하부 코일 중간 높이에서 최대 2.1 mm, 기울기 1.2° | 음의 잔차를 미끄럼 시작으로 해석하면 틀림 |

출처: Lemerle & Bruant (2013), INRS NS304 pp. 14–19, https://www.inrs.fr/dam/inrs/Publication/NOETUDE-P2013-120-01.pdf . 단위 환산과 R_0/m은 본 보고서 계산. Fig.12의 2.1 mm는 중심 높이에서 관찰한 기울어짐에 따른 변위이며, 바닥 sliding distance 2.1 mm라는 뜻이 아니다. 서로 다른 이동 정의를 한 숫자로 평균 내지 않는다.

추가 held-out D(규모/구조가 다른 외부 구성): §3.2 실물 기존 방식 Trial 5의 실제 구름 및 충돌; §5 실물 개선 2코일·3코일 각각 4회의 cm 수준 이동 및 1° 미만 회전. 둘 사이에는 질량, 방식, 감속파형 차이가 있으므로 무작위 대조시험의 인과효과 추정은 하지 않는다. D의 벽 충돌 peak 30 kN을 실제 시점의 힘으로 재현하는 목표를 둘 수 있지만 이를 모델의 사전 blocking 용량으로 넣으면 데이터 누수다. 정확한 mm 변위(Trial 5)와 전 접촉력 벡터·벨트 강성·원시 파형 파일은 not found. 따라서 **B0의 실패를 수치로 재현할 수 있지만 개선 모델의 전체 힘평형 잔차 및 mm 오차를 실증할 수는 없다.**

다음 표는 프로토콜이다.

| 비교 팔 | 사전에 고정하는 정보 | 평가 |
|---|---|---|
| B0 | 고정 μ, 정적 중량, a | 위 공개 사례의 단순 힘잔차 재현 |
| B1 | B0 + 실제 양측 장력, 방향·모멘트·각 앵커 용량, 화물군 연결, 유격 | 규정 방향별 capacity margin 및 onset/mode |
| B2 | B1 + 정상력 변화, 탄성·slack·접촉 활성화, stick/slip/rolling 상태 | 독립적으로 계측된 시계열로 힘 잔차 및 이동량 |
| B3 | B2 + 특정 차체 위치의 가속도 및 물리 시간 | 진동/동시하중을 포함한 held-out 운행 또는 제동 사건 |

현 시점에서는 B0 산술값을 계산했고 B1–B3 실제 실행은 not found(엔진 및 원시 시간열 미제공). 실제 B1/B2 예측을 산출한 것처럼 적지 않는다. 필요한 데이터를 얻기 전에는 해당 항목 unknown. 보고서와 그림을 독립 보정/검증하는 규칙으로만 사용한다.

### 5.3 실제 거리와 동일 잔차가 양립하지 않는 반례: 합성 fixture

아래는 실측이 아니라 운동방정식의 분석해를 쓰는 재현 단위 시험이다. 일차원, 단일 강체, 평탄면, 속도 0에서 시작, μ_s=μ_k=0.4, m=1,000 kg, g=9.81, 0.5g의 일정 감속 동안만 자유 미끄럼, 구속재 없음. 양의 방향을 관성력이 향하는 앞쪽으로 정한다.

$$R_{\rm cap}=0.4mg-0.5mg=-981\ \mathrm{N},\qquad a_{\rm rel}=981/1000=0.981\ \mathrm{m/s^2}.$$
$$D_{\rm pulse}=\tfrac12 a_{\rm rel}\tau^2.$$

| 합성 시험 | 제동 지속 τ | R_cap | 제동 구간 종료 시 변위 |
|---|---:|---:|---:|
| baseline | 0.10 s | -981 N | 4.905 mm |
| held-out | 0.50 s | -981 N | 122.625 mm |

동일 마진에서 거리 비는 25. 제동 종료 후의 추가 미끄럼까지 계산하려면 별도의 정지 과정을 모델링해야 하며 여기의 D_pulse는 전체 사건 최대 변위가 아니다. 30초 물류 틱을 τ로 사용하면 전혀 다른 문제를 푸는 셈이다. 이 수치는 모두 명시한 합성 가정의 계산값이고 실차 권고 제동 프로파일이 아니다. 동적 검증 필요성의 외부 근거: https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf ; https://doi.org/10.3390/s21082881 ; https://www.inrs.fr/dam/inrs/Publication/NOETUDE-P2013-120-01.pdf

또 다른 합성 시험은 방향별 마찰 공유 반례(§2.2), 장력 비대칭 반례(§2.4), 축하중 감소 역전 반례(§1.2)다. 별도 코드 없이도 수치 확인이 가능하고 실제 물류 엔진의 테스트에 옮길 수 있다.

### 5.4 판정 계약: 정확도, 반증 조건, 불확실성

실제 검증을 수행할 때 측정된 좌표와 동일한 좌표계의 위치를 사용한다. 다음 지표들은 본 보고서의 제안 정의이며 외부 표준의 합격 수치가 아니다.

$$D_{\max}=\max_{t\in[0,T]}\|\mathbf x_{\rm rel}(t)-\mathbf x_{\rm rel}(0)\|,\qquad D_{\rm end}=\|\mathbf x_{\rm rel}(T)-\mathbf x_{\rm rel}(0)\|.$$
$$E_D=\frac{1}{n}\sum_{j=1}^n |D_{{\rm pred},j}-D_{{\rm obs},j}|.$$
$$E_F=\frac{\sqrt{\frac1K\sum_{k=1}^{K}\|\mathbf r_F(t_k)\|^2}}{mg}.$$

D_max, D_end, E_D는 m 또는 mm(같은 단위), T[s]는 시험 기간, n은 실제 이동거리 관측과 예측이 모두 있는 **시험 수**, K는 모든 필수 힘·가속도 측정이 시간 정렬되어 있는 **샘플 수**, E_F는 중량으로 정규화한 무차원 RMS 힘 잔차다. 회전 오차는 별도로 각도 단위를 명시한다. 접촉력 미계측으로 r_F를 완전하게 산출할 수 없으면 E_F=not found/unknown이지 0이 아니다. 정적 계산의 자체 평형 잔차와 실측 비교의 잔차도 구분한다.

오분류 지표는 실제 실패를 pass로 분류한 FN/(TP+FN)과 실제 성공을 fail로 분류한 FP/(TN+FP)로 정의한다(positive=실패). unknown 비율은 n_unknown/n_all로 별도 보고한다. 동일한 시험의 모든 센서 샘플을 독립 화물 사건 수로 부풀리지 않는다. 자료가 부족해 어느 쪽인지 판정할 수 없는 사건은 confusion matrix 분모에서 제외하고 누락률을 공개한다. 이동 허용값 D_tol 및 정적 예측의 마찰 불확도·힘 측정 오차 범위는 용도별로 사전에 승인한다. 보편적인 mm 합격 기준 및 독립 검증 데이터가 확인되지 않았다(not found). 본 프로젝트 자체 기준을 법규 수치라고 칭하지 않는다.

불확실한 입력 θ에 대해 모델 허용 범위 Θ를 먼저 명시하고 R_lower=min_{θ∈Θ} R_cap(θ), R_upper=max_{θ∈Θ} R_cap(θ)를 계산한다. 예시 정책: R_lower≥0이면서 다른 구조·전도·법규 조건도 만족하면 해당 설계 시나리오에 한한 pass; R_upper<0인 확실한 부족은 fail; 중간·누락·영역 외 조건은 unknown. 이 구간은 입력 불확실성의 envelope이지 통계적 신뢰구간 또는 사고 확률은 아니다. 보수적 hard gate와 재검토 가능한 경계 사례를 나누고, 불확실성을 비용 최적화로 덮어버리지 않는다.

반증 조건(제안, 사전 확정 필요):

1. 동일한 측정 조건 및 오차를 포함한 양의 최소 정적 마진인데 반복적으로 예측 밖의 미끄럼·전도·구름이 관측되면 해당 compact model 또는 가용 힘 가정 기각.
2. 실제 이동이 없거나 작게 제한된 독립 실험에 대해 단순 모델이 반복적으로 실패를 예측하면 그 모델의 보수성/누락된 직접 구속 효과를 진단. 단, 보수적인 규범적 불합격과 실제 물리적 false rejection은 별도 지표.
3. B2의 이동 거리 및 E_F가 사전 정한 측정오차 기반 허용범위를 반복적으로 벗어나거나 방향·스케일 바뀐 held-out에서 오류가 커지면 동적 모델 승격 거부. 정적 onset이 맞았다는 이유로 동적 이동 검증까지 통과 처리 금지.
4. 하역 후 지지 화물 삭제, 트레일러 교환, 트랙터 교환, 센서 위치/진동/마찰 상태 변경에서 dependency가 갱신되지 않으면 구현 자체 실패.
5. 규범적 적합성을 예측한 모델로 사고 빈도나 보험 비용까지 계산하려면 별도의 분모와 운행 노출자료가 필요하다. 그런 보정·검증 자료는 not found.

## 6. 결론: 이 관점에서 달라지는 사항

안전 여유를 단순한 최적화 점수로 두면 화물 종류·방향·정차 후 배치·환경·구속재 상태가 사라진다. 본 보고서의 권고는 기존 정적 검사를 폐기하라는 것이 아니다. 검증 범위를 명확히 한 저비용 사전 gate로 유지하되, 구름/다접촉/진동/경계 상태는 별도 물리 모드 또는 unknown으로 남겨야 한다. 사례 기반의 합성 반증과 실측 hold-out을 구별하고, 제동시험 전체가 없는 경우 movement 예측 능력을 인정하지 않는다. 더 많은 구속재 또는 더 높은 마찰이 반드시 더 적은 이동을 보장하지 않고, 반대로 정적 부족이 실제 이탈을 항상 의미하지도 않는다. 실제 적용은 관할별 규정 및 전문가 검증이 필요하며 이 연구는 시뮬레이터 모델 및 테스트 설계에 한정된다.

### 권고 및 근거 URL 매핑

| 이 관점이 TAKT에서 바꾸는 것 | 증거 수준 | 근거 URL |
|---|---|---|
| 매 stop 후 적재 revision, 접촉·앵커·축하중·하역 안정성 갱신; 총중량 감소를 자동 안전 개선으로 보지 않음 | 일반 관행 + diminishing-load 반례 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/5-how-to-load-different-hgvs-light-goods-vehicles-small-vans-and-cars |
| 미국 WLL/파단강도/수직 기준과 EU 및 기타 지역 기준을 분리 | 확립(규범), 한국·일본 수치 not found | https://www.govinfo.gov/content/pkg/CFR-2025-title49-vol5/xhtml/CFR-2025-title49-vol5-sec393-102.html ; https://www.legislation.gov.uk/eudr/2014/47/annex/III/adopted?view=plain |
| 정지/미끄럼/구름/전도, 구조 및 공유 앵커 모드를 구별하고 LC를 실제 힘과 분리 | 실물 실패 관측 | https://www.inrs.fr/dam/inrs/Publication/NOETUDE-P2013-120-01.pdf ; https://trid.trb.org/View/504458 |
| 양쪽 장력의 균등화·유지를 기본 가정하지 않음 | 주행시험의 부정 결과 | https://www.ccmta.ca/web/default/files/PDF/Report_5.pdf |
| 마찰계수의 재질·오염·압력·시험법을 함께 저장, 평균을 최소/동적 계수로 사용하지 않음 | 실측 및 상반된 결과 | https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf ; https://doi.org/10.1002/pts.2655 ; https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf |
| 축소 시험을 실물로 직접 전이하지 않으며 scale·pressure·transient를 검증 | 직접 전이 실패 관측 | https://www.inrs.fr/dam/inrs/Publication/NOETUDE-P2013-120-01.pdf |
| 센서 위치/시간창을 고정하고 트랙터·트레일러의 국소 가속도를 구별, 30초와 제동시간 분리 | 계측 관측 + 모델 제안 | https://doi.org/10.3390/s21082881 ; https://doi.org/10.1504/IJVP.2016.079919 |
| capacity margin, 실측 force-balance residual, 이동·회전 오차를 별도로 검증하고 INRS held-out 사용 | 공개 시험 + 본 보고서의 재현 계획 | https://www.inrs.fr/dam/inrs/Publication/NOETUDE-P2013-120-01.pdf ; https://www.ccmta.ca/web/default/files/PDF/Report_2.pdf |
| 이동 후 재고정 및 하역 단계의 위험을 독립 사건으로 처리 | 사고 조사·공식 지침 | https://www.worksafebc.com/en/resources/health-safety/incident-investigation-report-summaries/worker-seriously-injured-when-load-shifted ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/3-what-to-do-if-a-load-becomes-unstable-during-a-journey |
| 기존 TIS 시험의 kg/daN 표기 차이, 단일 구성 및 작은 경계 여유 명시; 오픈 데이터로 과장 금지 | 원문 감사, 명시적 오픈 라이선스 not found | https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ ; https://www.ccmta.ca/web/default/files/PDF/Report_7.pdf |
