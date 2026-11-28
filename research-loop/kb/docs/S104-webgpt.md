---
id: S104-webgpt
question_id: S104
domain: semiconductor-processes
source: webgpt
title: 현상 속도와 패턴 잔막 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — RESIST_DEVELOP 행의 공정 모델·실측 연결 한계
---
# S104 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S104 연구 보고서 — 포토레지스트 현상 중 막 두께 감소의 축약 물리 모델

조사일: 2026-11-28. 범위: 웨이퍼 전공정, 노광·노광 후 베이크(PEB) 완료 → 현상 → 린스·건조 후 잔막. 목적: 이산 시간 제조 시뮬레이터에서 노광부 제거, 비노광부 잔막 손실, 현상 완료 시간을 예측하고, 측정 근거와 적용 범위를 따로 관리하는 것.

## 0. 결론과 근거 등급

**추천: 1차원 수직 이동 경계 모델(dissolution-front model) + Mack 벌크 용해율 + 깊이에 따른 표면 억제 계수.** 시간마다 균일 용해율을 곱하는 모델은 비교 기준으로 보존한다. 현상 시작부의 지연을 구현할 필요가 있을 때 표면 억제를 추가하고, 레지스트별 벌크 속도와 억제 계수를 별도로 식별한다. 원식의 근거는 C. A. Mack(1987), Journal of the Electrochemical Society, 134(1), 148–152, Eq. 11–15: https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf.

**단, 지금 이 모델을 DUV 양성 화학증폭형 레지스트의 검증 완료 모델이라고 부를 수 없다.** C. A. Mack, M. J. Maslow, J. Byers(1999), Proceedings of SPIE 3741, pp.148–160, Table V–VI에서 KrF용 APEX-E의 현상액 온도·노르말농도에 따른 실험 기반 벌크 계수를 얻을 수 있다. 그러나 비노광부 속도는 표면 효과를 분리하지 않은 평균값이고, APEX-E 자체의 표면 억제 독립 측정 계수 및 완전한 두께 시계열 원시 수치와 불확도는 not found. 따라서 계수의 출처가 일치하는 벌크 모델을 먼저 구현하고 표면 억제는 별도 실험이 있을 때 활성화할 것을 추천한다. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf

| 항목 | 판정 | 근거 |
|---|---|---|
| 노광 상태에 따라 용해율이 달라지는 현상 | 확립된 실험 결과 | Dill et al.(1975), IEEE Transactions on Electron Devices, https://research.ibm.com/publications/characterization-of-positive-photoresist, https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf |
| 초기 표면 억제와 내부의 서로 다른 용해 속도 | 특정 재료·조건에서 확립 | Mack(1987), https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf; Gardiner et al.(2001), JVST B, https://doi.org/10.1116/1.1343096 |
| Mack 형태를 공정 모델로 사용하는 것 | 문헌에 근거한 공학적 모델링 관행; 보편 물리 법칙은 아님 | Mack(1987), https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf; Mack(1998), https://lithoguru.com/scientist/litho_papers/Chris_Mack_PhD_Thesis.pdf; Mack(2007), https://doi.org/10.1002/9780470723876.ch7 |
| 표면 억제의 단일 원인: 표면 잔류 용매 농도 구배 | 논쟁적; 특정 실험에서 지지되지 않음 | Gardiner et al.(2001), https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf; Burns et al.(2001), https://willson.cm.utexas.edu/Research/Sub_Files/Dissolution_Studies/Files/SPIE_2001_manuscript.pdf |
| 온도·농도와 계수 관계의 전 재료 공통화 | 지지되지 않음 | Mack et al.(1999), https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 공개 원시 수치로 독립적인 DUV 잔막 두께 검증 | not found; 아래 그림 기반 후보와 별도 실험 계획 제시 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf, https://www.sigmaaldrich.cn/deepweb/assets/sigmaaldrich/marketing/global/documents/957/954/material_matters_v6n1.pdf, https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/, https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en |
| 실제 held-out 검증 성공 | not found; 본 조사에서는 수행하지 않았음 | 검증 계획은 §6, 방법론 https://standards.nasa.gov/node/263 |

### 0.1 가정과 범위

- TAKT의 전공정 흐름에 맞추어 양성 DUV, 특히 248 nm KrF 화학증폭형(CAR), 수계 염기성 현상액을 우선 대상으로 선정했다. 사용 중인 실제 제품명, 레지스트 초기 두께, 노광·PEB·현상 레시피, 패턴 치수는 주어지지 않았다. 이는 설계 가정이며, 사용자의 실공정 조건이라는 주장이 아니다.
- 공개 정량 데이터가 있는 APEX-E를 초기 비교 기준으로 삼는다. 193 nm, EUV, DNQ/노볼락, 음성톤, 유기용매 현상은 별도 재료 프로파일로 관리한다. 문헌의 재료에 따른 차이는 https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf, https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/, https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en 참조.
- 대면적 균일 노광 또는 비노광 패치의 중앙에서 수직 막 두께를 예측한다. 측벽 이동·선폭(CD)·LER·패턴 붕괴는 이 모델의 산출물이 아니다. 원 모델은 국소 용해율을 정의하며 일반적인 형상 계산과 구분된다. https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf, https://lithoguru.com/scientist/litho_papers/Chris_Mack_PhD_Thesis.pdf
- 시뮬레이터의 시간 단위는 초(s)로 통일한다. 물류 판의 시간 틱을 현상 공정의 물리 시간 간격으로 그대로 사용하지 않는다. 공통 엔진의 save/restore에는 현상 경과시간, 두께, 노광/PEB 상태, 현상액 경계 이력을 함께 보존할 것을 제안한다.
- 아래에서 [확립]은 관찰 또는 정의·측정 근거, [관행]은 사용되는 공학적 절차, [논쟁]은 특정 메커니즘 해석 또는 상충하는 결과, [제안]은 본 보고서의 구현·실험 선택, [not found]는 조사 범위에서 근거 미발견을 뜻한다. 미발견은 존재하지 않는다는 뜻이 아니다.

## 1. 공정 경계 및 측정 계약 — 질문 (a)

### 1.1 경계와 물질 상태

[제안] 모델 입력 경계는 PEB가 종료되어 정해진 상태의 레지스트 막이 실제 현상액과 접촉하는 시점이다. 출력 경계는 현상액이 제거된 뒤 정의된 린스·건조 레시피까지 완료하는 시점이다. wet 두께와 dry 두께를 서로 다른 관측값으로 저장한다. 팽윤성 재료에서는 용액 흡수와 용해가 함께 나타날 수 있으므로, 액중 광학/QCM 등가 두께가 건조 잔막과 동일하다고 간주하지 않는다. 근거: Rao et al.(2006), Proc. SPIE 6153, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852551; Wieberger et al.(2013), Molecules 18(4), 4120–4139, https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/.

권장 상태 전이(시뮬레이터 인터페이스 제안):

    노광량 지도 E(x,y), 레지스트 상태 m(z)
      → PEB 및 대기 이력 확정
      → 현상액 접촉 시작 t=0
      → 국소 표면 이동 z(t), 잔막 h(t)
      → 실제 현상 종료 및 린스 전환
      → 건조 후 측정 h_dry
      → 식각 공정에 잔막·불확도·유효범위 전달

표면 이동 좌표 z=0은 원래 막 상면, z=h0는 기판 계면으로 둔다. h0는 현상 직전 건조 기준 두께[nm], z는 제거된 깊이[nm], h=h0−z는 단순 비팽윤 모델의 남은 두께[nm]. 재료 손실과 관측 두께 변화의 구분은 위 두 논문을 근거로 한 모델링 제안이다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852551, https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/

### 1.2 계측 변수 및 단위

| 입력/출력 | 정의, 단위, 측정 및 기록 | 근거/제안의 성격 |
|---|---|---|
| 노광 E | 웨이퍼 면에서의 에너지 밀도, mJ/cm². 파장, 노광 시간, 강도, 위치/균일도, 교정 일자 기록 | [관행] Dill et al. 광강도 교정과 노광량 측정, https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf; SEMI P26 공개 설명 https://store-us.semi.org/products/p02600-semi-p26-parameter-checklist-for-photoresist-sensitivity-measurement |
| 현상 전 화학 상태 m | 무차원, DNQ의 잔류 감광 성분 분율 또는 CAR의 잔류 보호기 분율. 서로 같은 물질 변수가 아님 | [확립] https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf, https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| PAB/PEB | 실제 웨이퍼 온도[°C 또는 K], 유지시간[s], ramp·냉각·현상 전 대기[s], 레지스트 ID/lot | [관행/제안] 실험 레시피 통제 https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf, https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf |
| 현상액 c 또는 N | mol/L 또는 eq/L. 제품 ID, 배치, 희석·적정 결과, 첨가제와 재사용 이력 기록. wt%와 별도 | [관행] 농도 변화 실험 https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf, 적정법 https://www.metrohm.com/en_us/applications/application-notes/prozess-applikationen-anpan/an-pan-1028.html |
| 현상액 온도 T_d(t) | wafer 접촉부 또는 검증된 bath/puddle 대리 온도, °C; 식에는 K. 설정값과 실제값 구분 | [관행] https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 현상 시간 t | 실제 접촉 시작~현상액 교체/종료, s. 디스펜스 명령 시간과 구별; 린스 동안 계속 반응하는 경우 종료 경계 별도 식별 | [제안] 측정 방식 근거 https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf, https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf, https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en |
| 초기 막 두께 h0 | 현상 전 동일 좌표 또는 매칭된 패치의 건조막 두께, nm; 광학 상수/기판/측정법/불확도 기록 | [관행] SEMI P27 https://store-us.semi.org/products/p02700-semi-p27-parameter-checklist-for-resist-thickness-measurement-on-a-substrate; https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf |
| 액중 두께 h_wet(t) | 측정 시각별 액중 광학 두께 또는 QCM 등가 두께, nm; 어떤 두께인지 명시 | [확립/관행] https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf, https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/, https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en |
| 잔막 h_dry | 동일한 린스·건조 종료 조건 후 막 두께, nm; 광학모델 또는 단차 측정으로 확인 | [관행] https://store-us.semi.org/products/p02700-semi-p27-parameter-checklist-for-resist-thickness-measurement-on-a-substrate; [제안] wet/dry 별도 |
| 표면 용해율 R(t) | 제거된 깊이의 시간 미분, nm/s; 국소 회귀로 기울기 추정, 미분 구간과 불확도 저장 | [관행] https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf, https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf, https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en |
| 유동·액 공급 | puddle/immersion/spray, 공급·교체 시각, rpm, 유량 등 장비 측정 단위, 레지스트 면적과 현상액 부피 | [제안] 물질전달 차이에 관한 근거 https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf, https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf |

노광량의 정의:

$$ E=\int_{t_0}^{t_1} I_{\rm wafer}(t)\,dt $$

여기서 I는 웨이퍼 면에서의 광강도[mW/cm² = mJ/(s·cm²)], t는 초, E는 mJ/cm². 위치마다 별도 값을 적용할 수 있다. 측정기는 사용하는 파장에 맞춰 교정한다. Dill et al.(1975), pp.445–452, 노광·광학 특성 측정: https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf. 광원 설정값만으로 E를 대체하지 않는 것은 본 보고서의 계측 계약이다.

현상액 농도: 적정액이 일가 강산이고 산/염기 당량에 따라 종말점을 해석하는 경우, 원액 aliquot의 총 알칼리도에 대한 정의는 다음과 같다.

$$ N_{\rm base}=\frac{N_{\rm acid}(V_{\rm acid}-V_{\rm blank})}{V_{\rm aliquot}} $$

N은 eq/L, V들은 같은 부피 단위(예: mL). V_aliquot는 적정에 들어간 원액 환산 부피이며 별도 희석을 했으면 그 희석 배수를 반영한다. w(%)=100 m_solute/m_solution. TMAH만의 화학량론적 노르말농도를 질량분율로 환산할 경우, 순수 일가 염기라는 가정 아래

$$ N=\frac{10\rho w_{\%}}{M} $$

ρ는 kg/L 단위의 밀도 수치, w_%는 퍼센트 수치, M은 g/mol 단위 몰질량. 첨가제 및 다른 알칼리 성분이 존재하면 총 적정 알칼리도와 순수 TMAH 농도를 동일시하지 않는다. 적정 절차 참고: Metrohm, AN-PAN-1028, 공정 응용 노트, https://www.metrohm.com/en_us/applications/application-notes/prozess-applikationen-anpan/an-pan-1028.html. 특정 현상액의 온도·밀도·농도 변환표와 분석 불확도: not found. 따라서 제품별 CoA와 측정 결과로 채운다.

### 1.3 출력 지표 정의

[제안: 아래 식은 측정 계약으로 정의한다.] 동일한 h0 기준으로 노광부 e와 비노광부 u를 구분한다.

$$ L_j(t)=h_{0,j}-h_j(t),\qquad \ell_j(t)=\frac{L_j(t)}{h_{0,j}},\quad j\in\{e,u\}. $$

- L: 두께 손실[nm], 분모 없는 절대량.
- ℓ: 초기 두께로 정규화된 무차원 손실률, 100ℓ [%]. h0>0인 유효 막에 한해서 정의한다.
- dark loss = L_u(t_end) [nm]; 노광부의 제거율만 높고 dark loss도 큰 현상을 별도로 판단한다.
- t_clear = inf{t: h_e(t)≤h_det}, 단위 s. h_det는 계측 또는 기능상 잔막 검출 한계로 사전 고정한다.
- 평균 속도 R_avg=(h0−h(t))/(t−t0) [nm/s]와 벌크 속도 R_B는 구별한다.
- 벌크 선택비 S=R_B,e/R_B,u [무차원]; 분모가 검출 한계 이하이면 측정한계 기반 하한을 보고하고 임의로 0으로 두지 않는다.
- 기능적 잔막 손실을 모델 목적에 맞춰 사용하되, 막 두께만으로 CD나 식각 마스크 성능까지 검증했다고 판정하지 않는다.

속도·두께 측정의 문헌 근거: Dill et al.(1975) https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf; Mack et al.(1999) https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf; Vesters et al.(2017) https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en. 특히 검출 한계 이하의 관측을 수치 0과 구별하는 것은 본 보고서의 데이터 품질 규칙이다.

## 2. 지배방정식과 표준 참고문헌 — 질문 (b)

### 2.1 최저 복잡도: 상수 또는 테이블 기반 벌크 모델

[제안] 우선 기준 모델 M0:

$$ \frac{dz}{dt}=R_B(E,\mathrm{PEB},c,T_d), \qquad h(t)=h_0-z(t), \qquad 0\le z\le h_0. $$

R_B≥0[nm/s]. 고정 레시피에서 벌크 용해율의 측정값이나 lookup table을 직접 사용한다. 시간 변화가 있다면 R_B(t)를 적분한다. 한 타임스텝에서 일정한 경우

$$ z_{k+1}=\min(h_0,z_k+R_{B,k}\Delta t_k). $$

이 기준모델은 벌크 속도와 막 두께의 단위를 연결하는 정의 기반 모델이다. 실제 깊이별 속도가 다를 수 있는 근거: https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf, https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf. 표면 지연이 없는 경우 또는 데이터 부족 시 비교 기준으로 적합하다. 이를 전공정 재료 공통의 정확한 모델이라고 주장하지 않는다.

### 2.2 Mack 벌크 속도식 M1

[확립: 발표된 모델 형태. 적용 계수는 실험 적합.] Mack(1987), Eq.11:

$$ R_B(m)=R_{\max}\frac{(a+1)(1-m)^n}{a+(1-m)^n}+R_{\min}, $$
$$ a=\frac{n+1}{n-1}(1-m_{\rm th})^n. $$

원문: https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf. m∈[0,1]은 잔류 억제성 성분 분율, n은 무차원 비선형 지수, m_th는 무차원 임계 위치 매개변수, a는 무차원. 통상적인 내부 변곡점 매개변수화를 적용할 때 n>1, 0<m_th<1, a>0. R_min, R_max는 원 논문의 속도 계수[nm/s].

**중요한 정규화:** 위 식 그대로라면 R_B(1)=R_min, R_B(0)=R_max+R_min이다. 문헌에서 R_max를 최대 속도라고 서술한 경우라도 식의 정의와 표를 확인해야 한다. 코드 내부는 혼동을 막기 위해 A_R=R_fast−R_dark≥0를 진폭으로 사용한다.

$$ R_B=R_{\rm dark}+A_R F(m;n,a),\qquad
 F=\frac{(a+1)(1-m)^n}{a+(1-m)^n}. $$

출판된 식에서 R_max가 가산 진폭으로 쓰인 경우 그대로 A_R에 매핑한다. 완전 노광 속도 R_fast가 직접 측정되어 주어진 경우에는 A_R=R_fast−R_dark로 변환한다. 두 규약을 혼용하지 않는다. 원문 식으로부터 도출한 항등식: https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf. 단위 변환을 해도 m, n, m_th, a는 무차원이다.

DNQ/노볼락에서 감광 성분의 노광 상태를 연결하는 Dill 모델(Dill, Hornberger, Hauge, Shaw, 1975, IEEE TED 22(7), 445–452):

$$ \frac{\partial m}{\partial t}=-C I(z,t)m,\qquad
 \frac{\partial I}{\partial z}=-(Am+B)I. $$

A, B는 µm⁻¹, C는 cm²/mJ, I는 mW/cm², 이 광학식에서 z는 µm, t는 s. 반사와 정상파가 없는 단순 감쇠 조건에서 쓴 식이며, 균일 광강도·균일막 가정 아래 m=e^(−CE). 문헌에는 광학 모델의 보다 일반적인 처리가 있으므로 이 단순식을 모든 다층막에 적용하지 않는다. https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf; IBM 원문 서지 https://research.ibm.com/publications/characterization-of-positive-photoresist.

DUV CAR의 m은 PEB 이후 보호기 잔류 상태로 정의한다. 248 nm 노광 dose만을 DNQ의 m=e^(−CE)에 그대로 넣지 않는다. APEX-E의 모델 적합에서는 보호기 상태를 고려한 현상 속도 데이터가 사용됐다. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf. [제안] CAR는 노광+PEB 모델에서 측정·보정된 m(z)를 받아오거나, 해당 레시피에 한해 실측 R_B(E)를 lookup한다. 독립적인 m(z)와 불확도가 없으면 m_th와 n을 기계적으로 물성 계수라고 등록하지 않는다.

### 2.3 표면 억제 모델 M2

[확립: 실험적 모델.] Mack(1987) Eq.12의 표면 보정:

$$ R(z,m)=R_B(m)\left[1-(1-r_0)e^{-\beta_1 z}\right]
       =R_B(m)f_s(z), $$
$$ f_s(z)=1-(1-r_0)e^{-z/\lambda_s},\qquad \lambda_s=1/\beta_1. $$

z=원래 표면으로부터 제거된 깊이. R, R_B는 nm/s, r_0=R(0)/R_B는 무차원 초기 억제 계수, λ_s[nm]는 억제 특성 길이, β_1[nm⁻¹ 또는 µm⁻¹]는 역길이이다. 0<r_0≤1, λ_s>0을 기본 허용 조건으로 둔다. r_0=1은 표면 억제가 없고, r_0<1은 초기 억제이다. 문헌 Eq.12와 깊이 관찰: https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf; Mack 박사논문(1998) Eq.5.17 및 Fig.5-3: https://lithoguru.com/scientist/litho_papers/Chris_Mack_PhD_Thesis.pdf.

r_0는 초기 표면 속도와 벌크 속도를 같은 m,c,T에서 측정해 구한다. λ_s는 벌크에 대한 상대 속도 차이의 깊이별 감소를 측정한다.

$$ \ln\left[\frac{1-R(z)/R_B}{1-r_0}\right]=-z/\lambda_s. $$

이는 원식을 재정리한 식이며, R(z)<R_B인 관측에서만 로그가 정의된다. 노이즈가 크면 로그 선형화보다 원래 h(t)에 가중 비선형 적합을 하는 것을 제안한다. r_0=1에서는 λ_s가 식별 불가능하므로 미확정으로 둔다. 속도 미분법과 깊이 분석의 근거: https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf, https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf, https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en.

[제안] 단조 수직 이동으로 표현:

$$ \dot z=R_B(m(z),c(t),T_d(t))f_s(z),\quad
 z(0)=0,\quad z\in[0,h_0]. $$

Mack의 원문은 기판 근접 영역의 별도 속도 저하도 제시했다. 해당 재료에서 확인되면 남은 두께 h에 대한 별도 factor f_b(h)=1−(1−r_b)exp(−h/λ_b)를 후보로 둔다. 원문 Eq.15: https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf. M2에서 기본값은 이 효과 off이며, 근거 없는 중복 곱셈을 하지 않는다.

### 2.4 정확한 시간 업데이트 및 수치 검증

[제안, §2.3 방정식에서 직접 유도.] 한 구간 Δt 내 R_B=B≥0, r_0=r, λ_s=λ가 상수이고 기판 억제가 없는 경우:

$$ z(t)=\lambda\ln\!\left[1+r(e^{Bt/\lambda}-1)\right]\quad (z(0)=0). $$

도출: y=exp(z/λ), dy/dt=(B/λ)[y−(1−r)], y(0)=1. 따라서 y(t)=1−r+r exp(Bt/λ). 일반적인 시작 깊이 z_k에서의 정확한 업데이트는

$$ z_{k+1}=\min\left\{h_0,\ z_k+\lambda\ln\!\left[1+f_s(z_k)(e^{B\Delta t/\lambda}-1)\right]\right\}. $$

수치 구현은 log1p 및 expm1을 이용하고, 매우 큰 BΔt/λ에서는 log-sum-exp 또는 제거 완료 시각을 먼저 검사해 overflow를 피한다. h0에서 멈추며 린스·건조 시간은 별도 event로 처리한다. 고정 상태에서 h_det=0일 때 이 모델의 이상적 제거 완료 시간은

$$ t_{\rm clear}=\frac{\lambda}{B}
 \ln\left(\frac{e^{h_0/\lambda}-(1-r)}{r}\right),\qquad B>0,\ r>0. $$

r=0, z0=0은 이 ODE에서 영원히 움직이지 않는 해이므로 실제 유한 유도시간을 표현하는 기본값으로 허용하지 않는다. B=0인 동안도 이동하지 않는다. 진짜 시간 의존 화학 활성화가 필요한 경우 별도 상태 모델을 실험으로 식별한다. 원식 출처: https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf. 나머지는 본 보고서의 수학적 유도 및 수치 설계이며 출판된 검증 결과가 아니다.

노광/보호기 분율이 깊이별로 변하면 z에 따라 B가 달라지므로 위 해를 무조건 한 스텝 전체에 적용할 수 없다. m(z)의 층 경계, 액 교체 event, 온도 이력 경계에 substep을 두거나 적응적 ODE 적분을 한다. 적분 오차는 물리 모델 오차와 분리한다.

### 2.5 화학적 억제와 공간적 억제의 구별

Mack(1998), UT Austin 박사논문 Modeling Solvent Effects in Optical Lithography, Eq.5.13은 강화된 용해 모델로 다음을 제시한다.

$$ R=R_{\rm resin}\frac{1+k_{\rm enh}(1-m)^n}{1+k_{\rm inh}m^l}. $$

R_resin[nm/s], k_enh, k_inh, n, l은 무차원. m=0에서 R_fast=R_resin(1+k_enh), m=1에서 R_dark=R_resin/(1+k_inh). m에 따른 화학적 억제/촉진을 구분하는 식이지 z에 따른 표면 억제와 동일한 항이 아니다. 원문: https://lithoguru.com/scientist/litho_papers/Chris_Mack_PhD_Thesis.pdf. [제안] 수많은 계수를 한 번에 맞춰 식별성이 악화되지 않도록 기본 M1/M2의 잔차를 먼저 확인한다. R_resin·k_enh·k_inh·l의 APEX-E 독립 측정 세트: not found.

### 2.6 온도 및 현상액 농도

온도 의존성을 한 레짐에 한해 Arrhenius 근사로 나타내는 경우:

$$ R_B(T)=A_{\rm rate}\exp(-E_a/(R_gT)), $$
$$ \frac{R_B(T)}{R_B(T_{\rm ref})}
 =\exp\left[-\frac{E_a}{R_g}\left(\frac1T-\frac1{T_{\rm ref}}\right)\right]. $$

A_rate[nm/s], E_a[J/mol], R_g[J/(mol·K)], T[K]. 온도 계수의 실제 적합은 Mack et al.(1999), Table II–VI 및 온도 의존성 분석에 근거한다. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf. 데이터가 있는 각 계수별로 적용 여부를 판단하며, R_min, R_max, n, m_th가 반드시 같은 E_a를 갖는다고 가정하지 않는다.

[제안] 농도는 첫 구현에서 온도-농도 격자의 직접 보간을 사용한다. 필요하면 양수 속도 계수에 대해 보간 좌표를 log R로 선택할 수 있지만 그 선택은 검증 대상이다. 농도에 대한 단일 선형 비례나 전체 레짐에 공통된 거듭제곱은 채택하지 않는다. 1999년 APEX-E 데이터는 농도에 따라 여러 계수가 변하고 고온에서 양상이 달라짐을 보여준다. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf.

[논쟁/한계] Mack(1987)의 이론적 설명과 Mack et al.(1999)의 관찰을 구분해야 한다. 앞의 모델 단순화에서는 농도 변화의 특정 영향이 제안되지만 후자의 재료별 적합에서는 n과 m_th도 변한다. https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf, https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf. 직접 측정하지 않은 물질전달 계수 k_m, 표면 반응 상수 k_s를 별도로 도입할 경우 R의 데이터만으로 둘을 독립 분리할 수 없다. 목표 레지스트의 k_m 및 k_s 독립 측정값: not found. M2는 그 미확정 메커니즘을 속도와 깊이 factor에 유효하게 흡수하는 경험적 모델로 다룬다.

### 2.7 표준과 권위 있는 참고서

| 자료 | 상태와 사용 목적 | URL |
|---|---|---|
| SEMI P26-0703, Parameter Checklist for Photoresist Sensitivity Measurement | 공개 카탈로그에 inactive로 표기; 노광 감도 측정 항목 확인용. 현행 의무 표준으로 인용하지 않음 | https://store-us.semi.org/products/p02600-semi-p26-parameter-checklist-for-photoresist-sensitivity-measurement |
| SEMI P27-96 (0703 재승인), Parameter Checklist for Resist Thickness Measurement on a Substrate | 공개 카탈로그에 inactive로 표기; 단층 막 두께 계측 항목 참고. 전체 유료 본문의 공차: not found | https://store-us.semi.org/products/p02700-semi-p27-parameter-checklist-for-resist-thickness-measurement-on-a-substrate |
| Dill et al.(1975), IEEE TED 22(7) | 감광 상태, 광학·용해 특성화의 원 논문 | https://research.ibm.com/publications/characterization-of-positive-photoresist; https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf |
| Mack(1987), J. Electrochem. Soc. 134(1) | 벌크 용해율·표면 및 기판 억제의 모델 원식 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf |
| Mack(1998), UT Austin 박사학위 논문 | 용매 효과와 표면 억제, enhanced Mack 모델, 가정과 한계 | https://lithoguru.com/scientist/litho_papers/Chris_Mack_PhD_Thesis.pdf |
| Mack(2007), Fundamental Principles of Optical Lithography, Ch.7, Wiley | 권위 있는 참고서의 장 서지. 상세한 정량 근거는 공개 원 논문에서 인용 | https://doi.org/10.1002/9780470723876.ch7 |
| NIST Technical Note 1297, §§5–7 | 합성 표준불확도, 확장불확도, 보고 방법 | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty |
| NASA-STD-7009B, 2024 | 모델·시뮬레이션 신뢰도와 검증 계획의 일반적 참고. 반도체 현상 규격은 아님 | https://standards.nasa.gov/node/263 |

현상 두께를 예측하는 Mack 모델을 의무화하고 재료별 계수·합격 공차까지 정하는 현행 SEMI/ISO/ASTM 국제표준: not found. 위 체크리스트와 모델 원 논문은 별개이다.

## 3. 출판 계수와 측정 조건 — 질문 (c)

### 3.1 전통적 DNQ/노볼락: 역사적 비교·수치 회귀용

Dill et al.(1975), Table I, AZ1350J, PAB 70°C 1시간에서 보고한 광학 계수. 다음 수치는 DUV CAR에 적용할 수 있는 값이 아니다. https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf.

| 파장[nm] | A[µm⁻¹] | B[µm⁻¹] | C[cm²/mJ] | 출처 |
|---:|---:|---:|---:|---|
| 365.0 | 0.74 | 0.20 | 0.012 | https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf |
| 404.7 | 0.86 | 0.07 | 0.018 | https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf |
| 435.8 | 0.54 | 0.06 | 0.014 | https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf |

같은 논문에서 설명된 당시 DNQ 계열 대표 용해율: 비노광 약 0.1–0.2 nm/s, 수지 약 15 nm/s, 노광 후 최대 약 100–200 nm/s. 해당 서술의 재료 및 파장 맥락을 벗어난 일반 사양으로 사용하지 않는다. https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf.

Mack(1987), Table I, AZ1350J, 1:1 AZ developer:

| PAB 온도 | R_max[nm/s] | R_min[nm/s] | n | m_th | 출처 |
|---:|---:|---:|---:|---:|---|
| 70°C | 55 | 0.15 | 6 | 0.61 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf |
| 100°C | 21 | 2 | 5 | 0.61 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf |

위 값은 문헌의 재료·현상액에 대한 모델 적합값이다. PAB와 현상액 온도를 혼동하지 않고, AZ developer를 0.26 N TMAH로 바꾸어 적용하지 않는다. 해당 적합 파라미터의 개별 측정불확도 및 공분산: not found. https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf.

### 3.2 목표와 가까운 공개 사례: APEX-E, 248 nm CAR

C. A. Mack, M. J. Maslow, J. Byers(1999), Effect of Developer Temperature and Normality on Conventional and Chemically Amplified Photoresist Dissolution, Proc. SPIE 3741, 148–160. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf.

측정 조건: RDA-790, 다채널 간섭 방식, 교반 침지식, 온도 제어 사양 better than 0.02°C(절대 측정 정확도와 동일하지 않음). Table I의 APEX-E PAB 90°C 60 s, PEB 90°C 60 s, Shipley CD-26 developer. Conventional resist군의 시험 막 두께는 0.6–1.8 µm 범위였으나 APEX-E 각 run의 h0는 별도 확인되지 않아 not found로 둔다. 벌크 rate는 깊이별 관측의 중간부에서 추출하고, 비노광 R_min은 전후 두께 감소에 따른 평균으로 얻은 사례이다. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf.

아래는 Table V의 APEX-E 0.26 N에서의 값이다. ±는 원문에 표시된 수치를 옮긴 것으로, 장비의 한 점 두께 불확도나 본 보고서가 산출한 95% 구간이 아니다. 정확한 통계적 커버리지와 계수 전체 공분산: not found. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf.

| 현상액 T[°C] | R_max[nm/s] | R_min[nm/s] | m_th[-] | n[-] | 출처 |
|---:|---:|---:|---:|---:|---|
| 5 | 53.14 ± 8.96 | 1.176 | 0.571 ± 0.036 | 3.931 ± 0.556 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 10 | 67.97 ± 10.87 | 1.2833 | 0.578 ± 0.031 | 4.169 ± 0.519 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 15 | 91.93 ± 13.81 | 1.349 | 0.586 ± 0.028 | 4.250 ± 0.485 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 20 | 115.66 ± 14.10 | 1.482 | 0.682 ± 0.016 | 4.786 ± 0.488 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 25 | 146.05 ± 15.21 | 1.554 | 0.637 ± 0.015 | 5.562 ± 0.544 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 30 | 177.83 ± 15.99 | 1.621 | 0.646 ± 0.012 | 6.355 ± 0.554 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 35 | 199.65 ± 14.56 | 2.562 | 0.693 ± 0.008 | 15.578 ± 2.171 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 40 | 196.17 ± 13.14 | 2.135 | 0.694 ± 0.008 | 11.247 ± 1.321 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 45 | 209.54 ± 22.52 | 1.834 | 0.665 ± 0.014 | 6.642 ± 0.736 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |

핵심은 30–35°C 부근에서 단순 온도 법칙을 유지하기 어렵다는 것이다. 저온 영역의 R_max Arrhenius 적합 E_a≈8.2 kcal/mol, A_rate≈1.49×10⁸ nm/s, 고온 영역 E_a≈0.9324 kcal/mol, A_rate≈903.22 nm/s가 보고됐다. 이 수치는 벌크 최대 속도 계수의 특정 적합이며, 높은 온도의 모든 계수를 같은 식으로 표현할 수 있다는 의미가 아니다. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf, APEX-E 온도 분석.

Table VI 농도 변화:

| T[°C] | N[eq/L] | R_max[nm/s] | R_min[nm/s] | m_th | n | 출처 |
|---:|---:|---:|---:|---:|---:|---|
| 20 | 0.195 | 45.88 ± 7.93 | 0.272 | 0.527 ± 0.030 | 5.263 ± 1.002 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 20 | 0.24425 | 90.93 ± 11.27 | 0.9121 | 0.607 ± 0.018 | 5.408 ± 0.607 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 20 | 0.260 | 115.66 ± 14.10 | 1.482 | 0.682 ± 0.016 | 4.786 ± 0.488 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 35 | 0.195 | 78.08 ± 12.91 | 0.3953 | 0.533 ± 0.010 | 17.329 ± 2.176 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 35 | 0.24425 | 151.33 ± 13.07 | 1.191 | 0.667 ± 0.008 | 11.091 ± 1.140 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 35 | 0.260 | 199.65 ± 14.56 | 2.562 | 0.693 ± 0.008 | 15.578 ± 2.171 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 40 | 0.195 | 118.49 ± 94.60 | 0.3953 | 0.511 ± 0.074 | 8.715 ± 1.925 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 40 | 0.24425 | 182.86 ± 12.36 | 1.473 | 0.675 ± 0.005 | 16.441 ± 1.617 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 40 | 0.260 | 196.17 ± 13.14 | 2.135 | 0.694 ± 0.008 | 11.247 ± 1.321 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |

원문에서 0.13 N 조건은 충분한 용해가 없어 분석에서 제외됐다. 따라서 0.195 N보다 낮은 농도까지 매끈한 보간을 연장하지 않는다. 40°C, 0.195 N R_max의 큰 적합 변동 역시 저신뢰 조건임을 나타내는 경고로 저장한다. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf.

표 V·VI를 활용한 수치 범위(중심값의 min–max, 논문의 시험점에서만 계산):

| 계수 | 0.26 N, 5–30°C | 20°C, 0.195–0.260 N | 단위 | 출처 |
|---|---:|---:|---|---|
| R_max | 53.14–177.83 | 45.88–115.66 | nm/s | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| R_min | 1.176–1.621 | 0.272–1.482 | nm/s | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| m_th | 0.571–0.682 | 0.527–0.682 | 무차원 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| n | 3.931–6.355 | 4.786–5.408 | 무차원 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |

이 범위는 관측된 적합 중심값의 범위이며, 제조사 공정 보증 범위 또는 다른 레지스트의 사전 분포가 아니다. 특히 R_min은 비노광 막의 평균 손실로 얻은 값이므로 M2의 순수 내부 속도와 동일하다고 볼 수 없다. [제안] APEX-E 문헌 재현용 M1에는 published effective dark rate임을 명시하여 사용하고, M2에서는 비노광 표면·내부 속도를 독립 재측정한다. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf.

### 3.3 표면 억제·기판 억제 및 베이크 이력

Mack(1987), Eq.12–15의 역사적 수치와 성격:

| 매개변수 | 문헌 수치/식 | 측정·가정 조건 | 출처 |
|---|---|---|---|
| β_1 | 약 10 µm⁻¹ | 표면 억제 깊이에 관한 근사 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf |
| λ_s | 약 100 nm | β_1의 역수로 본 보고서가 단위 변환 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf |
| 표면 유도 깊이 | 약 150 nm | 벌크 속도와의 25% 차이로 정의한 예 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf |
| r_0 | exp(−K t_bake) | AZ1350J/1:1 AZ developer에 대한 PAB 관련 제안. 보편 범위 not found | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf |
| K | A exp(−E_a/(R_g T_bake)) | bake 온도에서의 역사적 적합/근사 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf |
| E_a | 약 20 kcal/mol | 위 표면 억제 bake 모델 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf |
| A | 약 2.6×10¹⁰ min⁻¹ | 위 모델; t_bake와 시간 단위 일치 필요 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf |
| β_2 | 약 30 µm⁻¹ | 기판 인근 추가 억제 예 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf |
| r_b | 0.5 | 원문의 예시 가정값; 독립 측정값으로 사용 금지 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf |
| r_0=0.1, λ_s=100 nm | Mack(1998) Fig.5-3 | 모델 예시값; 목표 재료의 측정 범위 아님 | https://lithoguru.com/scientist/litho_papers/Chris_Mack_PhD_Thesis.pdf |

원식에서 r_0≈0이라고 단순 가정하고 f_s=0.75인 깊이를 150 nm로 두면 β_1=ln(4)/0.15≈9.24 µm⁻¹, λ_s≈108 nm가 된다. 이는 약 10 µm⁻¹와 정합적인 계산 예이지 독립 측정 추가 사례가 아니다. https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf.

[not found] 248 nm APEX-E의 r_0, λ_s를 노광부/비노광부로 분리해 동일한 농도·온도·PAB/PEB 조건에서 독립적으로 보고한 데이터 세트. [not found] 193 nm 현행 제품에 직접 이전할 수 있는 r_0 및 λ_s 범위. [not found] 이 계수의 온도·농도 결합 법칙과 공분산. 그러므로 역사적 수치를 DUV 모델의 생산 기본값으로 채우지 않는다.

### 3.4 메커니즘과 모델 실패 구간

Gardiner, Burns, Qin, Willson(2001), Surface Inhibition in Novolac Resists, JVST B 19, p.136 ff., https://doi.org/10.1116/1.1343096, 공개 저자본 https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf, Fig.1–2: 제조 용매에 따라 초기 억제가 달라지는 DNQ/노볼락의 측정 사례이다. 해당 연구에서는 방사성 표지와 간섭 측정으로 조사했으나 70–110°C PAB 조건에서 표면 용매 농도 구배를 설명에 필요한 방식으로 확인하지 못했다. Burns et al.(2001), SPIE 공개 원고 https://willson.cm.utexas.edu/Research/Sub_Files/Dissolution_Studies/Files/SPIE_2001_manuscript.pdf도 표면 억제 메커니즘을 실험적으로 논의한다. [논쟁] 따라서 표면 억제의 관찰과 특정 용매 구배·가교 등의 원인 가설을 동일한 증거 등급으로 두지 않는다.

[확립] CAR에서도 재료 및 현상액에 따라 팽윤, 속도 비선형성 등 단순 수직 침식과 다른 현상이 관측된다. Rao et al.(2006), SPIE 6153, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852551; Wieberger et al.(2013), Molecules, https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/; Vesters et al.(2017), J. Photopolym. Sci. Technol. 30(6), 675–681, https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en.

| 조건/실패 양상 | 문헌 근거 | 초기 모델의 처리 제안 |
|---|---|---|
| APEX-E 저온 0.26 N | 5–30°C의 Table V 자료, https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf | 동일 제품·레시피에서만 우선 보간 후보 |
| APEX-E 35–45°C | 다른 속도 레짐과 n의 큰 변화, https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf | 별도 레짐 검증 전 단일 Arrhenius 외삽 금지 |
| APEX-E 농도 변화 | 20°C에서 0.195–0.260 N 관측; 다른 온도는 별도 시험점, https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf | 전체 직사각형 격자가 검증된 것이 아님. 결측 조합은 unsupported |
| 0.13 N | 해당 실험에서 분석 가능한 용해 부족, https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf | 0 nm/s로 확정하지 말고 범위 밖으로 표시 |
| 특이 용해율 곡선 | SPR955, TDMR-AR80, PFR-iX1040G 등에서 notch 관찰, https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf | 단조 Mack 모델의 잔차 검사 후 lookup 또는 다른 모델 |
| 팽윤 | QCM 및 현상 연구, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852551, https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/, https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en | 이동 경계+용매 흡수 상태가 필요; 단조 h(t) 부적합 |
| 억제의 조건 의존성 | 용매 및 베이크 변화, https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf, https://willson.cm.utexas.edu/Research/Sub_Files/Dissolution_Studies/Files/SPIE_2001_manuscript.pdf | lot/recipe별 r_0 및 λ_s; 추정값 이전 금지 |
| 물질전달과 액 교체 | 현상액 교체/중단 실험 및 모델 논의, https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf, https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf | bath/puddle/spray 별도 식별. 공급 이력 불명 시 예측 경고 |
| 계면 잔막 및 매우 얇은 막 | 기판 근접 속도 변화 https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf; 박막 계측 한계 https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en | 기판 factor 별도 검증, 계측 해상도 이하 결과는 구간/검출한계 처리 |
| 음성 레지스트/유기 현상 | 재료·톤 의존 데이터 https://www2.eecs.berkeley.edu/Pubs/TechRpts/1996/Archive/ERL-96-30.pdf, https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en | 양성 m 매핑을 그대로 적용하지 않고 별도 재료 프로파일 |
| 패턴 형상, CD/LER/붕괴 | 국소 속도 모델의 정의 https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf, https://lithoguru.com/scientist/litho_papers/Chris_Mack_PhD_Thesis.pdf | 수직 blanket 모델의 외부; 형상 solver 및 별도 검증 필요 |

[제안] 운영 범위 정책은 '공개 시험점에 해당하는지', '동일 제품·공정 방식인지', '독립 검증 완료인지'의 세 가지를 구분한다. 공개된 시험 범위는 안전한 생산 레시피라는 보증이 아니다. 목표 제품의 제조사 공정 보증 창, 안전한 현상 시간 범위, 유량·rpm에 따른 계수 창: not found.

## 4. 공개 막 두께 시간계열과 계측 불확도 — 질문 (d)

### 4.1 공개 자료를 사용하기 위한 최소 요건

[제안] 자료별로 (1) 노광/비노광 구분, (2) t와 h 단위, (3) 레지스트/현상액/온도/PEB, (4) 측정 방식, (5) 원시 데이터인지 그림인지, (6) 계측불확도, (7) 사용 가능한 권리를 저장한다. 표에 not found가 있으면 값을 임의 생성하지 않는다. 상대/정규화 두께는 초기 실제 두께가 없으면 절대 nm 검증으로 바꾸지 않는다. 방법론의 근거: NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty; 광학/QCM 차이 사례 https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf, https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/.

### 4.2 후보 데이터 목록

| ID | 연구 및 원문 위치 | 노광/비노광 두께 시계열 여부 | 계측·메타데이터 | 판정 및 URL |
|---|---|---|---|---|
| D1 | Dill et al.(1975), IEEE TED 22(7), pp.445–452, Fig.9–11 | 용해율 대 감광 상태; 본문은 1회 측정에서 다수 두께 데이터를 얻는 방식 설명. 원시 h(t) 쌍 not found | 원시 수치 표 및 점별 불확도 not found | 벌크 모델 역사적 근거, 독립 두께 검증 불충분. https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf; https://research.ibm.com/publications/characterization-of-positive-photoresist |
| D2 | Mack et al.(1999), SPIE 3741, Fig.1, Fig.5, Table V–VI | 깊이별/노광량별 속도, 표에 적합 계수; APEX-E의 쌍별 원시 h(t) not found | RDA-790, 온도 제어 better than 0.02°C; 절대 두께 불확도 not found | 목표에 가까운 벌크 계수 및 속도 검증 후보. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| D3 | Gardiner et al.(2001), JVST B 19, Fig.1–2, Fig.5 | Fig.1의 두께-시간, Fig.2 속도-깊이; 용매 조건 비교. Fig.5는 현상 중단/변경 이력 | 간섭 측정 및 표지 기법; 동일 레시피의 노광/비노광 쌍 및 점별 불확도 not found | 표면 억제와 변화하는 경계의 후보. https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf; https://doi.org/10.1116/1.1343096 |
| D4 | Ishii, Kokubo, Uenishi, Tan(1991), J. Photopolym. Sci. Technol. 4(3), 527–537, p.534 Fig.7 | 비노광 h(µm)-t(s) 곡선, 0–300 s; 0.105, 0.131, 0.157, 0.183, 0.210, 0.236, 0.262 N. Fig.5–6의 노광 속도/선택비는 보완 자료이며 쌍별 h(t)는 아님 | KrF용 DNQ; 공개 PDF. 기기 절대 불확도, raw table not found | dark loss·농도 민감도 후보. https://www.jstage.jst.go.jp/article/photopolymer1988/4/3/4_3_527/_pdf/-char/en |
| D5 | Sanders, Sooriyakumaran, DiPietro(2011), Material Matters 6(1), p.4 Fig.4 상단 | 248 nm용 재료, 254 nm lamp, E=0, 1.5, 2, 5 mJ/cm²; 0.26 N, 그림 축 0–90 s 및 0–500 nm | QCM 환산 두께; 온도, PEB 상세 및 점별 불확도 not found. 전문 기술지의 저자 자료이지 원시 데이터 공개 동료심사 논문으로 확정하지 못함 | 노광/비노광이 모두 있는 그래프 후보; 정량 합격 판단 보류. https://www.sigmaaldrich.cn/deepweb/assets/sigmaaldrich/marketing/global/documents/957/954/material_matters_v6n1.pdf |
| D6 | Wieberger, Kolb, Neuber, Ober, Schmidt(2013), Molecules 18(4), 4120–4139, Fig.6 | E=0, 50, 75, 100 mJ/cm²; 물 및 단계별 염기 농도에서의 QCM 정규화 두께 시간 변화 | 물 → 10, 25, 50, 100, 260 mN 단계; 특정 노광 조건에서 팽윤 관측. 원시 수치 표·점별 절대 nm 불확도 not found | 팽윤과 농도 이력에 대한 모델 구조의 반례/후속 모델 후보. https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/; https://doi.org/10.3390/molecules18044120 |
| D7 | Zenk(1996), UC Berkeley ERL M96/30, Fig.3(a),(b) | 간섭계의 노광/비노광 용해 측정 출력, SNR248/ML93 | 음성 CAR, 248 nm KrF, 0.18 N TMAH 순환, PAB/PEB 110°C 90 s; 온도와 점별 두께 불확도 not found | 측정·파이프라인 참고; 양성 모델 검증으로 혼합 금지. https://www2.eecs.berkeley.edu/Pubs/TechRpts/1996/Archive/ERL-96-30.pdf |
| D8 | Vesters, De Simone, De Gendt(2017), J. Photopolym. Sci. Technol. 30(6), 675–681, Fig.3, 5, 6 | Fig.3 비노광 NXE1719 여러 h0의 h(t); Fig.5 다른 유기 현상 곡선; Fig.6 양성 CAR의 dose-rate, paired h(t) 아님 | 광학식 RDA의 재현성·시간 및 두께 변화 검출한계 실험; 점별 절대 두께 불확도 not found | 수치 파이프라인/박막 계측 한계의 독립 참고, DUV 양성 수계 계수 이전 금지. https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en; https://doi.org/10.2494/photopolymer.30.675 |
| D9 | Rao et al.(2006), Proc. SPIE 6153 | 193 nm methacrylate 계열의 팽윤·용해 연구 | QCM 기반 관측; 목표 APEX-E raw pair와 점별 uncertainty not found | M2의 구조적 실패 검토. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852551 |

D4는 농도 별 비노광 곡선이며, D5/D6/D7은 노광/비노광이 있는 공개 후보이나 제품·현상 톤 및 계측 방식이 서로 다르다. D5의 중간 패널 193 nm 사례는 다른 재료/조건이므로 상단과 합치지 않는다. D6의 정규화 QCM 곡선은 농도 단계 변화와 팽윤을 함께 보여주므로 단조 막 침식의 독립 정답지로 삼지 않는다. 각 원문: https://www.jstage.jst.go.jp/article/photopolymer1988/4/3/4_3_527/_pdf/-char/en, https://www.sigmaaldrich.cn/deepweb/assets/sigmaaldrich/marketing/global/documents/957/954/material_matters_v6n1.pdf, https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/, https://www2.eecs.berkeley.edu/Pubs/TechRpts/1996/Archive/ERL-96-30.pdf.

**결과:** 목표 248 nm 양성 CAR + 동일 현상 레시피 + 노광/비노광 절대 두께 시간계열 + 완전한 입력 이력 + 독립적인 기기 불확도 + 기계 판독 원시 수치 표를 모두 충족하는 단일 공개 자료는 not found. 공개 그래프를 찾은 것은 독립 원시 데이터를 확보했다는 뜻이 아니다.

### 4.3 기기 불확도: 확인한 것과 확인하지 못한 것

Vesters et al.(2017)에서 보고한 특정 장비/실험의 수치:

| 측정 특성 | 보고된 값 | 해석 | 출처 |
|---|---|---|---|
| 반복 실험의 rate | 평균 약 111 nm/s, 95% 구간 약 107.4–114.2 nm/s | 특정 재료·장비에서 5회 반복의 속도 통계; 단일 두께 표준불확도가 아님 | https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en |
| 속도 재현성 | 표준오차 약 1.5%; 평균 대비 약 ±3% 구간 | 해당 조건만 적용 | https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en |
| 두께 변화 검출 | 약 1 nm | 변화 검출 성능. 절대 두께 교정 불확도와 다름 | https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en |
| 최저 검출 속도 사례 | 10 min 측정에서 약 0.002 nm/s | 측정 시간이 분모인 특정 실험 사례 | https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en |
| 현상 초기 관측 불가 시간 | 약 50 ms | 초기에 빠른 용해를 놓칠 수 있음 | https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en |
| 측정 간격 | 3 ms 이상이 유용한 조건으로 논의 | 1–2 ms에서의 노이즈 문제; 장비 일반 사양 아님 | https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en |
| 목표 APEX-E의 점별 u_h[nm] | not found | 다른 장비에서의 검출 한계를 대체값으로 쓰지 않음 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf; https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en |

위 논문의 고속 측정 조건을 설명하는 관계를 단순 정리하면 R_lim≈h0/(t_blackout+N_min t_acq). h0[nm], 시간[s], N_min은 필요한 최소 샘플 수, R_lim[nm/s]. 예를 들어 논문의 조건인 h0=40 nm, t_blackout=0.05 s, N_min=10, t_acq=0.003 s에서 500 nm/s의 한계를 얻는다. 이는 주어진 단순 샘플 수 조건의 계산이며 불확도 0이라는 뜻이 아니다. https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en.

RDA-790에 대해 Mack et al.(1999)의 온도 제어 정보는 있으나, 교정성적서, 액중 굴절률 오차, 공통 원점 오차, 측정 점별 nm 불확도와 시간 동기화 오차의 완전한 budget은 not found. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf. 실제 검증에서 별도 측정한다.

### 4.4 그래프 디지털화 계약

[제안] D3–D8과 같은 자료에서 그래프를 추출할 때 논문·그림 번호, PDF 페이지, 접근 날짜, 파일 hash, x/y 축 단위, 곡선 legend, 도구 및 버전, 픽셀 좌표와 축 보정, 추출자, 반복 추출 차이를 보존한다. 그림만 접근 가능한 경우 provenance=figure_digitized로 표시한다. 축이 정규화된 경우 원래 값 복원이 불가능하면 absolute_h_nm=null로 남긴다.

픽셀 축 눈금 간격을 p_x[pixel], 대응 시간 간격을 Δx[s]라 하면 시간 좌표의 분해능 스케일 s_x=Δx/p_x [s/pixel]. y축도 동일하게 s_y[nm/pixel]. 픽셀 선택 표준불확도가 u_px[pixel]라면 단순 좌표 오차 성분은 u_x=s_x u_px[s], u_y=s_y u_px[nm]. 실제 곡선 두께, 캡션 불확실성, 축 보정 오차를 더 고려한다. 이 식은 제안한 측정 모델에 대한 오차전파이고, 출판된 장비 불확도를 대신하지 않는다. 일반 불확도 전파 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty.

이번 조사에서 일부 PDF 그림 캡처는 확인 가능했으나 다른 PDF/이미지의 직접 화면 렌더링은 실패하였다. 접근 가능한 본문·캡션·검색된 그림 위치를 기반으로 후보를 지정했으며, 판독이 보장되지 않는 곡선의 좌표를 임의로 디지털화하지 않았다. 따라서 실제 digitized CSV, raw table 다운로드 및 검증용 숫자 전사본: not found/미생성. 공개 자료의 그림 위치와 링크는 위 표에 명시했다.

## 5. 계수 식별 및 구현 계약

### 5.1 독립 식별 계획

[제안] 서로 다른 관측으로 계수를 제한한다. 원 모델의 측정 아이디어는 https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf, https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf, https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf, https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf에 근거한다.

| 단계 | 실험 및 추정 대상 | 독립성/금지 규칙 |
|---|---|---|
| A | PAB/PEB 완료 후 h0, 노광 dose 및 화학 상태(필요하면 보호기 분율을 별도 분광 분석) 측정 | 동일 h(t)에서 m과 모든 속도계수를 한꺼번에 추정하지 않음 |
| B | 포화 노광 및 비노광 패치에서 depth-dependent R을 측정, 초기/말기 구간을 별도 분리 | R_dark는 내부값과 전체 평균값을 명시적으로 분리 |
| C | 중간 노광 또는 m 단계에서 벌크 속도 곡선을 구성해 n,m_th 적합 | 다른 wafer/lot/recipe의 validation 제외 |
| D | 같은 m,N,T에서 초기 깊이 영역의 h(t)와 독립 B를 사용해 r_0,λ_s 적합 | B와 r_0가 강하게 보상되지 않도록 B를 고정하거나 prior covariance 사용 |
| E | 고정 노광/베이크·농도에서 온도별, 고정 온도에서 농도별 실험 | 서로 다른 레짐을 한 Arrhenius에 합치지 않음 |
| F | 현상 방식 및 액 교체 실험, 린스·건조 전후 두께 별도 측정 | 공급 종료와 용해 종료를 동치로 미리 확정하지 않음 |
| G | 독립 웨이퍼 및 lot에서 사전에 정한 held-out 실험 | fitting을 위해 재사용하면 holdout 자격 소멸 |

한 시점의 최종 두께만 있으면 평균 속도만 식별할 수 있으며, 표면·벌크 계수는 일반적으로 분리하기 어렵다. 예를 들어 초기 작은 z에서는 R≈R_B r_0이므로 곱만 관측된다. z≫λ_s 영역에서는 R≈R_B가 된다. 이는 §2.3 원식의 극한에 따른 식별성 설명이다. https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf. 측정이 없는 r_0,λ_s는 예시값이라도 measured로 표기하지 않는다.

### 5.2 권장 이산시간 인터페이스

[제안] 입력과 상태는 물리 단위가 있는 레코드로 만들고 각 값에 provenance를 결합한다.

| 필드 | 타입/단위 | 의미 |
|---|---|---|
| material_id, lot_id, process_mode, developer_id | ID | 화학 재료와 공정 방식 |
| tone | positive/negative | 노광에 따른 제거 방향 |
| h0_nm, z_nm, h_nm | nm | 초기, 제거 깊이, 잔막 |
| m_profile / dose_mJ_cm2 | 무차원 / mJ/cm² | 현상 전 화학 상태 또는 보정된 대리 입력 |
| pab_peb_history | °C 또는 K, s | 열처리 이력 |
| developer_normality, temperature_K | eq/L, K | 경계 입력; 실제 시간 이력 |
| surface_model | off / depth_inhibition | 표면 보정 사용 여부 |
| r0, lambda_nm | 무차원, nm | 표면 보정; 미검증이면 null |
| rate_parameters | nm/s, 무차원 | 계수와 규약(amplitude vs endpoint) |
| validity_domain | recipe grid / bounds | 물리적 적용범위와 검증 범위 |
| time_s, phase, event_history | s, ID | 반응 및 린스/건조 이력 |
| parameter_source, measurement_u, fit_covariance | URL, 계수 단위 | 원문, 측정/적합 구분, 공분산 |
| prediction_status | calibrated / validated / unsupported | 결과의 증거 수준 |

권장 실행 순서:

    advance(state, dt, boundary_history):
        assert dt >= 0
        if phase != develop: use phase-specific rule; do not silently dissolve
        split at actual recipe events and depth-profile boundaries
        validate material / recipe / parameter provenance
        if outside measured envelope: mark unsupported
        calculate bulk rate with explicit parameter convention
        if surface model active: require independently identified r0 and lambda
        integrate z with bounds and clearance event
        record wet h prediction and model version
        if rinse/dry measurement requested: use separate observation contract
        checkpoint all physical state and elapsed time
        return h, lost_nm, clearance_event, validity, uncertainty_status

구조의 근거: Mack 원식 https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf, 온도·농도 계수 https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf, 실제 두께 관측의 한계 https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en, https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/. 인터페이스 자체는 본 보고서의 제안이다.

### 5.3 수치 회귀 시험(실험 검증 아님)

[제안, 임의의 테스트 입력] h0=500 nm, B=10 nm/s, r=0.1, λ=100 nm, 일정한 B. t=0에서 h=500 nm. t=10 s에서 z=100 ln[1+0.1(e−1)]≈15.86 nm, h≈484.14 nm. M0에서는 h=400 nm. t_clear≈(100/10)ln[(e^5−0.9)/0.1]≈72.96 s. 이 값들은 §2.4의 수학적 예제이며 실측값이나 특정 제품의 성능이 아니다. 원식 근거: https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf.

테스트: 전체 Δt와 여러 하위 단계 결과가 허용 수치 오차 내 일치하는지, h≥0, z≤h0, 제거 깊이 단조 증가, r=1일 때 M0 환원, B=0일 때 상태 불변, 일정 이력에서 save/restore 후 동일 계산인지 검사한다. λ>0에서 큰 지수도 안정적으로 계산한다. 허용 수치 오차는 부동소수점 구현 및 사용 목적에 따라 물리 검증 공차와 별도로 정한다.

APEX-E의 Table V로 할 수 있는 산술 smoke test도 구분한다. 예컨대 20°C, 0.26 N에서 m=0과 m=1을 가정하고 출판식의 R_max를 가산 진폭으로 해석하면 각각 117.142 nm/s 및 1.482 nm/s이다. h0=500 nm, 표면 보정 off, 일정한 속도로 2 s를 계산하면 각각 265.716 nm와 497.036 nm가 남는다. 이는 출판 계수 https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf를 코드에 넣은 **가정 입력의 계산 예**일 뿐, 실험 wafer의 관측값이 아니다. R_max 규약을 다르게 확인했다면 변환해야 한다. 비노광부 1.482 nm/s는 effective rate라는 제한도 함께 유지한다.

## 6. Held-out 검증 계획 — 질문 (e)

### 6.1 사전 등록 원칙

[제안] 검증의 intended use를 먼저 확정한다. 여기서는 '대면적 양성 레지스트의 현상 후 노광부 잔막과 비노광부 잔막을 nm로 예측하여 후속 식각의 입력으로 전달'로 한다. NASA-STD-7009B(2024) https://standards.nasa.gov/node/263의 모델 신뢰도·용도 기반 평가를 일반적 참고로 삼되 반도체 고유 허용치로 인용하지 않는다.

이 보고서는 공개 문헌의 결과와 그림을 이미 열람했다. 공개 그림을 나중에 제외한다고 해서 이 조사에서 엄격한 blind validation을 완료했다고 주장할 수 없다. 검증 가능한 신규 출력은 시험 담당자가 봉인하고 예측 파일·모델 hash·합격 기준을 제출한 후 공개하는 방식으로 한다.

### 6.2 H1 — 실제 독립 실험의 명세

[제안: 아래 선택 수치는 사용자의 실공정 사양이나 출판된 검증 결과가 아니다. 1999년 APEX-E 데이터의 관련 레시피 및 온도/농도 범위를 참고했으며 나머지는 실험 설계 가정이다. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf]

| 항목 | 사전 등록 명세 |
|---|---|
| material | APEX-E 또는 동일 제품 확보가 불가능하면 새 제품 ID와 계수 세트를 별도 연구로 정의. 혼용하지 않음 |
| 대상 | calibration과 다른 wafer/lot, 동일 wafer 위 충분히 넓은 균일 노광 패치와 비노광 패치 |
| h0 | 목표 500 nm(설계 예), actual h0는 각 패치의 측정값을 입력. 실제 h0·u_h0를 예측 제출 전에 제공 |
| PAB/PEB | 각 90°C, 60 s(문헌 레시피를 참고, https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf); ramp/대기/냉각을 기록 |
| 노광 | 248 nm; E=0, 10, 20 mJ/cm²(설계 수준). 중간·고 dose의 보호기 상태를 독립 측정하거나 동일 레시피의 calibration map 적용. dose만 보고 완전 탈보호라고 간주하지 않음 |
| 현상 | 0.26 N, 25°C 일정 교반 침지; 실제 접촉 t=0부터 실제 농도/온도/공급 이력 기록. 제안 조건이 공개 시험점 안에 있는 근거 https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| 입력 이력 | t<0: 노광/PEB 상태 고정, t∈[0,60] s: 실제 현상액 접촉, t=60 s: 린스 전환, 이후 별도 건조 및 잔막 측정. 60 s는 연구 설계값 |
| 관측 | 동일 패치의 wet h(t) 또는 사전 정의된 광학 환산 두께, dry endpoint h_dry. 두 종류는 별도 데이터와 모델로 취급 |
| 샘플링 | 노광부 초기 구간은 ≤0.1 s 간격을 연구 목표로 하고 기기 성능에 따라 정함, 이후 1 s 등 사전에 고정; 비노광부와 동일하거나 더 성긴 grid도 별도 등록. 계측 성능 사례 https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en; 실제 사용할 장비 사양 not found |
| 반복 | 제안: 각 dose에서 독립 wafer 최소 3개로 시작하되, 허용오차 및 사전 변동성에 따라 표본 수를 별도 설계. 3은 통계적 보증 수치가 아님 |
| 훈련 분리 | 별도 lot 및 온도/농도 조건에서 §5.1 계수 결정. H1의 25°C h(t) 및 dry endpoint는 출력 공개 전 사용 금지 |
| 산출 | predicted_h_nm(t_i), lost_nm, dark_loss_nm, t_clear_s(또는 >60 s), 상태/범위 표시 및 예측 불확도 |
| 보고 | 원시 time series, 온도/농도 history, 교정 및 uncertainty budget, calibration 데이터 ID, model hash, 사전 판정 기준 |

현상액이 목표 농도/온도에서 벗어난 경우 실제 입력 이력을 시뮬레이터에 제공한다. 단, 허용된 레짐 바깥이면 unsupported로 판정하며 관측을 본 후 범위를 확장하지 않는다. 기기 blackout으로 놓친 초기 구간은 결측/검출한계로 표시하고 인공 보간해 정확도 점수를 올리지 않는다. 기기 한계 근거: https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en.

H1에서 정확한 생산 적용 공차, 실제 h0, 보호기 분율 측정값, wafer별 불확도, 원시 관측값은 not found/실험 전 미확정이다. 따라서 H1은 구체적인 시험 명세이지 검증 결과가 아니다.

### 6.3 H2 — 공개 데이터 기반 대리 검증 후보

[제안] H1 실행 전 다음과 같은 연구용 제한 검증이 가능하다.

- 1999년 Table V의 0.26 N, 5–30°C 조건에서 예를 들어 5,10,15,20,30°C의 벌크 속도만으로 low-temperature 식을 결정하고, 25°C의 R_max와 R_min을 withheld로 지정한다. 입력: 온도 25°C, 0.26 N, 해당 APEX-E 레시피, 관측: 속도계수[nm/s]. 단 이것은 **속도 proxy** 검증이며 25°C 표의 결과는 이미 이 보고서에서 열람했으므로 현재 조사 자체는 blind가 아니다. 독립 실행자가 고정 프로토콜로 재현할 수 있다. 원자료 https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf.
- D8의 Fig.3에서 두꺼운 막의 비노광 h(t)로 특정 음성톤 유기현상 속도를 추정하고, 다른 초기 두께의 h(t)를 예측할 수 있다. Fig.3의 80, 40, 15 nm 조건은 해당 NXE1719 예의 자료이며 저두께 조건은 장비 한계도 고려한다. 이는 DUV 양성 검증이 아니라 공통 시간 적분 및 관측 처리 파이프라인 확인용이다. 원자료 https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en.
- D3의 용매 조건 중 일부를 별도 외부평가 후보로 지정할 수 있으나 서로 다른 용매의 r_0·λ_s를 같게 놓는 검증은 부적절하다. source https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf.
- D5/D6의 노광/비노광 곡선은 데이터 접근·디지털화 및 단위/재료 조건 확인 이후 holdout 후보로 등록한다. QCM 등가 관측과 광학/건조 잔막의 관측모델을 혼용하지 않는다. 원자료 https://www.sigmaaldrich.cn/deepweb/assets/sigmaaldrich/marketing/global/documents/957/954/material_matters_v6n1.pdf, https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/.

H2의 digitized 데이터와 예측 잔차 파일은 이번 조사에서 만들지 않았으므로 정량 점수 not found. 표 V를 보고 그 중심값을 그대로 예측값으로 출력하는 것은 독립 검증이 아니다.

### 6.4 오차 지표 및 분모

[제안] 독립 wafer w, dose 그룹 j, 유효 측정 시간 t_i에서

$$ e_{wji}=\hat h_{wji}-h_{wji}^{obs}\quad[\mathrm{nm}]. $$

$$ \mathrm{MAE}_j=\frac{1}{N_j}\sum_{w,i}|e_{wji}|,\qquad
 \mathrm{RMSE}_j=\sqrt{\frac{1}{N_j}\sum_{w,i}e_{wji}^{\,2}}, $$
$$ \mathrm{bias}_j=\frac1{N_j}\sum_{w,i}e_{wji},\qquad
 e_{\max,j}=\max_{w,i}|e_{wji}|. $$

모두 nm. N_j는 해당 dose 그룹에서 사전 등록된 유효 관측 쌍의 수이지 wafer 수나 모든 계획 관측 수가 아니다. 측정 누락은 별도 분모 N_planned에 대한 유효율 N_j/N_planned,j로 보고한다. wafer 내 시간점은 독립 반복이 아니므로 통계 신뢰구간을 계산할 때 wafer/lot 단위의 상관을 고려한다. 그룹별 RMSE와 wafer별 결과를 함께 보고하고, 샘플 수가 많은 군이 다른 군을 가리지 않도록 그룹별 판정을 유지한다. 이들은 본 보고서에서 정의한 지표 및 통계 설계이다.

$$ e_{\rm dark}=\hat L_u(t_{\rm end})-L_u^{obs}(t_{\rm end})\quad[\mathrm{nm}], $$
$$ e_{\rm clear}=\hat t_{\rm clear}-t_{\rm clear}^{obs}\quad[\mathrm{s}]. $$

dark loss는 잔막 손실 방향을 기준으로 한다. clearance time은 미제거 상태에서는 우측 검열(>t_end)이며 60 s를 가짜 실제 완료 시간으로 넣지 않는다. 검출한계 미만의 h는 구간으로 비교한다. 시간별 계측 편향과 검출 제한의 근거 https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en. 0에 가까운 잔막에서 상대오차가 발산하는 것을 피하기 위해 % 오차보다 nm를 주판정 단위로 선정한다.

### 6.5 결과를 보기 전 합격 공차 선정

[제안] 사용 목적에서 허용 두께 오차 δ_use[nm]를 먼저 정의하고, 기기 성능이 그 공차를 확인할 수 있는지 평가한다. 실제 δ_use는 레지스트 식각 마스크 여유, 후속 공정의 불량/잔막 한계, 의사결정 분해능에서 역산해야 한다. 사용자가 해당 사양을 제공하지 않았으므로 생산용 δ_use는 not found.

단순한 독립 오차 성분 예:

$$ u_e^2=u_{\hat h}^2+u_{h^{obs}}^2+u_{\rm dig}^2+u_{\rm time\to h}^2,\qquad
 U_e=k u_e. $$

u와 U는 nm, k는 coverage factor. 공유 h0, 공통 광학 calibration, 중복 시간의 상관 성분이 있으면

$$ u_e^2=\sum_i c_i^2u_i^2+2\sum_{i<j}c_ic_j\,\mathrm{cov}(X_i,X_j), $$

c_i=∂e/∂X_i는 감도계수이다. 시간 오차가 두께로 전파되는 1차 성분은 u_time→h≈|dh/dt|u_t. 디지털화 성분은 그림을 사용할 때만 넣고, 같은 오차를 두 번 합산하지 않는다. NIST TN1297, §§5–7: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty, https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty. 모델 편향을 공차 안으로 가리기 위해 무제한으로 불확도를 늘리지 않는다. 측정 불확도와 예측 불확도, 관측 차이는 따로 보고한다.

사전 판정 예:

| 평가 | PASS | FAIL | INCONCLUSIVE |
|---|---|---|---|
| 중요 개별 두께 오차 | |e|+U_e ≤ δ_use | |e|−U_e > δ_use | 그 사이 또는 불확도 부족 |
| 그룹별 RMSE | 사전 δ_RMSE 이하 + 중요 시점 판정 만족 | 사전 정의한 위반 | 관측 누락/불확도 때문에 판단 불가 |
| dark loss | 사전 δ_dark 내이며 기능적 최소 잔막 조건 충족 | 확실한 초과 | 경계 겹침 또는 계측 한계 |
| clearance | 사전 δ_t 내 또는 동일 검열 조건 충족 | 명백한 시간 불일치 | blackout/검열 때문에 확인 불가 |
| 적용범위 | 독립 실험이 선언된 영역 내부 | 영역 외 모델을 승인하지 않음 | 레시피·계측 이력 미확정 |

표의 규칙은 제안이며 NIST 또는 NASA가 특정 반도체 공차를 의무화한다는 주장이 아니다. 예를 들어 연구 초기 임시 목표를 노광부 10 nm, dark loss 3 nm로 제안할 수 있으나 이는 설계 예일 뿐, 해당 수치의 생산 타당성 및 APEX-E 제조사 보증은 not found. 적용 전 해당 공정 책임자가 목적 기반 공차로 대체한다.

프로토콜을 데이터와 함께 commit/hash로 봉인하고, 합격 기준을 고정한 뒤 H1의 관측을 공개한다. 관측을 본 뒤 모델 변경이나 공차 변경이 발생하면 새 버전을 만들고 별도의 holdout을 구성한다. 일반 모델 신뢰도 근거: https://standards.nasa.gov/node/263; 불확도 보고: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty.

## 7. 연구 라이브러리 등록 및 증거 판정

[제안] 등록할 모델 family:

| ID | 모델/산출물 | 현재 상태 |
|---|---|---|
| S104-M0 | 상수/표 기반 R_B, h 이동 경계 | 구현 가능; 독립 실험 검증 전 |
| S104-M1 | Mack 벌크 속도, 레시피별 m 또는 dose map | APEX-E 출판 적합계수 있음; independent coefficient 여부 별도 |
| S104-M2 | M1+표면 깊이 억제, 필요시 기판 억제 | 역사적 원식과 예시 있음; 목표 DUV 독립 r0,λ_s not found |
| S104-M3 | 팽윤/반응/물질전달 모델 | 후속 후보, 독립 계수 not found |
| S104-D1~D9 | 논문/그림/원시 위치 레지스트리 | 공개 후보; raw 숫자·불확도 결측 표시 |
| S104-H1 | 신규 독립 현상 실험 | 계획만 작성, 결과 not found |
| S104-H2 | 공개 대리 검증 | 후보 지정; 독립 blind 점수 not found |

모델 계층의 원식과 실험 근거: https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf, https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf, https://lithoguru.com/scientist/litho_papers/Chris_Mack_PhD_Thesis.pdf, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852551, https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en, https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/. 각 계수에는 measured_independent / fitted_from_rate / fitted_from_thickness / illustrative / not_found 중 하나를 반드시 붙인다. Table V·VI의 적합계수는 measured_independent로 전체를 표시하지 않는다.

등록 전 최소 검토는 다음과 같다. 모델 코드에 단위 일관성, 적분 테스트, 정확한 상태 복원, event 처리, 미지원 레짐 검출을 요구한다. 물성 검증은 모델 코드 시험과 별개로 실제 독립 관측에서 판단한다. 예상 AMS 레버는 현상 시간, 현상액 농도, 온도, 공급 레시피, 노광량 및 PEB 레시피(각 공정의 소유 변수로 유지)이다. 모델에서 반응하는 변수라고 해서 실장비에서 안전하게 조절 가능한 레버라는 뜻은 아니므로 실제 장비 권한·공정 허용범위가 없는 레버는 실행하지 않는다. 이 설계는 문헌의 온도·농도 영향 https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf 및 검증 목적 https://standards.nasa.gov/node/263를 근거로 제안한 것이다.

### 7.1 조사 방법 및 미발견 항목

일반 웹 검색에서 positive photoresist dissolution rate model, Mack surface inhibition, Dill development, developer temperature normality APEX-E, in situ resist film thickness versus development time, dissolution rate monitor uncertainty, QCM exposed unexposed resist, TMAH concentration titration, SEMI resist thickness measurement 등을 교차 조사했다. 학술지/학회 저자 원고, 대학 자료, NIST/정부·표준기관 페이지를 우선했고, 기술지는 실험 후보로 별도 등급화했다. 유료 또는 렌더링 불가 자료는 확인 가능한 본문·캡션 및 공개 서지에 한정했다. 모든 논문의 그림을 직접 디지털화했다고 주장하지 않는다. 

명시적 미발견:
- 목표 APEX-E 양성 CAR의 동일 조건 노광/비노광 raw h(t) CSV 및 complete pointwise uncertainty: not found.
- 목표 재료의 독립 r_0, λ_s 및 기판 억제 계수의 측정 분포: not found.
- 실제 사용자의 레지스트 제품·공정 레시피·제조사 보증 운영창: not found(입력 미제공).
- 동일 재료에서 별도로 식별된 반응과 물질전달 상수의 완전한 세트: not found.
- APEX-E 적합 파라미터의 전체 covariance 및 측정 오차 원장: not found.
- wet thickness와 dry residual thickness를 잇는 독립 관측 모델의 목표 제품 계수: not found.
- 생산용 허용 잔막 공차와 독립 held-out 실측 결과: not found.
- 범용 현행 표준에서 규정한 단일 현상 모델과 공차: not found.

## 8. 참고문헌 및 출처 원문

1. F. H. Dill, W. P. Hornberger, P. S. Hauge, J. M. Shaw (1975). Characterization of Positive Photoresist. IEEE Transactions on Electron Devices 22(7), 445–452. IBM 서지 https://research.ibm.com/publications/characterization-of-positive-photoresist; 원문 PDF https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf.
2. C. A. Mack (1987). Development of Positive Photoresists. Journal of the Electrochemical Society 134(1), 148–152. https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf.
3. C. A. Mack (1998). Modeling Solvent Effects in Optical Lithography. PhD dissertation, University of Texas at Austin, Chapter 5. https://lithoguru.com/scientist/litho_papers/Chris_Mack_PhD_Thesis.pdf.
4. C. A. Mack, M. J. Maslow, J. Byers (1999). Effect of Developer Temperature and Normality on Conventional and Chemically Amplified Photoresist Dissolution. Proceedings of SPIE 3741, 148–160. https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf.
5. A. B. Gardiner, S. Burns, A. Qin, C. G. Willson (2001). Surface inhibition 연구. Journal of Vacuum Science & Technology B 19, p.136 ff. DOI https://doi.org/10.1116/1.1343096; 공개 PDF https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf.
6. S. Burns et al. (2001). Surface inhibition 관련 SPIE 공개 원고. https://willson.cm.utexas.edu/Research/Sub_Files/Dissolution_Studies/Files/SPIE_2001_manuscript.pdf. 정확한 개별 저자 및 서지의 추가 확인이 필요한 부분은 not found로 남기며 Gardiner 원 논문과 구분한다.
7. Ishii, Kokubo, Uenishi, Tan (1991). KrF resist dissolution 연구. Journal of Photopolymer Science and Technology 4(3), 527–537. https://www.jstage.jst.go.jp/article/photopolymer1988/4/3/4_3_527/_pdf/-char/en.
8. Sanders, R. Sooriyakumaran, R. A. DiPietro (2011). Hexafluoroalcohol-functionalized Methacrylate Monomers for Lithographic/Nanopatterning Materials. Material Matters 6(1), Fig.4. https://www.sigmaaldrich.cn/deepweb/assets/sigmaaldrich/marketing/global/documents/957/954/material_matters_v6n1.pdf. 전문 기술지 자료.
9. Wieberger, Kolb, Neuber, Ober, Schmidt (2013). Molecules 18(4), 4120–4139. https://doi.org/10.3390/molecules18044120; open full text https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/.
10. Zenk (1996). UC Berkeley Electronics Research Laboratory, Memorandum ERL-96-30, Fig.3. https://www2.eecs.berkeley.edu/Pubs/TechRpts/1996/Archive/ERL-96-30.pdf.
11. G. Vesters, D. De Simone, S. De Gendt (2017). Journal of Photopolymer Science and Technology 30(6), 675–681. https://doi.org/10.2494/photopolymer.30.675; https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en.
12. A. Rao, S. Kang, B. D. Vogt, V. M. Prabhu, E. K. Lin, W.-L. Wu, K. Turnquest, W. D. Hinsberg (2006). 193 nm resist swelling/dissolution 연구. Proceedings of SPIE 6153. NIST 공개 PDF https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852551.
13. C. A. Mack (2007). Fundamental Principles of Optical Lithography. Wiley, Chapter 7. https://doi.org/10.1002/9780470723876.ch7.
14. SEMI P26-0703, Parameter Checklist for Photoresist Sensitivity Measurement (inactive). https://store-us.semi.org/products/p02600-semi-p26-parameter-checklist-for-photoresist-sensitivity-measurement.
15. SEMI P27-96 (0703), Parameter Checklist for Resist Thickness Measurement on a Substrate (inactive). https://store-us.semi.org/products/p02700-semi-p27-parameter-checklist-for-resist-thickness-measurement-on-a-substrate.
16. Metrohm, AN-PAN-1028, TMAH 농도 공정 분석 응용 노트. https://www.metrohm.com/en_us/applications/application-notes/prozess-applikationen-anpan/an-pan-1028.html.
17. B. N. Taylor, C. E. Kuyatt, NIST Technical Note 1297, 1994 edition. §5 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty; §6 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty; §7 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty.
18. NASA (2024). NASA-STD-7009B, Standard for Models and Simulations. https://standards.nasa.gov/node/263.

## 9. 최종 권고-근거 URL 대응표

| 권고 ID | 실행 권고 | 채택/유보 판단 | 직접 근거 URL |
|---|---|---|---|
| S104-R01 | 초기 및 잔막 두께를 nm, 노광량을 mJ/cm², 현상시간을 s로 저장; 계측 위치·방식 분리 | 채택 제안 | https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf; https://store-us.semi.org/products/p02600-semi-p26-parameter-checklist-for-photoresist-sensitivity-measurement; https://store-us.semi.org/products/p02700-semi-p27-parameter-checklist-for-resist-thickness-measurement-on-a-substrate |
| S104-R02 | 노광부/비노광부의 h(t), dark loss, clearance time을 각각 평가 | 채택 제안; 실제 기기 한계 사용 | https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf; https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf; https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en |
| S104-R03 | CAR의 보호기 상태 m를 별도 입력으로 관리하고 DNQ 노광식을 전용하지 않음 | 채택 제안 | https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf; https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| S104-R04 | 상수 또는 표 기반 벌크 모델을 기준 모델 M0으로 구현 | 채택 제안 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf; https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| S104-R05 | Mack 벌크식 M1 구현, 가산 진폭과 최대 endpoint 규약 명시 | 채택 제안 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf; https://lithoguru.com/scientist/litho_papers/Chris_Mack_PhD_Thesis.pdf |
| S104-R06 | 깊이 기반 표면 억제 M2를 독립 계수 확보 후 활성화 | 조건부 채택, 목표 계수 not found | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf; https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf; https://lithoguru.com/scientist/litho_papers/Chris_Mack_PhD_Thesis.pdf |
| S104-R07 | 일정 입력에서 해석적 시간 업데이트, 변동 시 event/substep; 수치 시험과 실측 시험 분리 | 원식에서 유도한 구현 제안 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf; https://standards.nasa.gov/node/263 |
| S104-R08 | APEX-E 1999 Table V–VI를 재료 한정 벌크 계수로 등록; 평균 dark rate 구분 | 채택 제안, 독립 계수 전체 확보 아님 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| S104-R09 | 0.26 N에서 5–30°C를 초기 단일 레짐 후보로, 다른 시험점을 별도 취급 | 조건부 채택, 생산창 not found | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf |
| S104-R10 | 농도·온도별 실측 표 및 범위 밖 판정, 현상액 적정 기록 | 채택 제안 | https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf; https://www.metrohm.com/en_us/applications/application-notes/prozess-applikationen-anpan/an-pan-1028.html |
| S104-R11 | 역사적 r0·λ_s 및 베이크 계수를 DUV 생산 기본값으로 이전 금지 | 채택 제안 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf; https://lithoguru.com/scientist/litho_papers/Chris_Mack_PhD_Thesis.pdf; https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf |
| S104-R12 | 특정 용매 구배를 표면 억제의 유일 원인으로 고정하지 않음 | 채택 제안, 메커니즘 논쟁 구분 | https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf; https://willson.cm.utexas.edu/Research/Sub_Files/Dissolution_Studies/Files/SPIE_2001_manuscript.pdf |
| S104-R13 | 팽윤·기판·음성톤·유기 현상 등은 별도 모델로 판단 | 채택 제안 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852551; https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/; https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en; https://www2.eecs.berkeley.edu/Pubs/TechRpts/1996/Archive/ERL-96-30.pdf |
| S104-R14 | 공개 그래프 자료 D1–D9를 raw/figure/normalized/부적합으로 구분해 등록 | 후보 등록; 목표 raw pair not found | https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf; https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf; https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf; https://www.jstage.jst.go.jp/article/photopolymer1988/4/3/4_3_527/_pdf/-char/en; https://www.sigmaaldrich.cn/deepweb/assets/sigmaaldrich/marketing/global/documents/957/954/material_matters_v6n1.pdf; https://pmc.ncbi.nlm.nih.gov/articles/PMC6270551/; https://www2.eecs.berkeley.edu/Pubs/TechRpts/1996/Archive/ERL-96-30.pdf; https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=852551 |
| S104-R15 | 초기 기기 blackout, 관측 간격, 검출한계와 절대 불확도를 구분 | 채택 제안 | https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en; https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty |
| S104-R16 | SEMI P26·P27은 공개 체크리스트 참고로만 사용하고 현행 의무 표준이라고 하지 않음 | 채택 제안; 현재 의무 모델 표준 not found | https://store-us.semi.org/products/p02600-semi-p26-parameter-checklist-for-photoresist-sensitivity-measurement; https://store-us.semi.org/products/p02700-semi-p27-parameter-checklist-for-resist-thickness-measurement-on-a-substrate |
| S104-R17 | 독립 노광 상태, 벌크 속도, 초기 표면 속도를 분리 계측하여 모델 식별 | 채택 제안 | https://diyhpl.us/~nmz787/mems/unorganized/Dill_PosResChar.pdf; https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf; https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf; https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Gardiner_JVSTB_v19_p136_2001.pdf |
| S104-R18 | H1의 입력 이력, nm/s 단위, 평가 기준 및 모델 버전을 관측 공개 전 동결 | 신규 실험 필요; 실측 결과 not found | https://standards.nasa.gov/node/263; https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf; https://www.jstage.jst.go.jp/article/photopolymer/30/6/30_675/_pdf/-char/en |
| S104-R19 | 용도 기반 공차와 불확도 guard band로 PASS/FAIL/INCONCLUSIVE 구분 | 채택 제안; 생산 공차 not found | https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty; https://standards.nasa.gov/node/263 |
| S104-R20 | 공통 물리 엔진에는 M0/M1을 먼저 넣고 M2는 독립 검증 후 승격; AMS에는 유효 범위가 있는 레버만 노출 | 채택 제안; 목표 제품의 독립 검증 전 'validated' 금지 | https://www.lithoguru.com/scientist/litho_papers/1987_6_Development%20of%20Positive%20Photoresist.pdf; https://lithoguru.com/scientist/litho_papers/1999_88_Developer%20Temperature%20and%20Normality%20on%20Chemically%20Amplified%20Dissolution.pdf; https://standards.nasa.gov/node/263 |

