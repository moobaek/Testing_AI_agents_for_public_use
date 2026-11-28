---
id: S101-webgpt-adjacent
question_id: S101
domain: semiconductor-processes
source: webgpt-adjacent
title: 웨이퍼 세정에서 입자 제거율과 초순수 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_CLEAN 행의 공정 모델·실측 연결 한계
---
# S101 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 웨이퍼 린스 입자 제거 모델: 이웃 산업의 동역학·계측·제어·검증 방법에서 얻는 설계 원칙

조사 기준일: 2026-11-29. 주된 조사 범위: 2021–2026년. 이전 문헌은 최신 연구가 사용하는 기초 방법 또는 비교용 공개 실험자료에 한정한다.

## 0. 결론 및 조사 경계

기존 일반 조사 원문을 GitHub master에서 읽었다. 원문: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S101/webgpt.md . 기존의 DIW 스핀 세정 PRE 사례 및 단일 지수식 설명을 반복하기보다, 다른 산업이 어떻게 **표면과 유체 사이의 이동, 유량 이력, 독립 계수 식별, 관측 불확도, 블라인드 검증**을 다루는지를 조사했다.

**권고: 입경 구간별 표면–액상 2구획 교환·배출 모델을 기본형으로 채택하고, 필요할 때만 부착 강도 구간 및 공간 구역을 추가한다.** 최종 입자 제거율만으로 탈착과 재부착을 따로 식별할 수 없으므로 배출수 농도 이력, 깨끗한 웨이퍼의 재부착 실험, 독립 반복 측정을 함께 요구한다. 유량만이 아니라 유량으로 결정되는 국소 유동 조건과 이전 상태를 보존한다. 유사 구조의 근거는 콜로이드 수송, 상수도 관벽 오염의 VCDM, 약동학 실험설계이다(https://doi.org/10.3389/frwa.2022.827923 ; https://doi.org/10.1039/D2EW00855F ; https://www.nature.com/articles/s41540-023-00325-1).

단, 아래의 웨이퍼 전용 방정식, 상태 정의, 수치 알고리즘, 검증 계약은 이 조사에서 도출한 **설계 제안**이며 특정 논문이 이미 웨이퍼 린스에 대해 검증했다는 뜻이 아니다. 실제 장비, 표면 재질, 레시피, 입경별 계수, 측정기 교정 기록은 주어지지 않았다. 린스 공정은 단일 웨이퍼의 액체 접촉 단계로 가정한다. 건조, 브러시, 메가소닉, 약액에 의한 표면 식각은 다른 작동 모드 또는 공정으로 구분한다. 건조가 전후 관측 사이에 필수라면 건조까지 포함한 관측 경계를 명시한다. 본 조사에서 확보하지 못한 직접 자료는 not found로 표시한다.

증거 구분: **확립** = 수지·차원·수학적 성질 또는 명시된 계측 표준; **사례 검증** = 특정 조건에서 논문이 시험한 결과; **통상 방법** = 타 산업에서 사용하는 절차; **제안** = 우리 시스템으로의 전이; **미확립/논쟁** = 일반화되지 않은 물리 가정 또는 경쟁 설명. 논문에 적힌 수치도 실험 영역 밖의 보증이 아니다.

## 1. 2021–2026년 이웃 분야의 주요 진전

| 연도·분야 | 원문 및 관찰된 진전 | 이 문제로 전이할 것 / 하지 말아야 할 것 |
|---|---|---|
| 2022 환경공학 | Y. S. R. Krishna, N. Seetha, *Frontiers in Water* 4:827923. 여러 종류의 콜로이드에 대해 가역·비가역 부착, 유동·화학 조건별 회귀식을 비교했다. https://doi.org/10.3389/frwa.2022.827923 | 가역 교환과 조건부 계수. 모래 기공의 계수를 평면 웨이퍼로 이식하지 않는다. |
| 2022 수문학 | E. T. de Vries, Q. Tang, S. Faez, A. Raoof, *Advances in Water Resources* 159:104086 (DOI 2021, 권호 2022). 포화 마이크로모델에서 입자 궤적을 추적해 부착 및 재이동을 관찰했다. https://doi.org/10.1016/j.advwatres.2021.104086 | 최종 개수 대신 궤적 또는 유출 시계열을 수집. 기공의 분산·여과 구조 자체는 린스와 다르다. |
| 2023 상수도 | I. Sunny, S. Husband, J. Boxall, *Environmental Science: Water Research & Technology* 9:756–771. 서로 다른 유압 관리 이력을 가진 세 송수관의 장기 VCDM 모델링. https://doi.org/10.1039/D2EW00855F | 부착 강도 구간별 상태, 전단 이력과 누적·이동의 동시 추적. 탁도와 입자 개수를 혼용하지 않는다. |
| 2023 화학공학 | A. Hashemi, C. Nguyen, G. Loi, N. Khazali, Y. Yang, B. Dang-Le, T. Russell, P. Bedrikovetsky, *Chemical Engineering Journal* 474:145436. 입자별 힘·토크 평형의 확률적 분포를 최대 잔류량 모델로 상향 축약. 네 코어플러딩 실험과 비교했다. https://doi.org/10.1016/j.cej.2023.145436 ; https://hdl.handle.net/2440/143720 | 부착 강도 분포의 축약화. 다공질 기하 및 특정 재질 계수는 전이하지 않는다. |
| 2023 기계학습 | D. Hansen, D. C. Maddix, S. Alizadeh, G. Gupta, M. W. Mahoney, ICML 2023, PMLR 202:12469–12510; 확장판 *Physica D* 2024:133952. ProbConserv는 보존 제약과 확률적 예측을 결합한다. https://proceedings.mlr.press/v202/hansen23b.html ; https://doi.org/10.1016/j.physd.2023.133952 | ML을 도입해도 수지를 구조적으로 만족하도록 한다. 해당 PDE 벤치마크의 성능을 웨이퍼 성능으로 주장하지 않는다. |
| 2023 운영연구·경제 | *Water Research* 242:120301, “Costing of strategies for long-term trunk main discolouration management.” VCDM과 개입 비용으로 Pareto 비교. https://doi.org/10.1016/j.watres.2023.120301 | 물 사용량, 처리시간, 잔류 위험을 별도 목적함수로 둔다. 송수관의 비용·개입 주기는 전이하지 않는다. |
| 2024 에어로졸·표면 세정 | J. P. Metzger, C. Mehring, *Journal of Aerosol Science* 179:106364. 기체 충돌 제트에 의한 PSL 입자 탈착의 CFD-DEM/실험 비교. https://doi.org/10.1016/j.jaerosci.2024.106364 ; https://doi.org/10.3929/ethz-b-000666935 | 제거의 공간 분포와 국소 전단을 비교한다. 기체 제트의 마찰·항력 계수나 수치를 물 린스에 사용하지 않는다. |
| 2024 약동학·통계 | J. L. Gevertz, I. Kareva, *npj Systems Biology and Applications* 10:2. Profile likelihood 기반 최소 충분 실험설계. https://www.nature.com/articles/s41540-023-00325-1 | 최소 비용의 계측 조합과 계수 식별성 검사를 먼저 실시한다. 약물 분포 계수는 전이 대상이 아니다. |
| 2023–2024 의료기기 | FDA, 2023년 계산 모델 신뢰성 지침 및 2024-02-07 RST24CM03.01. 위험과 사용 목적에 연동한 검증 기준. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/threshold-based-approach-determining-acceptance-criterion-computational-model-validation | 합격 오차를 모델 사용 결정과 연결하고, 보정과 독립 검증을 분리한다. 의료기기 법적 요구를 반도체 규정으로 오인하지 않는다. |
| 2025 에어로졸–반도체 접점 | S. Lee, J. Kim, D. Lee, *Aerosol Science and Technology* 59(6):765–778. 미세 액적 충돌 Monte Carlo 모델과 입경별 세정 실험. https://doi.org/10.1080/02786826.2025.2449666 ; https://npt.pusan.ac.kr/sites/npt/download/%5B70%5D%20AST2025-S%20LEE.pdf | 물막 형성이라는 숨은 상태가 유효 제거율을 바꿀 수 있음. 액적 분무와 연속 액막 린스의 모드를 구별한다. |
| 2026 상수도 | R. Lokk, J. Boxall, S. Husband, *Environmental Science: Water Research & Technology* 12:1021–1036. 침전과 응집층의 이동을 별도 유동 조건으로 구분했다. https://doi.org/10.1039/D5EW00873E ; https://eprints.whiterose.ac.uk/id/eprint/237681/ | 전단 임계 및 입자 저장 이력의 검증, 외부 데이터로 구조 시험. 임계 전단값 자체는 전이 금지. |
| 2026 막 여과·ML | C. L. Alves 외, *Scientific Reports* 16:24415. 출판물 단위 홀드아웃으로 오일–물 막 오염 모델의 범용성을 시험했다. https://doi.org/10.1038/s41598-026-54120-z | 논문·장비·로트 단위 분할, 메타데이터의 충분성 평가. 높은 개별 곡선 적합도를 독립 예측 정확도로 간주하지 않는다. |

위 표는 검색된 관련 사례이지 2021–2026 전수 체계적 문헌고찰이 아니다. 2026년까지의 신규 웨이퍼 연속 DIW 린스에서 독립적으로 측정된 탈착/재부착 계수 세트 및 원시 좌표 데이터의 완전한 공개 표준: **not found**.

## 2. (a) 공정 경계와 계측: 자동차 부품 청정도·제약 세척 검증에서 가져올 방법

### 2.1 표준이 알려 주는 것

자동차 부품 분야의 ISO 16232:2018은 제조 중 청정도 검사와 입자 오염의 계측·문서화 및 결과의 비교 가능성을 다룬다. 개별 부품의 공통 허용 청정도 한계를 정하지는 않는다. 2024년 재검토되었고 조사 시점에 개정 초안 ISO/DIS 16232가 별도로 존재한다. 확립된 표준의 적용 범위: https://www.iso.org/standard/70267.html/ ; 개정 초안: https://www.iso.org/standard/90988.html . 자동차 부품 청정도 검사 절차를 웨이퍼 광학 스캐너의 인증으로 간주할 수는 없다. 그러나 동일 표면의 전후 상태와 추출된 입자, 면적, 빈 시험, 검사법을 명시해야 한다는 설계에는 유용하다.

제약 산업 FDA의 설비 세척 질의응답은 린스 샘플만으로는 잔류 표면 오염을 평가하기 부족하며 직접 표면 측정을 병행해야 한다고 설명한다. 이는 제약 규제의 설명이고 웨이퍼에 대한 직접 규정은 아니다. https://www.fda.gov/drugs/guidances-drugs/questions-and-answers-current-good-manufacturing-practice-requirements-equipment ; https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/inspection-guides/validation-cleaning-processes-793

액중 입자 계측의 ISO 21501-2:2019(2025년 확인)는 광산란식 액중 입자계수기의 교정 및 확인에 관한 표준이다. 적용되는 전형적 입경 범위는 0.1–10 μm이며, 크기 설정 오차, 계수 효율, 크기 분해능, 허위 계수, 최대 농도, 채취 유량·시간·부피 오차를 다룬다. 검출 크기는 굴절률에 의존하는 교정 입자 등가 크기이다. https://www.iso.org/standard/75048.html . 따라서 10–30 nm 입자에 대해 이 표준의 전형적 범위만으로 검출을 보증해서는 안 된다. 해당 크기에서 우리 계측기의 효율 및 불확도: **not found**.

### 2.2 우리 모델의 입출력 계약(제안)

웨이퍼 전면을 중심, 중간, 가장자리 등의 필요한 구역 z로 나눌 수 있지만 처음부터 많은 구역을 강제하지 않는다. 입경 구간 i는 겹치지 않는 [d_i,d_(i+1)) 구간으로 정의한다. 앞면, 뒷면, 베벨 및 가장자리 제외 영역을 명시하고 동일 영역을 비교한다. 아래는 제안 측정 명세이며 근거는 ISO 16232, ISO 21501-2 및 FDA의 두 종류 샘플링 원칙이다(위 URL).

| 관측량 | 정의·단위 | 계측/기록 |
|---|---|---|
| S_iz(0), S_iz(T) | 표면에 남은 진짜 입자의 수 [개/웨이퍼의 구역] | 같은 웨이퍼 ID, 좌표 정합된 스캔 전후, 원시 좌표 및 크기, 검출한계 |
| A_z | 검사한 표면적 [m²] | 검사 마스크, edge exclusion, 결측 면적; 표면밀도 S_iz/A_z [개/m²] |
| C_in,i(t), C_out,i(t) | 유입·유출 액상 입자 농도 [개/L] | 채취 위치와 시간 지연, 교정 입자 재질, 농도 측정 범위 |
| Q_in(t), Q_out(t) | 실제 유입·배출 유량 [L/s] | 유량계 이력, 장비 시각, 분기/재순환 여부 |
| V_w(t) | 웨이퍼 접촉 제어체적 내 액체량 [L] | 체류량·액막 두께 또는 추적자 시험에서 추정 |
| W | 신선 용수 누적량 [L/wafer] | 공정 내 적분; 장비 대기·프리플러시 등은 별도 원장 |
| u(t) | 유동 및 표면 조건 벡터 | 유량, 회전수[rpm], 온도[K], 전단응력[Pa] 또는 유동 대리지표, 수질·표면·입자 물성, 장비 모드 |
| y_i(t) | 측정된 입자 개수 [개] | 진짜 S와 분리, 측정기 버전·반복 측정·교정·검출한계 기록 |

신선 용수량, 웨이퍼에 공급된 총 유량 적분, 배출량을 각각 기록한다. 재순환이 있으면 동일한 물이 여러 번 공급될 수 있기 때문이다. 단일 웨이퍼 전용 신선수 입구가 있는 경우의 정의:

$$W=\int_0^T Q_{\mathrm{fresh}}(t)\,dt \quad [\mathrm{L/wafer}].$$

여러 웨이퍼의 장비가 공유하는 용수는 배분 규칙과 분모를 고정하고, 직접 측정된 개별 사용량인 것처럼 표시하지 않는다. 액상 입자 수지는 다음의 유입·유출 누적 개수로 평가한다.

$$I_i=\int_0^T Q_{\rm in}(t)C_{{\rm in},i}(t)dt,\quad O_i=\int_0^T Q_{\rm out}(t)C_{{\rm out},i}(t)dt.$$

두 값 모두 [개]이며, 배출 농도가 낮다는 사실만으로 표면 청정 상태를 증명하지 않는다. 농도와 표면 수를 결합하는 것은 제안이다(https://www.iso.org/standard/75048.html ; https://www.fda.gov/drugs/guidances-drugs/questions-and-answers-current-good-manufacturing-practice-requirements-equipment).

## 3. (b) 축약 모델과 이산시간 갱신

### 3.1 상수도: 같은 유량이라도 다른 결과를 낳는 상태 기억

Sunny, Husband, Boxall (2023)의 VCDM은 오염층을 전단 강도 구간으로 나누어, 각 구간의 상대량을 유압에 따라 동시에 축적·이동시키는 방식이다. 운영 사례와 모델 설명: https://pubs.rsc.org/en/content/articlehtml/2023/ew/d2ew00855f . 공개 구현의 입출력은 유량 시계열 및 선택적인 탁도, 관경·조도·모델 파라미터이다: https://vcdm.sheffield.ac.uk/ . 다만 관벽 응집층과 침전층의 구분 및 축적 방식은 지속적으로 연구 중이고, 동일 메커니즘이 웨이퍼에 존재한다는 근거는 아니다(https://doi.org/10.1039/D5EW00873E).

VCDM의 핵심을 우리 모델에 옮긴 개념식(논문 식의 문자 그대로의 재현이 아니라 축약 설계):

$$\dot\phi_j=-\beta_e[\tau_a-\tau_j]_+\phi_j + r_j(\tau_a,\phi_j),\quad 0\le\phi_j\le1.$$

여기서 [x]_+=max(x,0), $\phi_j$는 강도 구간 j의 상대 점유량(무차원), $\tau_a,\tau_j$는 적용 전단 및 해당 강도[Pa], $\beta_e$는 [Pa⁻¹s⁻¹], $r_j$는 [s⁻¹]의 축적 항이다. 실제 VCDM의 상세 이산화·축적 규칙은 원문과 코드에 따른다. 우리의 전이는 '강한 부착 입자와 약한 부착 입자를 같은 속도로 떼어내지 않는다'는 상태 구조이며 상수도 식을 그대로 채택한다는 뜻이 아니다.

### 3.2 권고 기본형: 표면–액상–배출 원장

Krishna와 Seetha(2022)는 다공질 매질에서 가역 부착·탈착을 다루며, 그 계수의 의존성을 조사했다(https://doi.org/10.3389/frwa.2022.827923). 이를 평면 웨이퍼와 접촉하는 잘 혼합된 액체 제어체적으로 축약한다. 아래는 수지에 기반한 독자적인 설계 제안이다. 하나의 입경 i에 대한 식에서 i는 생략한다.

$$
\begin{aligned}
B&=V_w C,\qquad D=k_d S,\qquad R=k_a B,\\
\dot S&=-D+R,\\
\dot B&=D-R+Q_{\rm in}C_{\rm in}-Q_{\rm out}B/V_w,\\
\dot O&=Q_{\rm out}B/V_w,\qquad
\dot I=Q_{\rm in}C_{\rm in}.
\end{aligned}
$$

| 기호 | 정의 | 단위 |
|---|---|---|
| S | 표면 부착 입자량의 기대값 | 개 |
| B | 해당 액체 제어체적에 떠 있는 입자량의 기대값 | 개 |
| O, I | 누적 배출, 누적 유입 입자량 | 개 |
| C, C_in | 접촉액, 유입액의 입경별 농도 | 개/L |
| V_w | 물 체류량, 양수인 습윤 모드에 정의 | L |
| Q_in, Q_out | 유입, 유출 유량 | L/s |
| k_d, k_a | 탈착 및 액상에서 표면으로 이동하는 1차 속도계수 | s⁻¹ |
| D, R | 탈착 및 재부착 속도 | 개/s |

재부착 계수를 표면 물질전달 속도 $v_a$ [m/s]로 측정할 경우, $k_a = 1000 A v_a/V_w$이며 A[m²], V_w[L]로 썼다. $R=1000Av_a C$ [개/s]가 되어 차원이 맞는다. 표면 포화가 관측된다면 $R=k_aB(1-S/S_{\max})_+$를 후보로 추가하지만 기본형에서는 희박한 오염과 선형 교환을 가정한다. 표면 자체의 생성/분해, 응집에 의한 입경 구간 이동, 챔버 벽 포획을 무시한다. 해당 현상이 중요하면 명시적 이동·생성·소멸 항을 추가하고 '입자 개수 보존'의 적용 범위를 다시 정한다. 총 질량과 입자 개수는 다른 양이다.

수지의 수학적 결과:

$$S(t)+B(t)+O(t)-I(t)=S(0)+B(0)+O(0)-I(0).$$

O와 I를 0에서 시작하면 우변은 초기 표면+액상 입자량이다. S만 감소한다고 해서 장비 밖으로 완전히 제거된 것이 아니다. B에 남은 입자는 재부착될 수 있다. 장비 오염의 추가 경로가 확인되면 장비 표면 구획 W_wall을 별도로 둔다. 근거가 되는 이웃 연구: https://doi.org/10.3389/frwa.2022.827923 ; https://doi.org/10.1039/D2EW00855F . 이 식 자체의 웨이퍼 교정 및 검증: **not found**.

### 3.3 변화하는 유량, 시간 간격, 정확한 선형 상태 전이

각 시뮬레이션 구간에서 유량·체류량·계수를 상수로 취급한다. V_w가 변하면 물 수지 $\dot V_w=Q_{\rm in}-Q_{\rm out}$도 풀고, 건조 또는 급격한 수막 붕괴 구간에서는 별도 이벤트로 전환한다. 상수 구간의 상태와 행렬:

$$x=(S,B,O,I)^\mathsf{T},\quad q=Q_{\rm out}/V_w,\quad f=Q_{\rm in} C_{\rm in},$$

$$
M=\begin{pmatrix}
-k_d&k_a&0&0\\
k_d&-k_a-q&0&0\\
0&q&0&0\\
0&0&0&0
\end{pmatrix},\qquad b=(0,f,0,f)^\mathsf{T}.
$$

$$
x_{n+1}=\exp(M_n\Delta t)x_n+
\int_0^{\Delta t}\exp(M_n s)b_n\,ds.
$$

$\Delta t$ [s]. 수치적으로 1을 덧붙인 확장 상태와 블록행렬을 지수화하면 M이 특이해도 역행렬이 필요 없다. 행렬의 비대각 원소가 비음수이고 외부 유입 b가 비음수이면 정확한 연속 전이는 비음수 상태를 유지한다. O 및 I가 없는 닫힌 계에서는 S+B가 보존된다. 이는 제안식으로부터 유도한 수학적 성질이다. 보존 제약을 모델 구조에 넣는 이웃 분야 원리의 근거: Hansen 외(2023) https://proceedings.mlr.press/v202/hansen23b.html .

예를 들어 장비 시뮬레이터의 상위 이벤트 시간이 긴 경우, 린스 내부를 레시피의 스위치·밸브 변동·회전 변경 구간에서 쪼갠다. 상위 틱을 그대로 물리 적분 시간으로 쓰도록 가정하지 않는다. 단순 Euler 갱신을 쓰려면 최소한 이 선형 구획에서 $\Delta t k_d\le 1$, $\Delta t(k_a+q)\le1$이 비음수성의 충분 조건이다(정확도 조건은 별도). 상수 구간 행렬지수 또는 제약된 수치 적분을 권고한다.

구현 검증용 인공 사례(실험 데이터가 아님): $S(0)=100$, $B(0)=0$, $k_d=0.1$ s⁻¹, $k_a=q=f=0$, 10 s이면 $S=100e^{-1}\approx36.7879$, $B\approx63.2121$, $O=I=0$. 이 수치는 독립적인 실험 계수가 아니라 방정식의 단위 시험용으로 정의한 입력이다.

### 3.4 두 가지 최소 확장 후보

1. 강도 구간: $S=\sum_j S_j$, $\dot S_j=-k_{d,j}S_j+w_j k_aB$, $w_j\ge0$, $\sum_jw_j=1$. 유량과 전단에 따른 탈착을 $k_{d,j}=k_{0,j}+b_j[\max(\tau-\tau_{c,j},0)/\tau_{\rm ref}]^{p_j}$로 후보화한다. $k_0,b_j$ [s⁻¹], $\tau,\tau_c,\tau_{\rm ref}$ [Pa], p와 w는 무차원. 표면에 미치는 실제 전단과 회전수·유량 간 매핑을 별도로 측정/계산해야 한다. 제안된 임계식의 웨이퍼 보편성 및 수치 계수는 not found. 근거 아이디어: https://doi.org/10.1039/D2EW00855F ; https://doi.org/10.1016/j.cej.2023.145436 .
2. 공간 구역: 중심과 가장자리 잔류 차이가 반복 측정 불확도보다 클 때만 z 구역을 추가하고 $S_{iz},B_{iz},Q_{zz'}$의 연결을 수지로 정의한다. Metzger와 Mehring (2024)의 기체 제트 실험은 국소 전단과 공간별 제거를 비교하고, CFD-DEM이 실제의 완만한 공간 전이를 충분히 재현하지 못한 부분을 보고한다. 따라서 동일 전단에서 모든 입자가 동시에 탈착한다는 결정적 문턱보다는 강도 분포를 검토할 가치가 있다. 이는 기체 제트 관찰로부터의 가설 전이이다. https://doi.org/10.1016/j.jaerosci.2024.106364

### 3.5 물 부피 하나만으로 공정을 계산할 수 있는 조건

$C_{\rm in}$, 재부착 및 축적이 무시 가능하고 $k_d(t)/Q(t)=\kappa$가 해당 레시피에서 상수이면 $\dot S=-k_d S$를 적분하여 $S(T)=S(0)e^{-\kappa W}$를 얻는다. $\kappa$는 L⁻¹. 그러나 Q=0 상태가 있거나, 물막이 달라지거나, $k_d/Q$가 유량별로 다르면 W만으로 입력 이력을 대체할 수 없다. 이 조건은 제안 기본형의 수학적 특수 경우다. 부피만 동일한 레시피의 시간 이력이 실제로 다른 성능을 보일 가능성을 뒷받침하는 사례는 상수도 VCDM과 액적 충돌 연구이다(https://doi.org/10.1039/D2EW00855F ; https://doi.org/10.1080/02786826.2025.2449666). 

또한 기존 일반 조사에서 제시한 $dN/dV=-k_d N+k_r C_{\rm fluid}$를 사용할 경우, N [개], V [L], C [개/L]이므로 $k_d$ [L⁻¹], $k_r$는 무차원이어야 차원이 일치한다. 두 계수를 모두 L⁻¹로 정의하면 둘째 항이 맞지 않는다. 이번 권고는 시간 기준 계수와 액상 상태를 사용해 모호성을 해소한다.

## 4. (c) 계수 범위: 이웃 분야의 수치를 어떤 증거로 취급해야 하는가

### 4.1 문헌 수치와 그 유효 조건

| 문헌·위치 | 공개 수치 및 조건 | 증거의 성격 및 전이 제한 |
|---|---|---|
| Sunny, Husband, Boxall (2023), *Environ. Sci.: Water Res. Technol.* 9:756–771, §5 VCDM parameters 및 Table 1 | $\beta_e=3\times10^{-5}$–$7\times10^{-5}$ Pa⁻¹s⁻¹; 방출 스케일 $\alpha=1.5$–3.15 NTU·m/s(논문 단위); 축적 기간 1.65–1.85년. 세 송수관 직경 305, 407, 305 mm. https://pubs.rsc.org/en/content/articlehtml/2023/ew/d2ew00855f | 현장 시계열의 보정 계수, 독립 접촉력 측정치가 아니다. 탁도 단위와 연 단위 축적은 웨이퍼에 이식 불가. |
| Krishna, Seetha (2022), *Frontiers in Water*, Tables 6–9, Supplementary Table 6 | CML 콜로이드의 문헌 컬럼 조건은 반지름 0.5–2.85 μm, 기공수 속도 0.139–0.87 cm/min, pH 2–10, 이온강도 1–60 mM를 포함한다. 여러 개별 실험의 범위이지 직교 실험으로 전체 조합을 시험한 것이 아니다. https://www.frontiersin.org/journals/water/articles/10.3389/frwa.2022.827923/full | 부착·탈착 회귀값의 원자료 위치는 보충표 6. 이는 컬럼 돌파곡선 적합값이다. 웨이퍼 독립 속도계수 범위 not found. |
| Lokk, Boxall, Husband (2026), *Environ. Sci.: Water Res. Technol.* 12:1021–1036 | 8개 독립 주간 관로 실험, 18개 유압 이력, 유속 제어 정밀도 0.002 m/s. 침전 지배 구간 경계 Re≈15,100 (0.25 m/s, 0.21 Pa); 침전 후 제거에 유효한 전단 0.77 Pa (0.5 m/s, Re≈30,300). 해당 실험에서 응집층 완전 제거의 유효 상한은 찾지 못했다. https://eprints.whiterose.ac.uk/id/eprint/237681/ ; https://doi.org/10.1039/D5EW00873E | 직접 유압 제어 실험의 조건부 문턱이다. 웨이퍼에 대한 임계 전단 및 $k_d$가 아니다. |
| Lee, Kim, Lee (2025), *Aerosol Science and Technology* 59:765–778, §2.2, Figs. 4, 5, 8–10 | 1 cm × 1 cm Si 쿠폰의 Ti 입자. UPW 노즐 유량 10–80 cm³/min을 조사하고 후속 시험 10 cm³/min, 질소 50 L/min 사용. 물방울 평균 직경 23.4 μm, 표준편차 8.4 μm. Fig. 9의 충돌 속도 14, 33, 50 m/s, 시간 1–3 s. https://npt.pusan.ac.kr/sites/npt/download/%5B70%5D%20AST2025-S%20LEE.pdf ; https://doi.org/10.1080/02786826.2025.2449666 | 유량/액적 속도/입경이 알려진 분무 사례. 기체 혼합 노즐의 공급 유량은 쿠폰 실접촉량이 아니다. 연속 DIW 회전 린스 계수로 사용 불가. |
| Lee, Kim, Lee (2025), Fig. 9, 10 및 결론 | 50 m/s에서 15 nm 입자의 연속 3 s 제거율 61%, 1 s 분무+20 s 건조를 3회 반복했을 때 94%. https://doi.org/10.1080/02786826.2025.2449666 | 특정 시험의 관측 결과. 수막·건조 모드가 변한다는 강한 사례이나 모든 린스에 적용하는 보편 법칙은 아니다. |

VCDM 관련 논문에서 $k_d$에 대응하는 수치가 있다고 해서 그 수치를 웨이퍼에 넣는 일은 금지한다. 예를 들어 2026년 관로 실험의 임계값은 거대 관로 침전물의 결과이며 웨이퍼 표면의 nm 입자 결합 및 경계층과 다르다. 이것은 원문에 명시된 실험 영역과 이번 모델의 적용 영역을 비교한 판단이다.

### 4.2 독립 계수 측정과 식별가능성: 약동학에서 얻는 실험 설계

Gevertz와 Kareva (2024)는 약동학/약력학 모델에서 profile likelihood를 이용해 정보가 있는 관측 시간 및 최소 측정 조합을 선택하는 절차를 제시한다. https://www.nature.com/articles/s41540-023-00325-1 . 웨이퍼에 전이할 것은 실험비용의 효율적인 사용과 식별성 검사이지 그 생물학적 상수는 아니다.

상수 계수 및 액상 농도가 외부에서 고정된 단순 예에서 $\dot S=-k_dS+r$ ($r$ [개/s])라면,

$$S(T)=S_0e^{-k_dT}+\frac{r}{k_d}(1-e^{-k_dT}).$$

단일 최종 표면량은 미지의 $k_d,r$를 구별하기에 부족하다. 같은 끝점으로 가는 서로 다른 조합을 만들 수 있다. 설령 여러 끝점을 수집해 수학적으로 식별할 수 있어도 독립 물리 계측으로 측정했다는 뜻은 아니다. 아래는 제안 분리 실험이다.

| 실험 | 독립 입력·관측 | 추정하거나 확인할 값 |
|---|---|---|
| E0 빈 물/장비 시험 | 입자 없는 것으로 검증된 웨이퍼 또는 별도 공정 블랭크, 유입·배출 농도 이력, 미세 입자 장비의 blank | 장비 자체 기여, 허위 계수, 농도 바닥; 웨이퍼를 넣지 않은 경우 별도 장비 블랭크 |
| E1 탈착 | 부착량이 알려진 challenge wafer, 청정 유입수, 여러 단시간 표면 관측 또는 시간 분할 유출 채취 | $k_d(u)$; 재부착이 무시할 수 있는지를 물 수지와 별도 실험으로 확인해야 순수 탈착으로 해석 가능 |
| E2 부착 | 깨끗한 동일 표면, 알려진 농도·입경의 표준입자 공급, 초기 시간·유입 및 배출 농도 측정 | $k_a(u)$ 또는 $v_a$; 초기 S≈0인 조건의 기울기 이용 |
| E3 수리 | 입자 흡착과 별도로 검증된 보존성 추적자, 유량 스텝, 유출 응답 | V_w와 유출 지연/혼합 가정. 유량계 실측 및 체류량 추정 |
| E4 부착 강도 | 강도·재질·표면 상태가 일정한 입자에서 유동 램프 또는 전단 스텝, 가능하면 AFM 등 접촉력 계측 | $\tau_{c,j}$ 분포 또는 $k_d$의 조건 의존성; 힘 [N]을 유체 전단 [Pa]으로 바꾸는 기하·토크 모델 별도 필요 |
| E5 반복·재현성 | 무린스 전후 스캔, 스캐너 교정 입자, 독립 웨이퍼·날짜·로트 | 계측 분산, 웨이퍼 간 분산, 입경 오분류, 위치 정합 오차 |

E1에서 액상 체류가 짧고 재부착과 유입이 무시 가능할 때만 $\hat k_d=-\ln(S(t)/S_0)/t$ [s⁻¹]가 탈착계수 추정량이다. E2에서 S≈0이고 B를 독립 측정했으면 $k_a\approx \dot S(0)/B(0)$ [s⁻¹]; 또는 $\hat v_a\approx \dot S(0)/(1000AC(0))$ [m/s]. 이 식은 제안 모델에서 유도한다. 각각에 대한 입력 오차·시간 해상도·가정 위반 여부를 기록한다. 독립 실험 없이 PRE를 위 식에 넣은 값은 순 제거 유효계수로만 저장한다.

통계적 실험 선택: 계수 벡터 $\theta$, 관측 $y_m$, 예측 $\mu_m(\theta)$에 대해 감도 행렬 $J_{mj}=\partial\mu_m/\partial\theta_j$, 관측 공분산 $\Sigma$를 사용하여 Fisher 정보 근사 $F=J^\mathsf{T}\Sigma^{-1}J$를 계산한다. 관측 수 m의 단위는 원래 관측별 단위를 따르므로 파라미터 단위를 정규화한 상태로 조건수·최소 고유값 등을 평가한다. 실험 후보 중 log det F를 최대화하는 D-optimal 설계 또는 예측 분산을 직접 줄이는 설계를 선택한다. 작은 고유값이 있으면 다른 관측량 또는 다른 유동 입력을 추가한다. 이는 권고 설계이고 어떤 한 최적 설계가 웨이퍼에 이미 입증된 것은 아니다. Profile likelihood는 다른 파라미터를 다시 최적화하며 한 계수의 값별 우도 곡선을 얻는다. 열린 신뢰구간이나 강한 상관이 있으면 별도 계수로 인증하지 않는다. 참고: https://www.nature.com/articles/s41540-023-00325-1 ; N. N. Lam, P. D. Docherty, R. Murray (2022), *Mathematics and Computers in Simulation* 199:202–216, https://doi.org/10.1016/j.matcom.2022.03.020 .

### 4.3 운전 영역과 실패 판정

기본형의 영역은 실측된 (입경, 재질, 표면, pH/이온강도, 온도, 회전, 유량, 체류량, 습윤 모드, 오염량, 계측 범위)의 조합으로 정의한다. 범위의 최솟값과 최댓값을 모아 만든 직육면체가 전부 검증된 영역이라는 뜻은 아니다. 각 레시피 조건과 계수 세트의 출처를 함께 보관한다.

| 실패 징후 | 모델 대응(제안) | 근거 |
|---|---|---|
| 물막 형성 후 효율 포화 또는 건조 후 제거 응답 급변 | 분무/연속 액막/건조 모드의 상태 분리; 동일 $k_d$ 강제 금지 | https://doi.org/10.1080/02786826.2025.2449666 |
| 유출 농도와 표면 감소량의 수지 불일치 | 계측 교정, 물 체류량, 장비 벽, 응집·분해 여부 확인 | https://www.iso.org/standard/75048.html ; https://doi.org/10.3389/frwa.2022.827923 |
| 위치별 잔류가 반복 오차 이상으로 다름 | 구역 모형, 국소 전단 또는 접촉 이력 모델 필요 | https://doi.org/10.1016/j.jaerosci.2024.106364 |
| 입자 재질·표면화학·유동 범위 변화 | 기존 계수 사용 중단, 재식별 또는 영역 외 표시 | https://doi.org/10.3389/frwa.2022.827923 ; https://doi.org/10.1038/s41598-026-54120-z |
| 제거와 패턴 파손이 함께 발생 | 제거와 손상을 각각 다른 결과 및 제약으로 취급 | https://doi.org/10.1088/1361-6641/ab675d (2020년 기초 비교) |

보편 임계 전단, 보편 $k_a,k_d$, 실제 장비의 전 영역 실패 수치 경계: **not found**. 계수는 없지만 구조가 합리적인 모델과 계수가 독립 실험에서 측정된 모델을 같은 '검증 완료' 상태로 놓지 않는다.

## 5. (d) 공개 전후 데이터: 원자료의 종류와 접근 위치

다른 공정·산업의 공개자료라도 관측 구조의 검증용으로 유용하다. 단, 이미 결과를 본 문헌은 진정한 블라인드 검증 자료라고 표시하면 안 된다.

| 자료 | 공개 원자료 위치·내용 | 불확도와 사용 등급 |
|---|---|---|
| F. Fournel, L. Bally, D. Dussault, V. Dragoi (2010), *ECS Transactions* 33(4):495–500, “Innovative Megasonic Cleaning Technology Evaluated Through Direct Wafer Bonding”. https://doi.org/10.1149/1.3483540 ; https://prosysmeg.com/wp-content/uploads/2021/10/Innovative-Megasonic-Cleaning-Technology-Evaluated-Through-Direct-Wafer-Bonding.pdf | 공개 PDF 3쪽 Fig. 2는 같은 웨이퍼 ID의 전후 맵, Table 2는 9개 웨이퍼의 초기·오염 후·세정 후 개수. Fig. 3은 입경별 분포, Fig. 4는 의도적 질화물 오염 전/후/세정 후 맵. 본 조사에서 PDF 3쪽 스크린샷 확인. | SP2 분석으로 보고, 세정 조건은 메가소닉 포함. 스캐너 계수 표준불확도 및 원시 좌표 CSV: not found. 입자 맵 정합, 계수 산술, 측정 기준 차이 검증용. PDF 업로드 경로의 2021은 연구 발표 연도가 아니다. |
| D. H. Wang 외 (2013), *Solid State Phenomena* 195:185–190, “Removal of Fine Particle using SAPS Technology and Functional Water”. https://doi.org/10.4028/www.scientific.net/SSP.195.185 ; https://www.acmr.com/wp-content/uploads/Remove-fine-particles.pdf | Fig. 4 inspection maps, 세정 전후 개수 및 PRE. 비교 대상은 일반 분무와 SAPS/기능수. | 원시 좌표·측정 반복성·동적 유량 이력 not found. PDF 텍스트의 그림 설명 확인, 페이지 스크린샷은 접근 실패. 기초 맵 후보이며 직접 DIW 린스 홀드아웃 아님. |
| S. Lee, J. Kim, D. Lee (2025), *Aerosol Science and Technology*, 59(6):765–778. https://npt.pusan.ac.kr/sites/npt/download/%5B70%5D%20AST2025-S%20LEE.pdf | §2.2: FE-SEM ZEISS Supra25, 1 cm² 쿠폰, 전후 각 15개 무작위 사이트, ImageJ 분석. Supplement Fig. S1은 초기 입자 이미지/분포, Fig. 8은 전후 크기 분포, Fig. 9는 입경별 PRE와 모델 비교, Fig. 10은 분무/건조 반복. | 무작위 사이트 비교이지 전체 웨이퍼의 동일 좌표 쌍이 아니다. 물방울 속도의 산포는 Fig. 4에 있지만 스캐너의 입경별 계수 불확도와 사이트 원시표/좌표 CSV는 not found. PDF 텍스트 확인, 해당 페이지 스크린샷 요청은 실패. |
| SCREEN Semiconductor Solutions (2025-12-16), IR Day 자료 47쪽. https://hdjp-corporateweb-files.screen.co.jp/6917/6835/8151/20251216_Mtg_E.pdf | Edge clean after wafer trimming 슬라이드에 브러시 세정 전후 웨이퍼 맵 및 제거율 막대 그래프. 페이지 스크린샷 확인. | 제조사 발표 자료이고 정식 독립 검증이 아님. 입경·원시 카운트·정확한 유량·스캔 불확도·동일 웨이퍼 ID의 공개 표는 not found. 가장자리 구역화의 동기 부여로만 사용. |
| Lokk 외 (2026), 상수도 관로, https://eprints.whiterose.ac.uk/id/eprint/237681/ | 기관 저장소가 연계한 데이터셋 DOI: https://doi.org/10.15131/shef.data.31157800 . 유량·관벽 물질 이동 시험의 관련 데이터셋이다. | 웨이퍼 데이터 아님. DOI 연결은 확인했으나 저장소 직접 열람이 실패해 실제 파일명, 열 정의, 원시 행은 not found. 다운로드 성공이나 재현 완료를 주장하지 않는다. |
| Alves 외 (2026), 막 여과, *Scientific Reports* 16:24415. https://www.nature.com/articles/s41598-026-54120-z | 논문 Data availability에 공개 코드·정리 데이터 저장소 명시: https://github.com/CarineLourencoAlves/Physics-informed-machine-learning-for-cross-study-prediction-of-oil-water-membrane-fouling . | 액상 막 오염의 유속 곡선 자료이며 웨이퍼 입자 맵이 아니다. 저장소 실제 파일별 검증은 하지 않았다. |

**직접적인 결손:** 전후 동일 웨이퍼 ID, 원시 (x,y,d) 좌표, 린스만의 Q(t), 배출 C_out(t), 독립 측정 계수, 입경별 교정 불확도까지 함께 갖춘 공개 실험 세트는 이번 조사에서 **not found**. 따라서 자료 접근의 단계(공개 이미지/표, 기계 판독 원시 파일, 메타데이터, 블라인드 상태)를 별도로 표시한다.

### 5.1 제거율 분모를 검증하는 공개 사례

Fournel 외(2010) Table 2의 wafer #1은 초기 274개, 의도적 오염 후 5709개, 세정 후 237개다. 논문의 배경 보정 PRE 100.68%는 수학적 오류라기보다 초기 기저량까지 함께 감소했을 때 사용하는 분모/분자의 효과다. 아래는 공개 표의 세 수치로 재계산한 정의 비교다. 출처: https://prosysmeg.com/wp-content/uploads/2021/10/Innovative-Megasonic-Cleaning-Technology-Evaluated-Through-Direct-Wafer-Bonding.pdf (PDF 3쪽 Table 2).

$$
\mathrm{PRE}_{net}=100\frac{5709-237}{5709}\approx95.85\%,\qquad
\mathrm{PRE}_{added}=100\frac{5709-237}{5709-274}\approx100.68\%.
$$

이는 진짜 초기 입자 하나하나의 제거 확률이 100%를 넘었다는 뜻이 아니다. 추천 관측은 다음과 같이 서로 다르게 보관한다.

- 순 제거율 $100(N_0-N_T)/N_0$ [%]; 분모는 세정 직전의 관측 개수이며 N_0>0일 때만 정의한다. 새 부착 때문에 음수가 될 수 있다.
- 원래 입자 소실률 $100D_{\rm match}/N_0$ [%]; 좌표 정합으로 기존 점 중 사라진 개수의 비율. 일시 탈착 후 다른 위치에 재부착된 같은 입자를 완전 제거로 확정하지 않는다.
- 신규 점 수 $A_{\rm match}$ [개/wafer]; 최종 점 중 매칭되지 않는 점. 장비 미검출·오분류 및 위치 이동을 고려해 진짜 재부착률과 구별한다.
- 정합된 공통 영역에서 $N_T=N_0-D_{\rm match}+A_{\rm match}$가 성립하도록 중복 및 매칭 정책을 고정한다. 이는 점 집합의 산술이며 실제 물리 사건을 완전히 복원했다는 뜻은 아니다.

### 5.2 계측 불확도와 관측 방정식

표면 모델의 상태 S와 스캐너 출력 Y를 분리한다. 간단한 제안 관측 모형은

$$Y_i=\sum_j Z_{ji}+F_i,\qquad \mathbb E[Y_i\mid S]=\sum_j p_{ji} S_j+\lambda_i.$$

$p_{ji}$는 진짜 j 입경 입자가 i로 검출·분류될 확률(무차원, $\sum_i p_{ji}\le1$), $\lambda_i$는 해당 영역의 허위 계수 기대값[개]이다. 희박한 입자에서 독립 검출을 가정할 때 검출·누락을 다항 분포, 배경 허위 계수를 Poisson으로 후보화할 수 있다. 실제 상관 및 과산포가 있는지는 반복 스캔으로 확인한다. ISO 21501-2가 액상 계측에 요구하는 교정 특성을 표면 계측 계약에 유추한 모델이며 표면 스캐너에 해당 표준이 직접 적용되는 것은 아니다(https://www.iso.org/standard/75048.html).

NIST TN 1297의 합성 표준불확도 원칙(공분산 포함): https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty . 표면 전후 차이의 불확도는

$$u^2(N_T-N_0)=u^2(N_T)+u^2(N_0)-2\operatorname{Cov}(N_T,N_0)$$

이고, PRE의 1차 전파는

$$u^2(\mathrm{PRE})\approx 10^4\left[\frac{u^2(N_T)}{N_0^2}+\frac{N_T^2u^2(N_0)}{N_0^4}-\frac{2N_T\operatorname{Cov}(N_T,N_0)}{N_0^3}\right].$$

$u(N)$ [개], Cov [개²], $u(\mathrm{PRE})$ [%p]. 작은 N_0 또는 0 부근에서는 비율의 선형 근사를 그대로 쓰지 않고 카운트 분포 또는 반복 데이터로 구간을 평가한다. 저계수에서 임의의 상대오차를 분모에 사용하는 문제도 피한다. 장비 모델별 실제 오차가 ±몇 개 또는 ±5%라는 근거는 **not found**. 계측기와 시험법을 정하지 않은 상태에서 그 수치를 사실로 채택하지 않는다.

## 6. (e) 진정한 홀드아웃 검증을 위한 사전 판정 계약

### 6.1 보정과 검증을 구별하는 최근 연구

FDA 2023년 지침은 계산 모델의 사용 목적과 위험에 비례한 신뢰성 증거를 요구하는 틀을 제안한다. ASME V&V 40은 신뢰성 평가의 틀이지만 모든 모델의 허용 오차를 한 숫자로 제공하는 표준은 아니다. FDA의 2024년 threshold-based 도구는 사용 결정의 안전/성능 기준이 있는 경우 비교 오차 허용 기준을 구성하는 접근이다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.asme.org/codes-standards/find-codes-standards/assessing-credibility-of-computational-modeling-through-verification-and-validation-application-to-medical-devices ; https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/threshold-based-approach-determining-acceptance-criterion-computational-model-validation .

Alves 외(2026)의 막 여과 연구는 112개 실험 곡선을 분석했다. 개별 축약 표현의 평균 R²≈0.95와 그룹 교차검증의 정규화 유속 MAE 0.08–0.14를 구별했으며, 논문 단위 홀드아웃에서 성능이 낮아졌다. https://doi.org/10.1038/s41598-026-54120-z . 이 수치를 우리 웨이퍼의 허용 오차로 가져오지 않는다. 전이할 것은 논문·장비·로트 단위의 누수 없는 분할과 실험 메타데이터 표준화다.

### 6.2 사전 등록할 실제 신규 검증 사례 H-RINSE-01 (설계 예)

아래 조건은 실제 장비에서 안전·적합성을 확인한 뒤 확정할 **시험 제안값**이다. 실제 시험 결과가 아니라 값과 분모를 확정하는 계약 예시다. 전체 조건이 실제 장비의 계수 식별 영역에 포함되어야 한다. 기존 일반 조사의 PRE를 답으로 대입하지 않는다.

| 항목 | 사전 등록안 |
|---|---|
| 시험대상 | 300 mm 평탄 산화막 Si 웨이퍼, 명목 500 nm PSL challenge; 실제 크기 분포와 스캔 조건 기록. 동일 로트 내 새로운 웨이퍼. 이 선택은 예시이며 해당 크기/직경의 장비 호환성을 주장하지 않는다. |
| 학습 | E0–E5 독립 시험, 0.2 및 0.4 L/min 일정 유량 시험, 공정 지속시간별 유출 농도와 표면 관측, 별도의 반복 스캔. 홀드아웃의 전후 결과는 사용 금지. |
| 홀드아웃 레시피 A | 0–30 s: 0.2 L/min; 30–60 s: 0.4 L/min. 신선수 총량 0.3 L/wafer (제안 유량 적분). |
| 홀드아웃 레시피 B | 0–30 s: 0.4 L/min; 30–60 s: 0.2 L/min. 신선수 총량 0.3 L/wafer. 두 레시피 순서는 무작위 배정한 독립 웨이퍼에서 비교. |
| 고정/기록 조건 | 예시 회전수 60 rpm, 목표 25°C. 실제 시간별 회전·온도·유량, 실제 $C_{\rm in}$와 초기 $S_{iz}(0)$, 측정 조건을 기록. 시작 액상량과 농도는 실측 또는 추적자 측정으로 확정. 설정값을 실제 입력과 혼동하지 않음. |
| 공통 종료 | 같은 배수/건조 절차 후 정합된 최종 검사. 건조 중 변화는 별도 측정하거나 포함 모델 명시. 같은 물량을 비교하려면 추가 배수/세정 용수 또한 양팔에서 동일하게 계측. |
| 주요 예측량 | $\hat N_{T,i}$ [개/wafer] 또는 관측 모형 적용 $\hat Y_{T,i}$; 기준 초과 여부. 부차: 입경·구역별 값, $\hat C_{\rm out}(t)$ [개/L], $\hat O_i$ [개], W [L/wafer], PRE [%]. |
| 동결 | 모델 버전/해시, 계수 출처와 공분산, 수치 시간 간격, 전후 정합 정책, 실험 수와 제외 규칙, 주요 입경 및 판정 기준, 입력으로 사용할 측정과 숨길 결과를 공개 또는 내부 원장에 미리 기록. |
| 현재 실행 상태 | 실험을 수행하지 않았다. 실제 입력 이력·독립 계수·블라인드 결과: not found. |

이 비교는 물 사용량이 같아도 순서가 다르면 상태 전이가 달라지는지 테스트한다. 수학적으로 두 구간의 전이행렬이 교환되지 않으면 일반적으로 $\exp(M_Ht)\exp(M_Lt)x_0$와 $\exp(M_Lt)\exp(M_Ht)x_0$가 같지 않다. 실제 차이가 큰지 여부는 계측할 문제다. 만약 1구획 탈착만 있고 계수가 오직 해당 구간의 Q 함수라면 순서 교환 효과가 없어질 수 있다. 따라서 A/B 차이의 존재를 강제하는 것이 아니라 **모델이 예측하는 차이의 크기와 방향**을 시험한다. 근거 아이디어: https://doi.org/10.1039/D2EW00855F ; https://www.nature.com/articles/s41540-023-00325-1 .

### 6.3 판정 지표(제안, 단위·분모 명시)

홀드아웃 웨이퍼 r=1,...,m, 사전 지정 입경 i에서 $e_{ri}=\hat Y_{ri}-Y_{ri}$ [개/wafer].

$$\mathrm{MAE}_i=\frac{1}{m}\sum_r |e_{ri}|,\qquad
\mathrm{RMSE}_i=\sqrt{\frac{1}{m}\sum_r e_{ri}^2},\qquad
\mathrm{Bias}_i=\frac{1}{m}\sum_r e_{ri}.$$

단위는 모두 [개/wafer]. 분모 m은 독립 홀드아웃 웨이퍼 수이며 시계열 점 수와 혼동하지 않는다. 시간별 배출 농도의 비교는 실제 시간 정렬을 적용하고, $\mathrm{MAE}_{C,i}=(1/T)\int_0^T|\hat C_{{out},i}-C_{{out},i}|dt$ [개/L]로 별도 평가한다. PRE 예측 오차는 예측 PRE와 측정 PRE의 차이 [%p]이다. 최종 수지가 적분된 유입/유출과 일치하는지(관측 불확도 내)를 별도로 확인한다.

운전 영역 내에서 최종 카운트가 맞더라도 유출 이력이 틀리면 동적 탈착·재부착 모델의 검증은 통과한 것이 아니다. 용도가 오직 최종 개수 추정인지, 재부착 억제 레시피 선택인지에 따라 필수 검증 항목을 다르게 고정한다. 방법 근거: FDA 2023–2024 지침 URL 위, 그리고 https://doi.org/10.1038/s41598-026-54120-z .

### 6.4 결과를 열기 전에 허용 오차를 정하는 순서

(1) 실제 의사결정에 사용되는 입경별 잔류 한계 $L_i$ [개/wafer], 또는 공정 간 허용 여유를 품질 담당자가 정의한다. ISO 16232도 부품별 공통 한계값을 정해주지 않는다는 점이 타 분야의 근거다(https://www.iso.org/standard/70267.html/). 웨이퍼의 실제 제품별 $L_i$는 not found.

(2) 검증과 독립인 계측 반복 시험으로 $u_{meas}$, 계수·입력 전파로 $u_{pred}$, 수치 적분 오차 $u_{num}$ 등을 평가한다. 독립성이 근거로 뒷받침되면 $u_{cmp}=\sqrt{u_{meas}^2+u_{pred}^2+u_{num}^2}$, 그렇지 않으면 공분산 항을 포함한다. 단위는 [개/wafer]. 모델의 실제 오차를 허용범위를 확대하는 이유로 사후 사용하지 않는다. 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

(3) 허용 비교 오차 $\delta_i$는 제품 한계·공정 선택이 바뀌지 않는 여유·오분류 손실로 결정한다. 독립 계측으로 달성 가능한 불확도보다 작은 $\delta_i$라면 더 정밀한 계측과 더 많은 자료를 요청하거나 '판정 불가'로 둔다. FDA threshold-based approach의 응용: https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/threshold-based-approach-determining-acceptance-criterion-computational-model-validation .

(4) 예시 판정 규칙(본 연구의 제안): 주요 입경마다 MAE의 사전 선택한 일측 신뢰상한이 $\delta_i$ 이하이고, bias의 신뢰구간이 사전 설정한 등가성 범위 안에 있고, 위험한 허위 합격이 허용 개수를 넘지 않고, 수지/영역 검사에 통과해야 한다. 신뢰수준은 예컨대 95%를 사전에 설정할 수 있으나 이는 이번 제안의 정책값이며 반도체 표준이 요구하는 보편 값이 아니다. 표본 수는 별도 파일럿 분산과 필요한 정밀도·검정력으로 결정한다. 추론 방법은 카운트 분포, 웨이퍼 내 상관, 로트 단위 독립성을 반영하고 웨이퍼 단위 재표본추출 등으로 수행한다. 다중 입경이 모두 합격해야 할 경우 동시성 및 오판정 정책도 고정한다.

예시: 실제 품질 한계가 100개/wafer이고 의사결정자가 20개를 허용 오차 예산으로 정했다는 **가상의 계약**에서 $\delta=20$개로 둘 수 있다. 사전에 측정한 비교 표준불확도가 6개라면 단순 정규근사 확장불확도 12개(k=2)와 오차 예산을 구별해 기록한다. 그 숫자들은 문헌에서 측정된 웨이퍼 오차가 아니며 실제 판정 기준에 사용하지 않는다. '허용치 ±5% PRE'를 일괄 적용하는 대신 이처럼 사용 목적과 측정 정밀도를 별도 명시해야 한다.

### 6.5 이웃 분야 자료로 가능한 공개 검증의 수준

- 소프트웨어 검증: 위 해석해, 무유량/무탈착/무재부착/유입만 존재, 단계 경계의 저장·복원, 비음수성, 유량 단위 변환, 수지 보존, 크기 구간 합산을 테스트한다. 이는 수학적 검증이지 실험 검증이 아니다.
- 공개 외부 구조 시험: VCDM 관련 유량-탁도 시계열로 이력 입력·강도 구간·교정/검증 분할을 시험할 수 있다. 하지만 탁도를 웨이퍼 카운트로 변환하는 계수 없이 같은 모델의 웨이퍼 물리 검증이라고 주장할 수 없다. Lokk 외 관련 데이터 접근은 미완료: https://doi.org/10.15131/shef.data.31157800 .
- 공개 웨이퍼 표 검산: Fournel Table 2의 분모 검산 및 맵 입출력 어댑터의 유용성은 확인 가능하다. 본 보고서 작성 중 이미 결과를 확인했으므로 독립 블라인드 시험은 아니다. https://prosysmeg.com/wp-content/uploads/2021/10/Innovative-Megasonic-Cleaning-Technology-Evaluated-Through-Direct-Wafer-Bonding.pdf .
- Lee 외 Fig. 9–10을 미세액적 모드의 별도 보조 데이터 후보로 등록할 수 있다. 그 논문에 보고된 예측치를 그대로 비교하면 논문 재현이고, 논문의 파라미터를 결과를 보지 않고 동결한 신규 실험만 독립 홀드아웃으로 분류한다. https://doi.org/10.1080/02786826.2025.2449666 .
- 완전한 새 웨이퍼 린스 홀드아웃 실측 실행 및 합격: not found.

## 7. 운영연구·제어·ML 관점: 모델을 사용하는 방식

### 7.1 비용과 품질을 분리한 레시피 선택

상수도 장기 관리에서 비용과 수질 성능을 함께 비교하는 Pareto 접근이 사용되었다(*Water Research* 2023, 242:120301, https://doi.org/10.1016/j.watres.2023.120301). 우리에게 유용한 것은 다음과 같은 최적화 형식이지 그 논문의 비용 수치가 아니다.

$$
\begin{aligned}
&\min_{u_{0:H-1},\,T}\quad \big(W,\ T,\ E,\ \mathrm{Cost}\big)\\
&\text{subject to }\Pr\{S_i(T)\le L_i\ \forall i\}\ge1-\epsilon,\\
&u(t)\in\mathcal U_{\rm verified},\quad \text{damage}(u)\le L_D .
\end{aligned}
$$

W [L/wafer], T [s], E [J/wafer], Cost [통화/wafer], $u$는 제어 입력, $\epsilon$은 허용 실패확률, $L_i$는 입경별 잔류 한계[개/wafer], $L_D$는 사전에 정의한 손상 지표 한계. 여러 목적을 가중합으로 바꿀 경우 단위가 맞는 가격·가중치를 사용한다. $\epsilon,L_i,L_D$의 공장 실제 값과 손상 모델은 not found. 검증된 파라미터 분포와 반복 자료가 없으면 확률 제약을 인증할 수 없으므로 결정론적 시나리오 비교와 미검증 표시만 허용한다.

제어 적용 순서 제안: 실측 계수로 기본 모델 → 레시피 입력 이력 예측 → 제약 만족 후보 검색 → 위험한 영역 외 후보 제외 → 필요하면 MPC/상태 추정. 유출 센서로 액상 상태를 추정하는 것은 가능성을 시험할 수 있지만 표면 S가 유출 신호만으로 항상 관측 가능하다고 가정하지 않는다. 검증 전에 에너지 최적화가 실제 제거 성능을 보장한다고 표시하지 않는다. 출처 아이디어: https://doi.org/10.1016/j.watres.2023.120301 ; https://www.nature.com/articles/s41540-023-00325-1 .

### 7.2 ML은 물리계수의 학습으로 제한

학습 데이터가 충분해질 때만 $k_d(u)=\operatorname{softplus}(g_d(u))$, $k_a(u)=\operatorname{softplus}(g_a(u))$처럼 양의 계수를 생성하는 작은 회귀 모델을 후보로 삼을 수 있다(출력 스케일은 s⁻¹로 정의). 표면과 액상 방정식에 동일 교환 항을 반대 부호로 쓰고, 학습기가 임의로 입자를 만들거나 소멸하지 않게 한다. 기본형으로는 조건별 표, 단조성이 실측된 좁은 영역의 보간, 신뢰구간 및 영역 외 반환이 더 적합하다. 모든 유량 구간에서 탈착의 단조 증가를 강제하는 것도 액적/막 모드 전환에는 부적절할 수 있다. 보존과 확률적 불확도를 결합한 방법의 참고: https://proceedings.mlr.press/v202/hansen23b.html ; 모드에 따른 시간의 효과: https://doi.org/10.1080/02786826.2025.2449666 .

Alves 외(2026) 사례가 특히 중요한 이유는 곡선 표현 능력과 새로운 연구 조건에서 그 곡선을 예측하는 능력이 다르다는 것이다. 웨이퍼 자료의 랜덤 행 분할 대신 동일 웨이퍼·동일 실험·동일 장비·논문 전체를 묶어 홀드아웃하고, 보정에 쓰인 데이터와 파생 데이터는 같은 그룹에 둔다. https://doi.org/10.1038/s41598-026-54120-z . ML이 독립 계수 실험을 대체한다는 직접 웨이퍼 증거는 not found.

## 8. 연구 라이브러리의 구현·증거 판정

아래는 제안 등록 계약이다. 공통 엔진의 다른 공정에도 재사용 가능하지만, 물리 프로파일마다 독립 검증한다.

| 등록 항목 | 필수 내용 | 차단 조건 |
|---|---|---|
| model | governing equations, state/port, unit, mass_or_count_balance, discretization, mode guards, version | 수지/단위 검증 실패 |
| coefficient | name, value, unit, material, instrument, method, operating_conditions, uncertainty, source_url, raw_locator, status | 인용된 적합값을 독립 실측값으로 표시하면 안 됨 |
| operating_envelope | actual tested conditions, interpolation policy, out-of-domain flags, failure_mode | 범위 밖 입력에 인증 상태 부여 금지 |
| dataset | wafer_id, run_id, before_after_id, coordinates/size bins, flow history, area, initial/final state, detection limit, measurement uncertainty, missing fields, source_url | 전후 짝 또는 단위 미확인 자료를 검증 원자료로 승격 금지 |
| validation | context_of_use, frozen hash, holdout grouping, observables, error_units, prior acceptance rule, comparator uncertainty, result, verdict | 결과 확인 후 기준 조정 또는 calibration/validation 혼합 금지 |

계수 status 권고: unknown / analogous_only / fitted / independently_measured / validated_in_envelope. 모델별 검증 단계는 equation_verified, calibration_only, external_structure_test, wafer_holdout_validated로 별도 관리한다. 타 산업 실측값을 analog 값으로 등록할 수는 있지만 웨이퍼 계수 라이브러리에 자동 승격하지 않는다. 연구 라이브러리의 의사결정 상태 정의는 본 보고서 제안이다. 출처 원리: https://www.nature.com/articles/s41540-023-00325-1 ; https://www.iso.org/standard/75048.html ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://doi.org/10.1038/s41598-026-54120-z .

## 9. 조사 한계 및 최종 판단

기존 보고서에서 제시한 단일 지수식의 대체 후보를 마련했고, 다른 산업의 실제 교정·검증 및 최근 공개 연구를 확인했다. 그러나 연속 DIW 린스에 대한 독립 탈착/재부착 계수 범위 및 완전한 paired particle map + Q(t) + 불확도 원자료는 not found. 특히 수처리와 에어로졸의 수치를 그대로 가져오지 않기로 결정했다. 2025년 미세액적 논문은 기관 공개 PDF 텍스트를 확인했지만 그림 페이지 스크린샷 호출에 실패했다. 상수도 2023년 RSC 논문은 검색에서 확인된 본문 발췌로 수치·절을 확인했으며 직접 페이지 열기는 403이었다. 2026년 RSC 논문의 기관 저장소 초록·메타데이터를 확인했으나 관련 데이터 DOI의 파일은 열지 못했다. 이 보고서는 실제 실험 수행이나 시뮬레이터 실행을 포함하지 않는다. 미확인 원자료를 확인했다고 표기하지 않았으며, 블라인드 검증은 신규 실험 설계로만 제시했다.

## 10. 최종 권고–출처 매핑: 이 시각이 우리 사례에서 바꾸는 것

| 이웃 분야 시각에서 바꾸는 것 | 적용 수준 / 근거 원문 URL |
|---|---|
| 제거율 하나 대신 표면↔액상↔배출 상태 및 수지 | 모델 구조 제안; https://doi.org/10.3389/frwa.2022.827923 ; https://doi.org/10.1039/D2EW00855F |
| 유량 이력·부착 강도·수막 상태를 유지하고 필요한 경우만 구역 확장 | 조건부 구조 후보; https://doi.org/10.1016/j.cej.2023.145436 ; https://doi.org/10.1039/D5EW00873E ; https://doi.org/10.1080/02786826.2025.2449666 ; https://doi.org/10.1016/j.jaerosci.2024.106364 |
| 표면 전후 스캔과 유출수 입자계측, 물 부피를 함께 기록 | 검사 계약; https://www.iso.org/standard/70267.html/ ; https://www.iso.org/standard/75048.html ; https://www.fda.gov/drugs/guidances-drugs/questions-and-answers-current-good-manufacturing-practice-requirements-equipment |
| 탈착·재부착 독립 실험과 계수 식별성 평가를 요구 | 아직 웨이퍼 독립값 not found; https://www.nature.com/articles/s41540-023-00325-1 ; https://doi.org/10.1016/j.matcom.2022.03.020 |
| 원시 전후 맵·분모를 구별하고 실제 장비 불확도를 평가 | 공개 예시는 메가소닉 등 다른 모드; https://prosysmeg.com/wp-content/uploads/2021/10/Innovative-Megasonic-Cleaning-Technology-Evaluated-Through-Direct-Wafer-Bonding.pdf ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
| 물량 동일·순서 다른 신규 홀드아웃, 판정 계약 사전 동결 | 시험 설계만 완료; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://www.fda.gov/medical-devices/regulatory-science-tools-catalog/threshold-based-approach-determining-acceptance-criterion-computational-model-validation ; https://doi.org/10.1038/s41598-026-54120-z |
| 검증 후에만 물·시간·에너지·품질의 다목적 최적화 및 보존형 ML 적용 | 후속 연구; https://doi.org/10.1016/j.watres.2023.120301 ; https://proceedings.mlr.press/v202/hansen23b.html |
