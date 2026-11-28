---
id: M107-webgpt-practice
question_id: M107
domain: manufacturing-processes
source: webgpt-practice
title: 자용로의 정광 물질수지와 열수지
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — COPPER_FLASH_SMELTER 행의 공정 모델·실측 연결 한계
---
# M107 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 동 정광 자용제련 매트 수율: 제련소의 계측·금속수지·운전 제약을 반영한 축약 모델

조사일: 2026-11-29. 대상: 황화동 정광을 처리하여 동 매트(matte), 슬래그, 배가스 및 분진을 생산하는 자용로(FSF). 목적: TAKT와 같은 이산시간 제조 시뮬레이터에 실제 계측 가능한 입력과 출력, 물질·열수지, 운전범위, 검증 계약을 갖춘 모델을 등록하는 것.

## 0. 요약 및 기존 조사와의 차이

기존 일반 조사 원문을 GitHub master에서 읽었다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M107/webgpt.md (읽은 blob SHA 59cba451e8f8adc28a79e1fda7742a019ebbf0a0). 기존 보고서가 INCO 및 Atlantic Copper의 수지, 광물 반응식, 상평형, 일반 V&V를 상세히 다루므로 여기서는 그 내용을 반복하기보다 다음 새로운 실무 증거에 집중한다.

- AMIRA P754 금속회계 지침 개발팀의 실제 감사 경험, ISO의 시료채취 정밀도·편향·금속량 산정 규격.
- 유럽위원회 비철금속 BAT Reference Document(BREF)의 사업장별 운전 자료와 BAT 법적 배출 경계.
- 일본 사가노세키·다마노 제련소의 직접 운전 보고, Metso의 버너 개선 실적 및 HSC 계산 매뉴얼.
- 공개 운전표를 그대로 학습하기 전에 분모와 원소수지의 일관성을 검사하는 방법.

**권고:** 원소수지와 열수지를 기반으로 하는 **운전 레시피별 제약 분배 모델 + 출탕 재고 + 독립 계측 원장 + 불확도 기반 수지 조정**을 채택한다. 계산 가능한 모델과 실제 제련소에서 정확도가 입증된 모델은 다른 상태로 관리한다. Metso의 Process Advisor는 실시간 물질·열수지와 공정 및 실험실 데이터를 연결하는 벤더 사례이고, HSC 매뉴얼은 종별 조성과 사용자가 지정한 원소 분배를 사용하는 계산 사례다. 어느 쪽도 우리 모델의 정확도를 보증하지 않는다. 근거: https://www.metso.com/portfolio/process-advisor/ ; https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf (2023, §§11.1, 11.9, Figs. 13–14).

| 판단 대상 | 판정 |
|---|---|
| 원소 보존 및 엔탈피 장부 | [확립] 구현 |
| 레시피·설비 버전별 분배 입력, 열수지 및 교정 | [통상/제안] 구현 후보 |
| 실측값과 수지 조정값의 구분 및 감사 추적 | [통상/제안] 필수 |
| 공개 산업 운전 자료 기반의 정밀도/편향 검증 | 일부 자료만 확보; 완전한 동기 원시자료 not found |
| 30초 등 임의 엔진 tick에서의 동적 매트 수율 정확도 | not found |
| 규격이 지정하는 모든 제련소 공통 수율 계수와 공차 | not found |

이 보고서에서 [확립]은 보존법칙 또는 출처가 특정 조건에서 보고한 사실, [통상]은 산업 지침·운영 사례, [조건부]는 설비·자료·모델 가정에 종속되거나 독립 검증이 부족한 주장, [제안]은 우리 엔진 설계 및 유도식이다. not found는 이번 조사에서 확인하지 못했다는 뜻이지 존재하지 않는다는 뜻은 아니다. 표준은 공개 범위 설명을 확인했으며 유료 전문은 검토하지 못했다. 일부 PDF의 페이지 이미지 접근은 캐시 오류로 실패하여 검색 가능한 본문 및 구조화된 표·그림 추출을 이용했다. 숫자가 추출되지 않는 표는 임의 복원하지 않았다.

## 1. (a) 실무 공정 경계: 물류 로트가 아니라 금속 원장

### 1.1 세 가지 경계와 설비 종류

[통상] Cusano, Rodrigo Gonzalo, Farrell, Remus, Roudier, Delgado Sancho (2017), European Commission JRC, *Best Available Techniques Reference Document for the Non-Ferrous Metals Industries*, EUR 28648 EN, DOI 10.2760/8224, §13.1.2.13, Fig. 13.19 및 §3.3의 설명에 따르면 건조 정광과 산소부화 공기는 버너를 통해 반응부로 투입되고, 분리부에서 매트와 슬래그가 분리되며, 배가스는 열회수·집진으로 이송된다. https://publications.jrc.ec.europa.eu/repository/handle/JRC107041 ; https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf

[제안] 엔진에서는 아래 경계를 서로 다른 자산으로 명명한다.

| 경계 | 입력 | 출력 및 상태 | 주의 |
|---|---|---|---|
| FSF-CORE | 건조 정광, 외부 환류 분진/슬래그, 플럭스, 산소부화 공기, 연료, 전력(해당 시) | 매트·슬래그 탭, 고온 uptake 배가스와 분진, 냉각열, 용탕·부착물 재고 | 출탕구의 슬래그와 최종 폐기 슬래그는 다름 |
| FSF-GAS | 고온 배가스, 분진, 추가 공기/시약 | 회수 증기, ESP 회수분진, 외부 반출 분진, 냉각 가스 | 산소 추가·공기 침입·수분 변화 기록 |
| SMELTER-NET | 건조/제련/전로/슬래그 처리/가스 정제 연결 | 매트가 중간재라면 내부 스트림, 외부 생산물 및 폐기물 | 내부 재순환은 순투입량으로 재계상하지 않음 |

근거: 위 BREF Fig. 13.19, §§3.3, 13.1.2.13; https://www.metso.com/portfolio/flash-converting-process/ (전로 슬래그의 환류 옵션).

[확립/통상] 모든 flash furnace가 매트를 생산하는 것은 아니다. BREF §3.3과 BHP의 Olympic Dam 환경관리 매뉴얼 FY26, Fig. 13-4(p.57, 도면 ODE0000-0-0445)는 direct-to-blister 설비와 슬래그 청정로를 명시한다. 이 도면에는 정광 공급 50–70 t/h, 실리카 플럭스 약 1 t/h(95% SiO₂), 회수 분진 약 7 t/h 등 설계·운전 표시가 있으나 주 생산물은 blister copper이다. 따라서 그 설비를 매트 생성식의 교정 자료로 쓰지 않는다. https://www.bhp.com/-/media/bhp/regulatory-information-media/copper/olympic-dam/olympic-dam/environment-protection-and-management-program-current-sa-govt/environmental-management-manual_fy26_final.pdf ; https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf

[제안] 전극을 포함한 다마노 FSFE는 일반 FSF와 분리된 equipment_variant로 등록하고, 별도 슬래그 정련이 있는 경우 역시 경계 메타데이터에 넣는다. 근거: Takesue (1981), https://doi.org/10.2473/shigentosozai1953.97.1122_637.

### 1.2 원소별 금속회계 표준이 요구하는 계측

[통상] AMIRA P754 개발팀 Gaylard, Morrison, Randolph, Wortley, Beck (2009), *Extending the Application of the AMIRA P754 Code of Practice for Metal Accounting*, SAIMM Base Metals Conference, pp.15–38, Fig.3 및 pp.36–37은 계량·시료·분석에서 출발하는 데이터 관리와 수지 조정, 보고, 예외 승인 체계를 제시한다. 실제 초기 감사에서는 계량·시료채취 장비의 선정·설치·유지보수 및 데이터 통제가 불충분한 사례가 관찰됐다. 따라서 수지 계산 알고리즘만 맞는다고 신뢰 가능한 금속회계가 되는 것은 아니다. https://www.saimm.co.za/Conferences/BM2009/015-038_Gaylard.pdf. SGS도 AMIRA 기반으로 계량기 교정 및 수지 조정 절차를 감사한다고 설명한다. https://www.sgs.com/en-kr/services/audits-and-metal-accounting.

| 계측/표준 | 공개 확인된 적용 범위 | 엔진에 추가할 계약 |
|---|---|---|
| ISO 12743:2021 | 정광의 대표 시료, 이동 스트림 우선; stopped-belt 참조; 슬러리 제외 | 채취 위치, increment ID, composite lot, 시간, 분석 대상 로트. https://www.iso.org/standard/81126.html |
| ISO 12744:2025 | 1차 채취, 시료 처리·분석·물성·수분 정밀도를 표준편차로 평가. 2006판 대체 | sampling_sd, preparation_sd, analysis_sd; 단위를 보존. https://committee.iso.org/standard/81916.html |
| ISO 13292:2006 | ISO 12743에 따른 시료채취 편향 비교; ISO 공식 페이지상 2025년 확인 | reference sampler 대비 bias 시험과 결과 기록. https://committee.iso.org/standard/41318.html |
| ISO 12745:2008 | 거래·운송용 정광 습량 측정의 편향·정밀도 및 정적 저울 선형성 평가 | 계량 QA 방법의 참고; 로내 고온 탭 계량에 직접 적용된다고 주장하지 않음. https://www.iso.org/standard/45783.html |
| ISO 13543:2016 | 정광 로트의 습량·수분·건량 분석값에 기반한 함유 금속량과 분산/신뢰구간 산정 | mass_basis, lot_copper, confidence_interval. https://www.iso.org/standard/63363.html |
| ISO/IEC 17025:2017 | 시험·교정 실험실의 역량, 일관성, 공평성 | 시험법/실험실/교정성적서 ID 및 유효범위; 인증 자체가 정확도 수치는 아님. https://www.iso.org/standard/17025 |
| ISO 5167-1:2022 | 차압 유량 측정의 범위 제한을 갖는 일반 규격 | 가스 계측의 압력·온도·유량 보정 및 실제 설치 조건 확인. https://www.iso.org/standard/79179.html |
| EU Decision 2016/1032, BAT 10, 49 | 배출 모니터링과 해당 배출원의 SO₂ 배출수준 | 환경 측정 지점·평균 기간·배출원 별도 ID. https://eur-lex.europa.eu/legal-content/en/TXT/?uri=CELEX%3A32016D1032 |

2026-11-29 조사 시 ISO/CD 12743 신판은 개발 중이며 2021판을 대체할 예정으로 표시된다. 아직 발행 규격으로 간주하지 않는다. https://www.iso.org/standard/95819.html. SEMI/VDA/VDI/SAE/ASTM 중 동 FSF 매트 수율 자체를 정하는 전용 계산 규격은 이번 조사에서 not found. 관련 표준을 억지로 적용하지 않는다.

### 1.3 계측 지점·원시값·실패 시 처리

| 태그 | 실제 입력 또는 측정값 | 처리 규칙 [제안] | 근거 |
|---|---|---|---|
| Feed | 건조기 전후 습량/건량 계량, 블렌드 Cu/Fe/S/Si/O 및 수분; 필요시 mineralogy와 입도 | 체류/수송 지연을 반영하여 계량 구간에 분석 로트를 할당. Cu/Fe/S만으로 광물상 유일 추정 금지 | https://www.iso.org/standard/81126.html ; https://doi.org/10.3390/met10091229 |
| Flux | 개별 계량, SiO₂와 Fe/Ca/Al 등 분석, 수분 | 순수 SiO₂로 가정하지 않고 실제 성분과 산화상 기록 | https://doi.org/10.2473/shigentosozai1953.97.1122_637 ; https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf |
| Blast | 실제 공기 유량, 산소 유량·농도, 혼합 기체 농도, 온도/압력/수분, 표준상태 | 별도 측정인지 합계에서 역산한 값인지 명시, 중복 계상 금지 | https://www.jstage.jst.go.jp/article/shigentosozai1953/103/1190/103_1190_245/_pdf/-char/ja ; https://www.iso.org/standard/79179.html |
| Furnace gas | uptake의 총 가스 유량과 조성, SO₂/O₂/N₂/CO₂/CO/H₂O 등, 온도와 분진 | 기체와 분진 질량 분리; 측정 위치/건습·희석 기준 고정 | https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf |
| Slag/Matte | 개별 출탕 질량, 동/철/황 등 분석 및 온도, 탭 이벤트 | 평균 품위와 질량을 별도로 기록; 대표 시료와 시간 정렬; 고온 용탕 계량 불확도 not found | https://www.saimm.co.za/Conferences/BM2009/015-038_Gaylard.pdf ; https://doi.org/10.2473/shigentosozai1953.97.1122_637 |
| Recycle | 집진기/보일러 분진, 전로 슬래그, 침적물 청소 및 환류 | 생성과 재투입의 source_id, 경계 및 시간 별도; 물질재고 유지 | https://www.jstage.jst.go.jp/article/shigentosozai1953/103/1190/103_1190_245/_pdf/-char/ja (Fig.3) |
| Heat | 연료 질량과 발열량, 전극 전력, 공기 예열 온도, 냉각수 유량/입출구 온도, 보일러 증기 | 측정된 유틸리티와 추정된 열손실 분리, 연료와 폐열 중복 없음 | https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf ; https://doi.org/10.2473/shigentosozai1953.97.1122_637 |

다마노의 Takesue(1981), *Copper Operation at Tamano Smelter*, Journal of the Mining and Metallurgical Institute of Japan 97(1122), pp.637–642, §2.3은 입고 컨베이어 계량 및 자동 시료채취, 배딩 블렌딩, 실리카 광석의 계량 투입, 건조 후 수분 약 0.3%를 기술한다. 이는 실제로 채택했던 계측 흐름이지 최신 모든 제련소의 공통 수분 목표는 아니다. https://doi.org/10.2473/shigentosozai1953.97.1122_637 ; https://www.jstage.jst.go.jp/article/shigentosozai1953/97/1122/97_1122_637/_pdf.

가스 경계의 실무 함정: JRC BREF §3.3.3 및 Table 3.42 전후에 따르면 일부 유럽 로의 원 배가스는 SO₂ 20–45%, 약 1350–1400°C로 기술되고, 폐열보일러에서 400°C 미만으로 냉각되고 집진된다. 반면 EU BAT 49 Table 6의 1차 동 생산 50–500 mg/Nm³는 황산·액체 SO₂ 설비 또는 발전소로 보내지지 않는 대상 배출원에 대한 일평균/채취기간 평균 배출수준이다(각주 조건 포함). 원 배가스의 SO₂ 조성과 굴뚝 배출수준은 동일 지표가 아니다. https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf ; https://eur-lex.europa.eu/legal-content/en/TXT/?uri=CELEX%3A32016D1032. 고농도 원 가스의 해당 분석기 설치 사양, 전체 농도 교정 불확도, uptake 단면별 동시 유량 측정 불확도: not found.

## 2. (b) 현장에서 쓰이는 계산 구조를 축약하는 방법

### 2.1 원소 입력량 및 지표

[확립/제안] ISO 13543의 개념을 엔진에 구현한다. 로트 r의 습량 W_r(kg), 습량 기준 수분 w_r(kg/kg), 건량 기준 e 원소 질량분율 x_{r,e}(kg/kg dry)를 사용한다.

$$
F_r=W_r(1-w_r),\quad B_{r,e}=F_rx_{r,e}.
$$

$$
B_{e,k}=\sum_{r\in in}B_{r,e,k},\quad 
r_{e,k}=B_{e,k}-\sum_{r\in out}m_{r,k}x_{r,e,k}-(I_{e,k+1}-I_{e,k}).
$$

$B$는 kg element/tick, $m$은 kg stream/tick, $I$는 kg element, $r$은 kg element/tick. 고온 액체·가스에는 습량 보정 대신 각각의 실제 상태와 성분 기준을 적용한다. kg 단위의 총질량 및 원소 잔차는 0이 되어야 하지만 총 몰수와 기체 체적은 보존량이 아니다. 근거: https://www.iso.org/standard/63363.html ; HSC 2023 §11.1 https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf.

$$
Y_m={m_{m,tap}\over F_{fresh}},\quad
G_m={B_{m,Cu}\over m_{m,tap}},\quad
R_{Cu,m}={B_{m,Cu}\over B_{in,Cu}},\quad 
L_{Cu,s}={B_{s,Cu}\over B_{in,Cu}}.
$$

위에서 $Y_m$은 kg matte/kg fresh dry concentrate, $G_m$은 kg Cu/kg matte, $R$과 $L$은 무차원이며 % 표시 시 100배. 분모의 fresh와 total blend를 구분하고, 출탕분과 생성분을 구분한다. 재고 증감이 있을 때 단기간 출탕 회수율은 생성 회수율과 일치하지 않는다. 정의는 프로젝트 제안이며 AMIRA 금속회계와 FSF 물질 흐름을 근거로 한다. https://www.saimm.co.za/Conferences/BM2009/015-038_Gaylard.pdf ; https://www.metso.com/portfolio/process-advisor/.

### 2.2 실제 산소 공급 계약

$$
\dot V_{N,O_2}=\sum_j y_{O_2,j}\dot V_{N,j},\quad
OC={\dot V_{N,O_2}\over \dot F_{dry}},\quad
OE=100{\dot V_{N,O_2}\over\sum_j\dot V_{N,j}}.
$$

$\dot V_N$은 동일 표준상태의 Nm³/h, $y$는 O₂ 몰/체적 분율, $\dot F_{dry}$는 t/h, OC는 Nm³ O₂/t dry feed, OE는 vol.%. 실측 산소 유량과 공기 내 O₂를 함께 합산한다. 분모가 신선 정광인지 전체 장입 혼합물인지 레시피별 명시. 표준 온도·절대압력·건습 기준이 없으면 다른 자료의 Nm³를 직접 합산하지 않는다. 이상기체 근사 변환식은 $\dot n_j=P_N\dot V_{N,j}/(RT_N)$ (R을 Pa·m³/kmol·K로 쓰면 kmol/h), $\dot m_j=M_j\dot n_j$ (kg/h). 근거: https://doi.org/10.3390/met10091229 ; https://www.iso.org/standard/79179.html ; HSC §11.1은 밀도자료가 불충분하면 체적보다 질량/몰량 입력을 권장한다. https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf.

### 2.3 벤더 HSC 방식: 원소 분배 행렬과 반응 가능한 종

Kobylin, Roine, Björklund (2023), Metso Finland Oy, *HSC – Heat and Material Balance*, §11 및 Figs.13–14(pp.19–20)는 열수지 모듈을 평형 계산과 구분하며, 유입 종과 유출 종, 온도와 양을 연결하고 원소가 각 생성물/종에 배정되는 분율을 사용자 입력으로 지정하는 예제를 제공한다. https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf.

[제안] 그 구조를 코드에서 다음처럼 구현한다. $\mathbf a$를 원소-화학종 행렬(원소 e의 원자수/종 1분자), $\mathbf n$을 각 종의 kmol/tick, $\mathbf b$를 반응에 참여하는 원소 kmol atoms/tick으로 정의한다.

$$
\mathbf A\mathbf n=\mathbf b,\quad \mathbf n\ge0.
$$

원소 e의 각 출력 상 p에 분배할 비율 $\pi_{e,p}$ (kg element in phase / kg element available), 전체 분배에 대해 $\sum_p\pi_{e,p}=1$. 예를 들어 Cu의 매트/슬래그/분진/기체 분율을 $\pi_{Cu,m},\pi_{Cu,s},\pi_{Cu,d},\pi_{Cu,g}$로 한다.

$$
B_{m,Cu}=\pi_{Cu,m} B_{Cu,available},\quad
m_m={B_{m,Cu}\over G_m}.
$$

단, $G_m$은 실제 assay를 미리 주입하지 않고 종별 반응 및 분배로 구한다. 예를 들어 Cu₂S와 FeS만 있는 매트를 가정하면

$$
m_m=M_{Cu_2S}{n_{Cu,m}\over2}+M_{FeS}n_{Fe,m},\quad G_m={M_{Cu}n_{Cu,m}\over m_m}.
$$

$M_i$는 kg/kmol, $n_{e,m}$은 매트 내 원소 kmol atoms/tick. Cu, Fe 분율과 S/O 수지가 서로 불일치하면 독립 분율들을 무조건 적용할 수 없다. 실제로는 FeS 산화에 필요한 O, 황의 SO₂ 전환, 산화물의 O, 연료 연소, 잔류 O₂를 동시에 제약한다. $2CuFeS_2+O_2\to Cu_2S+2FeS+SO_2$, $FeS+1.5O_2\to FeO+SO_2$는 이상화 반응이다. 슬래그는 FeO/Fe₃O₄/SiO₂ 등과 Cu 손실을 포함하여 별도 종 또는 상으로 구성한다. 이미 존재하는 산화물의 산소도 입력 벡터에 넣는다. 근거 및 반응 가정: 기존 보고서의 유도와 Bacedoni et al. (2020), https://doi.org/10.3390/met10091229 ; 벤더의 원소 배정 방식 https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf.

[제안] 제약 최적화의 예:

$$
\min_{\mathbf n\ge0}\sum_{e,p}w_{e,p}
\left({B_{e,p}(\mathbf n)\over B_{e,available}}-\pi^*_{e,p}(\mathbf z)\right)^2,\quad
\mathbf A\mathbf n=\mathbf b.
$$

분모가 0인 성분의 분배항은 제외. $\mathbf z$는 실측 OC/OE, 온도, feed chemistry, burner_revision, slag-cleaning variant, 조업상태. $w$는 무차원 가중치(교정 자료의 신뢰도에 기반); $\pi^*$는 물리 제약을 만족하는 로별 사전 분배표. HSC의 예제를 그대로 최적화 알고리즘으로 구현했다는 의미는 아니다. 이 목적함수는 본 연구 제안이다. 가능한 해가 없으면 OUT_OF_DOMAIN/INVALID_MASS_BALANCE를 반환하고 수지를 강제 보정해 보이지 않는 손실을 만들지 않는다.

실제 로의 완전한 상평형 또는 동역학까지 요구한다면 별도 열역학 계산/현장 교정이 필요하다. 고정 분배는 출탕의 측정 Cu 품위를 알고 나서 사용하면 회계 재구성이지 순예측이 아니다. 제련소별 $\pi(\mathbf z)$를 독립 측정한 전 범위 데이터와 불확도: not found.

### 2.4 열수지와 폐열

[확립/제안] HSC와 같은 입출력 엔탈피 수지로 구성한다. 동일 기준온도 $T_0$의 생성엔탈피를 포함한 몰 엔탈피:

$$
h_i(T)=\Delta_fH_i^\circ(T_0)+\int_{T_0}^T c_{p,i}(T')dT'+\sum_l\Delta H_{i,l}.
$$

$h_i$와 상변화열은 kJ/kmol, $c_p$는 kJ/(kmol K), 온도는 K.

$$
U_{k+1}-U_k=\sum_{in,i}n_i h_i(T_{in})
-\sum_{out,i}n_i h_i(T_{out})+
P_{el}\Delta t+Q_{ext}-Q_{loss}.
$$

$U$는 kJ, $n_i$는 kmol/tick, $P_{el}$은 kW, $\Delta t$는 s, $Q$는 kJ/tick. 연료 종과 연소 생성물이 수지에 들어 있으면 별도의 LHV 열을 중복해서 넣지 않는다. 반응열만 사용하는 다른 엔탈피 기준과 혼합하지 않는다. HSC 2023 §11.1은 전력 투입, 열손실, 온도수지 계산을 명시한다. https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf.

실측 냉각 유틸리티의 열량은 다음 근사로 기록할 수 있다.

$$
Q_{cool}=\int_{t_k}^{t_{k+1}}\dot m_w c_{p,w}(T_{out}-T_{in})dt,\quad
Q_{steam}=\int\dot m_v(h_v-h_{fw})dt.
$$

$\dot m$ kg/s, 물 비열 kJ/(kg K), 증기/급수 엔탈피 kJ/kg, $Q$ kJ. 증기 생산량만으로 열량은 정해지지 않으므로 압력·온도·건도·급수 조건을 확보해야 한다. 폐열보일러가 FSF-CORE 외부라면 이미 고온 배가스 엔탈피로 내보낸 열을 다시 로 손실에 넣지 않는다. 근거: HSC §11 및 BREF의 폐열회수 설명 https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf ; https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf.

HSC §11.1 식(1)의 공랭·자연대류 반응기 1차 손실 추정식:

$$
H_{loss}=(6.8+0.046 T_2)(T_2-T_1)A \quad [\mathrm{kcal/h}].
$$

$T_2$는 외표면 °C, $T_1$은 주변 °C, $A$는 m². 6.8 및 0.046은 이 식의 단위계에 결합된 경험계수다. 수냉 재킷이 있는 자용로 내벽 온도를 대입하는 것은 범위 위반이다. 이 식의 실험적 불확도와 FSF에 대한 검증 범위 not found; 실제 냉각열 측정을 우선한다. https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf.

### 2.5 실측 원장과 조정 원장을 분리한다

[통상] AMIRA P754는 수지 조정, 예외 및 책임 있는 검토를 강조한다. https://www.saimm.co.za/Conferences/BM2009/015-038_Gaylard.pdf. [제안] 원시 측정 벡터 $\mathbf z$와 조정 벡터 $\mathbf x$를 구분하고 계측 공분산 $\Sigma$에 근거하여

$$
\min_{\mathbf x}(\mathbf x-\mathbf z)^T\Sigma^{-1}(\mathbf x-\mathbf z)
\quad\text{s.t.}\quad C\mathbf x=\mathbf d,\quad \mathbf x\ge0
$$

로 조정한다. 여기서 원소 질량으로 변환한 변수는 kg, 선형 제약 $C\mathbf x=\mathbf d$는 입력-출력=재고 변화, $\Sigma$는 해당 변수 단위의 공분산(kg² 등)이다. 단위가 섞이면 $\Sigma$의 상응 단위를 보존. 선형·비음수 제약이 비활성이고 역행렬이 존재하는 경우

$$
\mathbf x=\mathbf z-\Sigma C^T(C\Sigma C^T)^{-1}(C\mathbf z-\mathbf d).
$$

원시잔차의 표준화는 $r_e/u(r_e)$, $u^2(r_e)=J_e\Sigma J_e^T$로 한다. $J_e$는 해당 잔차의 측정 민감도. 공분산이나 편향 근거가 없으면 동일 가중치 조정을 자동으로 실측값으로 발표하지 않는다. 조정 전/후, 원시 시료 ID, 변경 이유, 승인을 저장한다. 이 수식은 본 연구가 AMIRA 원칙을 구현하기 위해 제안한 최소 선형 예제이며 AMIRA 표준의 지정 알고리즘이라는 주장이 아니다. 불확도 근거: https://www.iso.org/standard/63363.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty.

특히 수지 조정에 매트 질량 관측치를 사용한 뒤 같은 관측치를 예측 정답으로 채점하면 독립 검증이 아니다. 모델 예측, 관측, 회계 조정값을 서로 다른 데이터 필드와 권한으로 관리한다.

## 3. (c) 현장 수치: 운영점·분배계수·측정 범위를 혼동하지 말 것

### 3.1 사업장별 산소부화 및 처리량

출처: Cusano et al. (2017), JRC BREF, Table 3.42 part 1 (인쇄 p.273 전후), https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf. 표의 capacity는 설비 용량이지 매일 달성하는 실측 유량이 아니다.

| FSF 사업장 | O₂ enrichment (%) | 설비 capacity (t/day) | 폐열보일러 증기 (t/h) |
|---|---:|---:|---:|
| Atlantic Copper | 40–60 | 4000 | 52 |
| Aurubis Hamburg | 55–60 | 4000 | 49 |
| Aurubis Pirdop | 45–60 | 4000 | 54 |
| Boliden Harjavalta | 65–85 | 2180 | 40 |

같은 BREF §13.1.2.13은 여러 설비의 산소부화가 약 30–90% 범위라고 설명한다. 이 값들은 설정 가능한 전 세계 보장 범위가 아니라 문헌에 보고된 서로 다른 운전/설계 조건이다. 증기량은 열손실 계수가 아니고, 압력/급수 상태가 필요하다. 각 사업장에 대한 실제 동시 원소수지와 계측 불확도는 해당 표에서 not found.

### 3.2 분배 수치의 실제 의미

Metso 2023 HSC Fig.14(p.20)의 FSF 예제:

| 원소 | 매트에 지정한 분율 | 슬래그에 지정한 분율 | 분진에 지정한 분율 |
|---|---:|---:|---:|
| Cu | 88.0% (Cu₂S) | 4.0% (Cu₂O) | 8.0% (Cu₂O) |
| Fe | 10.5% (FeS) | 58.0% (철 규산염) + 26.0% (Fe₃O₄) | 5.5% (Fe₃O₄) |
| Ca | — | 94.0% | 6.0% |

분모는 각 해당 원소의 배정 대상 전체량이다. 이 수치는 벤더 교육용 **사용자 입력**이며 실제 제련소에서 계측한 Cu 회수율, 보편 계수, 정밀도 또는 범위가 아니다. https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf. 실측 분배계수의 로별 교정 범위와 표준편차는 not found.

현장 비교자료로 Elmira Moosavi-Khoonsari, Nagendra Tripathi (2024), *Gold Recovery from Smelting Copper Sulfide Concentrate*, Processes 12, 2795, Table 2(a), p.16을 보조 활용한다. Rio Tinto Commercial 소속 공동저자가 참여한 산업 데이터 종합이며 원시 동기 계측표는 아니다. https://espace2.etsmtl.ca/id/eprint/30364/1/Moosavi-Khoonsari-E-2024-30364.pdf.

| 자료 내 설비 | 매트 Cu wt% | 슬래그 전체 Cu wt% | 슬래그 온도 °C | SiO₂/Fe 질량비 |
|---|---:|---:|---:|---:|
| Pasar | 54–56 | 0.63 | 1240 | 0.87–1 |
| Aurubis | 63 | 1.50 | 1250 | 0.82 |
| Saganoseki | 63 | 0.80 | 1260 | 0.96 |
| Tamano | 63.5 | 0.74 | 1254 | 0.85 |
| Toyo | 62 | 0.86 | 1255 | 1.13 |
| Kennecott | 66.5–74.5 | 0.5–4 | 1320 | 0.64, 0.8 |

위 표의 단위·분모는 각각 매트 또는 슬래그 질량, 원소 Fe 질량 대비 SiO₂ 질량이다. [조건부] 매트 품위/전체 슬래그 Cu 비율 $D_{app}=G_m/x_{s,Cu}$ (무차원)는 예를 들어 Aurubis 63/1.50=42, Saganoseki 63/0.80=78.75, Toyo 62/0.86≈72.1이다. 이는 표의 단순 산술이며 상평형 분배계수가 아니다. 전체 슬래그에는 용해 Cu와 동반된 매트 등이 함께 들어갈 수 있고, 상기 논문은 화학/물리 손실을 분리하여 일부는 추정한다. 예를 들어 Aurubis의 Table 2(a)에 실린 화학 0.45 wt%, 물리 1.05 wt%는 독립 동시 분석으로 확인된 새로운 현장 계수가 아니다. 해당 표·방법·한계: 위 논문 pp.16, 30. 따라서 $D_{app}$를 로별 초기 민감도 조사에만 쓰고 독립 검증된 $\pi$나 $D_{eq}$로 등록하지 않는다.

### 3.3 버너와 설비 상태가 계수를 바꾸는 현장 증거

[통상/조건부] Metso Outotec (2022-12-14), Smelting Newsletter, *Stronger together: Metso Outotec develops Flash Smelting technology alongside customers to achieve optimal results*, Atlantic Copper 공동 개선 사례. 기존 공기 공급 채널의 비대칭과 불균일한 벽 열부하를 보고하고 2017년 버너/덕트 개조, 2020년 분배기 개선 이후의 비교를 제시한다. 벤더 작업장 시험에서 분배기의 절반에 55 t/h(전체 110 t/h에 해당)를 공급한 조건에서 평균 대비 ±1.4 %-unit, 한쪽 공급 132–138 t/h 조건에서 ±1.2 %-unit이 보고된다. 이것은 분배 균일도 결과이지 매트 수율 오차 또는 계측기의 표준불확도가 아니다. https://www.metso.com/insights/blog/mining-and-metals/stronger-together-metso-outotec-develops-flash-smelting-technology-alongside-customers-to-achieve-optimal-results/.

동 자료의 현장 비교 구간은 V1 staggered 누적 8.5개월(2020.5–2021.11 중 여러 구간), V2 aligned 누적 7개월(2021.6–2022.4), V3 swirl 13일(2021.5–6)이다. 벤더는 슬래그 Cu 감소 및 열부하 분포 개선을 보고하며 V3 기간이 짧아 결론을 내리기 어렵다고 명시한다. 수치 원자료와 신뢰구간은 공개 페이지에서 not found. 개선 사례 자체는 운전 조건과 설비 버전의 상호작용을 모델에서 분리해야 한다는 근거이지 무작위 인과실험은 아니다. 출처 위와 동일.

[제안] 다음 조건이면 레시피별 축약 모델의 승인 범위를 벗어난 것으로 처리한다.

| 모델이 무너지는 조건 | 현장 근거 | 엔진 처리 |
|---|---|---|
| 버너 정렬/분배기 변경·부착물 누적 | Metso 2022 공동 개선 사례 | burner_revision, buildup_state를 분리; 무교정 계수 이식 금지 |
| 공급량이 올라가 uptake/보일러의 흐름이 제한됨 | Saganoseki 1987 기술보고: 초기 70 t/h 이상에서 융착분진 때문에 가스 흐름 문제 | throughput cap을 열수지와 별개로 제약; 막힘 상태 별도 |
| 전극으로 슬래그를 추가 정련하는 로 | Tamano 1981 FSFE | 전력 및 전극 조건을 추가하고 일반 FSF와 교정 분리 |
| direct-to-blister 또는 flash converter | JRC BREF, BHP Olympic Dam, Metso flash converting | 다른 모델로 라우팅 |
| 슬래그 조성/온도가 바뀌어 고형상 또는 미분리 액적 발생 | HSC의 분배 입력 한계, 2024 산업 데이터 종합 | 상평형/침강 모델 추가 또는 범위 밖 처리 |

근거 URL: https://www.metso.com/insights/blog/mining-and-metals/stronger-together-metso-outotec-develops-flash-smelting-technology-alongside-customers-to-achieve-optimal-results/ ; https://www.jstage.jst.go.jp/article/shigentosozai1953/103/1190/103_1190_245/_pdf/-char/ja ; https://doi.org/10.2473/shigentosozai1953.97.1122_637 ; https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf ; https://www.bhp.com/-/media/bhp/regulatory-information-media/copper/olympic-dam/olympic-dam/environment-protection-and-management-program-current-sa-govt/environmental-management-manual_fy26_final.pdf ; https://www.metso.com/portfolio/flash-converting-process/ ; https://espace2.etsmtl.ca/id/eprint/30364/1/Moosavi-Khoonsari-E-2024-30364.pdf.

보편적 최소/최대 부하, 체류시간, settling 효율, 실제 로의 분진률 곡선, 열손실의 절대 실측 범위, 임의 tick에서의 과도응답 계수: not found. 개별 운전점 범위를 전역 유효영역으로 해석하지 않는다.

## 4. (d) 공개 운전 캠페인: 수지가 실제로 닫히는지 검사

### 4.1 사가노세키 1986년 9월 — 운영자가 직접 보고한 실적

末永近志·前田正俊·安田豊 (1987), 「佐賀関における最近の自溶炉操業について」, 日本鉱業会誌 103(1190), pp.245–248 전후, 특히 제2표(p.247), 제3표 및 Fig.4. 저자는 일본광업 사가노세키 제련소 소속. https://www.jstage.jst.go.jp/article/shigentosozai1953/103/1190/103_1190_245/_pdf/-char/ja.

1986년 9월 한 로 고부하 운전 실적 제2표:

| 항목 | 보고값 |
|---|---:|
| 운전일수 | 30 day/month |
| 정광 | 62,920 t/month |
| 스크랩류 | 1,640 t/month |
| 로 장입량 | 90.0 t/h |
| 매트 품위 | 59.0% |
| 공기 유량 | 668 Nm³/min |
| 산소 공급 | 93 Nm³/min |
| 전체 송풍 | 761 Nm³/min |
| 산소 농도 | 30.0% |
| 송풍 온도 | 922°C |
| 분코크스 | 800 kg/h |
| 증기 발생 | 32 t/h |
| 황산 생산 | 47,300 t/month |

위 수치는 원표에서 발췌. 장입량의 세부 분모(정광/환류/플럭스 포함 여부), 농도의 정밀도, 표준체적 기준, 분석/계량 불확도 및 각 시각의 입력 원자료는 not found. 월간 황산량은 전로 등과 연결된 제련소 지표여서 FSF uptake의 SO₂로 직접 환산하지 않는다.

[유도] 보고된 혼합가스 농도와 합계유량으로부터 표의 장입량 기준 산소 coefficient는

$$
OC_{charge}={761\times0.30\times60\over90}=152.2\ {\rm Nm^3\ O_2/t\ charge}.
$$

산소 공급 라인 93만 나누면 62.0 Nm³ supplied gas/t charge로, 공기 속 O₂를 무시하게 된다. 152.2는 반올림 표로부터 계산한 값이지 계측기 정밀도가 아니다. 근거: 제2표, 위 URL.

제3표는 75 t/h 대비 90 t/h의 에너지 원단위 **비용 지수**를 전체 100→91, 자용로 내부 연료 비용 100→58, 산소 플랜트 전력 비용 100→147로 보고한다. 이는 75 t/h 조업을 100으로 둔 광석 t당 비용이지 kWh/t나 열효율을 직접 측정한 값이 아니다. 같은 보고서는 공급량을 올릴 때 융착분진과 보일러 병목이 발생한 경험을 기술한다. 따라서 공급량, 산소 비용, 냉각·보일러 용량을 독립 제약으로 둔다. https://www.jstage.jst.go.jp/article/shigentosozai1953/103/1190/103_1190_245/_pdf/-char/ja.

**자료 판정:** 실제 산업 캠페인 B급(집계 운전점 및 일부 유틸리티 검증 가능). 독립 매트 탭 질량, 각 입력의 Cu/Fe/S/O, flux·슬래그·gas·dust의 동시 질량과 조성, 초기/종료 재고 및 불확도: not found. 전체 질량·원소·열수지 폐합 및 독립 수율 검증은 불가능. 월간 전로 매트 처리량을 해당 로의 생성 매트량으로 간주하지 않는다. 공개 PDF 이미지 접근 실패로 표는 구조화 텍스트를 확인했으며 원시 스캔과 대조 검수할 것을 권고한다.

### 4.2 다마노 1979 회계연도 — FSFE의 분석표와 운전표

Tatsuo Takesue (1981), *Copper Operation at Tamano Smelter*, Journal of the Mining and Metallurgical Institute of Japan 97(1122), pp.637–642, Fig.2(p.638) 공정흐름, Table 3(p.639) 1979 회계연도 원료·중간재·제품 분석 평균, Table 4(p.640) 운전 실적과 원단위. https://doi.org/10.2473/shigentosozai1953.97.1122_637 ; https://www.jstage.jst.go.jp/article/shigentosozai1953/97/1122/97_1122_637/_pdf.

본문과 초록에서 확인한 이 설비의 당시 조건: 건조 광석 수분 약 0.3%, 열풍 약 440°C, 로 배가스 약 1250°C, SO₂ 약 8%, 매트 Cu 약 54%, 슬래그 Cu 0.6 wt% 미만(본문에서 약 0.5%). 분리부에 전극을 넣어 별도 슬래그 청정로를 생략한 설비로 보고된다. 이 수치는 설비 고유 관찰이며 현재 다마노 또는 다른 FSF에 그대로 적용되지 않는다. 출처 위와 동일.

표 3–4의 위치는 확인했으나 페이지 이미지 접근 실패로 전체 셀을 검증할 수 없었고 계측기 불확도도 not found. 따라서 1979년 자료를 완전한 폐합 캠페인으로 선언하지 않는다. 교정 단계에서는 스캔 원본에서 전체 셀과 분모를 검수한 후 사용해야 한다. 공개 정보만으로 확보된 것은 설비 종류·계측 구조·품위·운전점 수준이다.

### 4.3 2024 산업 데이터 표: 표가 있어도 원소수지의 폐합은 보장되지 않는다

Moosavi-Khoonsari & Tripathi (2024), Table 2(a), p.16의 일부 값으로 신선 정광 Cu만의 겉보기 잔차를 계산한다. https://espace2.etsmtl.ca/id/eprint/30364/1/Moosavi-Khoonsari-E-2024-30364.pdf.

$$
r_{Cu}^{fresh-only}=F_cG_c-M_mG_m-M_sG_s.
$$

모든 질량은 t/day, 품위는 질량분율, 결과는 t Cu/day. 실제 원소수지에는 환류물·기타 동 함유 투입·분진·가스·재고가 추가되어야 한다.

| 표의 사업장 | 정광 t/d × Cu% | 매트 t/d × Cu% | 슬래그 t/d × Cu% | 계산된 fresh-only 잔차 t Cu/d |
|---|---|---|---|---:|
| Aurubis | 3300 × 29% | 1500 × 63% | 2000 × 1.50% | -18.0 |
| Saganoseki | 2204 × 28% | 1650 × 63% | 2700 × 0.80% | -443.98 |
| Toyo | 3830 × 26.3% | 1753 × 62% | 2973 × 0.86% | -105.14 |

예를 들어 Toyo의 신선 투입 Cu 1007.29 t/d에 비해 매트 Cu 1086.86 t/d와 슬래그 Cu 약 25.57 t/d가 표에 나온다. 누락 재순환·다른 투입 또는 집계/기간 차이 등 원인이 가능하지만 특정 원인을 이 자료만으로 확정할 수 없다. 해당 표는 여러 참고문헌의 수치 집약이며 원시 동시 측정값, 공급 O₂/flux/광물상·dust·재고·uncertainty가 함께 제공되지 않는다. 이런 표를 회귀의 정답으로 사용하면 물질보존 위반을 모델이 학습할 수 있다. [제안] 해당 rows는 범위 참고 및 데이터 검수 예제로만 등록하고 폐합 증거와 교정 대상에서는 제외한다. 출처 위와 동일. PDF 페이지 이미지 검수는 제한되어 표의 구조화 텍스트를 이용하였다.

### 4.4 공개 가상 수지 및 벤더 예제 — 회귀시험용, 실측 검증 아님

(1) Environment Canada, Mineral and Metal Processes Division (1982), *Air Pollution Emissions and Control Technology: Primary Copper Industry*, EPS 3-AP-82-4, Fig.22 인쇄 p.70 전후(본문에서 hypothetical smelter라고 명시). https://publications.gc.ca/collections/collection_2023/eccc/en42/En42-1-3-82-4-eng.pdf.

신선 정광 1200 t/d(28% Cu), converter slag 환류 350 t/d(5% Cu), flux 150 t/d, 매트 710 t/d(50% Cu), discard slag 860 t/d(0.71% Cu) 및 산소 284 t/d(97% 순도로 표시) 등이 나온다. 재구성 Cu 잔차는 1200×0.28+350×0.05−710×0.50−860×0.0071=−7.606 t Cu/d (추출된 그림의 반올림 숫자, 기타 흐름 제외). 신선 정광 기준 매트 비 710/1200≈0.592 kg/kg. 완전한 동시 실측이 아니며 잔차를 임의 보정하지 않는다. 가상 원장 경계 테스트용. 원시 PDF 페이지 이미지 접근 실패; 그림 추출값이므로 직접 검수 필요. 계측기 불확도 해당 없음/ not found.

(2) Kobylin, Roine, Björklund (2023), Metso HSC manual, Fig.13(p.19). 계산 도면에 concentrate 1000 kg/h, flux 125 kg/h, air 534.3 Nm³/h, matte 360.8 kg/h(1260°C), FSF slag 613.0 kg/h(1330°C), flue gas 478.3 Nm³/h(1350°C), flue dust 59.6 kg/h, FSF 열손실 90 kW가 표시된다. 내부 재순환 및 별도의 converting 단계도 있다. Fig.14(p.20)는 별도의 상세 조성/분배 입력 화면으로 concentrate의 CuFeS₂ 750.8, FeS 58.8, FeS₂ 30.4, CaO·Al₂O₃·2SiO₂ 160.0 kg/h와 60 vol% O₂의 gas 입력 등을 표시하지만 flux 합계는 112.0 kg/h로 Fig.13의 125와 다르다. 두 화면이 동일 파라미터 스냅샷이라고 단정하지 않는다. 계산된 matte yield는 Fig.13 표시값만의 산술 0.3608 kg/kg fresh concentrate. 정확한 워크북, 열역학 데이터 버전, 모든 내부 스트림 및 독립 관측은 not found. https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf.

이 벤더 예제는 입출력 데이터 구조/단위/분배 제약의 구현 확인에 가치가 있다. 소프트웨어 계산을 다시 맞추는 것과 실제 현장 매트 수율 정확도 승인은 구별한다.

### 4.5 증거 데이터 등록 판정

| 증거 | 종류 | 폐합에 충분한 동시 원시 스트림 | 계측 불확도 | 가능한 용도 |
|---|---|---|---|---|
| Saganoseki 1986-09 Table 2–3 | 운영자 집계 실적 | not found | not found | OC 산술, 운전점, 비용 지수, grade 검증 후보 |
| Tamano FY1979 Table 3–4 | 운영자 분석/운전 표 | 전체 셀 직접 확인 not found | not found | FSFE 경계, 조건 비교 |
| Atlantic Copper 2020–22 distributor | 벤더 현장 전후 사례 | not found | not found | 버너 버전별 적용범위 |
| 2024 Table 2(a) | 산업 자료 집약 | 부족; fresh-only 잔차 확인 | not found | 범위 및 수지 데이터 품질 테스트 |
| HSC Figs.13–14 | 벤더 계산 예제 | 일부; 화면 간 차이 존재 | 실측 불확도 not found | 코드 회귀·단위·경계 테스트 |
| Canada Fig.22 | 가상 공정 계산 | 일부 | 실측 불확도 not found | 가상 장부 검산 |

각 표의 원 URL은 위 절에 명시했다. 결론적으로 기존 INCO 및 Atlantic Copper 일반 조사 자료를 넘어, 모든 input/output 원소·열수지·시간 정렬·기기 불확도를 동시에 제공하는 새로운 산업 캠페인 공개 데이터는 **not found**. 실제 운전 집계는 공개되어 있지만 요구된 독립적 매트 수율 검증 수준을 충족하지 못한다.

## 5. (e) 홀드아웃 검증: 사전 계약과 자료 부족을 분리

### 5.1 공개 케이스의 명시적 검증 설계

[제안] 기존 보고서의 INCO A/B 검증을 반복하지 않고, Saganoseki 1986년 9월 제2표를 별도 산업 hold-out 후보로 등록한다. 모델 교정에 이 표의 매트 품위/출력값을 사용하지 않는다. 그러나 이 보고서 작성자는 이미 관측 품위(59%)를 읽었으므로 진정한 블라인드 시험을 실행했다고 주장하지 않는다.

| 필드 | 고정 계획 |
|---|---|
| case_id | M107-PRACTICE-SAG-1986-09 |
| 관측 기간 | 1986-09, 30일 월간 실적 및 표의 대표 운전점 |
| 공개 입력 조건 | 장입 90 t/h, 공기 668 Nm³/min, 산소 공급 93 Nm³/min, 혼합기체 30% O₂, 온도 922°C, 분코크스 800 kg/h |
| 입력 history | 공개된 것은 집계/대표 값. 시간별 유량·분석·flux·재고·온도 이력 not found. 정상상태 시나리오를 만들면 가정된 상수 입력임을 표시하고 실제 history로 간주하지 않음 |
| 1차 예측량 | 기간 내 매트 생성량 kg 또는 kg matte/kg dry fresh concentrate; 독립 탭 질량+재고를 정답으로 확보해야 함 |
| 2차 예측량 | 매트 Cu wt%, 슬래그 kg 및 Cu wt%, 산소 소비 Nm³/t charge, 가스 SO₂ kg/h 및 열잔차 kW |
| 현재 가능한 공개 검산 | OC=152.2 Nm³/t charge; 예측 산소 요구량의 독립 실측 검증은 아님 |
| 정답 | 표의 매트 품위 59%; 순매트 생산량과 독립 전체 수지 not found |
| 판정 상태 | BLOCKED_MISSING_INPUT 및 BLOCKED_MISSING_TARGET; 실제 홀드아웃 실행 not found |

원자료: https://www.jstage.jst.go.jp/article/shigentosozai1953/103/1190/103_1190_245/_pdf/-char/ja, Table 2, p.247. 자료 보완 후 모델 파라미터/코드/채점 기준을 고정하고 입력만 예측기에 노출한다. 자료 확보가 되지 않으면 새로운 독립 캠페인으로 대체한다. 실제 비교는 한 시점 품위만 계산하는 것이 아니라 매트 질량·품위·구리 회수율·열수지를 동시에 확인한다.

### 5.2 신규 산업 캠페인을 실제로 블라인드하는 절차

[제안] 모델 교정에 사용하지 않은 동일 설비의 별도 연속 조업 구간을 하나의 hold-out으로 예약한다. 입력 history에는 실제 timestamp와 기간별 공급 질량, 수분/광물상/Cu/Fe/S, 실측 O₂/공기, flux, 환류, 연료, 전력, 냉각, 초기 용탕 재고 및 운전 상태가 있어야 한다. 정답 history에는 tap timestamp, 탭 질량·조성, 기체/분진 및 종료 재고가 있어야 한다. 대표 운전점만 기록한 역사적 표로 30초 동특성을 채점하지 않는다. 실험 시작 전 기기의 교정 범위와 시료 대표성, 온도계·저울·분석값의 불확도를 확보한다.

금속 원장 측정·실험실·보고 체계 근거: https://www.saimm.co.za/Conferences/BM2009/015-038_Gaylard.pdf ; https://committee.iso.org/standard/81916.html ; https://committee.iso.org/standard/41318.html ; https://www.iso.org/standard/63363.html ; https://www.iso.org/standard/17025. 실제 공개된 이러한 블라인드 전체 시계열은 not found.

오차 단위:

$$
e_M=\hat M-M_{obs}\;[\mathrm{kg/tap\ or\ t/campaign}],\quad
e_Y=\hat Y-Y_{obs}\;[\mathrm{kg/kg}],\quad
e_G=100(\hat G-G_{obs})\;[\mathrm{wt\%-point}].
$$

$$
RMSE_M=\sqrt{{1\over N}\sum_{j=1}^Ne_{M,j}^2}.
$$

N은 채점되는 탭/관측구간 수이며 tick 수가 아니다. 생산량은 누적 구간 오차도 함께 사용하고, 평균이 작은 양에 상대오차를 사용하지 않는다. 출탕 일시가 엇갈리는 경우 일정한 시간 경계에서 누적량을 비교하며 생성량과 출탕량을 동일시하지 않는다.

### 5.3 사전 허용오차 및 불확도

[제안] ISO 13543의 분산/신뢰구간 개념을 이용한 1차 전파. $Y=M/F$에서

$$
u_Y^2={u_M^2\over F^2}+{M^2u_F^2\over F^4}
-{2M\over F^3}\mathrm{cov}(M,F).
$$

$u_M,u_F$는 동일 질량단위, $u_Y$는 kg/kg. 모든 오차원(습량·수분·분석·샘플링 편향, 온도/유량, 재고)을 포함할 때 $u^2=J\Sigma J^T$를 사용한다. 편향이 있는 것으로 확인되면 교정 및 그 불확도를 별도 등록한다. https://www.iso.org/standard/63363.html ; https://www.iso.org/standard/45783.html ; https://committee.iso.org/standard/81916.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty.

사용자 의사결정 관점에서 먼저 허용되는 캠페인 매트 공급 오류 $B_M$ (kg)를 정한다. 후속 전로의 계획 및 버퍼 여유에서 결정하며, 검증 결과를 확인하고 조절하지 않는다. 예정된 건조 정광량 $F_{plan}$ (kg)으로부터

$$
T_M=B_M,\quad T_Y={B_M\over F_{plan}}.
$$

품위 허용오차는 후속 설비가 허용하는 wt%-point 편차, 슬래그 동 손실 허용치는 허용 경제손실(원/기간)을 Cu 단위 가치(원/kg Cu)로 나눈 kg Cu/기간에서 역산한다. 유틸리티는 설비별 계획 허용량에서 역산. 계측·입력·수치오차를 합친 검증 비교 확장불확도 $U$를 사전에 정한 포함확률에서 산정하고 다음 보수적 판정식을 사용한다.

$$
PASS:\ |e|+U\le T,\quad
FAIL:\ |e|-U>T,\quad
INCONCLUSIVE:\ \text{otherwise}.
$$

이는 프로젝트의 판단 계약 제안이지 표준이 정한 FSF 공통 허용오차는 아니다. 측정 불확도가 허용오차보다 크다면 계측 개선 없이 정확도를 승인하지 않는다. $T$와 $U$의 현장 수치 not found; 임의 5%를 적용하지 않는다. 구체적인 사용 목적을 담당자가 승인하고 관측값 공개 전에 tolerance.json, model hash, input hash, 데이터 제외 규칙, 주·보조 지표를 동결해야 한다. 모델 물리 잔차의 수치 허용오차는 계측 비교 공차와 별개로 더 엄격하게 설정한다. 근거: ISO 13543 및 NIST 위 URL; 원시/보고 통제 https://www.saimm.co.za/Conferences/BM2009/015-038_Gaylard.pdf.

## 6. 실제 이산시간 제조 라이브러리로 옮길 때

### 6.1 원소 상태와 출탕 이벤트

[제안] 한 tick에서 생성된 매트 $q_{m,k}$와 출탕 $t_{m,k}$는 다르다.

$$
I_{m,e,k+1}=I_{m,e,k}+q_{m,k}x_{m,e,k}^{gen}
-t_{m,k}x_{m,e,k}^{tap}+\delta B_{m,e,k}.
$$

$I$는 kg element, $q,t$는 kg/tick, $x$는 kg/kg, $\delta B$는 내부 상간 전달 kg element/tick. 다른 상의 내부 전달과 합계가 0이어야 한다. 생성품은 배치/로트의 혼합이며 출탕 가능량은 보유 재고로 제한한다. 용탕 재고, 온도 및 열저장량, 분진 환류 대기량, 버너 버전, 부착 상태를 상태로 저장한다. 정확한 복원 시 다음 tick은 동일한 입력/파라미터/탭 이벤트로 이어져야 한다. 공정 근거: https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf ; https://www.metso.com/portfolio/process-advisor/ ; Saganoseki 실제 공정 사이클 Fig.4 https://www.jstage.jst.go.jp/article/shigentosozai1953/103/1190/103_1190_245/_pdf/-char/ja. 물리 시간상수 실측값 not found.

### 6.2 레시피 및 증거 상태

| 프로필 | 내용 | 사용 승인 |
|---|---|---|
| M107-BALANCE | 원소/엔탈피 및 비음수 제약, HSC와 가상 원장 회귀시험 | 수치 구현 후보 |
| M107-RECIPE | 로/버너별 분배 및 flux/OC/OE 입력, 교정·불확도 | 범위 내 조건부 예측 후보 |
| M107-TAP | 재고와 출탕 이벤트, 환류 지연, 부착·가스 제약 | 동적 검증 전 보류 |
| M107-VERIFIED | 동기 실측 독립 캠페인 및 사전 공차 통과 | 현재 not found / 미승인 |

[제안] 파라미터 레코드는 value, unit, denominator, measurement_method, calibration_date, uncertainty, equipment_variant, valid_domain, provenance_url, evidence_type, version을 가진다. evidence_type을 measured, reconciled, vendor_assumption, design_capacity, literature_aggregate, simulated로 구분한다. 설비가 바뀌면 분배계수와 열손실을 자동 이식하지 않는다. 목표 생산량과 목표품위를 입력하는 역문제(운전 권장)와 실제 산소/공급/연료를 입력해 매트량을 예측하는 순문제를 구분한다. 근거: https://www.metso.com/portfolio/process-advisor/ ; https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf ; https://www.saimm.co.za/Conferences/BM2009/015-038_Gaylard.pdf.

현장 운전의 중요한 차이는 물리식의 해가 가능해도 실제 생산이 가능하다는 보장이 없다는 것이다. 송풍/산소 제조 용량, 보일러 압손 및 부착물, 전로 매트 처리 가능량, 교대 및 출탕 일정, 냉각열 회수의 제약을 생산 계획 모델로 분리한다. 특히 Saganoseki의 고부하 운전 보고는 후단 전로 및 정제 설비의 능력 제한, 산소설비와 열회수 문제를 동시에 보여준다. https://www.jstage.jst.go.jp/article/shigentosozai1953/103/1190/103_1190_245/_pdf/-char/ja.

## 7. 출처 목록 및 접근 수준

1. Gaylard, P.G.; Morrison, R.D.; Randolph, N.G.; Wortley, C.M.G.; Beck, R.D. (2009). *Extending the Application of the AMIRA P754 Code of Practice for Metal Accounting*. SAIMM Base Metals Conference, pp.15–38. 개발팀의 공개 원문 및 Fig.3/결론 열람. https://www.saimm.co.za/Conferences/BM2009/015-038_Gaylard.pdf
2. Cusano, G.; Rodrigo Gonzalo, M.; Farrell, F.; Remus, R.; Roudier, S.; Delgado Sancho, L. (2017). *Best Available Techniques Reference Document for the Non-Ferrous Metals Industries*. EU JRC EUR 28648 EN. DOI 10.2760/8224. Table 3.42 및 §13.1.2.13. https://publications.jrc.ec.europa.eu/repository/handle/JRC107041 ; https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf
3. European Commission (2016). Commission Implementing Decision (EU) 2016/1032. BAT 10, 49. https://eur-lex.europa.eu/legal-content/en/TXT/?uri=CELEX%3A32016D1032
4. 末永近志·前田正俊·安田豊 (1987). 「佐賀関における最近の自溶炉操業について」. 日本鉱業会誌 103(1190), Table 2–3 및 Fig.4, 인쇄 p.247. 운영자 보고 공개 본문·표 추출 확인. https://www.jstage.jst.go.jp/article/shigentosozai1953/103/1190/103_1190_245/_pdf/-char/ja
5. Takesue, T. (1981). *Copper Operation at Tamano Smelter*. Journal of the Mining and Metallurgical Institute of Japan 97(1122), 637–642. 공개 본문·초록, 표 위치 확인. https://doi.org/10.2473/shigentosozai1953.97.1122_637 ; https://www.jstage.jst.go.jp/article/shigentosozai1953/97/1122/97_1122_637/_pdf
6. Kobylin, P.; Roine, A.; Björklund, P. (2023-09-05). *HSC – Heat and Material Balance*, Metso Finland Oy, 24 pp., §§11.1, 11.9, Figs.13–14. 공식 매뉴얼 본문·그림 추출 열람. https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf
7. Metso Outotec (2022-12-14). *Stronger together: Metso Outotec develops Flash Smelting technology alongside customers to achieve optimal results*. Smelting Newsletter. 공식 사례 기사; 독립 원시 데이터 없음. https://www.metso.com/insights/blog/mining-and-metals/stronger-together-metso-outotec-develops-flash-smelting-technology-alongside-customers-to-achieve-optimal-results/
8. Metso (공식 제품 설명). Process Advisor 및 Flash Converting Process. https://www.metso.com/portfolio/process-advisor/ ; https://www.metso.com/portfolio/flash-converting-process/
9. Moosavi-Khoonsari, E.; Tripathi, N. (2024). *Gold Recovery from Smelting Copper Sulfide Concentrate*. Processes 12, 2795. Table 2(a), p.16 및 결론. 산업 집약자료로 사용했으며 원시 독립 측정으로 간주하지 않음. https://espace2.etsmtl.ca/id/eprint/30364/1/Moosavi-Khoonsari-E-2024-30364.pdf
10. Environment Canada (1982). *Air Pollution Emissions and Control Technology: Primary Copper Industry*. EPS 3-AP-82-4. Fig.22와 본문, 가상 제련소임을 확인. https://publications.gc.ca/collections/collection_2023/eccc/en42/En42-1-3-82-4-eng.pdf
11. BHP (FY26). Olympic Dam Environmental Management Manual, Fig.13-4. Direct-to-blister 공정 경계 사례. https://www.bhp.com/-/media/bhp/regulatory-information-media/copper/olympic-dam/olympic-dam/environment-protection-and-management-program-current-sa-govt/environmental-management-manual_fy26_final.pdf
12. ISO: 공개 범위 설명. ISO 12743:2021 https://www.iso.org/standard/81126.html ; ISO 12744:2025 https://committee.iso.org/standard/81916.html ; ISO 13292:2006 https://committee.iso.org/standard/41318.html ; ISO 12745:2008 https://www.iso.org/standard/45783.html ; ISO 13543:2016 https://www.iso.org/standard/63363.html ; ISO/IEC 17025:2017 https://www.iso.org/standard/17025 ; ISO 5167-1:2022 https://www.iso.org/standard/79179.html ; ISO/CD 12743 https://www.iso.org/standard/95819.html
13. SGS, Audits & Metal Accounting. 산업 감사 서비스 설명. https://www.sgs.com/en-kr/services/audits-and-metal-accounting
14. Bacedoni, M.; Moreno-Ventas, I.; Ríos, G. (2020). *Copper Flash Smelting Process Balance Modeling*. Metals 10(9), 1229. 기존 조사와 공통인 기본 수지·OC/OE의 근거에 한해 재사용. https://doi.org/10.3390/met10091229
15. NIST TN 1297, Combined Standard Uncertainty. 불확도 전파. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty

## 8. 이 관점이 우리 모델에 바꾸는 것 — 최종 근거 매핑

**결론:** 모델의 기본 수지는 채택하되, 실제 매트 수율 정확도 승인은 보류한다. 산업 실무에 가까워지려면 단순 반응식의 정교화보다 측정·감사 가능한 물질 경계, 계수의 출처 및 사용 조건, 설비별 제한, 원시값과 조정값의 분리, 독립 출탕량 검증이 먼저다. 이번 조사는 전체 동적 수치모델 실행과 신규 실측 캠페인 확보를 수행하지 못했다. PDF 이미지 접근 실패 및 유료 표준 전문 미확인도 남은 한계다.

| 변경 권고 | 채택 판단/남은 일 | 출처 URL |
|---|---|---|
| 원소수지와 별도로 AMIRA형 원시·조정·보고 원장 및 예외 승인 | 채택; raw와 reconciled를 구분 | https://www.saimm.co.za/Conferences/BM2009/015-038_Gaylard.pdf ; https://www.sgs.com/en-kr/services/audits-and-metal-accounting |
| 정밀도·편향·함유량 측정 및 분석실 QA를 입력 계약에 추가 | 채택; 실제 기기 불확도 확보 필요 | https://committee.iso.org/standard/81916.html ; https://committee.iso.org/standard/41318.html ; https://www.iso.org/standard/45783.html ; https://www.iso.org/standard/63363.html ; https://www.iso.org/standard/17025 |
| 로 자체, 가스 정제, 제련소 전체를 다른 경계로 취급; FSFE/direct blister 별도 프로필 | 채택 | https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf ; https://doi.org/10.2473/shigentosozai1953.97.1122_637 ; https://www.bhp.com/-/media/bhp/regulatory-information-media/copper/olympic-dam/olympic-dam/environment-protection-and-management-program-current-sa-govt/environmental-management-manual_fy26_final.pdf |
| HSC식 원소 분배 및 열수지를 계산 구조로 사용하되 입력 분율을 실측 계수로 오인하지 않음 | 수치 구현 후보, 교정 범위 not found | https://www.metso.com/globalassets/portfolio/hsc-chemistry/11-heat-and-material-balance.pdf ; https://www.metso.com/portfolio/process-advisor/ |
| 산소부화·송풍·보일러·전로 제약과 버너 버전을 함께 관리 | 로별 운전범위만 인정 | https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf ; https://www.jstage.jst.go.jp/article/shigentosozai1953/103/1190/103_1190_245/_pdf/-char/ja ; https://www.metso.com/insights/blog/mining-and-metals/stronger-together-metso-outotec-develops-flash-smelting-technology-alongside-customers-to-achieve-optimal-results/ |
| 굴뚝 배출농도를 원 배가스 물질수지 입력으로 대체 금지 | 채택 | https://eur-lex.europa.eu/legal-content/en/TXT/?uri=CELEX%3A32016D1032 ; https://publications.jrc.ec.europa.eu/repository/bitstream/JRC107041/kjna28648enn.pdf |
| 실제 운전표·산업 집약표·가상 계산표를 분리하고 fresh-only 잔차 검사를 자동화 | 채택; 완전한 공개 동시 스트림 not found | https://espace2.etsmtl.ca/id/eprint/30364/1/Moosavi-Khoonsari-E-2024-30364.pdf ; https://publications.gc.ca/collections/collection_2023/eccc/en42/En42-1-3-82-4-eng.pdf |
| Saganoseki hold-out 후보는 품위/OC 범위 비교로만 제한; 신규 동기 캠페인, 독립 탭 질량 및 사전 공차 확보 | 독립 매트 수율 검증 보류 | https://www.jstage.jst.go.jp/article/shigentosozai1953/103/1190/103_1190_245/_pdf/-char/ja ; https://www.iso.org/standard/63363.html ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
