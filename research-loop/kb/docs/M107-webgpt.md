---
id: M107-webgpt
question_id: M107
domain: manufacturing-processes
source: webgpt
title: 자용로의 정광 물질수지와 열수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — COPPER_FLASH_SMELTER 행의 공정 모델·실측 연결 한계
---
# M107 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M107 연구보고서 — 동 정광 자용제련(Flash Smelting)의 공급 물질수지 기반 매트 수율 축약 모델

- 조사일: 2026-11-28
- 대상: 황화동 정광을 산소 또는 산소부화 공기로 용융·부분산화하여 동 매트(copper matte), 철 규산염 슬래그 및 배가스를 생산하는 자용로(Flash Smelting Furnace, FSF).
- 목적: 이산시간 제조 시뮬레이터에서 정광의 질량·광물조성, 산소·공기, 플럭스, 연료 및 재순환물로부터 매트 질량, 동 품위, 동 회수율과 배가스·슬래그를 계산하고 물질·에너지 장부를 닫는 경량 공정 모델 선정.
- 조사 방식: 일반 웹 검색 및 원문 열람. Deep Research 미사용. 주요 증거는 Atlantic Copper 공동저술 논문의 전문, INCO 제련소 기술보고서의 표, Aalto 실험 연구, ISO/OIML/EPA/NIST/ASME 공식 자료이다. 논문 본문이 접근 불가능한 경우 초록 수준으로 명시했다.
- 판정 태그: **[확립]** 보존법칙 또는 특정 조건의 실측 결과, **[통상]** 산업에서 사용되는 방법·계측 관행, **[조건부/논쟁]** 모델 선택·범위·추정에 따라 달라지는 결과, **[제안]** 본 보고서의 공학적 설계 및 수식 유도, **not found** 이번 조사에서 요구되는 공개 증거를 확인하지 못함. not found는 존재하지 않는다는 단정이 아니다.

## 0. 결론 및 채택 수준

**권고: 원소수지 + 산소 반응 화학량론 + 매트/슬래그 분배계수 + 엔탈피수지 + 용탕 재고의 이산시간 갱신**을 1차 모델로 채택한다. 정광에 일정 매트 수율을 곱하는 방식은 채택하지 않는다. 정광의 Cu/Fe/S뿐 아니라 산소량, 산소부화율, 플럭스, 재순환 슬래그/분진, 열손실, 화학적 용해 및 기계적 동반 손실이 서로 다른 경로를 통해 매트 수율을 바꾸기 때문이다. 산업에서 물질·열수지로 운전점을 정하는 사례는 Bacedoni, Moreno-Ventas, Ríos (2020), *Metals*, 10(9), 1229 및 장비 제작사 Metso의 Process Advisor 설명에서 확인된다. https://doi.org/10.3390/met10091229 ; https://www.metso.com/portfolio/process-advisor/

핵심 식은 다음과 같다. 매트 내 구리 질량을 원소수지로 결정하고 그 질량을 매트 품위로 나눈다. 단, 품위 자체가 산소수지·상평형의 결과여야 예측이 된다.

$$
M_m=\frac{C_{\mathrm{in}}-C_s-C_d-C_g-\Delta I_{Cu}}{G_m}.
$$

여기서 $M_m$은 매트 질량(kg), $C$는 구리 원소 질량(kg Cu), $G_m$은 매트의 Cu 질량분율(kg Cu/kg matte), $\Delta I_{Cu}$는 경계 안에 축적된 구리(kg Cu)이다. 아래에서 분배계수와 산소수지를 결합하여 $G_m$과 $C_s$를 함께 닫는다. 이는 원소수지의 직접적인 재배열이지 문헌에서 검증한 독립 경험식은 아니다. 근거: https://www.mdpi.com/2075-4701/10/9/1229 (식 1, 3, 7, 10–12).

| 항목 | 채택 판단 | 근거 |
|---|---|---|
| 원소·총질량 보존 | 채택 | https://doi.org/10.3390/met10091229 |
| 광물조성 기반 산소 및 열수지 | 채택 | https://doi.org/10.3390/met10091229 ; https://doi.org/10.1016/0892-6875(89)90084-8 |
| 고정 분배계수 | 제한된 운전점에서만 임시 채택 | https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf ; https://doi.org/10.1007/s11663-020-01933-6 |
| 침강·분진·열손실 계수 | 설비별 계측 및 보정 후 채택 | https://doi.org/10.3390/pr8040485 ; https://doi.org/10.3390/met10091229 |
| 독립 실측으로 검증된 범용 매트 수율 모델 | not found | 공개된 INCO와 Atlantic Copper 자료는 아래의 한계를 가진다. |
| 30초 등 임의 tick의 정확도 | not found | 시간 이력과 독립적인 재고/탭 질량/계측 불확도를 동시에 확보하지 못함. 30초는 예시 엔진 설정이지 문헌에서 확인된 물리 시간상수는 아니다. |

이 공정은 개별 고체 부품의 일대일 변형이 아니라 복수 투입 로트가 연속 용탕으로 섞인 후 분리·출탕되는 공정이다. 따라서 제조 시뮬레이터에서 workpiece는 물리적으로 동일한 정광 입자라기보다 질량과 조성의 장부 단위로 취급하는 것을 제안한다. 재료가 소실되는 것이 아니라 매트, 슬래그, 가스, 분진 및 설비 내 재고로 분기되어야 한다. 연속 반응 및 주기적 출탕의 근거: https://doi.org/10.3390/met10091229 ; https://www.metso.com/portfolio/flash-smelting-process/

## 1. 가정, 공정 경계 및 계측 (a)

### 1.1 시스템 경계

[확립/통상] 산소와 정광의 발열 반응이 일어나는 반응부, 매트/슬래그 분리부(settler), 배가스 출구(uptake)를 포함하는 자용로를 기준으로 한다. 매트와 슬래그는 분리 출탕되며 매트는 후속 전로 공정으로, 배가스는 열회수·가스정제·황 회수 계통으로 간다. 참조: Schlesinger, Sole, Davenport, Alvear Flores (2021), *Extractive Metallurgy of Copper*, 6판, Elsevier, 제6장 자용제련 및 제10장 슬래그 동 손실, https://www.sciencedirect.com/book/9780128218754/extractive-metallurgy-of-copper ; Bacedoni et al. (2020), 제1–2절, https://doi.org/10.3390/met10091229.

[제안] 두 가지 경계를 명시적으로 구분한다.

- B1(로 자체): 건조기 출구 이후 정광/플럭스 투입점부터 매트 탭, 슬래그 탭, 고온 uptake 단면까지. 로 외부로 나간 분진을 출력으로 계상하고, 되돌아오는 분진은 별도 입력으로 계상한다.
- B2(로+폐열보일러+집진기): 회수분진 루프가 경계 안이면 내부 순환으로 상쇄한다. 외부 반출 분진·슬러지, 희석 공기, 가스 정제에 공급되는 물과 회수 열은 해당 경계에 맞게 추가한다. 전로 슬래그 환류는 전로가 외부이면 입력이다. B1의 고온 기체와 B2의 냉각·희석 후 배가스를 혼합하지 않는다.

이 구별이 중요한 실측 사례: INCO Copper Cliff의 uptake SO₂는 희석 전 94.5 vol.%, 희석 후 83.0 vol.%, 정제 후 77 vol.%로 제시된다(표 4). 문헌: T. N. Antonioni, T. C. Burnett, C. M. Diaz, H. C. Garven (1980 발표, 1981 출판), *INCO Oxygen Flash Smelting of Copper Concentrates*, British Columbia Copper Smelting and Refining Technologies Seminar, BC Ministry Paper 1981-5, 인쇄면 pp. 9–48, 표 4. https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf

본 보고서의 기본 경계는 B1이다. 역사적 데이터는 공개 표의 집계 경계를 그대로 기록하여 B1과 완전히 동일하다고 가정하지 않는다.

### 1.2 계측 계약

| 스트림 또는 상태 | 권장 원시값과 계측 방법 | 단위 및 검증 | 근거 URL |
|---|---|---|---|
| 정광·블렌드 | 계량기/벨트 스케일의 누적질량, 이동 스트림 대표 시료, 수분 및 Cu/Fe/S/SiO₂/Pb/Zn 등 분석. 가능하면 광물종 분율, 입도분포 | kg wet, kg dry, kg/kg dry; 시료 시점과 공급 지연 연결 | https://www.iso.org/standard/81126.html ; https://www.iso.org/standard/41316.html ; https://www.oiml.org/en/publications/recommendations/50/2014/ ; https://doi.org/10.3390/met10091229 |
| 동 분석 | ISO 10258:2018 티오황산나트륨 적정법으로 교차 확인. 적용 범위 15–50 mass% Cu의 황화동 정광 | wt% Cu; 고품위 매트 및 저품위 슬래그에 이 표준의 범위를 그대로 적용하지 않는다. 각 매질에 맞는 검증 분석법 필요 | https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/46/74664.html |
| Fe, S, Si, 산화물/광물종 | 벌크 화학 분석과 광물 분석(예: XRF, ICP 등 매질에 대해 검증한 분석, XRD 및 미세분석으로 광물·산화상 식별)을 병행할 것을 제안. AC 연구는 벌크 화학, 미세분석 및 재순환물 광물조성을 이용 | kg/kg dry; Fe 원소량과 FeO 환산량은 다른 값. 산소수지용 산화 상태 보관. 동 정광의 Fe/S 전체에 적용 가능한 공개 통일 분석 SOP 및 재현성 수치: not found | https://doi.org/10.3390/met10091229 ; https://link.springer.com/article/10.1007/s11663-020-01933-6 ; https://www.iso.org/committee/54074/x/catalogue/ |
| 산소·공기 | 각 유입관의 교정된 가스 질량 또는 표준체적 유량계, 실제 O₂ 농도, 압력, 온도, 수분. 순산소/부화공기/누설공기를 구분 | kg/s, Nm³/h, mol/mol, K, Pa; ISO 5167-1은 만관 단상 아음속 비맥동 차압 유량의 일반 요구사항으로만 적용 | https://www.iso.org/standard/79179.html ; https://doi.org/10.3390/met10091229 |
| 플럭스 | 별도 건조질량 계량, SiO₂와 기타 산화물, 입도 및 수분. 순수 실리카로 간주하지 않음 | kg/s, kg SiO₂/kg dry flux; 수율 분모와 구별 | https://www.oiml.org/en/publications/recommendations/50/2014/ ; https://doi.org/10.3390/met10091229 |
| 재순환물 | 분진·슬러지·전로 슬래그·reverts 각각의 질량과 조성, 고온 반입일 경우 온도. 재순환 여부와 이동 지연 기록 | kg, kg/kg, K; 외부/내부 루프 ID | https://doi.org/10.3390/met10091229 ; https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf |
| 매트·슬래그 | 출탕 용기 질량 차, 채취시각, 온도, 출탕 중 대표 복합 시료. Cu/Fe/S/O/Si 및 산화상; 슬래그에서 용해 Cu와 동반 매트 액적을 구분할 미세분석 | kg/tap, K, wt%; 분석실 반복성/표준물질/시료 편향 별도. 현대 FSF의 공개 출탕 계량기 모델·정확도: not found | https://doi.org/10.3390/met10091229 ; https://doi.org/10.3390/pr8040485 ; https://link.springer.com/article/10.1007/s11663-020-01933-6 |
| 배가스 | 동일 단면에서 체적유량, T, P, 건/습 기준, SO₂/O₂/CO₂/N₂, 필요 시 SO₃, CO, H₂O와 먼지. EPA Method 2 계열 유속·유량, 3A O₂/CO₂, 4 수분, 6C SO₂, 5 입자상 물질을 참고하여 적합한 시료 취급 및 측정 범위 선정 | Nm³/h 또는 kg/s, mol/mol, kg dust/m³. 일반 배출시험법이 고온·고농도 자용로 uptake에서 검증됐다는 뜻은 아니다. 해당 매질/위치 계측기 불확도: not found | https://www.epa.gov/emc/emc-promulgated-test-methods ; https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf |
| 온도·열손실 | 냉각수 공급/회수 유량·온도, 용탕 온도, 연료 유량과 발열량, 가능한 경우 외벽 열유속 및 전력 | K, kg/s, MJ/kg, kW; AC의 열손실은 보정 파라미터로서 독립 열량 계측값이 아님 | https://doi.org/10.3390/met10091229 ; https://webbook.nist.gov/chemistry/guide/ |
| 로 재고 | 매트/슬래그 높이, 탭 이벤트, 가능하면 로 부피와 밀도 추정 또는 캠페인 전후 배출 계량 | kg, m, kg/m³; 시작/종료 재고와 침적/고형화 | https://doi.org/10.3390/met10091229 ; https://doi.org/10.3390/pr8040485 |

ISO 12743:2021은 이동 스트림 시료채취를 우선하고 stopped-belt를 참조법으로 제시한다. ISO 10251:2006은 규정 건조조건의 질량 감소로 수분을 정의하며 Hg, S 등 휘발성 원소 분석용 시료의 건조에는 적용하지 않는다. 따라서 수분 측정값을 황 손실과 동일시하지 않는다. 표준 전문이 유료인 경우 공식 범위 설명만 확인하였다. https://www.iso.org/standard/81126.html ; https://www.iso.org/standard/41316.html

### 1.3 질량 및 산소 단위

[제안/유도] 모든 물질 스트림에 다음 정규화를 적용한다. $w$는 습량 기준 수분 질량분율, $x_{r,e}$는 건량 기준 성분 $e$의 질량분율, $r$은 스트림이다.

$$
m_{r,d}=m_{r,w}(1-w_r),\qquad B_{r,e}=m_{r,d}x_{r,e}.
$$

$$
F_{d,k}=\int_{t_k}^{t_{k+1}}\dot m_{d}(t)dt,\qquad
\bar{x}_{e,k}=\frac{\int_{t_k}^{t_{k+1}}\dot m_d(t)x_e(t)dt}{F_{d,k}}.
$$

$F_{d,k}$ 단위 kg dry/tick, $\dot m_d$ kg/s, $B$ kg element. 농도 산술평균이 아니라 질량 가중평균을 사용한다. 수분 기준의 근거: https://www.iso.org/standard/41316.html ; 질량수지 기반: https://doi.org/10.3390/met10091229.

이상기체 근사에서 표준체적 환산을 다음과 같이 정의한다.

$$
\dot n_j=\frac{y_j P_N\dot V_N}{RT_N},\quad
\dot m_j=M_j\dot n_j,\quad
OC=\frac{\dot V_{N,O_2}}{\dot F_{d,t}},\quad
OE=100\frac{\dot V_{N,O_2}}{\dot V_{N,\mathrm{process\ gas}}}.
$$

$\dot n_j$ kmol/s, $M_j$ kg/kmol, $y_j$ 기체 몰분율(동일 상태에서 체적분율 근사), $R$ 일관된 SI 기체상수, $P_N,T_N$ 표준상태의 절대압력·온도, $OC$ Nm³ O₂/t dry feed, $OE$ vol.% O₂, $\dot F_{d,t}$ t dry feed/h와 체적 유량 Nm³/h로 계산한다. 표준상태는 시스템 설정으로 명시한다(제안 예: 273.15 K, 101325 Pa, 건조, 이상기체). 실제 출처에서 Nm³의 정의를 확인하지 못한 경우 not found로 두고 타 현장과 무조건 환산하지 않는다. OC 및 OE의 산업 정의: https://doi.org/10.3390/met10091229 ; 유량측정 범위: https://www.iso.org/standard/79179.html ; 원자량: https://www.ciaaw.org/atomic-weights.htm.

산소 공급률은 전체 부화공기량이 아니라 O₂ 자체의 유량이다. 산소 제조설비의 전력은 B1 에너지수지와 구분된 유틸리티 비용으로 계상한다. 산소 제조 전력을 알려면 별도 계량 또는 설비별 kWh/Nm³ 값이 필요하며 공개된 두 캠페인의 동일 시점 산소공장 전력 이력은 not found. 공급량과 부화율의 정의 근거: https://doi.org/10.3390/met10091229.

## 2. 성능 지표와 지배식 (b)

### 2.1 지표 정의

[제안] 캠페인 또는 관측 구간에 대해 다음 네 지표를 동시에 기록한다.

$$
Y_m=\frac{M_m}{F_c},\qquad G_m=\frac{C_m}{M_m},\qquad
R_{Cu,m}=\frac{C_m}{\sum_{r\in in} C_r},\qquad L_{Cu,s}=\frac{C_s}{\sum_{r\in in} C_r}.
$$

$F_c$는 신선 건조 정광 질량(kg), $M_m$ 출탕 또는 생성 매트 질량(kg; 어느 것인지 기록), $C_m$ 매트에 포함된 Cu 질량(kg), $C_s$ 슬래그에 포함된 Cu(kg). $Y_m$ kg matte/kg fresh dry concentrate, $G_m$ kg Cu/kg matte, $R$과 $L$은 무차원. 보고 시 100을 곱한 wt% 또는 %를 사용한다. $Y_{m,\mathrm{blend}}=M_m/(F_c+F_{\mathrm{external\ solid\ recycle}})$도 별도 필드로 제공할 수 있으나 분모를 바꾸면 이름을 바꾼다.

전체 입력 구리 기준의 로 회수율은 신선 정광 기원 구리의 순회수율과 다르다. 내부 루프가 포함된 B2에서 재순환을 이중 계상하지 않으며, 경계 축적이 있는 구간은 출탕 회수율과 생성 회수율을 구별한다. 단위와 분모를 위와 같이 정한 것은 본 보고서의 설계 결정이다. 구리 분배 및 출탕 근거: https://doi.org/10.3390/met10091229 ; https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf.

### 2.2 원소수지 — 반드시 지킬 불변량

[확립] 모든 원소는 화학반응을 해도 보존된다. [제안] 스트림 질량분율 $x_{r,e}$를 이용한 제어용적의 이산 수지는 다음과 같다. 원 논문의 정상상태 원소수지(식 1, 3–5)를 축적항까지 확장한 것이다. https://doi.org/10.3390/met10091229 ; 동적 수지의 산업 연구: Liu et al. (2014), https://doi.org/10.1016/j.apm.2013.10.035.

$$
I_{e,k+1}-I_{e,k}
=\sum_{r\in in}m_{r,k}x_{r,e,k}
-\sum_{r\in out}m_{r,k}x_{r,e,k}.
$$

$I_e$ kg element, $m_r$ kg stream/tick, $x$ kg element/kg stream. $e\in\{Cu,Fe,S,O,Si,N,C,H,Al,Ca,Mg,Zn,Pb,\ldots\}$ 중 모델에 포함된 모든 원소에 대해 계산. 질량분율은 합계가 1이 되도록 구성하되 미분석 잔량은 임의의 FeO나 Cu₂S로 메우지 않고 unknown으로 보관한다. 총질량수지 역시 별도로 검산한다.

$$
r_e=\sum_{\mathrm{in}}m_rx_{r,e}-\sum_{\mathrm{out}}m_rx_{r,e}-\Delta I_e,\quad
r_{\mathrm{tot}}=\sum_{\mathrm{in}}m_r-\sum_{\mathrm{out}}m_r-\Delta I_{\mathrm{tot}}.
$$

잔차 단위 kg 또는 kg/h, 입력이 양수일 때 상대 잔차 $100r_e/\sum_{\mathrm{in}}m_rx_{r,e}$ (%). 양수는 미설명 축적/누락 출력, 음수는 겉보기 초과 출력. 미분석 성분은 잔차 불확도를 발생시키며 0으로 간주하지 않는다.

정상상태는 $\Delta I=0$인 특수한 경우다. 로 출탕 시퀀스에서 순간적으로 $\Delta I=0$이라고 강제하면 안 된다.

### 2.3 가장 작은 화학량론 코어 (L0)

[확립] 정광의 부분산화에서 Fe 및 S의 산화, SO₂ 생성, 동 황화물 매트와 철 산화물/실리카 슬래그 생성이 일어난다. [제안] 이를 다음 이상화 반응으로 표시한다. 교재의 총괄 반응과 원소수지 기반이며 아래 반응은 독립적인 상세 속도식이 아니다. https://api.pageplace.de/preview/DT0400.9781483287850_A23884699/preview-9781483287850_A23884699.pdf ; https://doi.org/10.3390/met10091229.

$$
2CuFeS_2+O_2\rightarrow Cu_2S+2FeS+SO_2
$$
$$
FeS+\tfrac32O_2\rightarrow FeO+SO_2
$$
$$
3FeO+\tfrac12O_2\rightarrow Fe_3O_4,\qquad
2FeO+SiO_2\rightarrow Fe_2SiO_4.
$$

슬래그 내부에서 FeO와 SiO₂를 산화물 기준으로 기록할 경우 fayalite를 별도 중복 질량으로 더하지 않는다. 슬래그 산화 상태를 보려면 FeO/Fe₃O₄ 또는 Fe²⁺/Fe³⁺를 구별한다.

먼저 손실과 미반응물을 독립적으로 차감한 반응계에 들어가는 Cu, Fe, S 원자 몰수($C,F,S$; kmol atoms/tick)를 계산한다. 매트=Cu₂S+FeS, 슬래그의 Fe는 산화물, 제거 S는 SO₂라고 가정한다. Cu₂S kmol을 $a$, FeS kmol을 $b$, 슬래그 Fe 원자 kmol을 $c$, SO₂ kmol을 $g$라 하면:

$$
a=C/2,\quad c=F-b,\quad g=S-a-b.
$$

슬래그에 들어가는 Fe 원자당 결합 O의 평균 몰비를 $r$이라 하고, Fe/S 반응에 실제로 사용 가능한 순 O 원자량을 $O_A$라 한다. 이상적 FeO의 $r=1$, Fe₃O₄의 $r=4/3$이다. 이는 화학식으로부터 도출한 극한이지 공장 측정 범위가 아니다.

$$
O_A=r(F-b)+2(S-a-b)
$$

따라서

$$
\boxed{b=\frac{rF+2(S-a)-O_A}{r+2}}
$$

$$
M_m=M_{Cu_2S}a+M_{FeS}b,\quad
G_m=\frac{M_{Cu}C}{M_m},\quad
M_{SO_2}=M_{SO_2}^{mol}g.
$$

위 식에서 $M_{Cu_2S},M_{FeS},M_{Cu}$ 및 $M_{SO_2}^{mol}$은 각각 kg/kmol의 몰질량이다. $M_m$은 kg matte/tick, $M_{SO_2}$는 kg SO₂/tick. 혼동을 피하려면 코드에서는 molar_mass와 stream_mass 필드를 분리한다.

가용 산소 원자량 $O_A=2n_{O_2,in}+O_{\mathrm{feed,reactive}}-2n_{O_2,out}-O_{\mathrm{other,net}}$이다. 산화된 환류물에 포함된 O도 원소수지에 넣되, 양쪽에 그대로 남는 SiO₂ 등의 O는 반응부분에서 상쇄한다. 연료의 CO₂/H₂O 생성, 다른 금속산화물, 산소가 포함된 분진 등은 $O_{\mathrm{other,net}}$에 맞는 부호로 포함하거나 완전한 L1 행렬로 처리한다. 단일 효율 $\eta$로 산소 반응분을 표현하는 경우 $(1-\eta)$ 산소를 반드시 배가스 또는 별도 반응의 장부에 배정한다.

$$
0\le b\le\min(F,S-a),\quad a,c,g\ge0.
$$

제약을 만족하지 않으면 산소 부족·과다, 상의 누락 또는 입력 불일치이다. 값을 강제로 clip하여 원소를 소멸시키지 말고 INVALID_DOMAIN을 반환한다. $M_m=0$이면 품위는 undefined이다. Cu₂S/FeS 이원 매트에서는 Cu₂S 순상한이 약 79.85 mass% Cu(화학량론 계산, CIAAW 원자량 Cu 63.546, S 근사 32.06 kg/kmol)이다. 이 값이 산업의 안전 운전 상한이라는 뜻은 아니다. https://www.ciaaw.org/atomic-weights.htm ; 실제 고품위 손실에 대한 근거: https://doi.org/10.1016/0301-7516(90)90060-C.

[제안] L0 회귀시험용 인공 입력은 $C=2,F=2,S=4,O_A=5,r=1$ kmol, 즉 2 kmol의 CuFeS₂ 및 2.5 kmol O₂이다. 해는 $a=1,b=1,c=1,g=2$ kmol이다. 여기에 SiO₂ 1 kmol을 넣고 그대로 산화물 기준 슬래그에 배정한다. Cu₂S 1 kmol, FeS 1 kmol, FeO 1 kmol, SiO₂ 1 kmol, SO₂ 2 kmol을 출력하며 모든 원소가 닫혀야 한다. 화학량론 단위시험일 뿐 온도, 상평형, 공장 수율 검증은 아니다. 화학반응 근거: 위 교재 공개 미리보기 및 https://www.ciaaw.org/atomic-weights.htm.

### 2.4 분배계수·동반 손실 및 매트 수율 (L1)

[확립/조건부] 화학적 Cu 용해와 물리적으로 슬래그에 동반되는 매트 액적은 서로 다르다. 실험 상평형의 분배계수와 출탕 벌크 분석의 유효 분배계수를 분리한다. 근거: Jylhä et al. (2020), *Processes*, 8(4), 485, https://doi.org/10.3390/pr8040485 ; Chen et al. (2020), *Metallurgical and Materials Transactions B*, 51, 2107–2118, 식 3, https://doi.org/10.1007/s11663-020-01933-6.

$$
D_{Cu}^{m/s}=\frac{x_{Cu,m}}{x_{Cu,s,\mathrm{liquid}}},\quad
x_{Cu,s,\mathrm{bulk}}=(1-\phi)x_{Cu,s,\mathrm{liquid}}+\phi G_m.
$$

$D$ 무차원; $\phi$는 탭 슬래그 벌크 질량에 포함된 매트 액적의 kg droplet/kg bulk slag(0–1); $x$는 Cu 질량분율. 액적 품위가 벌크 매트와 같다는 근사이다. 액적의 성분이 다르면 독립 분석값 $G_{\mathrm{drop}}$을 사용한다. 벌크 슬래그 질량을 $M_s$라 두고 $\lambda=(1-\phi)/D+\phi$이면

$$
C_s=M_sG_m\lambda,\qquad
M_m=\frac{C_{\mathrm{in}}-C_d-C_g-\Delta I_{Cu}}{G_m}-\lambda M_s.
$$

여기서 $M_m$은 벌크 매트 출탕 스트림이며, $M_s$에 이미 포함한 액적을 다시 매트 질량에 더하지 않는다. $C_d$는 경계 외부 분진의 Cu, $C_g$는 기체/증기 Cu(있으면), 두 값의 단위 kg Cu. 식은 질량수지에 의한 유도다. $D$가 실제 벌크 탭 분석으로 얻은 유효계수라면 $\phi=0$으로 표현하거나 유효계수 하나만 쓰며, 화학적 분배계수에 기계적 손실을 중복 추가하지 않는다.

분진율 $f_d=M_d/F_c$와 분진의 $x_{d,e}$를 별개로 입력한다. 분진 조성이 정광과 같다고 기본 가정하지 않는다. 출탕 매트 품위와 슬래그 질량이 이미 알려진 경우 위 수식은 매트 질량 재구성이지 정광과 유틸리티로부터 독립 예측하는 모델이 아니다. 실제 예측에는 아래의 산소 및 엔탈피 해가 필요하다. 근거: https://doi.org/10.3390/met10091229 ; https://doi.org/10.3390/pr8040485.

선택적 침강 모델은 구형 고립 액적의 저 Reynolds 수 Stokes 근사를 사용한다.

$$
v_t=\frac{(\rho_m-\rho_s)gd^2}{18\mu_s},\quad
Re=\frac{\rho_s v_t d}{\mu_s},\quad
\tau_{\mathrm{set}}=H_s/v_t.
$$

$v_t$ m/s, 밀도 $\rho$ kg/m³, $g$ m/s², $d$ m, $\mu_s$ Pa·s, $H_s$ m, $\tau_{\mathrm{set}}$ s. [제안] 유효 침강율을 $k_{\mathrm{set}}=v_t/H_s$로 두고 미분리 액적 질량을 재고에 넣을 수 있다. 구형·희박·층류·정상 물성이 아니거나 spinel 부착, 난류, 응집, 계면 재유입이 중요하면 이 단순식은 실패한다. 자용로 분리 메커니즘과 CFD의 근거: https://doi.org/10.3390/pr8040485 ; https://doi.org/10.1016/j.heliyon.2023.e21570. 장치별 $\mu_s$, $H_s$, 입도분포 및 액적 동반율의 동일 캠페인 독립 공개값: not found. 따라서 L1의 필수 파라미터로 범용 수치를 고정하지 않는다.

### 2.5 완전한 축약 화학종 행렬 및 열역학 폐쇄

[제안] L0에 없는 원소 및 상을 L1에서 명시한다. 화학종 질량 벡터 $\mathbf m$ (kg/tick), 원소-종 행렬 $A_{e,j}=\nu_{e,j}M_e/M_j$ (kg element/kg species), $\nu$는 화학식에서 해당 원소의 원자수이다.

$$
A_{\mathrm{out}}\mathbf m_{\mathrm{out}}
=A_{\mathrm{in}}\mathbf m_{\mathrm{in}}-\Delta\mathbf I,\qquad
\mathbf m_{\mathrm{out}}\ge0.
$$

추천 종 구성:

| 상 | 핵심 종 | 필요 시 확장 |
|---|---|---|
| 정광 및 재순환 | CuFeS₂, FeS₂, Cu₂S, FeS, SiO₂ | Cu₅FeS₄, CuS, Fe₃O₄, Cu₂O, 황산염, 기타 산화물 |
| 매트 | Cu₂S, FeS | ZnS, PbS, Ni sulfide, 용해 O 및 기타 원소 |
| 슬래그 | FeO, Fe₃O₄ 또는 적절한 산화물 기저, SiO₂, Cu₂O, Cu₂S | Al₂O₃, CaO, MgO, PbO/PbS, ZnO/ZnS, 고체 spinel 및 액적 |
| 배가스 | SO₂, O₂, N₂ | SO₃, Ar, CO₂, CO, H₂O, 휘발성 Pb/Zn 종 |
| 분진 | 벌크 조성으로 원소수지 | 화학종/액적별 분리, 재순환 |

문헌 Bacedoni의 모델은 분배 및 분자종 비를 포함하는 행렬 형태이며 일부 종을 위와 같이 확장한 것은 본 설계의 제안이다. https://doi.org/10.3390/met10091229 (그림 2, 표 1–3, 4–9).

원소수지만으로 상별 질량이 유일하게 결정되지 않는다. FeO/Fe₃O₄, Cu₂O/Cu₂S, SO₂/SO₃ 등의 상평형 관계 또는 검증된 국소 응답표를 추가한다. 예를 들어 $FeS+\tfrac32O_2\rightleftharpoons FeO+SO_2$와 $Cu_2S+\tfrac32O_2\rightleftharpoons Cu_2O+SO_2$에 대해

$$
K_{Fe}(T)=\frac{a_{FeO}(p_{SO_2}/p^\circ)}{a_{FeS}(p_{O_2}/p^\circ)^{3/2}},\quad
K_{Cu}(T)=\frac{a_{Cu_2O}(p_{SO_2}/p^\circ)}{a_{Cu_2S}(p_{O_2}/p^\circ)^{3/2}}.
$$

$$
K_j(T)=\exp[-\Delta_r G_j^\circ(T)/(RT)].
$$

$a$는 무차원 활동도, $p$ 절대분압, $p^\circ$ 기준압, $\Delta_r G^\circ$ J/mol, $R$ J/(mol·K), $T$ K. 비이상 액체에 $a=x$를 무검증으로 넣지 않는다. [제안] 상평형 표 $D,\ r,\ x_{S,m}, x_{O,m}$ 등을 온도, 산소/황산화물 분압, 슬래그 조성 및 품위의 함수로 오프라인 계산하거나 실험 데이터로 구성하고 운전 영역 안에서만 보간한다. 근거: Chen et al. (2020), 식 1–3 및 Fig. 2–6, https://link.springer.com/article/10.1007/s11663-020-01933-6 ; Shishin & Decterov (2012), *Calphad*, 38, 59–70, Cu–O–S 액상 비이상 모델, https://doi.org/10.1016/j.calphad.2012.04.002.

보존법칙과 상평형 관계를 충족하는 경우 제약 최적화/비음수 방정식 풀이로 계산한다. 랭크가 부족하면 결과를 유일해로 보고하지 말고 필요한 추가 관측 또는 불확실성 구간을 반환한다. 온도·조성의 동시 비선형 문제를 빠른 해로 단순화할 수 있으나 축약모델 자체의 잔차와 독립 실측 잔차를 따로 기록한다.

### 2.6 엔탈피 및 에너지 폐쇄

[확립/제안] 제어용적의 에너지수지를 다음 부호 규약으로 사용한다. $\dot Q_{\mathrm{loss}}>0$이면 경계 바깥으로 나가는 열이다. 운동·위치에너지와 별도 축일을 무시한 고정 제어용적 근사이다.

$$
U_{k+1}-U_k=
\sum_{\mathrm{in}}m_r h_r(T_r)
-\sum_{\mathrm{out}}m_r h_r(T_r)
+(P_{\mathrm{elec}}+\dot Q_{\mathrm{ext}}-\dot Q_{\mathrm{loss}})\Delta t.
$$

$U$ MJ, $m$ kg/tick, $h$ MJ/kg, $P,\dot Q$ MJ/s, $\Delta t$ s. $1$ MW는 $1$ MJ/s. 정상상태에서 좌변 0. 유입 연료를 화학적 엔탈피로 포함했다면 $\dot Q_{\mathrm{ext}}$에 그 연소열을 또 넣지 않는다. 산화 반응의 발열은 동일한 생성 엔탈피 기준을 사용하는 반응물/생성물 차이에 자동으로 포함된다.

$$
h_j(T)=h_{f,j}^{\circ}(T_0)+\int_{T_0}^{T}c_{p,j}(T')\,dT'
+\sum_{\alpha}\Delta h_{\mathrm{tr},j,\alpha}+h_{\mathrm{mix},j}.
$$

$T_0$ 기준온도(제안 298.15 K), $h_f^\circ$ 생성 엔탈피 MJ/kg, $c_p$ MJ/(kg·K), $\Delta h_{\mathrm{tr}}$ 상전이 엔탈피 MJ/kg, $h_{\mathrm{mix}}$ 비이상 혼합 엔탈피 항. 액상/고상 상전이가 이미 열역학 데이터에 포함되면 중복 가산하지 않는다. NIST Chemistry WebBook은 생성엔탈피, 열용량, Shomate 계수 및 상전이 자료의 근거지만 산업 다성분 매트·슬래그의 완전한 활동도/혼합 엔탈피 DB를 대체하지 않는다. https://webbook.nist.gov/chemistry/guide/ ; https://doi.org/10.1016/j.calphad.2012.04.002.

[통상] Bacedoni et al.은 정광/플럭스 25°C, 공기 227°C, 매트·슬래그·가스 1300°C에서 FactSage FactPS의 엔탈피를 이용하였다. 열손실 값을 산소부화율에 맞추어 보정했다. 연구의 식 12는 열손실을 부호 있는 항으로 표시한다. 본 모델은 양의 외부 손실을 빼는 규약으로 변환한다. https://doi.org/10.3390/met10091229 ; 원문 PDF p. 7: https://scispace.com/pdf/copper-flash-smelting-process-balance-modeling-7vtk6861dl.pdf.

대안으로 냉각수에서 직접 열회수를 계측한다.

$$
\dot Q_{\mathrm{cool}}=\dot m_w[h_w(T_{\mathrm{out}},P_{\mathrm{out}})-h_w(T_{\mathrm{in}},P_{\mathrm{in}})]
\approx\dot m_w c_{p,w}\Delta T_w.
$$

$\dot m_w$ kg/s, $c_p$ MJ/(kg·K), $\Delta T$ K. 냉각수 상변화가 있으면 첫 식의 엔탈피 차를 쓴다. 외벽 방열, 다른 냉각 회로 등 경계를 추가하고, 폐열보일러 회수가 경계 밖이면 B1에서는 고온 가스 엔탈피만 기록한다. 계측 기반 총열손실은 고정 손실 계수와 독립적으로 비교해야 한다. 물성 근거: https://webbook.nist.gov/chemistry/guide/ ; FSF 열손실 모델 근거: https://doi.org/10.3390/met10091229. 냉각수 및 벽 열유속의 실측 원자료와 센서 불확도: not found.

**두 가지 계산 모드.** 역문제(레시피): 목표 품위/슬래그 조성/온도에서 OC/OE/flux를 결정한다. 순문제(시뮬레이션): 실제 OC/OE/flux와 원료를 주고 품위·상 질량·온도를 계산한다. 전자의 목표 품위를 후자의 관측값으로 입력하면서 품위 예측 검증이라고 부르면 안 된다. 문헌의 역문제 방식: https://doi.org/10.3390/met10091229 ; 동적 순문제 예: https://doi.org/10.1016/j.apm.2013.10.035.

## 3. 출판된 계수와 적용 영역 (c)

### 3.1 수치·계수 표

다음 숫자들은 서로 다른 로, 시점, 시험 조건에 속한다. 범위를 합쳐 하나의 사전분포로 만들지 않는다. 실측, 모델 계산, 조업 보고 및 본 보고서의 산술 유도는 구별했다.

| 계수/수치 | 값 | 근거와 조건 | 채택 수준 및 URL |
|---|---|---|---|
| $D_{Cu}^{m/s}$, 벌크 유효 | 70±10 (약 60–80), 매트 Cu 약 55% 이하에서 유효하다고 보고 | INCO Copper Cliff, 장기간 조업 경험, 1980 기술발표 p.20. ±10의 신뢰수준 또는 계측 불확도는 not found | 로별 초기 범위, 보편 상평형계수 아님. https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf |
| $D_{Cu}^{m/s}$, 액상 평형 | 약 60 (단일 범위의 정밀 상하한은 not found) | Chen et al. (2020), 1300°C, pSO₂=0.5 atm, 실리카 포화 FeOx–SiO₂, 목표 매트 60–75 wt% Cu, Fig.6; Al₂O₃/CaO 첨가 시 달라짐 | 독립 실험 근거. https://doi.org/10.1007/s11663-020-01933-6 |
| $D_{Cu}^{m/s}$, 계산 | 63.45 | Bacedoni et al. (2020), 표 1, FactSage, 62 wt% Cu matte, 29 wt% SiO₂ slag, 1300°C | 국소 계산값, 실측 계수 아님. https://doi.org/10.3390/met10091229 |
| 기타 분배계수, 계산 | Pb slag/matte 0.18; Pb matte/gas 1.25; Zn slag/matte 1.95; Zn matte/gas 5.63 | Bacedoni 표 1 동일 조건, 농도 비 기준 | 국소 계산값. gas 농도의 기준과 상태 일치 필요. https://doi.org/10.3390/met10091229 |
| 종 비율, 계산 | SO₂/SO₃ 188923.74; O₂(gas)/O₂(in) 9.74×10⁻⁸; Cu₂S matte/slag 1900.28 | Bacedoni 표 2 및 2.3.4절; 원문 수지의 종량 비 정의를 그대로 확인하여 구현해야 하며 실제 기체 누설/잔류 O₂는 별개 | 수치적 예시이지 독립 계측 계수 아님; 본문과 표의 슬래그 SiO₂ 30/29 wt% 표기가 일치하지 않음. https://doi.org/10.3390/met10091229 |
| 산소계수 OC, 계산 | 블렌드 154–159 Nm³/t feed, 개별 정광 123–189 Nm³/t feed | Bacedoni 결론의 특정 목표 운전 조건, Table 14의 별도 비교는 154–163.3 | 정광별 계산범위, 측정된 범위 아님. https://doi.org/10.3390/met10091229 |
| OC, 산업 로그 | 186–193 Nm³/t feed; OE 50.1–53.8 vol.% | AC 표 13 4개 블렌드, feed 155–165 t/h, air 227°C | 실측 운영 요약; 개별 계측기 오차 not found. https://doi.org/10.3390/met10091229 |
| 겉보기 산소 이용 보정, 계산 | 0.819–0.870 | AC 표 13/14의 OC_model/OC_log를 본 보고서가 산출. 모델이 실제보다 낮음. | 실제 O₂ 이용효율 측정값 아님. 원료, 분진, 반응속도, 열모델 오차가 섞일 수 있음. https://doi.org/10.3390/met10091229 |
| INCO 산소 | 정광 대비 20–21 wt% (열수지 표 2); 조업 A 20.6%, B 21.3% | Copper Cliff 1300–1400 t/day급, 고농도 산소 방식; 저품위 매트 | 다른 로에 이식하지 않음. https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf |
| 플럭스 상대 오차 | 모델 과소 추정의 크기 26.59–45.96% | AC 표 13/14 비교에 대한 저자 해석, 광물조성 및 미용해/배가스 동반 가능 | 겉보기 사용계수로만 탐색 가능, 실제 용해효율 분리 실측 not found. https://doi.org/10.3390/met10091229 |
| 열손실 | 33,000–37,000 MJ/h; 채택값 33,900 MJ/h | AC 저자가 보고한 전형적 범위 및 Blend1의 OE 50.1 vol.%에 맞춘 보정 | 열손실의 교정된 물리계측 범위로 오인 금지. https://doi.org/10.3390/met10091229 |
| INCO 열손실 | 72,000 kcal/t concentrate ≈301.25 MJ/t | 표 2, 처리량 1300–1400 t/day, 정광 Cu/Fe/S 30/31/33 wt%; 단위 환산은 1 kcal=4.184 kJ의 계산 | AC와 로형식/분모/열경계가 달라 직접 보편화 불가. https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf |
| 슬래그·매트 밀도 | slag 3300–3700, matte 3900–5200 kg/m³ | Bacedoni 서론이 인용한 문헌 범위; 본 논문에서 독립 계측한 값은 아님 | 침강 민감도 참고용. https://doi.org/10.3390/met10091229 |
| 기계적 동반 액적 크기 | 주로 ≤100 µm가 슬래그에 남을 수 있다는 문헌 종합 | Jylhä et al. (2020), FSF settler CFD 논문 서론 | 범용 임계직경 아님. https://doi.org/10.3390/pr8040485 |
| $D$의 온도·조성 전역 회귀계수, $\phi$, $k_{\mathrm{set}}$, 산소 반응 속도, 로 재고 시간상수 | not found | 동일 산업로에서 독립 측정과 입력·출력 이력을 동반한 공개 파라미터 세트 미확인 | 추정/검증 대상. https://doi.org/10.1016/j.heliyon.2023.e21570 ; https://doi.org/10.1016/j.apm.2013.10.035 |

### 3.2 독립 상평형 실험의 실제 조건과 한계

[확립] Chen, Avarmaa, Klemettinen, Shi, Taskinen, Lindberg, Jokilaakso (2020), *Metallurgical and Materials Transactions B*, 51(5), 2107–2118은 실리카 도가니에서 CO–CO₂–SO₂–Ar 제어 분위기, 1300°C, pSO₂=0.5 atm, 4시간 평형화 및 급랭 후 EPMA로 상 조성을 측정하였다. 반복 실험 총 24개, 목표 품위 60–75 wt% Cu. 이전 pSO₂=0.1 atm 결과와 비교하였다. 표 I은 가스 유량/분압, 표 II는 검출한계, 표 III은 평균 조성 및 표준편차, Fig.6은 분배계수이다. DOI: https://doi.org/10.1007/s11663-020-01933-6 ; 원문 공개 https://link.springer.com/article/10.1007/s11663-020-01933-6 ; 기관 PDF https://aaltodoc.aalto.fi/server/api/core/bitstreams/bb37c52e-799c-435e-8fe0-f88da4d31759/content.

선택적 데이터 예시(표 III, 무첨가 철 규산염 슬래그 조건; wt%, ±는 원문의 분석점 표준편차):

| 시편 | log10(pO₂/atm) | 매트 Cu | 매트 Fe | 매트 S | 매트 O |
|---|---:|---:|---:|---:|---:|
| 1 | -7.09 | 73.73±0.36 | 2.03±0.02 | 19.90±0.14 | 1.10±0.15 |
| 5 | -7.42 | 63.54±0.29 | 9.84±0.08 | 22.01±0.21 | 1.43±0.09 |
| 8 | -7.56 | 57.10±0.47 | 14.06±0.13 | 23.24±0.16 | 2.72±0.17 |

출처: 위 Chen 논문 표 III. 이 표는 이원 Cu₂S–FeS 근사가 실제 매트의 산소 등을 생략한다는 직접 증거다. 분석 합계가 정확히 100이 아닐 수 있으며 재정규화 전 수치를 보존한다. EPMA Cu 검출한계는 매트 373 ppmw, 슬래그 267 ppmw(표 II)이다. 검출한계, 반복 분석 표준편차 및 전체 캠페인 수지의 계측 불확도는 서로 다른 개념이다. 같은 논문에서 실험 가스 유량계와 교정된 S형 열전대의 종류는 설명하나 이 자료에서 수율 검증용 모든 스트림의 교정 불확도는 not found. https://link.springer.com/article/10.1007/s11663-020-01933-6.

### 3.3 운전창과 실패 조건

[확립/조건부] Bacedoni et al.은 일반 FSF 운전온도 1250–1350°C를 서술하지만 자신의 표 3 계산점은 1300°C, 62–64 wt% Cu matte, 29–30 wt% SiO₂ slag, 160 t/h feed, 227°C process air이다. 따라서 그 논문의 고정 계수를 전 온도 구간에서 검증된 값으로 취급하지 않는다. https://doi.org/10.3390/met10091229.

| 실패 모드 | 판정 규칙(제안) | 실제 근거 |
|---|---|---|
| 저품위 로의 분배계수 외삽 | INCO의 D=70±10을 Cu 약 55 wt% 초과에 사용하지 않는다. 다른 로에도 자동 적용 금지 | INCO p.20 및 표 6: Cu+Ni 품위가 높은 시험에서는 슬래그 Cu 증가. https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf |
| 고품위 매트/산화상 변화 | 고정 D 대신 해당 산소분압·온도·조성의 상평형표 사용; 유효한 상이 없으면 반환 실패 | Tavera & Bedolla (1990), *International Journal of Mineral Processing*, 29, 289–309, 1473–1573 K, 44–79.5% Cu matte, 실리카 포화 조건에서 약 65% Cu 이상 슬래그 Cu 급증 보고(초록 확인). https://doi.org/10.1016/0301-7516(90)90060-C |
| 연구 간 다른 고품위 경향 | 65%를 보편 실패 임계점으로 선언하지 않는다. 연구 간 포화상, 조성, 분석법이 다름 | Chen et al.의 1300°C 실리카 포화 무첨가계 D는 연구 구간에서 약 60, 첨가계의 D는 품위 증가에 따라 감소. https://doi.org/10.1007/s11663-020-01933-6 |
| 슬래그 포화/고상 출현 | spinel 또는 미용융 실리카가 나타나면 유효 점도·침강·상 수를 갱신하거나 평형 다상 모델로 승격 | https://doi.org/10.1080/08827508.2022.2047966 ; https://doi.org/10.3390/pr8040485 |
| 기계적 손실 지배 | 분진 및 액적 계수를 따로 계측; 평형 용해량만으로 출탕 벌크 Cu를 맞추지 않음 | https://doi.org/10.3390/pr8040485 ; https://doi.org/10.1016/j.heliyon.2023.e21570 |
| 반응속도 및 입도 변화 | 공급 입도/혼합/산소 접촉 상태가 교정 범위를 벗어나면 $\eta$의 불확실성을 표시하고 고정계수 해를 불합격 처리 | Bacedoni의 실조업 대비 OC·flux 편차; https://doi.org/10.3390/met10091229 ; 입자 반응 경로 연구 https://doi.org/10.3390/min14030315 |
| 연료, 산화 환류, 원료광물 급변 | C/H/O 및 산화 광물종 추가; 초기 엔탈피·잠열 포함 | INCO 전로 슬래그 환류 실험 및 calcine 시험 표 5–6; https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf ; https://doi.org/10.3390/met10091229 |
| 실제 기체의 희석·누설 | uptake와 정제후 배가스 혼용 금지. $\eta=1$을 다른 로에 전파 금지 | INCO 표 4; https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf |
| 시동/정지·탭 이벤트·짧은 tick | 재고/열용량이 없으면 정상상태 추정만 가능, 과도응답 판정 금지 | Liu et al. 2014 동적 DAE; https://doi.org/10.1016/j.apm.2013.10.035 |

논쟁 및 증거 한계: INCO 저자들은 자신의 로의 산소 이용효율이 100%라고 기술(p.20); AC 논문의 평형 모델은 실제보다 낮은 산소 요구량을 제시한다. 이는 로·계측경계·정의·반응조건이 다르므로 모순을 해결하기 위해 평균을 내서는 안 된다. 어느 쪽의 수치도 현행 범용 FSF의 산소 이용효율로 확정할 독립 증거는 not found. https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf ; https://doi.org/10.3390/met10091229.

## 4. 공개 산업 캠페인 및 원자료 감사 (d)

### 4.1 캠페인 A/B — INCO Copper Cliff, 1977–1978

최우선 실측 비교 자료. Antonioni, Burnett, Diaz, Garven (1980/1981), *INCO Oxygen Flash Smelting of Copper Concentrates*, BC Ministry Paper 1981-5. 표 3(인쇄면 p.35)은 1977년 8–10월 재순환 전 3개월 정상조업의 교대 평균, 표 5(p.37)는 1978년 1월 전로 슬래그 43% 환류 조건의 7일 평균을 제시한다. 표 2(p.34)는 별도의 전형적 열수지, 표 4(p.36)는 배가스 체적 조성이다. 실제 캠페인 데이터와 표 7의 가상 B.C. 정광 계산 예를 구분한다. 출처: https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf (Section II, pp.19–23 및 Tables 2–7).

선택한 필수 스트림 숫자를 표 3과 5에서 재구성했다. 각 칸은 '유량 DMT/day; Cu, Fe, S, SiO₂ wt%' 순이다. —는 원표에서 미기재 또는 해당 없음이며 0으로 인증된 수치가 아니다. 가스 항의 숫자는 원표의 질량 집계다.

| 스트림 | A (1977년 8–10월) | B (1978년 1월 7일 평균) |
|---|---|---|
| 정광 | 1360; 30, 31, 33.5, 2.0 | 1345; 30.1, 30.1, 33.3, 2.0 |
| 환류 분진 | 32; 42, 8, 19, 1.7 | 32; 41.8, 7.9, 19.7, 1.7 |
| 전로 슬래그 | 없음 | 214; 6.9, 47.9, 0.9, 18.9 |
| 플럭스 | 95; —, 2.2, —, 78.0 | 156; —, 2.2, —, 77.8 |
| 산소(표의 tonnage oxygen) | 280 (정광의 20.6%) | 286 (21.3%) |
| 매트 | 1030; 40.5, 28.8, 24.5, — | 940; 45.0, 25.2, 24.1, 0.3 |
| 슬래그 | 295; 0.57, 43.0, 1.3, 33.0 | 598; 0.68, 43.5, 1.4, 31.1 |
| 슬러지 | 20; 27, 16.0, 18.0, 2.6 | 22; 24, 16.8, 18.0, 2.2 |
| 배가스 | 410; — | 434; — |

원자료 URL: https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf (표 3, 5). DMT/day를 t dry/day로 읽어 계산한다. 산소 tonnage가 순 O₂ 질량인지 공급가스 총량인지와 모든 희석가스가 포함되어 있는지의 정밀 계량 정의는 not found. 해당 질량을 표 그대로 사용한다. 로 settling chamber 내부로 돌아오는 분진은 표 3에 포함되지 않는다고 저자가 설명한다. 원표의 슬러지와 고온 uptake 분진은 동일 물리 스트림이라고 가정하지 않는다.

### 4.2 실제 수지 검산 — 보고서 자체 계산

원표에서 제공된 항목만 합산했다. 미기재된 원소는 산술 검산에서 일단 0 기여로 놓았으나 실제 0이라고 인증하는 것은 아니다. 재고 변화는 미기재로, 정상기간이라는 가정 아래 0을 사용했다. **원표의 독립 센서 계측값인지 계산·조정한 흐름인지 모두 확인할 수 없으므로 이 결과를 물리적 완전 폐쇄 또는 계측 정확도 인증으로 취급하지 않는다.**

| 검산 항목 | A 입력 | A 출력 | A 입력-출력 | B 입력 | B 출력 | B 입력-출력 |
|---|---:|---:|---:|---:|---:|---:|
| 표기 총질량, t/day | 1767 | 1755 | +12 (+0.679%) | 2033 | 1994 | +39 (+1.918%) |
| Cu, t Cu/day | 421.440 | 424.2315 | -2.7915 (-0.662%) | 432.987 | 432.3464 | +0.6406 (+0.148%) |
| Fe, t Fe/day | 426.250 | 426.690 | -0.440 (-0.103%) | 513.311 | 500.706 | +12.605 (+2.456%) |
| SiO₂ 환산, t/day | 101.844 | 97.870 | +3.974 (+3.902%) | 189.258 | 189.282 | -0.024 (-0.013%) |
| S, t S/day (가스 제외 출력) | 461.680 | 259.785 | +201.895 (가스로 설명할 양) | 456.115 | 238.872 | +217.243 (가스로 설명할 양) |

근거 숫자: INCO 표 3/5, 위 URL. 상대 잔차는 입력 원소 질량으로 나눈 값. SiO₂는 해당 표가 제시하는 산화물 환산 장부이지 Si 원소와 O 원소의 별도 실측수지라고 부르지 않는다.

예: A의 Cu 입력 = 1360×0.30 + 32×0.42 = 421.44 t Cu/day. Cu 출력 = 1030×0.405 + 295×0.0057 + 20×0.27 = 424.2315 t Cu/day.

배가스 S를 제한적으로 점검할 수 있다. A의 표 4 희석 전 건조 기체 몰분율로 SO₂/Ar/N₂/CO₂/O₂를 0.945/0.028/0.010/0.017/0으로 놓고(원표 A를 Ar로 해석), 410 t/day가 바로 이 건조 단면의 가스 질량이라고 가정하면

$$
m_{S,g} = 410\frac{0.945M_S}{0.945M_{SO_2}+0.028M_{Ar}+0.010M_{N_2}+0.017M_{CO_2}}
\approx198.15\ \mathrm{t\ S/day}.
$$

그러면 S 잔차 약 +3.75 t/day(약 +0.81% of S in)가 된다. **조건부 검산**이며 표 4의 가스 분석과 표 3의 가스량이 동시 측정되었는지, 동일 단면인지 확인되지 않았다. B의 같은 기간 기체 조성은 not found이므로 A의 조성을 대입해 B의 S 수지를 닫지 않는다. 입력 원자료 https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf ; 원자량 https://www.ciaaw.org/atomic-weights.htm.

| 파생 성과(산술 계산) | A | B |
|---|---:|---:|
| 매트 수율 kg/kg fresh dry concentrate | 0.75735 | 0.69888 |
| 매트 Cu 품위 wt% | 40.5 | 45.0 |
| 매트 Cu 회수율 % of gross external Cu in | 98.982 | 97.693 |
| 벌크 Cu 품위비 $G_m/G_s$ (원표 값으로 재계산) | 71.05 | 66.18 |

출처: INCO 표 3, 5, 위 URL. 원문은 분배계수를 각각 70 및 68로 표기한다. 반올림 및 평균비/비의 평균/수지조정의 차이일 수 있지만 실제 이유는 not found. 값 66.18을 68로 덮어쓰지 않고 원문 보고값과 계산값을 별도 저장한다. 총 구리 회수율이 높더라도 매트 수율은 감소할 수 있음이 이 표의 산술에서 드러난다. 원료/플럭스/환류/산소가 동시에 달라졌으므로 인과효과를 하나의 산소 계수로 추론할 수 없다.

**공개성 및 불확도:** 표 3·5는 실제 산업 조업 평균을 제공하여 총질량·Cu·Fe 및 제한적 S/Si 수지에 충분히 유용하다. 그러나 독립적인 원소 O/N, 불순물 전수조성, 고온 가스의 동시 유량·조성·온도, 모든 스트림의 계량기 교정/시료채취 불확도, 초기/종료 용탕 재고 및 열량 시계열은 not found. A와 B의 전체 화학종·엔탈피 폐쇄는 불가능하다. 표 2의 열수지는 특정한 전형 조업 집계이므로 표 3의 동일기간 실측이라고 연결하지 않는다.

### 4.3 INCO 전형 열수지 및 calcine 시험

표 2는 정광 1300–1400 t/day, 정광 Cu 30%, Fe 31%, S 33%, 산소 20–21 wt% 기준의 전형적 열수지를 제시한다. 각 숫자는 원표의 kcal/t concentrate를 MJ/t로 변환한 값이다.

| 항목 | 원표 kcal/t | 계산 MJ/t |
|---|---:|---:|
| 산화 반응 발생열 | 430000 | 1799.12 |
| 매트로 | 182000 | 761.49 |
| 슬래그로 | 77000 | 322.17 |
| 배가스로 | 88000 | 368.19 |
| 분진으로 | 11000 | 46.02 |
| 로 열손실 | 72000 | 301.25 |
| 사용열 합 | 430000 | 1799.12 |

출처: INCO 표 2, https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf. 이는 반응열 분리 장부의 예이며 표의 합이 닫히는 것은 독립 에너지 예측 정확도의 증거가 아니다. 기체/용탕 입출구 온도 및 불확도와 열손실의 직접 측정 방법: not found.

표 6의 roasted+green concentrate 비교에서 calcine 첨가비 0/5.5/11.1/22.5 wt% (green concentrate 대비)에 대해 계산/실험 Cu+Ni 매트 품위는 40.0/42.4, 48.5/50.8, 58.5/58.6, 77.0/75.0 wt%이며 슬래그 Cu는 0.70/0.67/1.19/4.77 wt%로 보고되었다. 이는 높은 품위에서 손실 변화가 큰 예이나 Cu+Ni 지표를 Cu 단독 품위로 쓰면 안 된다. 표 6에 모든 질량 및 산소·가스·열량이 없으므로 완전 수율 검증에는 부족하다. 출처 동일 PDF 표 6 및 본문 p.22–23.

### 4.4 캠페인 C — Atlantic Copper, 스페인 Huelva

María Bacedoni, Ignacio Moreno-Ventas, Guillermo Ríos (2020), *Copper Flash Smelting Process Balance Modeling*, Metals 10(9), 1229. 정광/재순환 광물조성, 블렌드 및 조업기록을 열역학 기반 수지와 비교한 1차 논문. 원문 https://www.mdpi.com/2075-4701/10/9/1229 ; DOI https://doi.org/10.3390/met10091229 ; 공개 PDF 미러 https://scispace.com/pdf/copper-flash-smelting-process-balance-modeling-7vtk6861dl.pdf.

데이터 위치: 표 4–6 (PDF p.8) 12 정광의 광물/원소 조성과 환류물 광물조성, 표 7–9 (p.9) 블렌드 비율과 분석/추정 조성, 표 10–11 월별 미량원소 데이터, 표 13–14 (p.14) 실제 및 모델 운전값. 표 7의 블렌드는 converter slag 4.67%, flue dust 1.40%, recirculating dust 6.54%, reverts 2.80%를 포함하므로 순수 신선 정광 질량과 다르다. 표 6에는 Fe₃O₄, fayalite, 황산염 등의 산화 환류물이 포함되어 있다. 재순환물 조성은 월별 분석으로 동일 조성을 적용했다는 논문 설명이 있다. 이로 인한 시간별 조성 불확도는 not found.

표 8·13의 선택 항목을 결합한 입력/관측 요약:

| 값 | Blend 1 | Blend 2 | Blend 3 | Blend 4 |
|---|---:|---:|---:|---:|
| Cu wt% feed | 25.58 | 25.36 | 25.63 | 25.35 |
| Fe wt% feed | 26.70 | 26.39 | 28.03 | 26.63 |
| S wt% feed | 29.00 | 28.67 | 28.77 | 28.98 |
| SiO₂ wt% feed | 7.32 | 9.56 | 6.30 | 5.91 |
| Pb/Zn wt% feed | 0.27/1.95 | 0.28/1.53 | 0.29/2.28 | 0.29/2.04 |
| feed t/h | 165 | 160 | 165 | 155 |
| OC Nm³ O₂/t feed | 186 | 188 | 193 | 186 |
| OE vol.% | 50.1 | 51.0 | 53.4 | 53.8 |
| 공기 온도 °C | 227 | 227 | 227 | 227 |
| flux % (원문 표기) | 8.26 | 5.24 | 10.6 | 10.0 |
| 관측 매트 Cu wt% | 63.7±1.2 | 62.7±1.4 | 66.6±1.0 | 62.6±0.8 |
| 관측 슬래그 SiO₂ wt% | 29.0±0.8 | 28.5±1.0 | 27.5±1.2 | 30.0±1.6 |

출처 표 8, 13: https://doi.org/10.3390/met10091229. ± 값은 원표의 변동 표기 그대로이다. 센서의 교정 확장불확도인지, 시료 평균의 표준오차인지 명확히 입증할 별도 계측 불확도 표는 not found. flux %의 상세 분모/원표 반올림은 원 데이터 등록 시 확인 대상으로 둔다.

| 모델 계산 출력 (표 14) | Blend 1 | Blend 2 | Blend 3 | Blend 4 |
|---|---:|---:|---:|---:|
| OC Nm³/t | 161.8 | 154.0 | 163.3 | 157.6 |
| OE vol.% | 50.1 | 55.1 | 52.9 | 59.5 |
| Flux % | 5.9 | 2.8 | 7.8 | 6.9 |
| 모델 매트 Cu wt% | 63.9 | 61.9 | 63.9 | 61.9 |
| 모델 슬래그 SiO₂ wt% | 30.0 | 30.0 | 30.0 | 30.0 |

출처: 표 14, https://doi.org/10.3390/met10091229. 여기서 저자의 모델은 목표 품위/슬래그 조성에 대한 조업점 설정 수지이므로 모델의 품위 숫자를 고정된 실측 유틸리티로부터 생성된 블라인드 순예측으로 해석하지 않는다. 또한 Blend1은 열손실 보정에 사용되었으므로 해당 OE 일치도는 독립 검증이 아니다. 산소 및 플럭스 편차가 큰데도 논문은 전반적 일치를 긍정적으로 평가한다. 이것은 저자 해석이며 본 시뮬레이터의 품질 게이트를 통과한다는 판정이 아니다.

**충분성:** 입력 조성과 설정값 및 관측 품위는 공개되어 있으나 각 블렌드의 독립 계량 출탕 매트 질량·슬래그 질량·분진 및 고온 가스 유량/조성 전부의 동일기간 실측 표, 시작/종료 재고, 계측기 불확도는 not found. 표 3의 계산 대상 또는 그림의 모델 계산 출력은 독립 관측량이 아니다. AC는 산소수지/품위·조성 비교와 역문제 재현에 유용하나 단독으로 수율 실측 폐쇄를 검증하기에 부족하다.

### 4.5 추가 1차 연구와 자료의 등급

| 연구 | 공개 근거의 위치 | 이용과 한계 |
|---|---|---|
| T. Koskinen, H. Torvela (1989), *Minerals Engineering* 2(4), 489–500, “Energy balance and operation equations of a copper flash smelting furnance based on the superposition principle” | 초록 https://www.sciencedirect.com/science/article/pii/0892687589900848 ; https://doi.org/10.1016/0892-6875(89)90084-8 | 원료별 산소 요구량·유효열·가스 발생 특성의 중첩에 대한 선행 연구. 원문 계수 전체 공개표 not found. |
| W.-h. Gui, L.-y. Wang, C.-h. Yang, Y.-f. Xie, X.-b. Peng (2007), *Transactions of Nonferrous Metals Society of China*, 17(5), 1075–1081 | 학회 저널 초록 https://tnmsc.csu.edu.cn/EN/Y2007/V17/I05/1075 ; https://doi.org/10.1016/S1003-6326(07)60228-3 | 물리 모델+퍼지 신경망, 시간지연/비선형 문제를 다룸. 공개 전체 캠페인 수지와 계측불확도 not found. |
| J.-h. Liu, W.-h. Gui, Y.-f. Xie, C.-h. Yang (2014), *Applied Mathematical Modelling*, 38(7–8), 2206–2213 | 출판사 초록 https://www.sciencedirect.com/science/article/pii/S0307904X13006471 ; https://doi.org/10.1016/j.apm.2013.10.035 | 동적 물질수지·상평형 DAE로 실제 제련소 품위 예측, 저자 보고 최대/평균 상대오차 3.3%/0.54%. 이는 해당 저자 모델의 결과이지 본 L1의 허용오차가 아니다. 전체 입력 이력, 샘플 수, 독립 수율 및 오차 정의의 원문 상세 not found. |
| N. Kemori, H. Kurokawa, Z. Kozuka (1986), *Journal of the Mining and Metallurgical Institute of Japan*, 102(1175), 41–47 | J-STAGE 초록 https://www.jstage.jst.go.jp/article/shigentosozai1953/102/1175/102_1175_41/_article/-char/en ; https://doi.org/10.2473/shigentosozai1953.102.1175_41 | 실제 자용로의 지르코니아 산소 프로브는 슬래그·매트에 적용 가능했으나 가스에서는 분진 부착과 온도차로 문제가 있었다고 보고. 모든 스트림 수지 원자료 not found. |
| Jylhä et al. (2020), *Processes* 8(4), 485; 후속 CFD–DEM (2023), *Heliyon* 9(11), e21570 | https://doi.org/10.3390/pr8040485 ; https://doi.org/10.1016/j.heliyon.2023.e21570 | 침강·응집·반응·흐름의 물리적 중요성. CFD–DEM 논문의 데이터 접근은 요청 기반이라고 명시되어 있으며 공개 공장 전체 수지 파일 not found. |

조사는 영어 학술지, 캐나다 정부 아카이브, 일본 J-STAGE, 중국 학술지 및 공식 계측 표준을 포함했다. 이번 검색 범위에서 공개 산업 캠페인 중 **동시 측정한 모든 유입/출탕/배가스/분진/열손실/재고 및 계측 불확도가 있어 질량·원소·엔탈피가 모두 닫히는 데이터 세트는 not found**이다. INCO 표 3·5는 공개된 역사적 부분 폐쇄의 가장 유용한 후보이다. PDF 스크린샷을 요청했으나 캐시 미스/HTTP 제한으로 확인하지 못한 페이지가 있고, 위 숫자는 읽을 수 있었던 원문 표 텍스트를 사용하였다. 실측값의 추가 자릿수를 추정하지 않았다.

## 5. 검증 케이스 설계와 사전 허용오차 (e)

### 5.1 검증과 교정의 분리

[확립/방법론] ASME V&V 20은 특정 검증 위치·검증량에 대해 계산과 실험의 차이를 불확도와 함께 평가하는 접근을 정의한다. JCGM 100 및 NIST TN 1297은 측정 불확도의 전파에 관한 지침이다. 이 표준들이 자용로 매트 수율에 대한 특정 허용 수치를 정해 주는 것은 아니다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6?t=1659082531978&version=1.10.

검증 순서(제안): (i) 합성 반응의 보존법칙 단위시험, (ii) 물성/상분배 독립 실험 재현, (iii) 산업 정상수지 재현, (iv) 홀드아웃 산업 순예측, (v) 실제 변화 입력 이력의 동적 검증. (i) 통과는 (iv)·(v) 통과가 아니다.

### 5.2 과거 공개 자료를 이용한 홀드아웃 후보 INCO-B

- 케이스 ID: M107-HO-INCO-1978-01.
- 교정: INCO A(1977년 8–10월 표 3)와 별도 전형 열수지(표 2). $D_{\mathrm{eff}}$는 A의 계산 71.05 또는 저자 보고 70 중 하나를 사전에 지정한다. 산소 효율, 분진율, 열손실 등은 A 또는 독립 계측으로만 결정하며 B를 보지 않고 동결한다.
- 입력 이력: 공개 B 자료의 7일 평균을 piecewise constant로 재생하는 제한된 시험. fresh concentrate 1345 t/day, Cu/Fe/S/SiO₂ 30.1/30.1/33.3/2.0 wt%; recycle dust 32 t/day, 41.8/7.9/19.7/1.7 wt%; converter slag 214 t/day, 6.9/47.9/0.9/18.9 wt%; flux 156 t/day, Fe 2.2%, SiO₂ 77.8%; 산소 286 t/day(원표 기준). 다른 설정은 입력 manifest에서 명시적으로 not found로 표시한다. 실제 시각별 이력이 아님. 단위 환산은 t/day×1000/86400 kg/s. 예를 들어 30초 tick을 선택하면 그 값을 30 s와 곱해 각 tick 입력 질량을 만든다.
- 초기/종료 재고는 not found. 집계 비교에서는 정상 상태 축적 0을 가정한다. B의 산화상/총산소분석, 환류물 온도, 기체 조성 및 열수지는 not found. L1에 필요한 경우 A에서 사전 정의한 시나리오 불확실성으로 처리하고, 확인할 수 없으면 완전한 순예측 실행을 BLOCKED_MISSING_INPUT으로 판정한다.
- 1차 예측 관측량: 7일 총 매트 출탕 질량 kg 또는 평균 t/day; 매트 수율 kg/kg fresh dry concentrate. 2차: 매트 Cu 품위 wt%, 슬래그 mass t/day, 슬래그 Cu wt%, Cu 회수율 %, 배가스 mass t/day. 예측 함수는 이들 값을 입력으로 읽어서는 안 된다.
- 정답 위치: INCO 표 5. 위 4.1–4.2절에서 보고한 값과 비교할 수 있으나 구현 담당자에게는 입력만 주고 평가자가 출력 열을 봉인한다.
- 한계: 본 조사자는 이미 B의 결과를 읽었다. 따라서 이 보고서에서 정한 모델을 B로 비교한다고 진정한 최초 블라인드 시험이 되는 것은 아니다. 실제 독립 검증은 이후 새 캠페인 또는 B의 결과를 보지 않은 별도 평가자와 사전 동결한 모델로 수행한다. 실제 시계열 독립 시험 자료 not found.

모든 입력·정답 출처: https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf (표 3, 5).

**조건부 재구성 예(검증이 아님).** B의 Cu 입력 432.987, 슬러지 Cu 5.28 t/day, 실제 매트 품위 0.45, 실제 slag 598 t/day를 이미 안다고 가정하고 $D=70$을 사용하면

$$
\widehat M_m=\frac{432.987-5.28}{0.45}-\frac{598}{70}
\approx941.92\ \mathrm{t/day}.
$$

관측 940 t/day와의 차이는 약 +1.92 t/day이다. 이것은 구리수지 재구성의 유용성을 보여주는 예시일 뿐, 관측 품위·슬래그 질량·슬러지를 입력한 결과이므로 **독립 순예측 오차로 보고하면 안 된다**. 실제 예측을 수행하지 않았으며 실측 데이터 누락으로 전체 모델 검증 통과/실패 판정은 not found. 원표 출처 위와 동일.

### 5.3 보완 홀드아웃 후보 AC-Blend4 및 실험 상평형

AC Blend 1을 교정에 사용하고 Blend 2–3을 개발용으로 사용하되 Blend4는 구현자에게 관측 품위를 숨긴다. 입력은 표 7–9의 블렌드 광물조성 및 화학, 표 13의 155 t/h, OC=186 Nm³/t, OE=53.8 vol.%, 227°C, flux 10.0% (분모 확인 필요). 모델이 예측하는 관측량은 매트 Cu wt%, 슬래그 SiO₂ wt% 및 가능한 출력 온도이다. 매트 질량 실측 not found여서 이 케이스를 수율 검증이라고 부르지 않는다. 실제 시간 이력 not found로 정상운전 비교에 한정한다. 출처: https://doi.org/10.3390/met10091229 (Tables 7–9, 13).

상평형 홀드아웃: Chen의 pSO₂=0.1 atm 계열 또는 별도 열역학 DB로 상관식을 먼저 정한 뒤 pSO₂=0.5 atm에서의 독립 연구 표 III 및 Fig.6으로 화학적 분배계수/매트 Fe/S/O를 평가하는 방식을 제안한다. pSO₂=0.5 atm의 입력 이력은 표 I의 제어 가스 및 1300°C, 4시간 평형화, 광물 투입 조건이다. 예측량은 Cu·Fe·S·O wt% 및 $D_{Cu}$ (무차원). 오차는 wt%-point 또는 무차원. Fig.6 그래프만 이용할 경우 디지타이징 오차를 포함하고 원 데이터의 표준편차를 확인한다. 특정 실험의 입력 전체와 계측 불확도 범위를 맞추지 못하면 조건부 비교로 둔다. 출처 https://doi.org/10.1007/s11663-020-01933-6.

### 5.4 오차 단위 및 사전 수용 기준

[제안] 검증량 $y$의 예측-관측 오차:

$$
e_j=\hat y_j-y_j,\quad
MAE=\frac1N\sum_{j=1}^N|e_j|,\quad
RMSE=\sqrt{\frac1N\sum_{j=1}^Ne_j^2}.
$$

$N$은 검증용 관측 구간/탭 수(입력 tick 수가 아니다). $e$와 MAE/RMSE는 $y$와 같은 단위. 매트 질량은 t/day 또는 kg/tap, 수율은 kg/kg, 매트 및 슬래그 품위는 wt%-point(예 63→65 wt%는 +2 pp), 회수율은 %-point, 온도는 K, 가스량은 kg/day 또는 정의가 동일한 Nm³/h. 상대오차 $100e_j/y_j$는 관측량이 0이 아닐 때 %; 품위의 percentage point와 혼용 금지.

수율 $Y=M/F$의 표준불확도는 1차 전파로

$$
u_Y^2=\frac{u_M^2}{F^2}+\frac{M^2u_F^2}{F^4}-\frac{2M}{F^3}\operatorname{cov}(M,F).
$$

보다 일반적으로 $\mathbf x$가 입력/측정값이고 $\Sigma_x$가 공분산 행렬이면

$$
u_c^2(y)=J\Sigma_xJ^T,\qquad J=\frac{\partial y}{\partial\mathbf x}.
$$

$u_M,u_F$는 kg 또는 동일 질량단위, $u_Y$는 kg/kg. 계통편향(계량기 zero, 시료 대표성), 반복성, 시간 정렬, 건량 환산, 시료분석 공분산, 수치오차 및 입력 파라미터 불확도를 따로 기록한다. 비선형/경계 부근에서는 상관구조를 보존한 Monte Carlo도 가능하다. 근거: NIST TN1297 및 JCGM 100, 위 URL.

독립성을 가정할 수 있을 때 비교 불확도:

$$
u_{\mathrm{val}}^2=u_{\mathrm{obs}}^2+u_{\mathrm{input}}^2+u_{\mathrm{num}}^2,\qquad
U_{\mathrm{val}}=k u_{\mathrm{val}}.
$$

독립이 아니면 공분산을 포함한다. $k$는 사전 선택한 포함확률에 맞는 coverage factor; 유효 자유도가 충분한 정규 근사라면 $k\approx2$를 사용할 수 있으나 모든 경우 95%라고 가정하지 않는다. 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6?t=1659082531978&version=1.10 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer.

사전 허용오차 $T_y$는 사용 목적에서 역산한다. 예를 들어 매트 공급계획이 허용하는 질량 오류, 후속 전로의 투입품위 허용범위, 유틸리티 장부의 비용 오차 허용치, 슬래그 구리 손실의 경제적 중요도를 담당자가 수치화한다. 검증 자료를 공개하기 전에 허용오차, 적용 구간, 주요 지표, 계산 방식 및 결측 처리 규칙을 버전 고정한다. 본 보고서는 그 현장 허용치를 확인하지 못했으므로 **산업 수용 숫자: not found**로 둔다.

보수적 세 구간 판정을 제안한다.

- PASS: $|e_y|+U_{\mathrm{val}}\le T_y$.
- FAIL: $|e_y|-U_{\mathrm{val}}>T_y$.
- INCONCLUSIVE: 그 사이 또는 $U_{\mathrm{val}}$·$T_y$가 없는 경우. 결측 입력은 BLOCKED_MISSING_INPUT으로 분리.

이는 본 프로젝트용 사전 계약의 제안이지 ASME에서 규정한 보편적 통과식이 아니다. 산업 데이터 불확도가 없다는 이유로 임의의 5%를 검증 공차로 지정하지 않는다. 원소수지 허용오차도 같은 원리로 $\sigma(r_e)$와 수치 정밀도, 입력 원소량을 기준으로 사전 결정한다. 물리 모델의 내부 보존 잔차에는 더 엄격한 수치 허용오차를 별도로 둔다.

### 5.5 실제 독립 검증에 필요한 신규 자료

[제안] 캠페인을 하나 통째로 홀드아웃하고, 시작/종료 재고·정광 공급량/광물/수분·산소 질량과 순도·플럭스·연료·환류물·매트/슬래그 탭 질량/조성·배가스·분진·냉각수 및 계측 불확도의 시간 이력을 같은 clock으로 기록한다. 목표 품위나 운영자 수동 보정값은 레시피의 입력으로 구별하되 정답 assay를 예측기에 넘기지 않는다. 교정 데이터와 검증 데이터의 시료 중복/인접 시간 누설을 막는다. 공급 유량, 가스, 시료채취 및 불확도 근거: https://www.iso.org/standard/81126.html ; https://www.iso.org/standard/79179.html ; https://www.epa.gov/emc/emc-promulgated-test-methods ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty.

## 6. 이산시간 엔진 구현 제안

### 6.1 3단계 구현

| 모델 단계 | 구성 | 사용할 결과 | 검증 한계 |
|---|---|---|---|
| L0 | Cu–Fe–S–O 화학량론 + 실리카 통과 | 반응물/생성물 kg, 이상 매트 품위, SO₂, 산소 민감도 | 동 손실, 미량원소, 열역학 및 용탕 축적 없음. 수치 검증 전용 |
| L1 | 비음수 원소 행렬 + 국소 분배/산화상/분진 + 엔탈피 | 운전 범위 내 준정상 매트/슬래그/배가스 질량 및 품위·온도 | 로별 보정, 독립 계측 검증 필요 |
| L2 | L1 + 매트·슬래그·미분리 액적 재고, 열 저장, 탭 이벤트, 지연 | 이산시간 생산량, 재고, 유틸리티 및 과도응답 | 동적 시간상수/유동 모델의 공개 실측 not found. 신규 캠페인 필요 |

이는 본 보고서의 설계 제안이다. 선행 근거: https://doi.org/10.3390/met10091229 ; https://doi.org/10.1016/j.apm.2013.10.035 ; https://doi.org/10.3390/pr8040485.

### 6.2 용탕 재고 및 이벤트

$$
I_{m,e}^{k+1}=I_{m,e}^k+m_{\mathrm{form},m,k}x_{\mathrm{form},e,k}
-m_{\mathrm{tap},m,k}x_{\mathrm{tap},e,k}+\Delta B_{m,e,k}.
$$

슬래그와 미분리 액적에 대해 동형으로 식을 적용한다. $\Delta B$는 경계 내 상간 재분배량(kg element)이며 모든 내부 상을 합하면 0이어야 한다. $m_{\mathrm{tap},m,k}$는 보유량을 넘을 수 없다. 완전혼합 탱크로 근사할 때 탭 조성은 탭 직전 재고 조성으로 한다. 열 저장은 2.6절의 $U$에 포함한다. 필요 시 반응 생성량을 1차 지연으로 표현할 수 있으나, 저장 재고 없이 출력에만 지연 필터를 걸면 물질 보존을 훼손하므로 대기/반응 중 재료 재고로 모델링한다. 탭 및 연속 반응 근거: https://doi.org/10.3390/met10091229 ; 동적 수지 근거 https://doi.org/10.1016/j.apm.2013.10.035. 체류시간·동적 파라미터는 로별 입력이며 범용 숫자 not found.

권장 함수 입출력(제안):

    step(feed_streams, oxygen_streams, flux_streams, fuel, state, dt, calibrated_parameters)
      -> matte_generated, slag_generated, exhaust, dust,
         matte_tapped, slag_tapped, state_next,
         elemental_residual, energy_residual,
         yield_metrics, uncertainty, domain_status

    1. 질량·조성·온도·표준 상태·결측 검증
    2. 원소 벡터와 광물 엔탈피 계산
    3. 산소 및 상분배 방정식 풀이 (고정 입력 유틸리티)
    4. 온도 또는 에너지 잔차 풀이; 적용 영역 검사
    5. 반응/상간 이동의 물질 벡터를 용탕 재고에 반영
    6. 탭 및 배가스/분진 이벤트를 외부 경계에 기록
    7. 전 원소/총질량/열 잔차와 상태 저장
    8. 불확도 및 OK / OUT_OF_DOMAIN / INVALID / BLOCKED 반환

모델을 저장/복원할 때 상태에는 재고, 엔탈피, 대기 반응량, 재순환 이벤트, 입력 history pointer, 파라미터 버전과 표준체적 정의를 포함한다. 생산·비용 평가 시 산소 및 연료 실제 사용량, 매트 출탕량, 슬래그 Cu 손실을 모두 보존된 장부에서 읽는다. 정상상태 모델을 연속 tick에서 호출하더라도 독립 검증 이전에 물리 시간상수를 인증하지 않는다.

### 6.3 채택용 최소 검증 체크

- 입력 Cu/Fe/S/O/Si 등 원소별 원인 추적 및 전체 질량 보존.
- 비음수 종과 상; 산소 부족, 과다, 매트 없음, 0 feed 처리.
- 화학적 용해와 기계적 슬래그 동반의 이중 계산 금지.
- 산소/공기 체적의 표준상태, 플럭스의 순도와 건조 기준.
- 순문제와 역문제의 독립 인터페이스.
- 공개 INCO 데이터의 잔차 재현과 AC 계산/운전 차이 재현.
- B 및 새로운 실제 캠페인의 블라인드 검증 계약, 결측 불확도는 보류.
- 에너지 생성항 중복 방지 및 출탕·환류 지연의 상태 저장/복원.

위 항목은 본 보고서의 제안이며 근거는 해당 절의 원소수지·평형·계측·V&V 자료이다.

## 7. 주요 참고문헌 및 자료 접근 수준

1. Bacedoni, M.; Moreno-Ventas, I.; Ríos, G. (2020). *Copper Flash Smelting Process Balance Modeling*. Metals 10(9), 1229. 원문 및 표 확인. https://doi.org/10.3390/met10091229 ; https://www.mdpi.com/2075-4701/10/9/1229 ; https://scispace.com/pdf/copper-flash-smelting-process-balance-modeling-7vtk6861dl.pdf
2. Antonioni, T. N.; Burnett, T. C.; Diaz, C. M.; Garven, H. C. (1980/1981). *INCO Oxygen Flash Smelting of Copper Concentrates*. British Columbia Copper Smelting and Refining Technologies Seminar, edited by F. C. Basham, BC Ministry Paper 1981-5, Section II. 원문 표 및 본문 확인. https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf
3. Chen, M.; Avarmaa, K.; Klemettinen, L.; Shi, J.; Taskinen, P.; Lindberg, D.; Jokilaakso, A. (2020). *Equilibrium of Copper Matte and Silica-Saturated Iron Silicate Slags at 1300 °C and PSO2 of 0.5 atm*. Metallurgical and Materials Transactions B 51, 2107–2118. 원문 및 표 확인. https://doi.org/10.1007/s11663-020-01933-6 ; https://link.springer.com/article/10.1007/s11663-020-01933-6
4. Koskinen, T.; Torvela, H. (1989). *Energy balance and operation equations of a copper flash smelting furnance based on the superposition principle*. Minerals Engineering 2(4), 489–500. 초록 확인. https://doi.org/10.1016/0892-6875(89)90084-8
5. Tavera, F. J.; Bedolla, E. (1990). *Distribution of Cu, S, O and minor elements between silica-saturated slag, matte and copper-experimental measurements*. International Journal of Mineral Processing 29(3–4), 289–309. 초록 확인. https://doi.org/10.1016/0301-7516(90)90060-C
6. Shishin, D.; Decterov, S. A. (2012). *Critical assessment and thermodynamic modeling of the Cu–O and Cu–O–S systems*. Calphad 38, 59–70. 초록 확인. https://doi.org/10.1016/j.calphad.2012.04.002
7. Liu, J.-h.; Gui, W.-h.; Xie, Y.-f.; Yang, C.-h. (2014). *Dynamic modeling of copper flash smelting process at a Smelter in China*. Applied Mathematical Modelling 38(7–8), 2206–2213. 초록 확인. https://doi.org/10.1016/j.apm.2013.10.035
8. Gui, W.-h.; Wang, L.-y.; Yang, C.-h.; Xie, Y.-f.; Peng, X.-b. (2007). *Intelligent prediction model of matte grade in copper flash smelting process*. Transactions of Nonferrous Metals Society of China 17(5), 1075–1081. 초록 확인. https://doi.org/10.1016/S1003-6326(07)60228-3
9. Jylhä et al. (2020). *Computational Approaches for Studying Slag–Matte Interactions in the Flash Smelting Furnace (FSF) Settler*. Processes 8(4), 485. 공개 본문 검색 및 기관본 내용 확인. https://doi.org/10.3390/pr8040485 ; https://acris.aalto.fi/ws/portalfiles/portal/43328835/CHEM_Jylha_et_al_2020_Computational_Approaches_Process.pdf
10. Kemori, N.; Kurokawa, H.; Kozuka, Z. (1986). *Applications of Oxygen Probes to a Copper Flash Smelting Furnace*. Journal of the Mining and Metallurgical Institute of Japan 102(1175), 41–47. 초록 확인. https://doi.org/10.2473/shigentosozai1953.102.1175_41
11. Schlesinger, M. E.; Sole, K. C.; Davenport, W. G.; Alvear Flores, G. R. F. (2021). *Extractive Metallurgy of Copper*, 6th ed., Elsevier. 목차와 도서 소개 확인, 이전 판의 공개 미리보기에서 총괄 반응 확인. https://www.sciencedirect.com/book/9780128218754/extractive-metallurgy-of-copper ; https://api.pageplace.de/preview/DT0400.9781483287850_A23884699/preview-9781483287850_A23884699.pdf
12. ISO 12743:2021, ISO 10251:2006, ISO 10258:2018, ISO 5167-1:2022. 공식 범위 확인. https://www.iso.org/standard/81126.html ; https://www.iso.org/standard/41316.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/46/74664.html ; https://www.iso.org/standard/79179.html
13. OIML R50:2014, Continuous totalizing automatic weighing instruments. https://www.oiml.org/en/publications/recommendations/50/2014/
14. US EPA, EMC Promulgated Test Methods. https://www.epa.gov/emc/emc-promulgated-test-methods
15. NIST Chemistry WebBook, Guide; CIAAW, Standard Atomic Weights. https://webbook.nist.gov/chemistry/guide/ ; https://www.ciaaw.org/atomic-weights.htm
16. JCGM 100:2008; NIST TN 1297; ASME V&V 20. 공식 범위 및 지침 확인. https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf/cb0ef43f-baa5-11cf-3f85-4dcd86f77bd6?t=1659082531978&version=1.10 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer
17. Metso, Process Advisor 및 Flash Smelting Process. 제작사 기술 설명, 독립 실험으로 취급하지 않음. https://www.metso.com/portfolio/process-advisor/ ; https://www.metso.com/portfolio/flash-smelting-process/

## 8. 최종 권고 및 근거 매핑

최종 상태: **L0/L1 구현 후보 채택, 실제 매트 수율의 독립 정확도 승인 보류, L2 동적 실측 검증 보류.** 본 보고서는 수식을 유도하고 공개 캠페인의 부분 수지를 산술 검산했으나 실제 L1의 완전한 순문제 수치해를 실행하거나 별도 신규 산업 캠페인을 확보하지 않았다. 공개 원시 계측의 결측을 수치 보정으로 숨기지 않는 것이 핵심이다.

| ID | 권고 | 뒷받침하는 근거 URL | 검증에 남은 일 |
|---|---|---|---|
| M107-R01 | 건조 정광·산소·플럭스·환류·분진·가스·탭을 포함하는 명시 경계, 내부 재순환 이중계상 금지 | https://doi.org/10.3390/met10091229 ; https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf | 모든 스트림 동기화 |
| M107-R02 | 이동 스트림 대표 샘플 및 건량 기준 입력, 교정 계량 | https://www.iso.org/standard/81126.html ; https://www.iso.org/standard/41316.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/46/74664.html ; https://www.oiml.org/en/publications/recommendations/50/2014/ | 매질별 Fe/S/O 분석 불확도 not found |
| M107-R03 | 실제 산소량·부화율·배가스 단면/습도/유량 별도 계측 | https://www.iso.org/standard/79179.html ; https://www.epa.gov/emc/emc-promulgated-test-methods ; https://doi.org/10.3390/met10091229 ; https://doi.org/10.2473/shigentosozai1953.102.1175_41 | 고온 uptake 동시 계측 불확도 not found |
| M107-R04 | 산소 화학량론 및 비음수 원소 행렬을 핵심 불변량으로 | https://doi.org/10.3390/met10091229 ; https://doi.org/10.1016/0892-6875(89)90084-8 ; https://www.ciaaw.org/atomic-weights.htm | 미량원소·광물종 적용 범위 |
| M107-R05 | 국소 분배계수, 온도/분압/조성·상 종류별 응답표 | https://doi.org/10.1007/s11663-020-01933-6 ; https://doi.org/10.1016/j.calphad.2012.04.002 ; https://doi.org/10.1016/0301-7516(90)90060-C | 전역 회귀계수 not found |
| M107-R06 | 슬래그 용해 Cu 및 동반 액적, 분진 손실을 분리 | https://doi.org/10.3390/pr8040485 ; https://doi.org/10.1016/j.heliyon.2023.e21570 ; https://doi.org/10.3390/met10091229 | 공장별 액적률·분진율·침강 시간상수 not found |
| M107-R07 | 생성 엔탈피/현열/상전이 및 냉각 손실 장부 | https://doi.org/10.3390/met10091229 ; https://webbook.nist.gov/chemistry/guide/ ; https://doi.org/10.1016/0892-6875(89)90084-8 | 독립 열손실 계측 not found |
| M107-R08 | INCO A/B 부분 수지 재현과 관측/계산 구분 | https://cmscontent.nrs.gov.bc.ca/geoscience/publicationcatalogue/Paper/BCGS_P1981-05.pdf | 완전 O/N/열수지 및 계측불확도 not found |
| M107-R09 | AC 모델의 OC/flux 및 실측 품위와 별도 비교, 역문제·순문제 분리 | https://doi.org/10.3390/met10091229 | 독립 매트 수율 및 출탕 질량 not found |
| M107-R10 | 상평형 실험, 홀드아웃 캠페인, 사전 tolerance 및 불확도 전파 | https://doi.org/10.1007/s11663-020-01933-6 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty | 실제 미열람 시계열, 수용 공차 not found |
| M107-R11 | 재고 및 출탕 이벤트를 보존하는 이산 갱신, 범위 밖 계산 보류 | https://doi.org/10.1016/j.apm.2013.10.035 ; https://doi.org/10.3390/met10091229 ; https://doi.org/10.3390/pr8040485 | 독립 동적 실험 및 시간상수 not found |
