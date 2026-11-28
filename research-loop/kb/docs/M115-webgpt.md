---
id: M115-webgpt
question_id: M115
domain: manufacturing-processes
source: webgpt
title: 고로 축소 모델의 쇳물·슬래그·가스 수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — IRON_BLAST_FURNACE 행의 공정 모델·실측 연결 한계
---
# M115 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M115 연구보고서 — 고로의 축약 물질·열수지와 용선 생산량 예측

조사일: 2026-11-28. 대상: 이산시간 제조 시뮬레이터의 제선(ironmaking) 공정 어댑터. Deep Research 미사용. 일반 웹 검색으로 학술 원문, 표준 발행기관의 범위 설명, 정부 시험보고서, 공개 데이터 저장소를 조사했다.

## 0. 결론과 근거 수준

**채택 권고: 철 원소수지(필수) + C/O/H/N 수지 + Rist 방식의 2구역 축약 열수지(확장) + 용선·슬래그 재고 및 출선 지연(이산시간 상태).** 단일 비례식으로 코크스나 송풍량에서 용선 생산량을 직접 구하지 않는다. 정상상태 물질·열수지는 Rist 계열 제선 모델과 산업 고로 계산에서 널리 사용된 접근이지만, 정상상태 성립과 가스 이용률·열손실·환원 상태의 폐쇄조건은 별개다. 근거: Spanlang, Wukovits, Weiss (2020), BHM 165, 243–247, https://link.springer.com/article/10.1007/s00501-020-00963-6 ; Bailera, Nakagaki, Kataoka (2021), Open Research Europe 1:141, https://doi.org/10.12688/openreseurope.14275.1 ; Zhang, Wang, Li (2025), ISIJ International 65(2), 202–213, https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en .

- **확립:** 원소 보존, 에너지 보존, 화학양론, SI 단위 환산. 이들은 보정 계수가 아니다.
- **통상적 모델링:** 정상상태, 열적·화학적 예비영역, 간접/직접 환원 분할, 가스 이용률, 고로 내 열손실 추정, 슬래그 염기도 설정. 출처와 조건을 등록할 때에만 사용한다. 위 세 논문과 아래 각 절 참조.
- **조건부·논쟁적/미확정:** 예비영역 온도, 환원 평형 접근 정도, 열손실의 구역별 배분, 실제 조업에서 송풍·코크스·수소 변화에 따른 생산량 변화의 전달 가능성. 서로 다른 연구의 설정값이 일치하지 않으며, 이것이 보편 상수라는 근거는 없다. 특히 Hashimoto 등의 산업 동적 모델은 열손실 모델 변경에 따른 오차 변화와 일부 모델 응답 부호 문제를 보고했다. https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en
- **검증 판정:** 물리식 구현 채택 권고. 공장 독립 실측 정확도 승인 보류. 전체 입력 절대량·시각·출선 절대량·각 계기 교정 불확도가 동기화된 공개 시계열: not found. 공개된 톤당 수지와 정상상태 사례는 수지 재현용이며, 그 자체로 독립적인 생산량 예측의 합격 근거가 아니다.

### 0.1 조사 범위 및 가정

검색 주제: Rist operating diagram / blast furnace mass and heat balance / ironmaking material balance / experimental blast furnace heat balance / blast furnace time series / hot metal production validation / measurement uncertainty / iron ore and coke sampling / blast furnace slag LCI. 원문으로는 J-STAGE의 산업·수지·동적 모델 논문, Springer BHM, 미국 광산국 시험보고서를 우선했다. ISO의 공개 범위 설명은 열람했으나 유료 표준의 전체 시험 절차를 재현한 것은 아니다. Bailera 논문의 공개 색인 본문·표와 부록 안내는 확인했으나 일부 PMC/출판사 페이지 접근 차단 및 Zenodo 다운로드 제한으로 원자료 워크북을 직접 읽지 못했다. 미국 광산국 PDF는 검색 도구의 추출 본문·표를 읽었으며 해당 페이지의 스크린샷 요청은 캐시 오류로 실패했다. 따라서 원 PDF 표 시각 대조가 추가로 필요하다.

모델 대상은 일반적인 코크스 충전식 고로이다. 상부로 철원·코크스·융제, 풍구로 가열 공기·산소·미분탄 등의 보조연료가 들어오고, 용선·슬래그·노정가스·비산물과 열손실이 나가는 경계로 정한다. 가열로, 소결기, 코크스로, 가스 세정·발전, 제강 전처리는 별 공정으로 취급한다. 기본 모델은 정상적인 조업을 근방에서 변화시키는 모형이지 고로 설계, 시운전, 비상 운전 또는 안전 제어 모델이 아니다. 고로의 구역과 흐름 근거: https://link.springer.com/article/10.1007/s00501-020-00963-6 ; https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en .

이산시간 간격은 시뮬레이터에서 설정한다. 아래 상태식은 초 단위로 정의하며 30 s 같은 짧은 틱을 사용해도 정상상태 고로가 30 s 만에 반응한다고 가정하지 않는다. 서로 다른 공정의 틱과 물리 체류시간을 분리한다. 이산시간 어댑터 및 검증 판정 계약은 본 보고서의 설계 제안이며 출판 논문의 성능 주장으로 해석하지 않는다.

## 1. (a) 공정 경계와 입력·출력 측정

### 1.1 경계, 기준량 및 계측 원장

기본 경계는 고로 용기 자체이다. 열풍로에서 이미 가열된 송풍을 입력의 물질 유량과 엔탈피로 받는다. 열풍로 연료를 여기에 다시 더하지 않는다. 노정가스가 경계를 떠날 때 화학 및 현열을 보존하여 기록한다. 외부 회수 공정의 효과는 별 원장에 기록한다. 이 구분의 근거가 되는 공정별 열·물질 모델: Suzuki 등 (2015), https://www.jstage.jst.go.jp/article/isijinternational/55/2/55_340/_html/-char/en ; Spanlang 등 (2020), https://link.springer.com/article/10.1007/s00501-020-00963-6 .

본 보고서에서 kg는 질량, t는 1,000 kg의 미터톤, tHM은 용선 미터톤, kg/tHM은 **실제로 생산된 용선 질량**을 분모로 하는 원단위이다. 미국 시험자료의 net ton(nt)은 별도 표기한다. 질량유량 kg/s, 기체 몰유량 kmol/s, 에너지 MJ, 열률 MJ/s, 온도 K(표시용 °C 병기), 압력 Pa 절대압을 내부 단위로 권고한다. 모든 기체 표준체적의 기준 온도·압력·건습을 메타데이터로 보존한다.

| 측정량 | 공정 입출력 및 단위 | 계측·시료 채취 권고 | 근거 URL |
|---|---|---|---|
| 철원 투입 | 소결광·펠릿·괴광 종류별 습질량 kg, 시간, 수분 질량분율 | 장입 계량기 실측; 로트 대표시료; 건량 환산 | ISO 3082 https://www.iso.org/standard/66457.html ; ISO 3087 https://www.iso.org/standard/72159.html |
| 철 품위 | 건량 기준 총 Fe, FeO/Fe(II), SiO₂, Al₂O₃, CaO, MgO 및 기타, wt% | 총 Fe 분석과 산화상태 구분; 소결/펠릿 혼합 평균은 질량 가중 | ISO 2597-2:2019 https://www.iso.org/standard/74312.html ; ISO/TC 102 시험 카탈로그 https://www.iso.org/committee/51044/x/catalogue/ |
| 환원성 | 시험 조건별 산소 제거율 또는 환원성 지표 | 재료 시험 성적서를 보관; 고로 환원속도 계수와 동일시 금지 | ISO 4695 https://www.iso.org/standard/82818.html |
| 코크스 | kg, 수분, 회분, 휘발분, 고정탄소 및 원소 C·H·S 등 | 시료 대표성 확보; 공업분석 고정탄소와 원소분석 C를 별도 저장; CRI/CSR 보조 입력 | ISO 18283 https://www.iso.org/standard/77219.html ; ISO 17246:2024 https://www.iso.org/standard/86978.html ; ISO 18894:2018 https://www.iso.org/standard/72266.html |
| 보조연료 | PCI, 천연가스, 기타 kg/s 또는 kmol/s, 원소조성, 발열량, 수분 | 실제 주입 계량·분석; 톤당 환산값과 절대량 분리 | Zhang 등 (2025) https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en |
| 융제 | 석회석/백운석/생석회 kg, CaO·MgO·SiO₂·탄산염·수분 | 원료 상태와 강열 후 분석 상태를 구분; 탄산염의 CO₂와 열수지 반영 | ASTM C25-24 https://store.astm.org/standards/c25 ; Woolf (1985) https://stacks.cdc.gov/view/cdc/206770/cdc_206770_DS1.pdf |
| 열풍 | 실제 유량 또는 명시 기준 Nm³/s, 온도 K, 압력 Pa, O₂·N₂·H₂O 조성 | 풍량계, 온도계, 산소 및 습도 분석; 산소부화 공급을 공기량에 중복 합산하지 않음 | ISO 5167-1:2022 https://www.iso.org/standard/79179.html ; Kou 등 (2020) https://www.jstage.jst.go.jp/article/isijinternational/60/5/60_ISIJINT-2019-389/_html/-char/en |
| 용선 | 출선별 kg, 시간, 온도, Fe/C/Si/Mn/P/S 등 wt% | 출선 용기 영점·총중량 차, 출선 중 대표 시료; 분석 성적서와 출선 ID 연결 | ISO 14284:2022 https://www.iso.org/standard/77332.html ; ASTM E1806-23 https://www.iteh.eu/catalog/standards/astm/7bd0005b-23d1-4e44-989e-f7ca0f999041/astm-e1806-23 |
| 슬래그 | kg, 온도, CaO/SiO₂/Al₂O₃/MgO/FeO/S 등 wt% | 용선과 별 계량·시료; 전체 Fe 손실에 포함 | Suzuki 등 (2015) 표 3 https://www.jstage.jst.go.jp/article/isijinternational/55/2/55_340/_html/-char/en |
| 노정가스 | 유량, 압력, 온도, 건식 CO/CO₂/H₂/N₂, 수분 | 동기화된 가스 분석과 유량; 수분 및 응축 여부 기록 | Trofimov (2025) https://doi.org/10.1016/j.dib.2025.112159 ; Woolf (1985) https://stacks.cdc.gov/view/cdc/206770/cdc_206770_DS1.pdf |
| 분진·슬러지 | 경계 유출 건량 kg 및 Fe/C 등 조성 | 세정 전후의 경계 및 수분 혼입을 구분; 내부 재순환은 중복 제외 | Harvey (2020) https://www.jstage.jst.go.jp/article/isijinternational/60/6/60_ISIJINT-2019-239/_html/-char/en |
| 냉각·열손실 | 냉각수 유량 kg/s, 입·출구 온도, 외부 열유출 MJ/s | 각 회로 열량 측정; 미측정 외벽 손실은 별도 불확도·잔차 | Bailera 등 (2021) https://doi.org/10.12688/openreseurope.14275.1 ; Hashimoto 등 (2018) https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en |

ISO 5167-1의 차압 유량법은 적용되는 관로·유동 조건을 확인해야 한다. 적용범위를 벗어난 설치 보정은 ISO/TR 12767을 참조한다(https://www.iso.org/standard/85584.html). ISO 2597-2의 총 Fe 적정법 적용 농도는 30–72 mass%로 제시된다. 이는 분석법 적용 범위이지 고로가 운전 가능한 철 품위 범위가 아니다(https://www.iso.org/standard/74312.html). CRI/CSR 시험 적용 조건 역시 고로 조업 제한과 구별한다(https://www.iso.org/standard/72266.html). 위 표는 권고 계측 설계이며 특정 산업 고로에 모든 계기가 설치되었다는 뜻이 아니다.

### 1.2 기본 측정 변환

각 고체 흐름 $j$의 습량 $m_{j,w}$ [kg], 습기준 수분분율 $w_j$ [kg water/kg wet solid], 건량 $m_{j,d}$ [kg], 건량 Fe 질량분율 $x_{j,Fe}$ [kg Fe/kg dry solid]에 대하여:

$$
m_{j,d}=m_{j,w}(1-w_j),\qquad m_{j,Fe}=m_{j,d}x_{j,Fe}.
$$

혼합 철원 품위는 산술평균이 아니라

$$
x_{Fe,mix}=\frac{\sum_j m_{j,d}x_{j,Fe}}{\sum_j m_{j,d}}.
$$

수분 기준·시료 채취 근거: https://www.iso.org/standard/72159.html ; https://www.iso.org/standard/66457.html . 질량보존으로부터 직접 유도했다.

이상기체 근사에서 절대 기준압력 $p_b$ [Pa], 기준온도 $T_b$ [K], 기체 기준체적유량 $\dot V_b$ [m³/s], 압축계수 $Z_b$ [무차원], $R=8.314462618$ [Pa·m³/(mol·K)]에 대해:

$$
\dot n_g=\frac{p_b\dot V_b}{1000Z_b RT_b}\quad[\mathrm{kmol/s}],\qquad
\dot n_i=y_i\dot n_g .
$$

$y_i$는 해당 건식 또는 습식 몰분율. 원소량 계산 전에 동일 기준으로 통일한다. 건기체 수분이 $\dot n_w$ [kmol/s]이면 습식 전체 몰수는 $\dot n_{dry}+\dot n_w$이며 건기체 성분 습식 분율은 $y_{i,dry}\dot n_{dry}/(\dot n_{dry}+\dot n_w)$이다. 기체 몰수·엔탈피에 대한 열화학 데이터 및 단위 근거: NIST Chemistry WebBook https://webbook.nist.gov/chemistry/ ; https://webbook.nist.gov/chemistry/guide/ ; 유량 계측 범위 https://www.iso.org/standard/79179.html . 기준 온도·압력 미표기 체적은 임의로 Nm³로 바꾸지 않는다.

## 2. (b) 지배방정식과 공제품 배분

### 2.1 표준 참조와 모델 선택

| 자료 | 역할 및 한계 | URL |
|---|---|---|
| A. Rist, N. Meysson (1967), Journal of Metals 19(4), 50–59 | Rist 조업선의 역사적 문헌. 서지 확인; 본 조사에서 해당 원 논문의 완전한 자유 열람본 not found | https://jglobal.jst.go.jp/en/detail?JGLOBAL_ID=201602016523322380 |
| A. Spanlang, W. Wukovits, A. Weiss (2020), BHM 165, 243–247 | 물질·에너지수지 기반 Rist 모델, 가스·열 조건 | https://link.springer.com/article/10.1007/s00501-020-00963-6 |
| M. Bailera, T. Nakagaki, M. Kataoka (2021), Open Research Europe 1:141 | 수소 주입·열영역·산소 고로 등 확장 수지, 여러 문헌 사례 비교 | https://doi.org/10.12688/openreseurope.14275.1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10445826/ |
| X. Zhang, N. Wang, H. Li (2025), ISIJ International 65(2), 202–213 | 확장 Rist 수지, 온도별 열용량, 송풍/PCI/천연가스 조업 제약 | https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en |
| Y. Hashimoto 등 (2018), ISIJ International 58(12), 2210–2218 | 산업 고로의 동적 모델, 열손실 및 환원 모델의 문제와 보정 | https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en |

권고 모델은 이 자료들의 원리를 이용하되 원 논문의 모든 식을 그대로 재구현했다고 주장하지 않는다. 특히 아래의 이산시간 보존 상태, 신뢰도 플래그, 출선 처리 및 검증 계약은 시뮬레이터 구현을 위한 자체 설계이다.

### 2.2 원소 보존 — 반드시 구현하는 층

시간 간격 $\Delta t$ [s], 원소 $e\in\{Fe,C,O,H,N,Ca,Mg,Si,Al,S,Mn,P,\ldots\}$, 고로 안 원소 보유량 $S_e^k$ [kg], 질량유량 $\dot m_j^k$ [kg/s], 흐름 $j$의 해당 원소 질량분율 $x_{je}^k$ [kg/kg]라 하면,

$$
S_e^{k+1}=S_e^k+\Delta t\left(
\sum_{j\in in}\dot m_j^k x_{je}^k-
\sum_{j\in out}\dot m_j^k x_{je}^k\right).
$$

물질을 화학종으로 기록하면 화학양론 원소 행렬 $A_{ei}$ [kg element/kmol species]와 화학종 몰수 $n_i$ [kmol]를 사용하여 $S_e=\sum_i A_{ei}n_i$로 바꾼다. 반응 화학양론 행렬 $\nu_{ir}$ [kmol species/kmol reaction]에는 $A\nu=0$이 성립해야 한다. 원자량 기준: CIAAW https://www.ciaaw.org/abridged-atomic-weights.htm ; 철 https://ciaaw.org/iron.htm . 고로에서 수지를 사용하는 문헌: https://link.springer.com/article/10.1007/s00501-020-00963-6 .

정상상태에서는 $\Delta S_e=0$이고, 철원에서 나온 Fe 유량에서 슬래그·분진 등의 Fe 유출을 빼서 용선 Fe 유량을 구한다.

$$
\dot m_{HM}=
\frac{\sum_{j\in in}\dot m_jx_{j,Fe}
-\dot m_{slag}x_{slag,Fe}
-\dot m_{dust}x_{dust,Fe}
-\dot m_{other}x_{other,Fe}
-\dot S_{Fe}}{x_{HM,Fe}} .
$$

$x_{HM,Fe}>0$이며 용선 중 Fe 분율이다. 출력은 용선 전체 질량유량이며 순철 질량유량이 아니다. $\dot S_{Fe}$ [kg Fe/s]는 노내 철 보유량 변화이다. 출선량과 내부 용선 생성량을 구별할 때에는 이 식의 경계를 일관되게 선택한다(아래 2.7절).

정상상태에서 철 회수율은

$$
\eta_{Fe}=\frac{\dot m_{HM}x_{HM,Fe}}{\sum_{j\in in}\dot m_j x_{j,Fe}},\quad
\dot m_{HM}=\frac{\eta_{Fe}\sum_{j\in in}\dot m_jx_{j,Fe}}{x_{HM,Fe}}.
$$

$\eta_{Fe}$의 분모는 건 철원만이 아니라 선택한 경계에 들어오는 모든 철이다. 정상상태 회수율은 0–1이어야 한다. 과도상태에서는 이전 보유량의 방출 때문에 같은 기간의 단순 비율이 1을 초과할 수 있으므로 오류 여부를 전체 재고수지로 판정한다. 이 식은 보존식의 유도이며 보편 회수율을 제시하는 것이 아니다. 산업 자료에서 용선과 슬래그·가스 성분을 분리한 예: Suzuki 등 (2015), 표 3, https://www.jstage.jst.go.jp/article/isijinternational/55/2/55_340/_html/-char/en .

### 2.3 환원 반응과 Rist 폐쇄조건

대표 순반응(중간 산화물 단계의 합):

$$
\begin{aligned}
Fe_2O_3+3CO&\rightarrow2Fe+3CO_2\\
Fe_2O_3+3H_2&\rightarrow2Fe+3H_2O\\
FeO+C&\rightarrow Fe+CO\\
C+\tfrac12 O_2&\rightarrow CO\\
C+CO_2&\rightleftharpoons2CO\\
C+H_2O&\rightleftharpoons CO+H_2\\
CO+H_2O&\rightleftharpoons CO_2+H_2\\
CaCO_3&\rightarrow CaO+CO_2 .
\end{aligned}
$$

화학식은 선택한 순반응의 원소수지이며 모든 반응이 단일 단계에서 진행한다는 뜻은 아니다. 직접환원은 예컨대 FeO+C의 순반응으로 나타낼 수 있지만 코크스 가스화와 CO 환원 경로를 추가 계상하면 같은 탄소를 중복 소모하게 된다. 수소·탄소 환원과 열역학 처리의 근거: Bailera 등 https://doi.org/10.12688/openreseurope.14275.1 ; Spanlang 등 https://link.springer.com/article/10.1007/s00501-020-00963-6 ; 열화학 상태량 https://webbook.nist.gov/chemistry/ .

철 산화물의 공급 O/Fe 몰비(금속 철에는 0)는

$$
r_O=\frac{3n_{Fe_2O_3}+4n_{Fe_3O_4}+n_{FeO}}
{2n_{Fe_2O_3}+3n_{Fe_3O_4}+n_{FeO}+n_{Fe,metal}}.
$$

$n_i$ [kmol]는 입력 철 산화물 또는 금속 철의 양이다. FeO로 남는 손실 등은 별도로 처리한다. 순수 Fe₂O₃의 $r_O=1.5$, Fe₃O₄는 $4/3$, FeO는 1이다. 총 Fe 품위만으로는 이 값을 결정할 수 없다. 환원량 $N_{O,red}$ [kmol O]은 실제로 산화철에서 제거된 산소 원자 몰수이다. 직접환원 분율 $f_d=N_{O,red,direct}/N_{O,red}$, 수소 간접환원 분율 $f_H=N_{O,red,H_2}/N_{O,red}$, CO 간접환원 분율 $1-f_d-f_H$를 0–1 및 합 1 제약으로 둔다(분모가 양일 때). 이를 가스 출구 조성만으로 곧장 식별할 수 있다고 가정하지 않는다. 근거: Zhang 등 §2.1 및 Bailera 등 환원 구역 모델, https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en ; https://doi.org/10.12688/openreseurope.14275.1 .

가스 이용률의 정의를 고정한다.

$$
\eta_{CO}=\frac{n_{CO_2}}{n_{CO}+n_{CO_2}},\qquad
\eta_{H_2}=\frac{n_{H_2O}}{n_{H_2}+n_{H_2O}}.
$$

수증기를 포함한 동일 노정 위치의 몰수이며, 단순 지표이다. 탄산염 분해, 수성가스 전환, 외부 CO₂/H₂O 주입을 포함할 때 이 비율 자체가 광석 환원에 사용된 순반응 분율은 아니다. 분모 0이면 undefined. 혼합 가스에 대한 확장 Rist 좌표의 한 형태는 Zhang 등의 식 (10)–(17)의 정의에 따라

$$
X_A=1+\frac{n_{CO_2}+n_{H_2O}}
{n_{CO}+n_{CO_2}+n_{H_2}+n_{H_2O}},\qquad
Y_A=\frac{n_{O,iron\ oxides}}{n_{Fe}}.
$$

둘 다 무차원 몰비이다. CO/H₂의 혼합 가스 이용률은 $\eta_{CO}$와 동일하지 않다. Rist 조업선의 기울기와 위치는 유효 환원제량, 열적 예비영역, 화학 평형점 및 하부 열수지 조건을 결합하여 결정한다. 이를 단순히 kg coke/tHM와 동일시하지 않는다. 근거: https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en ; https://link.springer.com/article/10.1007/s00501-020-00963-6 .

최소 교육용 산소/탄소 폐쇄식은 추가 환원제와 수분·탄산염이 없는 제한적인 경우 다음처럼 유도할 수 있다. $C_g$ [kmol C]는 투입 탄소에서 용선 용해 탄소 및 분진 탄소를 뺀 값, $G=n_{CO}+n_{CO_2}=C_g$ [kmol], $n_{O_2,b}$ [kmol]는 송풍 산소이다.

$$
2n_{O_2,b}+N_{O,red}=(1+\eta_{CO})G.
$$

여기서는 철산화물 환원과 송풍 산소 이외의 산소 이동(예: SiO₂ 환원)도 무시했다. 따라서 이 식으로 추정한 제거산소량을 원료의 산화물 조성과 철수지에 비교할 수는 있지만, 실제 석회석·습풍·PCI 고로에 그대로 적용하면 안 된다. 일반 모델은 모든 관련 화학종에 대해 C/O/H/N 등 원소수지를 동시에 풀어야 한다. 위 식은 화학양론에서 유도했으며 Rist 계열 폐쇄조건의 개념 근거는 https://doi.org/10.12688/openreseurope.14275.1 이다.

### 2.4 열수지

각 흐름 화학종의 몰 엔탈피 $h_i$ [MJ/kmol]를 같은 기준온도 $T_0$에서 정의한다.

$$
h_i(T)=\Delta_f H_i^\circ(T_0)+
\int_{T_0}^{T}c_{p,i}(T')\,dT'
+\sum_{\ell}\Delta H_{phase,i,\ell} + h_{mix,i}.
$$

$\Delta_f H^\circ$는 생성엔탈피, $c_p$는 정압 몰열용량 [MJ/(kmol·K)], $\Delta H_{phase}$는 거쳐간 상변화 엔탈피, $h_{mix}$는 합금·슬래그 혼합 및 용해 엔탈피 기여이다. 실제 사용 가능한 상·온도 데이터로 일관되게 정의한다. 열화학 데이터 출처: NIST Chemistry WebBook https://webbook.nist.gov/chemistry/ ; https://webbook.nist.gov/chemistry/guide/ . 고로 수지의 구체적인 열항 및 열용량식: Zhang 등 §2.1, https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en .

선택한 고정 제어체적 내 에너지 $U$ [MJ]에 대해 운동·위치에너지 및 별도 축일을 무시하는 축약식을 권고한다. 축일이 무시 불가능하면 $\dot W$ [MJ/s], 경계 밖으로 한 일의 양을 양으로 정의해 빼야 한다.

$$
U^{k+1}-U^k=\Delta t\left[
\sum_{in}\dot n_i h_i(T_i)-
\sum_{out}\dot n_i h_i(T_i)+
\dot Q_{ext}-\dot Q_{loss}-\dot W
\right].
$$

$\dot n_i$ [kmol/s], $\dot Q_{ext}$ [MJ/s]는 엔탈피 유입에 포함되지 않은 외부 가열, $\dot Q_{loss}$ [MJ/s]는 냉각·환경 열손실이다. 이미 열풍을 고온 엔탈피로 포함했다면 열풍로 에너지를 이 항에 중복 포함하지 않는다. 고로 화학에너지와 제품의 열에너지를 분리한 문헌: https://www.jstage.jst.go.jp/article/isijinternational/55/2/55_340/_html/-char/en .

다른 구현 방식은 현열만 사용하고 반응열을 별도로 더하는 것이다. 반응 진행량 $\dot\xi_r$ [kmol reaction/s], 반응 엔탈피 $\Delta_rH_r$ [MJ/kmol reaction]를 사용하면 발생열은 $-\sum_r\dot\xi_r\Delta_rH_r$이다. 생성엔탈피까지 이미 포함한 첫 번째 방식과 동시에 반응열을 더하지 않는다. 연료 저위발열량(LHV)을 직접 쓰는 경우에도 경계와 기준반응을 동일하게 정의해야 한다. 근거: https://webbook.nist.gov/chemistry/guide/ ; https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en .

냉각수의 회수 열률은

$$
\dot Q_{cool}=\sum_c\dot m_{w,c}c_{p,w,c}(T_{out,c}-T_{in,c})
$$

이며 $\dot m_w$ [kg/s], $c_{p,w}$ [MJ/(kg·K)], 온도차 [K]이다. 상변화·압력 영향이 큰 회로라면 $c_p\Delta T$ 대신 엔탈피차를 사용한다. 이 값은 냉각수로 전달된 열이지 미계측 외벽 손실까지 포함하는 총열손실은 아니다. 구역별 손실의 처리 근거: https://doi.org/10.12688/openreseurope.14275.1 ; https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en .

권고 2구역: 상부에서는 가스 현열에 의한 건조·예열·간접환원, 하부에서는 직접환원·용융·용선/슬래그 가열과 풍구 반응을 묶는다. 열적 예비영역 온도 $T_R$ [K], 그 구역의 환원 평형 접근 정도 $r$ [무차원, 각 출처 정의와 매핑], 전체 열손실의 하부 배분 $\alpha_L$ [무차원] 등으로 폐쇄한다. 하부 손실 $\dot Q_{loss,L}=\alpha_L\dot Q_{loss}$, 상부는 $(1-\alpha_L)\dot Q_{loss}$이다. 정확한 구역 상태량·평형점은 선택한 Rist 변형의 정의를 따른다. 근거: Spanlang 등, Bailera 등, Zhang 등, 위 URL.

풍구 이론 연소온도 RAFT는 선택한 반응·생성물·단열 경계에서 입출구 엔탈피를 맞춰 구한다.

$$
\sum_{i\in in}\dot n_i h_i(T_i)=
\sum_{i\in raceway\ out}\dot n_i h_i(T_{RAFT}).
$$

$T_{RAFT}$는 계산되는 이론 온도이며 직접 계측된 노내 최고온도나 용선 온도와 같지 않다. $T_{RAFT}$의 하한·노정가스 온도의 하한을 설정값으로 넣을 수 있지만 해당 고로의 안전·품질 운전조건을 별도로 확보해야 한다. 근거: Zhang 등 식 (20), 그림 8, https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en .

### 2.5 슬래그와 노정가스

슬래그 성분 질량 $m_{slag,i}$ [kg]를 철원·코크스 회분·융제의 산화물 수지와 환원·휘발·비산 손실로부터 계산한다. 이성분 염기도를 사용하는 경우

$$
B_2=\frac{m_{slag,CaO}}{m_{slag,SiO_2}}.
$$

분자·분모는 같은 출선/기간의 질량이며, 분모 0이면 정의 불가이다. MgO와 Al₂O₃를 포함하는 별도 염기도 지표와 혼용하지 않는다. 슬래그 성분 수지 예: Harvey (2020), https://www.jstage.jst.go.jp/article/isijinternational/60/6/60_ISIJINT-2019-239/_html/-char/en ; Suzuki 등 표 3, https://www.jstage.jst.go.jp/article/isijinternational/55/2/55_340/_html/-char/en .

목표 $B_2$를 만족시키기 위한 석회 투입량을 구할 때 단순 모델은 추가 CaO 요구량 $B_2m_{SiO_2}-m_{CaO,already}$을 계산하고, 융제의 유효 CaO 분율로 나눈다. 석회석의 분해 CO₂, 원료 수분, MgO, 불순물 및 추가 SiO₂ 유입이 있다면 이 단일 식이 아니라 전체 수지를 다시 푼다. 음의 투입량이 나오면 원료/목표 불일치로 표시하고 임의로 염기도가 충족되었다고 기록하지 않는다. 이 계산은 염기도 정의에서 유도한 제안이다. 분석 방법 근거 https://store.astm.org/standards/c25 .

### 2.6 공제품 배분 — 물리와 환경·경제 원장의 분리

용선, 슬래그, 노정가스, 분진 및 외부 회수 에너지는 모두 경계 유출로 물리 장부에 남긴다. 이때 물질·에너지 보존에 배분계수를 곱하지 않는다. 환경 또는 경제 지표를 요청할 때에만 별도 배분 규칙을 적용한다. 세계철강협회의 LCI 방법은 시스템 확장과 슬래그 전용 방법을 설명한다. 근거: https://worldsteel.org/sustainable-steel/life-cycle-thinking/about-lca-lci/ ; https://worldsteel.org/wider-sustainability/life-cycle-thinking/methodology-for-slag-lci-calculation/ ; ISO 20915:2026 LCI https://www.iso.org/standard/89957.html (2018 판 https://www.iso.org/standard/69447.html 과 구분).

| 장부 | 제안식 | 분모·해석 |
|---|---|---|
| 총 물리 입력 | $E_{gross}=\int(\sum_{in}\dot n_i h_i+\dot Q_{ext})dt$ | 기준 상태를 명시한 물리적 입력; 화학 및 열 항 포함 여부 명시 |
| 노정가스 화학에너지 | $E_{gas,LHV}=\sum_i n_{gas,i}LHV_i$ | $n_i$ kmol, $LHV_i$ MJ/kmol; CO, H₂, CH₄ 등 해당 가연성분. 현열 별도 |
| 원단위 | $I=E/M_{HM}$ | MJ/tHM 또는 GJ/tHM; $M_{HM}>0$; 출선량 분모인지 생성량 분모인지 고정 |
| 질량 배분(선택) | $a_i=M_i/\sum_{j\in P}M_j$ | $P$는 정의된 제품 집합, 질량 기준. 가스·슬래그 포함 여부 명시 |
| 경제 배분(선택) | $a_i=p_iM_i/\sum_{j\in P}p_jM_j$ | $p_i$는 동일 시점·통화의 단위질량 가치; 분모 양수 |
| 시스템 확장(선택) | $B_{HM,net}=B_{gross}-\sum_j q_j b_{displaced,j}$ | $B$는 특정 환경 부담 또는 에너지 장부, $q_j$는 실제 대체량, $b_j$는 동일 기능 단위의 대체 부담 |

여기서 선택식들은 회계 규칙의 정의이지 고로 반응식이 아니다. 경제·질량 배분이 특정 철강 LCI 표준의 기본 방식이라는 주장은 하지 않는다. 가스가 열풍로에서 사용되었다면 물리 장부의 수출 에너지와 시스템 확장의 외부 대체 크레딧을 이중 차감하지 않는다. 가스의 대체연료, 회수효율, 슬래그의 실제 유용한 대체재 및 시장 조건은 사례별 입력이다. 고로 한 기의 일반적인 배분계수·대체계수: not found. 환경 배분 근거는 위 worldsteel/ISO 링크; 사업장 에너지·CO₂ 강도 경계의 별도 표준 ISO 14404-1:2024 https://www.iso.org/standard/88110.html 는 연간 사업장 단위이지 개별 고로의 틱당 물리식이 아니다.

### 2.7 이산시간 구현 권고: 작은 보존 상태 + 지연

고로는 개별 장입 로트가 즉시 하나의 용선 작업물로 변환되는 설비로 구현하지 않는다. 장입물의 내부 이동과 반응에 시간이 걸리고 출선은 저장·배출 사건이다. 산업 동적 모델 및 고로 내부 전달 관련 근거: Hashimoto 등 (2018), https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en ; ISIJ International 59(9) (2019), https://www.jstage.jst.go.jp/article/isijinternational/59/9/59_ISIJINT-2019-119/_html/-char/en .

다음 상태는 보고서 제안이다.

- 상부 미환원 장입 재고 $S^U$ [원소별 kg 및 엔탈피 MJ], 하부 반응·용융 대기 재고 $S^L$, 용선 저장 질량 $M_H$ [kg], 슬래그 저장 질량 $M_S$ [kg].
- 내부 에너지 $U_U,U_L$ [MJ]; 용선 성분별 질량 및 슬래그 성분별 질량, 노정가스 배출량, 누적 열손실 및 누적 물질 잔차.
- 필요하면 장입 순서를 FIFO 질량 큐 또는 보존형 구획 지연으로 표현하되, 실제 혼합·분포의 대용임을 명시한다. 체류시간 $\tau$ [s]는 독립 동특성 계측으로 보정한다.

예를 들어 구획 간 전달률은 $F_{UL}=S^U/\tau$ [kg/s]로 두고 이산 전달량은 $D^k=\min(S^{U,k},F_{UL}^k\Delta t)$로 제한한다. 원소별 조성과 동반 엔탈피를 같은 비율로 이동시킨다. 반응량은 반응물 가용량과 비음수 제약을 가진 화학양론 해를 사용한다. 이 전달식은 CSTR형 대용 모델이지 실측 고로 체류시간 분포의 보편식이 아니다.

용선 생성량률 $\dot m_{gen}^k$ [kg/s], 출선량 $D_{tap}^k$ [kg/event 또는 해당 틱 총량]에 대해:

$$
M_H^{k+1}=M_H^k+\dot m_{gen}^k\Delta t-D_{tap}^k,\quad
0\le D_{tap}^k\le M_H^k+\dot m_{gen}^k\Delta t .
$$

슬래그에 같은 구조를 적용한다. 출선 성분은 잘 혼합된 저장량에서 질량 비례 배출하는 최소 모델로 시작하고 별도 층상 모델이 필요할 경우 확장한다. 반응 구역 철수지에서 용선 생성량을 이미 유출로 잡았으면 전체 고로 경계에서 실제 출선량을 다시 처리할 때 내부 이동이 이중 차감되지 않아야 한다.

생산량 예측과 원료 요구량 역산은 다른 모드이다.

| 모드 | 독립 입력 | 계산 출력 | 제한 |
|---|---|---|---|
| 순방향 L0 | 절대 원료 유량, Fe 품위, 독립 회수율, 용선 Fe 조성 및 지연 | 용선 kg, kg/s, 출선 누적 | 열·환원 충족 여부는 별 경고; 조업 변화의 열적 생산성 예측 불가 |
| 순방향 L1 | 절대 원료/송풍/연료/융제 유량·온도·조성, 이전 상태, 구역 폐쇄조건 | 용선·슬래그·가스, 열률, RAFT, 조성, 재고 변화 | 제약 불능 및 범위 외 표시; 부족 열량을 임의 생성 금지 |
| 역산 | 목표 tHM, 목표 온도/조성 및 원료 조성 | 요구 코크스, 송풍량 등의 후보 | 목표 tHM은 이미 입력이므로 생산량 검증에 사용 불가 |
| 관측 수지 | 실측 입출력 모두 제공 | 잔차 및 추정 손실 | 수지 일치와 순방향 예측 정확도는 다름 |

모든 출력값에 입력 근거 ID, 단위, 건습, 시각, 정상/과도 상태, 모형 버전, 계수 출처, 잔차, 불확도와 applicability 플래그를 저장한다. 전체 원소수지와 에너지수지가 정합인 경우에만 출력 확정. 구간별 반응·온도 폐쇄조건을 풀 때 독립 방정식 수와 미지수 수를 확인한다. 과잉 제약은 측정 불확도를 고려한 잔차 최소화로 검사할 수 있으나, 입력이 불능일 때 임의의 비례식이나 생산량 절단으로 수지를 숨기지 않는다. 불능 또는 미식별이면 not found/invalid/out of domain을 구별한다. 원리 근거: https://link.springer.com/article/10.1007/s00501-020-00963-6 ; https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en .

## 3. (c) 출판된 계수와 조건, 적용 범위

**중요:** 아래 값은 서로 다른 고로, 정상상태 계산, 실험 및 논문 가정값을 구분한 것이다. 전 구간을 임의로 결합하여 하나의 고로에 대한 최솟값/최댓값으로 취급하지 않는다. 특히 직접환원 분율, 열손실, 열적 예비영역 온도는 실제로 독립 측정된 보편 계수라고 할 수 없다.

### 3.1 Rist·조업 설정과 보고값

| 항목 | 출판값 | 측정/계산 조건 및 판정 | 원문 URL |
|---|---|---|---|
| 열적 예비영역 온도 $T_R$ | 807.6°C, 950°C | Bailera 사례 1·2에서 채택한 서로 다른 문헌 기반 설정; 공통 실측 범위 아님 | https://doi.org/10.12688/openreseurope.14275.1 |
| 화학적 접근 정도 $r$ | 1.0, 0.92 | 같은 사례의 설정, 원문 정의로 사용; 독립 측정 분포 not found | https://doi.org/10.12688/openreseurope.14275.1 |
| 냉각/스테이브 열손실 | 500, 700 MJ/tHM | 같은 두 수지의 설정; 입력·보정과 독립된 계수로 해석 금지 | https://doi.org/10.12688/openreseurope.14275.1 |
| 하부 손실 배분 $\alpha_L$ | 0.77, 0.80 | 같은 두 사례; 모형의 구역 배분 | https://doi.org/10.12688/openreseurope.14275.1 |
| 혼합 가스 이용 지표 | 문헌 비교값 0.391, 0.373 | 사례별 CO/H₂ 결합 지표; $\eta_{CO}$와 구분 | https://doi.org/10.12688/openreseurope.14275.1 |
| 직접환원 분율 | 30.6%; 간접 69.4% | Bailera 사례 2의 계산값, 독립 반응 진행량 실측 아님 | https://doi.org/10.12688/openreseurope.14275.1 |
| 하부 모델 경계 | 930°C, 열손실 하부 몫 80% | Zhang 논문의 모형 설정; 용선 1510°C·슬래그 1520°C 조건을 포함 | https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en |
| 전체 열손실 비율 | 4.45% | Zhang 모델 설정; 독립 계측 구간 또는 원단위 계수로 전용 금지. 퍼센트 분모를 본 조사에서 독립 재구성하지 못함 | https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en |
| 조업 풍량 | 6,600–6,800 m³/min | Zhang 표 4, 상용 4,966 m³ 고로; 표의 체적 표기 그대로, 표준상태 확인 후 사용 | https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en |
| 열풍 온도·습도 | 1,200–1,240°C; 10–20 g/m³ | 동일 고로 표 4 | https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en |
| PCI·천연가스 | 100–180 kg/tHM; 0–30 m³/tHM | 동일 고로 표 4. 결과 tHM을 분모로 하는 조업 원단위 | https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en |
| 산소부화 | 4–8% | 동일 표 4의 enrichment 표기. 열풍 전체 O₂ 몰분율과 구분; 기준 확인 필요 | https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en |
| RAFT/노정 온도 하한 | 1,950°C / 110°C | Zhang 그림 8에서 선택한 시나리오 제약. 보편 안전한계 아님 | https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en |
| NG의 모델 감도 | PCI 180 kg/tHM 조건에서 NG 5 m³/tHM당 RAFT 약 18–23°C 감소, 코크스율 약 4–5.8 kg/tHM 감소 | Zhang 그림 6 등 모델 결과; 모든 고로의 인과계수 아님 | https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en |
| 환원 반응 속도 조정 | R1 속도 배율 0.10→0.15 | Hashimoto 산업 동적 모델의 특정 보정, FeO₁.₀₅ 부근 모델·시험 관계; 독립 보편 속도계수 아님 | https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en |
| 장입물 내부 이동시간 | 약 6 h | 2019 ISIJ 동적 운전 연구에서 상부→하부 전달 규모의 설명; 고로별 보정 필요 | https://www.jstage.jst.go.jp/article/isijinternational/59/9/59_ISIJINT-2019-119/_html/-char/en |

독립적으로 측정된 전 고로 공통 $\eta_{Fe}$의 통계적 범위, 열손실 $\alpha_L$의 불확도, 실제 체류시간 분포, $f_d$의 표준오차 및 이 계수들의 공분산: not found. 이 값들은 초기 시나리오·검증 후보로 사용하며 물리 엔진 기본 상수로 강제하지 않는다.

### 3.2 기체 열용량: 실제 구현 가능한 출판 상관식

Zhang, Wang, Li (2025), ISIJ International 65(2), 표 2 및 식 (9), https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en 에 제시된 형태:

$$
c_p=a+bT+\frac{c}{T^2}.
$$

$T$ [K], $c_p$ [J/(mol·K)]이며 수치상 kJ/(kmol·K)와 같다. $a$ [J/(mol·K)], $b$ [J/(mol·K²)], $c$ [J·K/mol]. 에너지 내부 단위가 MJ/kmol이면 적분값에 0.001을 곱한다.

| 기체 | $a$ | $b$ | $c$ | 출판 적용 온도 K |
|---|---:|---:|---:|---:|
| O₂ | 29.957 | 0.004184 | -167360 | 273–3800 |
| N₂ | 27.865 | 0.004268 | 0 | 273–3800 |
| H₂ | 27.280 | 0.003264 | 50200 | 273–3800 |
| CO | 28.409 | 0.004100 | -46000 | 273–2500 |
| CO₂ | 44.141 | 0.009037 | -853500 | 273–2500 |
| CH₄ | 23.640 | 0.047865 | -192500 | 273–1500 |
| H₂O | 29.999 | 0.010711 | 33500 | 273–3800 |

표 전체 출처: https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en . 이들은 논문에 수록된 열용량 상관계수이며 해당 고로에서 추정한 경험 계수가 아니다. 물성의 원 실험 불확도·계수 공분산: not found. 상관식을 적분한 현열 변화(상변화 없음):

$$
\Delta h_{sens}=0.001\left[a(T-T_0)+\frac b2(T^2-T_0^2)+c(1/T_0-1/T)\right]
\quad[\mathrm{MJ/kmol}].
$$

온도 범위를 벗어나면 클램핑하여 값을 확정하지 않는다. NIST WebBook 등 물성 출처에서 해당 상·온도 범위의 다른 식을 선택하고 기준 엔탈피 연속성을 검사한다. 예를 들어 CH₄의 1,500 K 상한을 넘어 반응 가스에 그대로 외삽하지 않는다. 근거: 위 표 및 NIST https://webbook.nist.gov/chemistry/ .

### 3.3 실패하는 운영 영역과 승격 규칙

| 조건 | 축약 모형의 위험 | 권고 | 근거 |
|---|---|---|---|
| 정상상태 가정 위반 | 장입·출선 재고 변화가 무시되어 투입 대비 생산량이 왜곡 | 재고/지연 상태 사용; 입력 이력 없이 틱별 정상상태 적용 금지 | https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en |
| 산소부화·수소·천연가스 조성이 보정 영역 밖 | 수성가스·열용량·노정 수분·환원 경로가 바뀜 | 해당 조성의 확장 Rist 또는 고급 반응 모델로 승격 | https://doi.org/10.12688/openreseurope.14275.1 ; https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en |
| 장입 분포·편류·투과성 변화·현수/슬립 | 단일 평균 가스 이용률·열손실로 공간 변화를 나타내기 어려움 | 구역 모델 또는 다차원 유동·반응 모델; 정상상태 예측 중지 | https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en ; https://stacks.cdc.gov/view/cdc/206770/cdc_206770_DS1.pdf |
| 용융/응축/상변화·슬래그 고화 | 고정 열손실과 단순 $c_p$ 식 실패 가능 | 상 엔탈피·조성 모델 및 손실 재식별 | https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en ; https://www.jstage.jst.go.jp/article/isijinternational/60/5/60_ISIJINT-2019-389/_html/-char/en |
| 고로의 기동·정지 및 급격한 변화 | 정상상태 조업선 및 경험 계수의 적용 근거 부족 | 범위 밖 플래그, 비상제어용 사용 금지, 독립 동특성 검증 | https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en |
| $T_{RAFT}$, 용선 온도, 노정 온도 등 계약 제약 위반 | 수학적으로 풀린 물질수지가 조업가능성을 보장하지 않음 | 제약 위반을 그대로 출력, 별도 조업 적합성 판정 | https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en |

보편적인 현수 시작 차압, 장입 분포 불균일성의 허용한계, 정상상태에서 과도로 전환하는 보편 수치, 상용 고로 전체에 적용할 수 있는 RAFT 또는 산소부화 운전 한계: not found. 따라서 표 3.1의 개별 사례 숫자를 안전 운전 한계로 승격하지 않는다. Hashimoto 등의 모델에서는 열손실 함수와 환원계수를 바꾸면 예측 오차가 변했고, 일부 환원제비 변화에 대한 계산 응답이 실제 거동과 정합하지 않는 문제도 보고됐다. 이는 축약 모델의 외삽이 불확실하다는 실증적 경고다. https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en .

## 4. (d) 공개 입력–출력 자료와 계측 불확도

### 4.1 자료 A — 미국 광산국 실험 고로의 실제 시험과 열 장부

P. L. Woolf (1985), U.S. Bureau of Mines, Open File Report 99-85. 원문: https://stacks.cdc.gov/view/cdc/206770/cdc_206770_DS1.pdf . 본문 표 1·2, 표 6 및 부록의 조업 표(인쇄 쪽 23–24 부근). 시험은 1964–1965년 수행된 소규모 실험 고로에 관한 것이다. 노상 지름 4 ft, 높이 19 ft 10 in, 풍구 3개, 펠릿 철원 조건. 시험 기간 가스 분석 및 유량 비교를 설명한다. 현대 상용 고로의 정상 조업 범위를 대표하지 않는다.

원료 분석(건기준; 표 1·2에서 선별):

| 원료 | 성분 | 보고 wt% |
|---|---|---:|
| 펠릿 | 총 Fe | 65.48 |
| 펠릿 | SiO₂ | 5.56 |
| 석회석 | Fe | 1.01 |
| 석회석 | CaO | 50.97 |
| 석회석 | MgO | 1.10 |
| 백운석 | Fe | 0.39 |
| 백운석 | CaO | 30.21 |
| 백운석 | MgO | 21.25 |
| 코크스 | 공업분석 고정탄소 | 89.6 |
| 코크스 | 회분 | 9.4 |
| 코크스 | 휘발분 | 1.0 |
| 코크스 | 원소분석 C | 88.6 |

표 전체 출처: Woolf 표 1–2, https://stacks.cdc.gov/view/cdc/206770/cdc_206770_DS1.pdf . 공업분석 고정탄소와 원소 C가 실제로 다르다는 사례이므로 두 필드를 분리한다.

조업 입력–출력 사례(부록에서 기준기 1·2 및 시험기 2b를 선별; 미국 원단위를 그대로 보존한다. nt는 2,000 lb의 net ton, scf는 보고서의 표준 입방피트이며 표준 온도·압력 정의 확인 전 SI 표준체적으로 환산하지 않는다):

| 항목 | 단위 | Base 1 | Base 2 | Trial 2b |
|---|---|---:|---:|---:|
| 용선 생산 | nt/day | 41.08 | 37.90 | 50.1 |
| 코크스 | lb/nt HM | 1149 | 1255 | 1249 |
| 펠릿 | lb/nt HM | 2843 | 2888 | 2883 |
| 석회석 | lb/nt HM | 230 | 261 | 237 |
| 백운석 | lb/nt HM | 137 | 213 | 236 |
| 건풍 원단위 | scf/nt HM | 50683 | 56392 | 27441 |
| 풍량 | cfm, 보고값 | 1500 | 1500 | 955 |
| 풍온 | °F | 2200 | 2200 | 130 |
| 건풍 O₂ | vol% | 20.9 | 20.9 | 44.14 |
| 습분 | gr/ft³, 보고값 | 24.4 | 25.1 | 4.4 |
| 슬래그 | lb/nt HM | 462 | 528 | 532 |
| 용선 온도 | °F | not found | 2644 | 2693 |
| 슬래그 Fe | wt% | 0.30 | 0.33 | 0.40 |
| 용선 C | wt% | 4.40 | 4.48 | 4.28 |
| 용선 Si | wt% | 1.10 | 0.97 | 0.90 |
| 용선 S | wt% | 0.026 | 0.035 | 0.107 |
| 건식 노정 CO | vol% | 23.2 | 25.9 | 38.0 |
| 건식 노정 CO₂ | vol% | 18.9 | 16.2 | 21.0 |
| 건식 노정 H₂ | vol% | 3.5 | 3.0 | 10.6 |
| 건식 노정 N₂ | vol% | 54.4 | 54.9 | 30.4 |

표 전체 출처: https://stacks.cdc.gov/view/cdc/206770/cdc_206770_DS1.pdf , 부록 조업 표. 위 CO·CO₂로 계산한 $\eta_{CO}$는 각각 0.449, 0.385, 0.356(반올림). 이는 본 보고서의 계산이며 직접환원율 실측값이 아니다. Trial 2b는 저온 산소부화/연료 시험이므로 Base 1·2와 같은 보정 영역의 사례로 사용하지 않는다. 원료 및 슬래그 수치는 실제 시험보고값이나 대부분 생산량으로 정규화되어 있다.

표 6 열수지(보고서 MBtu/nt, 여기서 M은 thousand; 동일 출처의 표 6, 인쇄 쪽 20 부근):

| 열 항목 | Base 1 | Base 2 | Trial 2b |
|---|---:|---:|---:|
| 열풍 현열 | 2376 | 2664 | 38 |
| 탄소→CO 열 | 2830 | 3163 | 3909 |
| 수성가스 항 | -522 | -600 | -52 |
| 천연가스 항 | — | — | 242 |
| 입력 합계 | 4684 | 5227 | 4137 |
| 순환원 | 621 | 609 | 322 |
| 기타 원소 환원 | 199 | 202 | 188 |
| 노정가스 현열 | 364 | 691 | 468 |
| 수분 관련 항 | 310 | 211 | 107 |
| 용선 열 | 1036 | 1138 | 1159 |
| 슬래그 열 | 356 | 416 | 439 |
| 슬래그 반응 | 174 | 178 | 172 |
| 차감으로 구한 손실 | 1624 | 1782 | 1283 |
| 출력 합계(위 항 합산) | 4684 | 5227 | 4138 |

표 6 출처: https://stacks.cdc.gov/view/cdc/206770/cdc_206770_DS1.pdf . Trial 2b의 합산 1 MBtu/nt 차이는 보고된 항의 반올림 또는 표 차이 후보이다(본 조사에서 원인 확정하지 못했다). 또한 PDF 추출 텍스트에서 부록과 본표의 일부 환원·수성가스 항 숫자가 일치하지 않는 부분이 있으므로 여기서는 표 6을 우선했다. 차감 손실로 장부를 닫는 방법은 독립 열손실 실측 검증이 아니다.

계측: 보고서에는 건조 코크스, Orsat 분석 및 산소 분석을 유량계 지시와 비교하는 과정이 기술되어 있다. 해당 분석은 약 4 h 간격이라는 시험 설명이 있으나 모든 장입/출선의 원시 시각 데이터와 개별 계기의 교정 성적서, 정량 표준불확도, 동시 측정 공분산: not found. 시험 중 현수 발생도 기술되어 있다. 이 자료는 **수지 재현과 비정상 영역 반례**로 유용하고 독립 동적 예측 정확도 합격 데이터로는 부족하다. 원문 동일 URL. PDF 추출 수치는 구현 전 원본 표와 대조할 것을 권고한다.

### 4.2 자료 B — 산업 고로 실제 조업 조건 + 계산 열수지

Mingyin Kou, Heng Zhou, Zhibin Hong, Shun Yao, Shengli Wu, Haifa Xu, Jian Xu (2020), ISIJ International 60(5), 856–864. 원문 https://www.jstage.jst.go.jp/article/isijinternational/60/5/60_ISIJINT-2019-389/_html/-char/en . 표 2: 2018년 Bayi/Baiyi Steel 고로 B 실제 생산 조건, 표 3: 이 조건을 사용한 열수지 계산.

| 변수 | 값 | 성격 |
|---|---:|---|
| 실제 용선 생산량 | 4456 t/day | 검증 대상으로 사용할 수 있는 공개 집계 결과 |
| burden | 7508 t/day | 논문 표기; 철원만인지 총장입인지 원시 계량 기록으로 확인 필요 |
| 철원 Fe | 56.20 wt% | 본문 보고 |
| 코크스 원단위 | 455 kg/t | 생산량 정규화 |
| PCI 원단위 | 101 kg/t | 생산량 정규화 |
| 코크스 C | 87.38 wt% | 본문 보고 |
| 석탄 C | 62.46 wt% | 본문 보고 |
| 송풍량 | 4198 Nm³/min | 실제 조업표 |
| 송풍온도 | 1122°C | 실제 조업표 |
| 산소부화율 | 0% | 실제 조업표 |
| 송풍압력 | 339 kPa | 절대압/게이지 확인 전 환산 금지 |
| 습분 | 5 g/m³ | 실제 조업표 |

출처 전체: 위 논문 표 2 및 본문, https://www.jstage.jst.go.jp/article/isijinternational/60/5/60_ISIJINT-2019-389/_html/-char/en .

표 3 열수지 [MJ/tHM], 계산 결과:

| 입력 | 값 | 출력/소비 항 | 값 |
|---|---:|---|---:|
| 풍구 반응 열 | 2961.83 | 직접환원 | 1246.45 |
| 고온 가스 유입 열 | 2057.26 | 탈황 | 17.53 |
| — | — | 수분 | 386.35 |
| — | — | 석탄 관련 열소비 | 397.60 |
| — | — | 용선 | 1300.00 |
| — | — | 슬래그 | 678.58 |
| — | — | 노정가스 | 441.32 |
| — | — | 분진 | 0.85 |
| — | — | 열손실 | 550.41 |
| 합 | 5019.09 | 합 | 5019.09 |

출처: Kou 등 표 3, https://www.jstage.jst.go.jp/article/isijinternational/60/5/60_ISIJINT-2019-389/_html/-char/en . 각 합은 본 보고서에서도 확인했다. 총 열량이 다른 논문의 생성엔탈피 포함 총열량과 같아야 한다는 뜻이 아니다. 이 논문 다차원 모델은 일부 용융, 비철 환원, 융제 반응을 생략하는 등 명시적 근사를 포함한다. 본문에서 계산 국부온도가 2616 K로 높게 나타나는 문제를 설명한다. 각 열 항이 독립 계측되었다는 주장이나 계기별 오차 범위: not found. 원시 시간 이력도 not found. 따라서 실제 조업표와 계산 열수지의 상태를 혼동하지 않는다.

### 4.3 자료 C — 용선·슬래그·가스 공제품 수지의 비교

Katsuki Suzuki, Kentaro Hayashi, Kohei Kuribara, Takao Nakagaki, Seiji Kasahara (2015), ISIJ International 55(2), 340–347. 원문 https://www.jstage.jst.go.jp/article/isijinternational/55/2/55_340/_html/-char/en . 표 2 투입 설정값: 소결광 1254, 기타 철원 339, 부원료 15, 코크스 385, 미분탄 112, 열풍 1045, 산소 25, 수분 27. 표에는 kg/tHM 또는 Nm³/tHM이라는 복합 헤더가 있으므로 개별 항목의 물질별 단위 정의와 가스 기준을 확인한 뒤 사용한다. 표 3은 계산값과 2007년 실적에 기반한 참조 수지를 비교한다. 2007년 원 실적 보고서 및 계기 교정 원자료: not found.

표 3(a)의 주요 물질수지 [kg/tHM, 가스 항목도 질량수지]:

| 항목 | 계산 | 참조 |
|---|---:|---:|
| 용선 합계 | 1002.14 | 1000.40 |
| 용선 Fe | 949.29 | 945.60 |
| 용선 C | 45.04 | 47.00 |
| 슬래그 합계 | 279.99 | 266.77 |
| 슬래그 MgO | 18.72 | 14.64 |
| 고로가스 합계 | 2215.14 | 2171.30 |

표 3(b)의 주요 에너지 항 [MJ/tHM]:

| 항목 | 계산 | 참조 |
|---|---:|---:|
| 용선 전체 엔탈피 관련 항 | 9620 | 9820 |
| 그중 열에너지 항 | 940 | 1118 |
| 슬래그 | 898 | 890 |
| 고로가스 | 5355 | 5277 |
| 전력 | 113 | 112 |
| 열손실 | 900 | 744 |
| 기타 | 307 | 315 |

두 표 출처: https://www.jstage.jst.go.jp/article/isijinternational/55/2/55_340/_html/-char/en . 해당 문헌의 에너지 경계와 화학·열·압력 에너지 구분을 유지한다. 전력 항이 포함된 이 표를 고로 용기의 단순 반응열 표와 동일시할 수 없다.

참조값 기준 상대 차이를 본 보고서에서 계산하면 슬래그 합계 +4.96%, MgO +27.87%, 열손실 +20.97%이다. 총량 비교가 양호하더라도 모든 개별 물성·열 항이 동일 정확도로 검증된 것은 아니다. 출력 용선 1 t 근방에 이미 정규화된 수지이므로 생산량 독립 검증에는 사용하지 않는다. 수지·공제품 분리·구현 단위 회귀시험에 적합하다.

### 4.4 자료 D — 대표 유럽 철원 및 슬래그 물질수지

L. D. D. Harvey (2020), ISIJ International 60(6), 1159–1171. 원문 https://www.jstage.jst.go.jp/article/isijinternational/60/6/60_ISIJINT-2019-239/_html/-char/en . 표 2는 IEA 2013 자료의 표 D2/D4/D6 등을 토대로 만든 대표 사례이다. 이는 개별 고로의 시계열 원시 실측이 아니다.

| 입력 [kg/tHM] | 값 | 고체/액체 출력 [kg/tHM] | 값 |
|---|---:|---|---:|
| 괴광 | 125 | 미립분 | 20 |
| 펠릿 | 352 | 분진 | 15 |
| 소결광 | 1120 | 슬러지 | 4 |
| 코크스 | 355 | 슬래그 | 308 |
| PCI | 152 | 용선 | 1000 |
| 석영 | 11 | — | — |
| 석회석 | 13 | — | — |
| 합계 | 2128 | 합계 | 1347 |

출처: Harvey 표 2, https://www.jstage.jst.go.jp/article/isijinternational/60/6/60_ISIJINT-2019-239/_html/-char/en . 원문 총출력은 1346으로 표기되어 있으나 위 표시된 성분을 합산하면 1347이다. 반올림 또는 표 자체 차이로 보고하고 원본을 확인한다. 가스·송풍이 포함되지 않은 부분 수지에 2128−1347을 물질수지 오류로 판정하거나 임의로 전량 노정가스 질량으로 채우지 않는다. 계측기 오차·실험 시각 이력: not found.

### 4.5 자료 E — Rist 확장 모델의 비교 데이터 및 계산 재현성

Bailera, Nakagaki, Kataoka (2021), Open Research Europe 1:141. https://doi.org/10.12688/openreseurope.14275.1 ; 공개 본문 https://pmc.ncbi.nlm.nih.gov/articles/PMC10445826/ ; 부록 및 워크북 안내 https://zenodo.org/records/5676570 ; 별 비교 자료 저장소 https://zenodo.org/records/5637581 .

원문의 표 3 및 사례 비교, 부록 A–D(하부 열, 석탄 분해, 상부 열, 풍구 연소)의 데이터 위치를 사용한다. 공개 저장소의 설명은 확인했으나 워크북 바이트를 열어 수치·셀 주소를 검증하지 못했다: not found.

| 원료 사례의 예 [kg/tHM] | 사례 1 | 사례 2 |
|---|---:|---:|
| 철원 총량(논문 표기) | 2276.4 | 1558 |
| Fe₂O₃ | 947.4 | 1146.9 |
| FeO | 357.3 | 187.3 |

출처: 위 DOI, 표 3. 다른 자료의 광석 총량과 직접 비교하기 전에 철원 범주와 포함 성분을 확인한다. 논문은 사례의 문헌 결과와 계산을 비교하고 대체로 낮은 차이를 보고했으나 비교 조건의 일부는 가정이다. 사례 2에서 직접환원 30.6%, 코크스율 차이 약 2.1% 등의 보고값도 있으며, 보정하지 않은 비교에서는 일부 풍구 이론 온도에 더 큰 차이가 나타난다. 논문의 비교 성능을 용선 생산량에 대한 실측 held-out 오차라고 전용하지 않는다. 계수 추정과 계기 교정의 독립 자료: not found.

### 4.6 자료 F — 실제 시간별 자료의 후보와 결정적인 결측

Vladimir Borisovich Trofimov (2025), Data in Brief 63, 112159, https://doi.org/10.1016/j.dib.2025.112159 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12557490/ ; 데이터 https://data.mendeley.com/datasets/6d7jbc7tb5/1 .

공개 데이터의 메타데이터·논문 표에는 2013-01-01~2016-05-18 시간별 관측 29,602건 및 별도 고로 상태 라벨 자료 200건이 보고되어 있다. 설비는 2,000 m³, 명목 생산능력 4,500 t/day인 고로로 설명되어 있다. 명목 능력은 실측 용선 생산 시계열이 아니다. 표 3의 센서 범위를 선별하면 다음과 같다.

| 센서/변수 | 공개 범위 | 해석 |
|---|---|---|
| SITRANS P DS III 7MF4433, 송풍 | 0–5000 m³/min | 센서/측정범위 |
| 산소 유량 | 0–40000 m³/h | 센서/측정범위 |
| TPR30/6, 열풍온도 | 0–1800°C | 센서/측정범위 |
| Ultramat 6, CO₂ | 0–30% | NDIR 분석 범위 |
| Calomat 6, H₂ | 0–15% | 분석 범위 |
| 열풍 압력 | 0–4 kgf/cm² | 보고 단위 범위 |

표 전체 출처: Trofimov 논문 표 3, https://doi.org/10.1016/j.dib.2025.112159 . 실제 설치 정확도, 계기 교정 결과, 시간별 원료 절대질량과 출선 절대질량의 동시 기록: not found. 공개 파일 전체를 이번 조사에서 다운로드하여 열 목록·행을 재검산하지 못했다. 원시 시간 데이터가 있는 점에서 센서·Si 성분 예측 모듈 및 조업 상태 검증 후보는 되지만, 핵심 목표인 용선 질량의 독립 검증에는 적합성이 확인되지 않았다.

### 4.7 자료 G — 상용 대형 고로 및 동적 검증 참고

Zhang 등 (2025), 표 4 및 그림 5: 4,966 m³ 상용 고로의 일 평균 조업 조건 및 계산 코크스율 비교. 저자들은 비교 오차가 3% 미만인 결과를 제시하지만 이는 해당 논문의 코크스율 비교이며 본 보고서의 순방향 용선 생산량 held-out 검증은 아니다. 원시 전체 일별 입력·출선량 파일 및 교정 불확도: not found. https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en .

Hashimoto 등 (2018), 그림 5, 6, 13 등을 포함하는 실제 조업 기간 비교: 환원 및 열손실 모델을 개선한 동적 결과와 기존 모형 오차 비교를 제시한다. 저자 보고의 RMSE 개선은 해당 개선 절차의 비교이며 독립적으로 잠긴 새로운 공장 시험을 본 조사에서 재현한 것은 아니다. 디지털 절대질량 입출력 이력과 측정불확도: not found. https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en .

### 4.8 계측 불확도: 공개 센서 범위와 실제 오차를 구분

권위 있는 방법론: JCGM 100:2008, Evaluation of measurement data — Guide to the expression of uncertainty in measurement (GUM), https://www.bipm.org/en/doi/10.59161/jcgm100-2008e .

관측 벡터 $\mathbf z$에 대해 유도값 $g(\mathbf z)$의 선형화 표준불확도는

$$
u_g^2=J\Sigma_zJ^\top,\qquad J_i=\frac{\partial g}{\partial z_i}.
$$

$\Sigma_z$는 입력 불확도의 공분산행렬이며 단위는 각 변수 단위의 곱이다. 독립 성분만이라면 제곱합으로 줄일 수 있다. 예를 들어 건량 $m_d=m_w(1-w)$에 대해

$$
u_{m_d}^2=(1-w)^2u_{m_w}^2+m_w^2u_w^2
-2m_w(1-w)\operatorname{cov}(m_w,w).
$$

Fe 입력량 $m_{Fe}=m_dx_{Fe}$의 불확도는 같은 방식으로 전파한다. 용선량에 대해서는 $\eta_{Fe},m_{Fe},x_{HM,Fe}$의 공동 불확도를 전파하고, 용선량을 별도로 계량한 실측 오차를 포함한다. 시간 합산 시 계량기의 영점·교정 편향은 여러 틱에서 상관될 수 있으므로 독립 랜덤오차처럼 평균으로 제거하지 않는다. GUM 원칙에서 유도한 적용식이다.

| 측정 채널 | 필요한 불확도 자료 | 이번 공개 사례에서 확보 여부 |
|---|---|---|
| 장입/연료 계량 | 교정편향, 반복성, 영점, 수분 표본오차, 시각 동기 | not found |
| 송풍 유량·산소 | 설치 상태, 표준상태 보정, 압력·온도·조성 교정 | 센서 범위·시험 방법 일부, 정량 불확도 not found |
| 노정가스 분석 | 조성 검교정, 건습 기준, 시료 채취 지연, 유량과 공분산 | 시험·기종 일부, 정량 불확도 not found |
| 출선 질량·온도 | 중량계 교정, 용기 잔류/슬래그 혼입, 온도계 위치·교정 | not found |
| 성분 분석 | 채취 대표성, 분석 반복성, 표준물질, 시간 매핑 | 표준 시험 범위 일부, 조업 데이터별 불확도 not found |
| 냉각열·벽손실 | 유량·차온 오차와 보정, 미측정 손실, 잔차 항 | 계산 또는 차감 손실 일부, 독립 전 항 실측 불확도 not found |

근거: JCGM 위 URL, Woolf https://stacks.cdc.gov/view/cdc/206770/cdc_206770_DS1.pdf , Trofimov https://doi.org/10.1016/j.dib.2025.112159 , Kou https://www.jstage.jst.go.jp/article/isijinternational/60/5/60_ISIJINT-2019-389/_html/-char/en . 제조사 데이터시트의 정확도가 있더라도 현장 설치 상태의 종합 불확도 대신 사용하는 것은 별도 가정으로 기록한다.

## 5. (e) 보류 검증(held-out validation) 계약

### 5.1 공개 사례로 가능한 시험과 불가능한 시험

원하는 것은 고로 입력 이력이 주어지면, 목표 용선 생산량을 미리 알려주지 않아도 예측하는 순방향 시험이다. 위 공개 사례들은 대부분 tHM을 분모로 쓴다. 예를 들어 $r_c$ [kg coke/tHM]가 실제 생산량 $Y$ [tHM/day]로 정규화된 값이면 $r_cY$로 연료 절대량을 재구성하는 순간 검증 정답을 입력에 사용하게 된다. 이것은 정의에서 따르는 논리적 정보 누설이다.

**후보 H-public (Kou, 2020, 표 2):** 보고 풍량 4198 Nm³/min, 열풍 1122°C, 산소부화 0%, 습분 5 g/m³, 철원 Fe 56.20%, 보고 burden 7508 t/day 조건을 일정하다고 두는 24 h 대표 정상상태 시나리오를 작성할 수 있다. 일정 조건 24 h는 제안 재현 조건이지 논문의 실제 시간별 원시 이력이 아니다. 철원 유량 범주, 코크스/PCI 절대량과 기타 원료, 초기 재고·가스와 손실 조건은 원 데이터 관리자가 제공해야 한다. 공개된 4456 t/day를 목표 관측으로 등록할 수 있지만 이미 보고서에서 열람했으므로 진정한 미열람 시험은 아니다. 455/101 kg/t를 이 생산량으로 곱하여 입력을 만들지 않는다. 출선량 관측 오차는 t/day 및 kg/24 h로 기록한다. 근거: https://www.jstage.jst.go.jp/article/isijinternational/60/5/60_ISIJINT-2019-389/_html/-char/en .

현재 H-public의 상태: **공개 재현 시험 후보, 블라인드 생산량 검증 불충분.** 시간 이력·불확도 및 정규화하지 않은 연료 투입 자료: not found. 임의로 실측 입력을 만들거나 성능 결과를 보고하지 않는다.

Woolf의 Base 1·2에 대해서도 실제 풍량·풍온 차이를 가진 공개 사례를 분리할 수 있으나 원료의 절대 이력과 초기 상태가 동일하게 필요하다. Trial 2b는 산소부화 저온풍이라는 변경 조건의 외삽 스트레스 시험이다. https://stacks.cdc.gov/view/cdc/206770/cdc_206770_DS1.pdf . 
Suzuki 및 Harvey 수지는 단위·물질 장부 회귀시험에 배정하고, Trofimov 자료는 독립 열/가스/Si 동특성 추가 시험 후보로 배정한다. https://www.jstage.jst.go.jp/article/isijinternational/55/2/55_340/_html/-char/en ; https://www.jstage.jst.go.jp/article/isijinternational/60/6/60_ISIJINT-2019-239/_html/-char/en ; https://data.mendeley.com/datasets/6d7jbc7tb5/1 .

### 5.2 진정한 미열람 생산량 시험 H-new — 사전 등록안

검증 원칙의 계측 부분은 GUM https://www.bipm.org/en/doi/10.59161/jcgm100-2008e 을 따르고, 산업 고로 동적 자료의 필요성은 https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en 을 참고한다. 아래 기간·판정 방식은 제조 시뮬레이터에 대한 본 보고서의 제안이며 발표된 합격 결과가 아니다.

| 계약 항목 | 사전 고정할 내용 |
|---|---|
| 분리 | 한 고로의 앞선 기간으로 계수 보정; 다음 연속 72 h 블록의 용선·슬래그·온도·가스 출력은 별 담당자가 봉인. 무작위 행 분할 금지. 다른 조업 상태 또는 고로 외부 검증은 추가 시험으로 분리 |
| 시간 | UTC 또는 고정 시간대 타임스탬프. 72 h는 제안 평가 길이이며 산업 표준이 아님. 평가 전 초기화 구간은 사전 보정된 전달·열응답 시간 및 재고 식별에 맞춰 확정; 24 h 초기화는 예시일 뿐 충분성 보장 없음 |
| 실제 입력 이력 | 장입 시각별 종류·건량·Fe/FeO/산화물, 코크스/PCI/가스 절대량, 융제 절대량, 열풍·산소의 절대 유량·조성·습도·온도·압력, 냉각 조건, 모델이 실제 운전 레버로 받는 출선 계획(실제 결과량 금지) |
| 입력 금지 | 테스트 기간의 실제 tHM을 분모로 계산된 원단위, 실제 가스·용선·슬래그 출력, 사후 수정된 계수, 목표 관측에서 역산한 열손실/회수율 |
| 초기 조건 | 시작 전 재고 및 온도 추정법, 허용 범위 및 초기화 절차 고정. 테스트 결과로 초기 상태 보정 금지 |
| 예측 | 24 h별 용선 출선 질량 [t], 72 h 누적 질량 [t], 출선 시각·개별 질량 [s, kg]은 별 추가 지표; 용선 C/Si [wt%]와 온도 [°C], 슬래그 질량 [t], 노정가스 CO/CO₂ [%]도 모델 범위에 포함된다면 동시 예측 |
| 계수 고정 | 데이터·모델·계수·단위 변환·시나리오·이산화 간격·초기 상태 알고리즘과 허용오차를 해시/버전으로 등록. 결과 공개 전 예측 파일 봉인 |
| 측정 | 용선 출선 계량의 교정 및 대표성 불확도, 기간 경계의 출선 중복 방지. 관측마다 독립 ID 부여 |
| 판정 | 아래 5.3–5.4절의 공정 사용 목적 기반 허용오차와 불확도 규칙; 정상범위 밖 사례는 별도 평가, 결측·불능을 제외하여 합격률 부풀리기 금지 |

이 계약에서 실제 아직 보지 않은 절대 원료·송풍·출선 시계열의 공개 다운로드: not found. 데이터 확보 전 H-new를 실행하거나 합격 처리하지 않는다.

### 5.3 예측량과 오차 단위

$Y_j$ [tHM]는 사전 고정한 평가창 $j$의 실측 출선량, $\widehat Y_j$ [tHM]는 예측 출선량, $n$은 유효한 평가창 개수, $T_j$ [day]는 기간 길이이다.

$$
e_j=\widehat Y_j-Y_j \quad[\mathrm{tHM}],\qquad
MAE=\frac1n\sum_j|e_j|,\quad
RMSE=\sqrt{\frac1n\sum_j e_j^2}.
$$

$$
Bias=\frac1n\sum_j e_j,\qquad
RE_{total}=100\frac{\sum_j\widehat Y_j-\sum_jY_j}{\sum_jY_j}\quad[\%].
$$

$$
e_{rate,j}=\frac{e_j}{T_j}\quad[\mathrm{tHM/day}].
$$

MAE/RMSE/Bias는 tHM, 상대 누적오차는 실제 총용선량이 양수일 때만 정의한다. 각 창의 오차에 추가해 총기간의 오차를 검사하며, 오차 부호 상쇄로 개별 일의 실패를 숨기지 않는다. 조성은 wt% 차(percentage point), 온도는 °C 또는 K 차, 가스 분율은 vol% 차, 에너지는 MJ 또는 GJ/tHM(실제 양의 용선 분모 명시)로 비교한다. 평가 결측수와 범위 외 수를 별도로 기록한다.

수지 잔차의 독립 구현 검증은 별 항목이다.

$$
R_e=S_{e,end}-S_{e,start}-M_{e,in}+M_{e,out}\quad[\mathrm{kg}],
$$

$$
R_E=U_{end}-U_{start}-E_{in}+E_{out}-Q_{ext}+Q_{loss}+W
\quad[\mathrm{MJ}].
$$

$M_{e,in/out}$는 기간 적분 원소 유입·유출 질량, $E_{in/out}$는 기간 적분 엔탈피, $Q_{ext},Q_{loss},W$는 기간 적분된 외부 가열·손실·축일이다. 정규화가 필요하면 $|R_e|/\sum M_{e,in}$ 등의 양의 분모를 명시하고, 입력이 0인 경우 절대 잔차를 사용한다. 이 식과 오차 지표들은 본 보고서에서 정의한 평가 지표이다. 수지가 정확히 닫히도록 내부 보정된 데이터에서 잔차가 0이라는 사실만으로 실제 생산량을 맞췄다는 뜻은 아니다.

### 5.4 사전 허용오차와 합격 기준

절대 허용오차 $T_{use}$ [tHM]는 예측의 사용 목적에서 먼저 정한다. 예를 들어 해당 평가창에서 후속 공정의 완충재고 중 예측오차에 배정할 수 있는 질량이 $B$ [tHM]이면 계약상 누적오차 허용량을 $T_{use}\le B$로 할당한다. 평가 길이 $D$ [day]에 대한 평균률 기준은 $T_{use}/D$ [tHM/day]이다. 구체적 공장 완충재고 및 운영상의 허용량: not found. 따라서 본 보고서에서 1%, 3% 또는 5%를 보편 합격선으로 선정하지 않는다.

측정과 예측 불확도의 비교는 GUM 원리(https://www.bipm.org/en/doi/10.59161/jcgm100-2008e)로 정의한다. 잔차 $E=\widehat Y-Y$의 결합 표준불확도는

$$
u_{val}^2=u_{\widehat Y}^2+u_Y^2-2\operatorname{cov}(\widehat Y,Y).
$$

$u_{\widehat Y}$는 잠금 전 결정한 입력·초기조건·계수·수치 불확도 전파치, $u_Y$는 관측 표준불확도이며 둘 다 tHM이다. 모델 구조 편향을 임의로 크게 만든 불확도로 감추지 않는다. 사전에 선택한 포함인자 $k$와 $U_{val}=ku_{val}$를 사용한다. $k=2$를 쓰는 경우에도 분포·자유도 조건에 따른 포함확률을 확인하고 이를 자동으로 정확한 95%라고 주장하지 않는다.

권고 판정은 다음과 같이 보수적으로 정의한다(본 보고서의 제안).

- 합격: $|E|+U_{val}\le T_{use}$.
- 불합격: $|E|-U_{val}>T_{use}$.
- 그 사이: 불확정; 추가 계측 또는 데이터 확보.
- $T_{use}$ 또는 $U_{val}$의 근거가 없으면 합격 판정 보류. 보존 위반, 비음수 위반, 입력 누설, 선언한 영역 밖을 성능 합격으로 세지 않는다.

숫자 예시(현장 자료가 아닌 가상 계약): 평가창 24 h에서 완충재고 중 100 t를 허용오차로 배정하고, $U_{val}=20$ t라면 $|E|\le80$ t일 때 합격, $|E|>120$ t일 때 불합격, 나머지는 불확정이다. 100 t와 20 t는 식의 작동을 설명하기 위한 값이며 산업 권고 범위가 아니다.

허용오차 및 검증창은 실측 결과를 본 뒤 변경하지 않는다. 변경 시 새 버전의 모델·계약과 새로운 held-out 시험을 등록한다. 데이터와 판정의 이러한 독립성은 본 연구의 구현 계약이다.

## 6. 라이브러리 등록 및 검증 단계

등록 이름 예: BF_REDUCED_BALANCE_V1. 공정별 어댑터에는 입력 로트/연료/가스/냉각과 용선/슬래그/노정가스의 포트를 선언한다. 화학양론·열화학·시간 적분은 공통 엔진에서 재사용할 수 있지만 고로별 환원·열폐쇄조건과 적용 영역을 공정 계수 세트로 둔다. 이 구현 구조는 본 보고서의 설계 결정이다.

| 항목 | 등록할 값 | 현재 증거 상태 |
|---|---|---|
| mass_balance | 원소수지 행렬, 단위, 재고 보존 | 확립 원리; 구현 단위시험 필요 |
| heat_balance | 공통 엔탈피 기준, 물성식, 상변화, 열손실 | 문헌식 있음; 독립 열손실 데이터 부족 |
| reduction_closure | 철산화물, 가스 이용률, 2구역 모델, Rist 정의 | 정상상태 문헌 근거; 계수는 조건부 |
| dynamic_state | 보존형 전달/출선 상태, 지연, 에너지 저장 | 설계 제안; 독립 전달시간 실측 부족 |
| coproduct_ledger | 용선·슬래그·가스·분진 및 회수 별도 | 물리 수지 확립; 환경 배분 별 규칙 |
| evidence_dataset | 자료 A–G의 URL·표·단위·성격·불확도 | 원문 확인 범위와 결측 표시 |
| validation | 잠근 입력/계수/관측, 용선 질량·온도·조성·가스 오차 | H-public 재현 후보; H-new 미실행 |
| domain | 고로 ID, 조성·온도·풍량 및 조업 상태 | 논문 사례 조건 있음; 보편 한계 not found |

권고 시험 순서:

1. 원자량/화학양론 행렬, 단위·수분 변환, 음수 및 분모 0 처리, 내부 전달량 보존 시험.
2. 동일 초기 상태에서 분할 틱과 연속 틱의 물리적 적분 오차 비교 및 상태 저장·복원 시험.
3. Woolf 표 6, Kou 표 3 및 Suzuki 표 3의 각 경계를 유지한 수지 회귀시험. 계산값과 실측값의 출처 유형을 별 표시.
4. 고로별 독립 측정으로 회수율·손실·환원 폐쇄조건·지연을 보정. 해당 범위 외에서는 경고 또는 모델 승격.
5. H-new로 실제 출선량의 사전등록 검증. 통과 전에는 공정 계획용 추정 모델로만 취급하고 생산량 정확도 승인 표시 금지.

위 시험 단계는 구현 제안이다. 근거 원리는 Rist 수지 https://link.springer.com/article/10.1007/s00501-020-00963-6 , 동적 모델 https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en , 불확도 https://www.bipm.org/en/doi/10.59161/jcgm100-2008e 이다.

## 7. 자료 접근 한계 및 미확인 목록

- Rist와 Meysson 원 논문 전체 공개 원문: not found. 대신 서지 및 후속 공개 Rist 계열 논문을 읽고 모델 원리를 확인했다.
- 각 ISO/ASTM 유료 표준의 상세 시료량·시험 정밀도·교정 절차: 공개 범위 페이지에서 확인 가능한 부분 외에는 not found.
- Woolf 원 보고서 표의 스크린샷 시각 대조: 도구 캐시 오류로 not found. 본문/표 추출 텍스트를 사용했으며 표 간 차이를 기록했다.
- Bailera 및 Trofimov 원시 워크북의 전체 다운로드 및 각 열/셀 독립 검산: not found. 색인 본문, 논문 표, 저장소 메타데이터를 근거로 사용했다.
- 공개된 산업 자료의 절대 투입–출선 질량, 시각, 노내 재고, 기체/슬래그/열 전 항 및 계기 불확도를 함께 제공한 동기화 데이터: not found.
- 범용 고로의 독립 측정 Fe 회수율·직접환원 분율·열손실/구역 분배·지연 계수의 공분산과 보편적인 조업 한계: not found.
- 실제 미열람 용선 생산량 예측 오차 및 합격 결과: not found. 본 조사에서는 모델 실행이나 데이터 보정·독립 검증을 수행하지 않았다.

결론적으로 **물질·에너지 보존은 확립된 기반**, **Rist 2구역 수지와 운전 지표는 조건을 명시해 채택할 모형**, **독립적인 용선 생산량 예측 정확도는 보류**라는 세 판정을 분리한다. 고로의 산출물을 단일 철 생산량만으로 축약하더라도 실제 유틸리티, 슬래그·가스 공제품, 손실, 저장 및 불확도를 폐기해서는 안 된다.

## 8. 최종 권고–출처 대응표

| ID | 권고 및 판정 | 직접 근거 URL(전체 주소) |
|---|---|---|
| M115-R01 | Fe 및 전 원소 보존을 최소 모델로 채택; 산화물 환원은 원자수지 행렬로 정의 | https://www.ciaaw.org/abridged-atomic-weights.htm ; https://link.springer.com/article/10.1007/s00501-020-00963-6 ; https://doi.org/10.12688/openreseurope.14275.1 |
| M115-R02 | 철원별 대표 시료·수분·건량·Fe/산화상태 분석을 독립 입력으로 저장 | https://www.iso.org/standard/66457.html ; https://www.iso.org/standard/72159.html ; https://www.iso.org/standard/74312.html ; https://www.iso.org/committee/51044/x/catalogue/ |
| M115-R03 | 코크스 원소 C와 공업분석 고정탄소 분리, 환원성·CRI/CSR은 별도 재료 특성 | https://www.iso.org/standard/77219.html ; https://www.iso.org/standard/86978.html ; https://www.iso.org/standard/72266.html ; https://www.iso.org/standard/82818.html ; https://stacks.cdc.gov/view/cdc/206770/cdc_206770_DS1.pdf |
| M115-R04 | 융제의 탄산염 분해·슬래그 조성 수지와 염기도를 구현 | https://store.astm.org/standards/c25 ; https://www.jstage.jst.go.jp/article/isijinternational/60/6/60_ISIJINT-2019-239/_html/-char/en |
| M115-R05 | 열풍의 유량 기준 상태·온도·O₂·습도 및 시각을 절대량으로 기록 | https://www.iso.org/standard/79179.html ; https://www.iso.org/standard/85584.html ; https://doi.org/10.1016/j.dib.2025.112159 |
| M115-R06 | 용선·슬래그 실측량, 출선별 조성·온도와 시료 대표성 기록 | https://www.iso.org/standard/77332.html ; https://www.iteh.eu/catalog/standards/astm/7bd0005b-23d1-4e44-989e-f7ca0f999041/astm-e1806-23 ; https://www.jstage.jst.go.jp/article/isijinternational/55/2/55_340/_html/-char/en |
| M115-R07 | Rist 상하부 물질·열수지와 CO/H₂ 환원 조건을 L1으로 채택, 계수 독립 측정 전 조건부 | https://jglobal.jst.go.jp/en/detail?JGLOBAL_ID=201602016523322380 ; https://link.springer.com/article/10.1007/s00501-020-00963-6 ; https://doi.org/10.12688/openreseurope.14275.1 ; https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en |
| M115-R08 | 물성 온도 범위와 공통 생성엔탈피 기준 사용; 발열량·반응열 이중 계상 방지 | https://webbook.nist.gov/chemistry/ ; https://webbook.nist.gov/chemistry/guide/ ; https://www.jstage.jst.go.jp/article/isijinternational/65/2/65_ISIJINT-2024-297/_html/-char/en |
| M115-R09 | 정상상태 한계, 재고·지연·열응답과 출선 사건을 분리; 고로 외삽은 경고 또는 승격 | https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en ; https://www.jstage.jst.go.jp/article/isijinternational/59/9/59_ISIJINT-2019-119/_html/-char/en ; https://stacks.cdc.gov/view/cdc/206770/cdc_206770_DS1.pdf |
| M115-R10 | 물리 공제품 원장과 환경/경제 배분을 분리; 가스 회수의 이중 차감 방지 | https://worldsteel.org/sustainable-steel/life-cycle-thinking/about-lca-lci/ ; https://worldsteel.org/wider-sustainability/life-cycle-thinking/methodology-for-slag-lci-calculation/ ; https://www.iso.org/standard/89957.html ; https://www.iso.org/standard/88110.html |
| M115-R11 | 실제 시험·실제 조업 조건·계산 수지·대표 데이터의 유형을 구분해 회귀시험 | https://stacks.cdc.gov/view/cdc/206770/cdc_206770_DS1.pdf ; https://www.jstage.jst.go.jp/article/isijinternational/60/5/60_ISIJINT-2019-389/_html/-char/en ; https://www.jstage.jst.go.jp/article/isijinternational/55/2/55_340/_html/-char/en ; https://www.jstage.jst.go.jp/article/isijinternational/60/6/60_ISIJINT-2019-239/_html/-char/en ; https://zenodo.org/records/5676570 ; https://zenodo.org/records/5637581 |
| M115-R12 | 계측기 범위를 오차로 오인하지 말고 공분산 포함 불확도 확보 | https://www.bipm.org/en/doi/10.59161/jcgm100-2008e ; https://doi.org/10.1016/j.dib.2025.112159 ; https://data.mendeley.com/datasets/6d7jbc7tb5/1 |
| M115-R13 | 실제 독립 생산량 검증을 위해 절대량 입력·시각·출선 실측을 잠그고 사전 허용오차 적용; H-new 미실행 | https://www.jstage.jst.go.jp/article/isijinternational/60/5/60_ISIJINT-2019-389/_html/-char/en ; https://www.jstage.jst.go.jp/article/isijinternational/58/12/58_ISIJINT-2018-177/_html/-char/en ; https://www.bipm.org/en/doi/10.59161/jcgm100-2008e |
