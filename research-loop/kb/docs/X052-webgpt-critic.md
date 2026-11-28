---
id: X052-webgpt-critic
question_id: X052
domain: environment-energy
source: webgpt-critic
title: 재이용수 오염 축적과 막 성능
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #29 — 재이용률을 높여도 오염물 축적이나 막 성능 저하가 발생할 수 있어 물 수지와 품질을 함께 계산해야 한다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X052 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 반도체 용수 재이용 루프의 반증 연구: 회수율을 높일수록 오히려 실패하는 조건

조사일: 2026-11-28. 대상: TAKT 제조 시뮬레이터의 공장 공동 용수 유틸리티, 공정별 사용점(POU), 공통 물리 엔진의 처리·저장·라우팅·상태 복원 모델.

## 0. 조사 범위, 방법과 반증의 기준

기존 일반 조사 research-loop/results/X052/webgpt.md(master, blob 28ff6ecdc4decb0056e8e95fd2a476424d67c76e)를 GitHub로 읽었다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X052/webgpt.md . 기존 문서는 보존형 물 네트워크, RO의 A/B 모델, 회수율·배제율 정의, 반도체 폐수 벤치 및 파일럿, 품질 게이트와 기말재고를 이미 다룬다. 이번에는 그 방법이 거짓 합격을 내는 경우, 실측 반례, 무효 결과, 이전 불가능 조건 및 별도의 반증 시험에 집중한다. 지정한 세 출처는 대조군으로만 다시 사용한다.

판정 표기:
- **확립**: 물리적 보존·단위·정의 또는 명시적 가정에 따른 수학적 결과.
- **측정**: 논문 저자 또는 현장 보고자가 관측했다고 제시한 값. 독립 재현 완료라는 뜻은 아니다.
- **계산/모델**: 문헌의 계산 또는 이 보고서의 계산. 측정과 구별한다.
- **관행/지침**: 표준·운영 문서·계측 권고.
- **조건부/논쟁**: 특정 경계·물성·모형 가정에 의존하거나 기작이 추정인 결과.
- **제안**: TAKT의 신규 판정 계약. 실제로 검증된 제품 구현은 아니다.
- **not found**: 이번 검색으로 근거를 확보하지 못함. 부존재의 증명이 아니다.

가정: 액상 유량 m³/h, 농도 mg/L(=g/m³), 질량 g, 시간 h를 기본으로 하고 미량 PFAS는 ng/L 또는 μg/L를 명시한다. 개별 팹의 배수 조성, 막·장비 사양, POU 한도, 방류 허가, 수요·전력 시계열은 제공되지 않았다. 아래 합성 수치는 실제 팹의 규격이 아니다. 이 공정의 시간 스텝은 계측·체류시간에 맞게 정하며 자동차 물류판의 틱을 자동으로 전용하지 않는다.

일반 웹 검색으로 출판사·기관 저장소·공개 PDF를 확인했다. DuPont 현장 PDF의 첫 두 페이지는 페이지 이미지를 확인했고 세 번째 페이지는 검색된 본문/표와 그림 설명을 사용했다. Howe 등의 OSTI 공개 저자 원고는 본문을 읽었으나 페이지 이미지 요청은 cache miss로 실패했다. 일부 Elsevier/ACS 직접 접속은 403 또는 cache miss, PubMed는 CAPTCHA가 발생하여 검색에 노출된 원저자 초록·출판사 메타데이터·기관 저장소의 내용을 활용했다. 모든 논문의 전체 표·부록을 확인했다고 주장하지 않는다. 공개 원자료 주소도 실제 파일 다운로드·실행을 못 했으면 명시한다. 정식 체계적 문헌고찰이나 현장 실험은 아니다. Deep Research는 사용하지 않았다.

### 핵심 결론

**회수율은 목적함수에 넣을 수 있는 관측 지표이지, 재사용을 승인하는 안전 지표가 아니다.** 수질 불확실성, 막 상태 이력, 분석 지연, 불용성·흡착상 오염질량, 농축수 처리시설의 순간·누적 용량, 가동률까지 반증하지 못한 절수 정책은 승인하지 않는다. 이는 프로젝트를 위한 권고이며 아래 실제 관측이 뒷받침한다.

1. 반도체 UPW의 RO와 VUV를 모두 사용해도 요소 등의 저분자 유기물 제거가 불완전했다. https://doi.org/10.1016/j.jclepro.2023.138714
2. 실제 미세전자 폐수 UF–RO 파일럿은 높은 TMAH 제거와 막 오염이 동시에 나타났고, 네 단계 중 2단의 오염이 특히 심했다. https://doi.org/10.1016/j.seppur.2024.126333
3. 대만 반도체 현장의 저에너지 막이 운전 중 심각한 오염으로 교체되고 대체 막도 짧은 기간에 차압이 크게 상승했다. https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf
4. 실규모 반도체 폐수처리 계통에서 표적 PFAS의 음의 제거율과 측정 집합의 질량 불일치가 보고되었다. https://doi.org/10.1016/j.jhazmat.2026.143576
5. 타 수원 고회수 파일럿에서 RO 배제 저하와 스케일 침착이 실제로 관찰됐다. https://doi.org/10.1016/j.seppur.2025.134308 ; https://doi.org/10.1016/j.seppur.2014.11.009

## 1. 실제 실패와 무효 결과: 어떤 조건에서 기존 결론이 뒤집히는가

### 1.1 RO + UV라는 명칭만으로 UPW 품질은 보장되지 않는다

Kang, Yonghwan; Kwon, Jiuk; Kim, Jungbin; Hong, Seungkwan (2023), Journal of Cleaner Production 423, 138714, *Fate of low molecular weight organic matters in reverse osmosis and vacuum ultraviolet process for high-quality ultrapure water production in the semiconductor industry*. 실험실과 파일럿에서 6종 저분자 유기물을 다룬 원연구다. 메탄올·에탄올·요소가 RO에서 잘 제거되지 않았다. 가속 VUV 시험에서도 TMAH와 요소는 각각 60분, 180분 내 완전히 제거되지 않았고, 실제 UPW 운전조건의 파일럿 VUV에서 320 W 램프로도 두 물질의 제거 한계가 나타났다. **측정/부정 결과**. https://doi.org/10.1016/j.jclepro.2023.138714 ; 기관 초록 https://pure.korea.ac.kr/en/publications/fate-of-low-molecular-weight-organic-matters-in-reverse-osmosis-a/

대조 연구: Choi, Jeongyun; Chung, Jinwook (2014), Industrial & Engineering Chemistry Research 53(27), 11167–11175, *Reuse of Semiconductor Wastewater Using Reverse Osmosis and Metal-Immobilized Catalyst-Based Advanced Oxidation Process*. 생물 전처리·RO·금속 고정화 촉매 AOP를 결합한 파일럿에서 아세토니트릴·아세트알데히드 산화의 개선 및 UPW 수질 기준 만족을 보고했다. **조건부 성공**이지 기존 VUV만으로 요소를 완전 제거할 수 있다는 증거는 아니다. 최적조건 결과이며 다른 물질·촉매 수명·실제 POU 장기 자료와 에너지 원시값은 not found. https://doi.org/10.1021/ie500805x

Westerhoff, Paul; Wang, Junli; Jung, Hyunki (2025), 제19회 한미 나노기술 포럼 발표 초록은 저분자 중성 유기물 때문에 일반 RO/UPW 재사용이 어려울 것이라는 가설과 다른 라디칼 AOP의 실험실 성과를 제시한다. 독립 실증 확정값이 아니므로 보조 근거에 그친다. https://www.cmu.edu/nanotechnology-forum/Forum_19/USA_Abstract/UKFN%202025_Abstract_Paul%20Westerhoff.pdf

**TAKT 반증:** 전도도와 TOC/DOC가 통과한 것만으로 개별 유기물까지 통과했다고 추정하면 탈락. 전도도만으로 미량 유기물 배제를 보증할 수 없다는 타 수원 실험도 있다(https://doi.org/10.1016/j.scitotenv.2019.134002). 대상 공정의 실제 농도 한도와 계측법이 없으면 미확인으로 처리하고, UPW 제조 전단에서 원수로 사용 가능하다는 것과 웨이퍼 사용점에 직접 공급 가능하다는 것을 구별한다.

### 1.2 높은 제거율과 막 운전 실패는 동시에 발생한다

Li, Xianfeng; Lin, Ling; Zhang, Xiaoxin; Dai, Ruobin; Wu, Zhichao; Wang, Zhiwei (2024), Separation and Purification Technology 337, 126333, *Performance and fouling characteristics in a pilot-scale reverse osmosis membrane system for microelectronic wastewater treatment*. 실제 미세전자 폐수 UF–RO 파일럿은 TMAH 제거율 99.5% 초과에도 불구하고 막 부검에서 유기·무기·생물 오염이 확인되었다. 생물 오염이 우세하고 네 단계 중 2단의 오염이 가장 심했다. 4단의 높은 TMAH 농도가 생물 오염을 일부 억제했을 가능성은 저자의 해석이다. **측정 + 기작 추정**. 저자들은 생물접촉 산화 처리의 유출 TOC 300 mg/L 초과 및 TMAH 350 mg/L 초과 사례도 기술한다. 모든 생물처리의 실패를 뜻하지 않는다. 단계별 농도·정확한 파일럿 운전 기간·회수율·SEC의 전체 원표는 not found. https://doi.org/10.1016/j.seppur.2024.126333 ; https://www.sciencedirect.com/science/article/pii/S1383586624000728 ; 저자/서지 https://ouci.dntb.gov.ua/en/works/7PXORPq7/

**반증:** 막 오염을 유입 총농도의 단조함수로 둔 규칙이나 최후단이 항상 최악이라고 지정하는 규칙은 보편적으로 성립하지 않는다. 2단과 4단 상태를 구별하며, 성장 억제 가설과 처리수 품질 위험을 분리한다. 독성물질을 오염 방지제로 사용하라는 제안이 아니다. 단계별 상태가 필요하다는 근거이지 미생물 성장계수의 이전 근거는 아니다.

### 1.3 산업 실증의 부정 결과: 저에너지 막도 계속 안정적인 것은 아니다

DuPont Water Solutions (2020년 5월), 기술 사례 45-D02519-en, *Employing FilmTec Eco Platinum-440i to Recycle RO Brine Cost-effectively in a Semiconductor Plant*, 대만 팹. 2014년 운전을 시작한 RO 농축수 재이용 설비이며 목적지는 냉각탑 보충수이다. 기술문서가 인용하는 기초 연구는 Ronald Wen-Jung Chang 등, IDA World Congress, 2015(학회 원문 공개 자료 not found). 공급업체 자체 보고라는 이해관계를 고려한다. https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf ; 2022년 홍보판 https://www.dupont.com/knowledge/water-recycling-at-taiwanese-semiconductor-plant.html

공정은 유기 폐수와 CMP 및 스크러버 처리 RO 농축수를 혼합하여 활성탄·비산화성 살생물제 전처리 뒤 2단 RO로 보낸다. 초기 Eco 막은 투과 45 m³/h에서 feed pressure 약 9 bar, 약 60일간 10 bar까지 상승했다. 이후 급격한 유량 저하 및 13.6 bar 압력 상승으로 막을 교체했다. 대체 HRLE 막 운전 약 3주간 정상화 차압은 4.0에서 7.2 bar로 증가했고 2단 기여가 컸다. 세척 Eco 막을 재설치한 뒤 성능이 회복되었다는 보고다. **공급자 현장 관측, 독립 검증 아님**. 위 PDF pp.1–3, Figs.2–3.

원문 Table 2의 경로별 조성 중 반증 시험에 유용한 일부:

| feed 경로 | 유량 m³/day | F mg/L | silica mg/L* | TOC mg/L | pH |
|---|---:|---:|---:|---:|---:|
| 유기 폐수 | 200–250 | 1.12 | 0.5 | 448 | 5.82 |
| 구리 CMP 회수 RO 농축수 | 300–400 | 2.2 | 2.6 | 36 | 9.9 |
| 스크러버 회수 RO 농축수 | 700–800 | 99 | 49.6 | 43 | 10.61 |

*원표 표기는 Silica (mg/l)로 SiO₂ 환산 기준 및 용존/총 분획은 명시적으로 확인하지 못했다. 이를 가정해 다른 표와 합산하지 않는다. ND는 0으로 간주하지 않는다. 시료 채취의 동시성은 not found. 출처: 위 PDF Table 2.

**반증 시험:** 세 배수의 평균을 하나로 고정하면 고불소·고TOC 사건을 놓칠 수 있다. 스크러버 농축수 비중 증가 사건과 유기 폐수 증가 사건을 분리하여 활성탄/UF/RO의 실제 부하를 검증한다. 위 값은 대표 조성이지 시계열이 아니므로 해당 사건 파형은 합성 입력으로 표시한다.

Table 1의 설계 계산과 Table 3의 초기 현장 데이터를 혼합하면 에너지 절감의 증거가 달라진다.

| 근거 유형 | 막 | feed pressure bar | 압력차 bar | SEC kWh/m³ | 출구 수질 |
|---|---|---:|---:|---:|---|
| 초기 현장자료(Table 3) | HRLE-440i | 11.0 | 4.0 | 0.51 | 전도도 205 μS/cm |
| 초기 현장자료(Table 3) | Eco Platinum-440i | 9.0 | 1.9 | 0.42 | 전도도 115 μS/cm |
| ROSA 설계 추정(Table 1) | BW30HR-440i | 14.85 | not found | 0.69 | TDS 21.70 mg/L |
| ROSA 설계 추정(Table 1) | BW30HRLE-440i | 11.23 | not found | 0.52 | TDS 49.15 mg/L |
| ROSA 설계 추정(Table 1) | Eco Platinum-440i | 10.71 | not found | 0.50 | TDS 24.67 mg/L |

출처: 같은 PDF Tables 1, 3. Table 1은 feed TDS 추정 1,643 mg/L, 설계 회수율 75%, 처리열 투과 45 m³/h, $0.10/kWh, 35개 막이라는 조건이다. 연 $7,490 에너지비 절감은 ROSA 예상치이지 실측 결산이 아니다. Table 3은 동일 초기 제품수 유량 45 m³/h의 비교로 장기 수질·가동률은 달라질 수 있다. 전도도와 TDS를 직접 환산하거나 실측과 추정을 같은 회귀에 넣지 않는다. 이 초기 SEC로 전처리·분배·세척·농축수 외부처리까지 포함한 공장 전력을 추정할 수 없다.

**반증:** 초기 SEC 0.42가 유지된다고 가정하면 오염과 교체의 시간 이력을 놓친다. 13.6 bar는 초기 9 bar 대비 약 51% 상승(산술)이지 실제 장기 SEC가 정확히 51% 상승했다는 관측이 아니다. 유량·펌프 효율·세척·중단이 달라질 수 있기 때문이다. 원시 kW, 막별 압력, 농도·유량의 동기 자료와 CIP 전력·비용은 not found. 현장 비교는 같은 날 무작위 교차실험이 아니므로 막 자체의 순수한 인과 효과로 해석하지 않는다.

### 1.4 높은 회수율의 임계 전환과 스케일 방지제의 무효 결과

Salvador Cob, S.; Yeme, C.; Hofs, B.; Cornelissen, E.; Vries, D.; Genceli Güner, F. E.; Witkamp, G. J. (2015, 온라인 2014), Separation and Purification Technology 140, 23–31. *Towards zero liquid discharge in the presence of silica: Stable 98% recovery in nanofiltration and reverse osmosis*. 전처리 지하수/수돗물 기반, Al이 검출되지 않는 조건의 양이온교환–NF–RO 파일럿. 98% 총회수에서 23일간 투과성 저하가 작았지만 99%에서는 실리카와 철-실리케이트 침착 및 투과성의 큰 감소가 관찰됐다. 시험한 두 상용 스케일 방지제는 침착을 막지 못했고 비커 시험에서도 효능이 입증되지 않았다. 평균 체류시간은 약 1 h. **측정/무효 결과**. https://doi.org/10.1016/j.seppur.2014.11.009 ; https://hero.epa.gov/reference/3033208/

이는 반도체 폐수 허용 회수율이 98%라는 뜻이 아니다. Al이 있는 CMP 혼합수, pH, 이온 조성, 체류시간·막표면 과포화가 다르면 위험도 달라진다. 99% 실패를 근거로 모든 수원의 98%를 금지할 수도 없다.

Lee, Jaewon; Shin, Yeojin; Ryu, Hoyoung; Boo, Chanhee; Hong, Seungkwan (2025), Water Research 279, 123410, *Toward zero liquid discharge treatment of semiconductor wastewaters with a hybrid system integrating forward osmosis and multi-stage nanofiltration*. HF 및 황산 폐수에 특화된 FO–다단 NF 구성을 보고했다. **조건부 대안**: 분리 유입 및 화학별 전처리/농축이 가능할 때 일반 혼합 RO와 결과가 달라질 수 있다. 전체 장기 에너지 원시 로그·공장 전체 ZLD 에너지 실측·슬러지 처리비는 not found. https://doi.org/10.1016/j.watres.2025.123410

### 1.5 PFAS: 높은 rejection이 파괴나 동시 오염물 제거를 뜻하지 않는다

Griffin, Aron M.; Bellona, Christopher; Strathmann, Timothy J. (2024), Water Research 262, 122111, *Rejection of PFAS and priority co-contaminants in semiconductor fabrication wastewater by nanofiltration membranes*. NF90과 NF270 평막 시험 및 NF90 spiral-wound 반연속 파일럿. NF90 평막에서 시험한 PFAS 배제율은 모두 97% 초과였으나 DIA, TPS, TMAH 양이온 공동오염물의 배제율은 그보다 낮았다. 실제 팹 배수의 TFA 96,413 ng/L, PFPrA 11,796 ng/L, PFBA 504 ng/L; 반연속 파일럿 90% 물 회수와 시험 PFAS별 92% 이상의 배제율을 보고했다. **측정**. https://doi.org/10.1016/j.watres.2024.122111 ; https://pubmed.ncbi.nlm.nih.gov/39089122/

이 결과는 NF90이 쓸모없다는 뜻이 아니라 높은 성능에도 개별 물질·절대농도·농축수 처리가 필요하다는 근거다. 92%라는 하한을 모든 종의 정확한 R로 넣거나 평막의 97%를 고회수 파일럿에 그대로 이전하지 않는다. 종별 적산 투과농도 및 reject 실측표·전력계 raw는 not found.

[가정 계산] 논문 feed TFA를 사용하고 적산 회수 y=0.90, 가상 시스템 R=0.92, 흡착·반응·저장량 변화 없음이라면 제품수 농도 7,713.04 ng/L, 농축수 농도 894,712.64 ng/L이다. 투과 부하 비율 y(1−R)=0.072 즉 7.2%, 농축수 이동 비율 92.8%. 이 수치는 물질수지의 결과이며 논문의 제품수 측정값이 아니다. 반연속 배제 정의·샘플링에 따라 실제 값이 다를 수 있다.

Xian, Ao; Liu, Jieying; Xu, Yuanyuan; Zuo, Xiaojun; Xiong, Jianglei (2026), Journal of Hazardous Materials 517, 143576, *Unveiling the fate and transformation of per- and polyfluoroalkyl substances (PFAS) in full-scale semiconductor wastewater treatment*. 실제 팹의 분리 폐수 계통 7개, 핵심 공정 4개 및 표적 PFAS 24종. 제거율 범위 −472%~69%; 입자상(>0.45 μm)이 계통 유출 부하의 약 47%를 차지했다. 불소계 폐수의 침전·탈착과 스크러버 계통 흡착재의 빠른 파과를 보고했다. 연간 표적물 질량 추산: 유입 1.49 kg, 보유 1.58 kg, 유출 0.67 kg. 저자는 미계측 전구물질의 변환을 가능한 원인으로 해석한다. **현장 관측·추산; 변환은 추론**. https://doi.org/10.1016/j.jhazmat.2026.143576 ; https://pubmed.ncbi.nlm.nih.gov/42743626/

합산 차이 2.25−1.49=0.76 kg/year, 유입 대비 약 51%(계산). 이는 보존법칙을 위반하여 PFAS가 생성되었다는 의미가 아니다. 표적 24종의 질량합은 모든 전구종·흡착상·고체상·불소 원소의 장부와 다르다. 유입/유출/보유량 정의·계측 불확실성을 확인하기 전에 0.76 kg/year를 반응속도로 입력하지 않는다. 독립 추적 실험으로 전구종별 변환을 확정한 자료·완전 원시 데이터는 not found.

### 1.6 측정 불충분은 공정 안전의 증거가 아니다

Droz, Boris; Heron, Christopher G.; Kim-Fu, Mitchell L.; Reardon, Patrick N.; Roig-Paul, Mireia; Field, Jennifer A. (2025), ACS Measurement Science Au 5(4), 399–423, *Practical Guidance on Selecting Analytical Methods for PFAS in Semiconductor Manufacturing Wastewater* (분석법 리뷰). 표적 PFAS·총불소 분석법의 적합성은 화학구조에 의존한다. 단기 농도변동과 질량유량 추정은 샘플링 목적이 다르며 반도체 배수 PFAS 조성의 시간변동 정보가 부족하다는 지적이 있다. 단일 grab sample이 부하 적산에 부적합할 수 있고 복합·수동 채취도 목적과 분획에 맞춰 선택한다. https://doi.org/10.1021/acsmeasuresciau.5c00021 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12371593/

미 EPA (2022), *Electrical & Electronic Components (40 CFR Part 469) Detailed Study Report*, EPA-821-R-22-005, §§2–4 및 첨부 A–C: 허가·방류 모니터링 및 처리계통 자료를 검토했다. EPA 공식 안내도 PFAS 관측 자료가 제한적이라고 밝힌다. 이것은 방류기준 만족이 재이용 또는 UPW 적합을 보장한다는 주장이 아니다. 보고서에 인용된 2016년 업계의 미국 무방류 설비 인식 역시 2026년 모든 국가의 팹에 이전할 수 없다. https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1016OK1.txt ; https://www.epa.gov/eg/electrical-and-electronic-components-effluent-guidelines

**반증:** 측정 없음=0, 규제 목록에 없음=안전, 방류 허용=웨이퍼 투입 허용으로 변환하지 않는다. 모든 팹에 통용되는 PFAS/TMAH/요소의 POU 한도, 센서별 LOQ·샘플 주기, 고장에 따른 wafer 수율 손실량은 not found.

## 2. 표준 축약식의 숨은 가정과 수학적 반례

### 2.1 평균 배제율을 막 말단 및 공장 전체에 재사용하는 오류

Howe, Kerry J.; Hernandez-Quintero, Jose Pedro; Lee, Carson O. (2024), AWWA Water Science 6(5), e70000, *Rejection of low-molecular weight neutral organics is highly sensitive to reverse osmosis system design and operation*. 공개 저자 원고 https://www.osti.gov/pages/servlets/purl/2475588 ; https://doi.org/10.1002/aws2.70000 . **타 산업 물 재이용의 계산연구, 기존 실험값 인용·비교**. 순구동압력 저하, 고회수, 막 요소 배치의 결합을 분석한다. 반도체 수질이나 막의 고유 계수로 직접 사용하지 않는다.

국소 면적 dA_m [m²]의 물/용질 유속:

$$
J_w=A_w(\Delta P-\Delta\pi),\qquad J_{s,i}=B_i(C_{m,i}-C_{p,i}),\qquad C_{p,i}=J_{s,i}/J_w.
$$

J_w [L/(m²·h)], A_w [L/(m²·h·bar)], ΔP 및 Δπ [bar], B_i [L/(m²·h)], C_m은 막 표면 농도, C_p는 투과농도 [mg/L], J_s [mg/(m²·h)]. 모든 물질에 동일한 B를 적용하지 않는다. 농도분극·활동도 효과가 작고 C_m≈C_b(국소 벌크 농도)라 가정하면

$$
R_{\mathrm{local},i}=1-C_{p,i}/C_{b,i}\approx J_w/(J_w+B_i),\qquad
s_i=B_i/(J_w+B_i).
$$

이 관계는 정상, 희석, 수동 수송, 농도분극 무시의 **현상론적 특수식**이다. J_w=0일 때 실제 생산수를 선언하지 않는다. NF의 전기화학적 이온 수송, 결함, 흡착·탈착·반응계에는 추가 항 또는 제한범위가 필요하다. 분자적 기작의 확정이라는 뜻은 아니다. 근거: Howe 등의 위 원고 및 Griffin 등 https://doi.org/10.1016/j.watres.2024.122111 .

국소/전체 경계의 차이:

$$
R_{\mathrm{inlet},i}(x)=1-C_{p,i}(x)/C_{f,i}(0),\qquad
R_{\mathrm{sys},i}=1-\frac{\int J_w(x)C_{p,i}(x)dA_m}{C_{f,i}(0)\int J_w(x)dA_m}.
$$

x는 막 위치, C_f(0)은 용기 입구 농도이다. R_local>0이어도 C_b(x)>C_f(0)이므로 R_inlet이 음수일 수 있다. R_sys는 유량가중이며 국소 음의 값이 곧 전체 계통 음의 제거를 뜻하지 않는다. 막 끝단 오염 및 유량 상한이 중요할 경우 적어도 위험 구간을 나누어 수지를 풀어야 한다.

Howe 등 Figure 4의 모델 예: feed NaCl 500 mg/L, 아세톤 5 mg/L, 약 10 bar 공급압력. 68% 회수에서 말단 아세톤 C_p=5 mg/L(입구와 동일), 90% 회수에서 국소 C_b=24.3 mg/L 및 C_p=13.9 mg/L. 이 지점의 입구 기준 겉보기 배제율은 −178%인 반면 국소 배제율은 약 42.8%. NaCl 국소 배제는 같은 구간에서도 높았다. **모델 결과, 독립 실측 시계열 아님**. 원고 pp.13–16. https://www.osti.gov/pages/servlets/purl/2475588

**반증:** 입구 기준 R을 항상 0~1로 강제하고 모든 위치 투과수가 입구보다 깨끗하다고 가정하는 구현은 이 사례를 표현하지 못한다. 반대로 음의 겉보기 R만으로 막 파손을 단정하는 것도 오류다.

### 2.2 고회수 배치의 적산 평균과 종료 시료를 혼동하는 오류

[계산, 제안] 반연속 batch/closed-circuit 운전의 단순 특수 경우. 초기 feed 부피 V0, 초기 농도 C0, 잔류 V, 일정한 국소 passage s=1−R, 순간 투과농도 C_p=s C_b. 완전 혼합, 추가 유입·반응·흡착·샘플 손실 없음.

$$
d(VC_b)=sC_b\,dV,\qquad C_b=C_0(V_0/V)^{1-s}=C_0(1-y_b)^{-R}
$$

$$
C_{p,\mathrm{last}}=sC_0(1-y_b)^{-R},\qquad
\overline C_p=C_0\frac{1-(1-y_b)^s}{y_b},\qquad y_b=1-V/V_0.
$$

C_b/C_p [mg/L], V [m³], y_b/s 무차원. 실제 폐회로 유입·plug-flow 세척·농도분극·압력 변동과는 다른 이상적 모델이다. 적산 평균과 마지막 순간의 농도를 구별한다. 근거 동기: https://doi.org/10.1016/j.watres.2024.122111 ; https://doi.org/10.1016/j.seppur.2025.134308 ; https://doi.org/10.1002/aws2.70000 .

가상 y_b=0.90, s=0.08, C0=10 mg/L이면 C_b≈83.18, 종료 C_p≈6.65, 적산 평균 C_p≈1.87 mg/L(계산). 가상 한도 2 mg/L에서 평균은 통과하나 종료 출구는 불합격한다. 제품수 전체를 균질 탱크에서 완전 혼합하고 검사한 뒤 공급한다면 평균이 의미가 있을 수 있으나, 생산 중 POU에 직접 공급한다면 평균 합격은 부적합하다. 같은 국소 R=92%라도 적산 R은 약 81.3%다. 실제 팹 규격이 아니다.

### 2.3 농축수의 부피가 줄어도 오염 부하·후단 용량 문제가 사라지지 않는다

[확립, 보존식 유도] 정상상태 장치, Q_f=Q_p+Q_c [m³/h], y=Q_p/Q_f, R_i=1−C_p/C_f:

$$
C_{c,i}/C_{f,i}=\frac{1-y(1-R_i)}{1-y},\qquad
L_{c,i}=Q_cC_{c,i}=Q_fC_{f,i}[1-y(1-R_i)].
$$

C [mg/L=g/m³], L [g/h]. R_i=1일 때 Q_c가 줄어도 L_c=Q_f C_f로 일정하다. 고회수에서 농축수의 체적 및 질량처리 용량을 따로 확인한다. 근거: https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-FilmTec-Additional-Information-TechFact-45-D04931-en.pdf ; 실제 침착 반례 https://doi.org/10.1016/j.seppur.2014.11.009 .

농축수 허용 농도 C_c,max, k=C_c,max/C_f로 두고 k≥1, k>1−R이면 다음 상한이 성립한다.

$$
y\le (k-1)/(k-1+R_i).
$$

가상 R=0.99, feed 10 mg/L, 농축 한도 100 mg/L이면 y≤90.09%. feed spike 50 mg/L에서 k=2이므로 y≤50.25%로 감소한다. 이는 정적 수지 상한이며 압력·막표면 과포화·후단 부하 한도·제품수 한도가 더 엄격할 수 있다. 실제 R도 y에 따라 달라지므로 보수적 유효 범위로 계산한다. 낮은 y가 모든 제품 품질 문제를 해결하지는 않는다.

[관행/제안] 광물상 m의 포화지수

$$
SI_m=\log_{10}(IAP_m/K_{sp,m}),\qquad IAP_m=\prod_i a_i^{\nu_{im}}
$$

a_i는 기준상태로 무차원화한 이온 활동도, ν_im 화학양론 계수, K_sp는 동일 활동도 기준의 평형상수. SI>0은 과포화이지 즉시 침착된다는 속도법칙이 아니다. 실리카·금속 복합침착과 체류시간의 중요성은 https://doi.org/10.1016/j.seppur.2014.11.009 . 팹별 활동도 모형, 침전 유도시간, 실리카/금속 상호작용 계수는 not found. 초기 버전은 검증된 운전영역 경보로 시작하고 임계 영역 밖에서의 성능을 확정하지 않는다.

### 2.4 막 오염 정도 하나로 수리와 수질을 함께 예측하는 오류

Fujioka, Takahiro; Kodamatani, Hitoshi; Aizawa, Hidenobu; Gray, Stephen; Ishida, Kenneth P.; Nghiem, Long D. (2017), Water Research 118, 187–195, *Role of membrane fouling substances on the rejection of N-nitrosamines by reverse osmosis*. 2차 처리 하수 및 fulvic acid 계열에서 NDMA 등 N-nitrosamine 투과가 감소했으나 다른 시험 오염질은 투과에 거의 영향을 주지 않았다. **측정/무효 결과**. https://doi.org/10.1016/j.watres.2017.03.057 ; https://pubmed.ncbi.nlm.nih.gov/28431351/

Fujioka, Takeuchi, Tanaka, Kodamatani (2019), Science of the Total Environment 696, 134002. 고배제 RO 파일럿에서 flux 20 L/(m²·h), feed 온도 13–27°C의 NDMA 배제 75–87%, 비교 저압 RO는 26–47%. 높은 배제를 위해 TMP도 높았으며 전도도만으로 23종 미량 유기물 배제를 보증할 수 없었다. **비반도체 파일럿 측정**. https://doi.org/10.1016/j.scitotenv.2019.134002 . NDMA를 팹의 TMAH·요소 대리변수로 직접 사용하지 않는다.

[제안] 하나의 가능한 상태공간 형태:

$$
A_{w,j}(t)=A_{w,j,0}/[1+h_j(t)],\qquad
dh_j/dt=k_{dep,j}(\mathbf C,J_w,T,\ldots)-k_{rem,j}(\mathrm{mode})h_j
$$

$$
B_{ij}(t)=B_{ij,0}\exp[b_{ij}(t)],\qquad
s_{eff,ij}=(1-\lambda_j)s_{mem,ij}+\lambda_j.
$$

j는 처리 단계, h_j≥0은 무차원 수리저항 증가 상태, k_dep/k_rem [h⁻¹], b_ij는 물질별 투과계수의 무차원 로그 변화, λ_j∈[0,1]은 우회/결함 경로가 전체 투과유량에 차지하는 분율. 마지막 식은 동일 feed 농도의 비선택 우회수와 선택막 통과수의 혼합에 한정한다. λ에 해당하는 물리적 유량도 장부에 포함한다. 오염 때문에 b_ij가 양수/음수/거의 0일 가능성을 열어둔다. 세척이 h를 줄여도 b 또는 λ까지 자동 초기화하지 않는다. 이는 보편적인 오염 법칙이 아니다. 팹별 동적 계수의 독립 측정 및 보정 데이터 not found. 동기: 2017 Fujioka, 2024 Li https://doi.org/10.1016/j.seppur.2024.126333 , 2026 재생막 성능 https://doi.org/10.1016/j.jwpe.2026.109481 .

### 2.5 음의 표적 제거율과 원소 보존을 구별한다

[확립/제안] 반응·흡착·탈착을 허용한 종별 수지:

$$
M_i^{k+1}-M_i^k=\Delta t(\sum Q_{in}C_{in,i}-\sum Q_{out}C_{out,i}+\sum_r\nu_{ir}v_r-\dot M_{ads,i}+\dot M_{des,i}).
$$

M_i [g]은 액상 저장질량, ν_ir [g/mol reaction]은 질량 기준 생성/소비계수, v_r [mol/h], 흡착/탈착률 [g/h]. 고체·흡착 상태에 반대 부호로 기록한다. PFAS 전구물질 변환은 전구종과 생성종의 몰질량 및 불소 원자수를 함께 정의해야 한다.

$$
M_F=\sum_i n_{F,i} W_F M_i/W_i+M_{F,\mathrm{unresolved}}.
$$

n_F,i는 분자당 F 원자수, W_F/W_i [g/mol], M_F [g]은 불소 원소 질량. 표적 24종만으로 전체 불소 장부를 닫았다고 주장하지 않는다. unresolved는 명시적으로 미측정인 상태/범위이며 잔차를 사후 없애는 자유 파라미터가 아니다. 근거: https://doi.org/10.1016/j.jhazmat.2026.143576 ; https://doi.org/10.1021/acsmeasuresciau.5c00021 .

## 3. 라우팅 당시의 정보가 부족하면 성공한 것처럼 보이는 실패

기존 문서의 상태 스키마에 아래 반증 필드를 더한다. 수질·막 상태의 참값과 운영 당시 사용 가능한 관측을 나누어 저장한다. 원격 평균값만 갖고 POU 순간 품질을 보장하지 않는다.

| 누락 정보 | 거짓 절수 경로 | 추가 관측·상태(제안) | 근거 URL |
|---|---|---|---|
| 배수 원천/혼합비 및 변화 | 평균 feed로 고불소/고TOC 단기 충격을 놓침 | 원천별 유량·성상·밸브 전환·이벤트 시각 | https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf |
| 막 열차별 유량·차압·salt passage·종별 passage | 평균 정상이나 특정 단계 과부하 | 요소/단 ID, 막 면적, 사용시간, 정상화 flux, feed/conc/permeate 압력·농도, CIP 전후 | https://doi.org/10.1016/j.seppur.2024.126333 |
| 표적물·전구물질·입자상 | ND 또는 미분석 물질을 0 처리, 침전으로 소멸 간주 | 농도 basis, phase, LOD/LOQ, 분석대상 목록, sampling method, 흡착·슬러지 상태 | https://doi.org/10.1016/j.jhazmat.2026.143576 ; https://doi.org/10.1021/acsmeasuresciau.5c00021 |
| 분석 지연·시료 위치·불확실성 | 미래 결과를 미리 알고 안전하게 우회 | sample_time, result_available_time, volume_since_sample, sensor status, 검열구간, 불확실성 | https://doi.org/10.1021/acsmeasuresciau.5c00021 |
| 순간 전력·가동 모드·가동률 | 초기 SEC로 장기 성능 과대평가 | power_meter_id, kW, 운전/대기/세척/배출/고장·교체, 전력계 경계 | https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf |
| 농축수 처리용량·적체 | 처리부채를 탱크에 쌓고 물만 절약 | reject 탱크 부피·종질량, 처리 kg/h·m³/h, 위탁 가능 시간, 폐흡착재 | https://doi.org/10.1016/j.seppur.2014.11.009 ; https://doi.org/10.1016/j.jhazmat.2026.143576 |

[제안] 품질 승인 시각 t에서 가능한 농도 상한 U_i(t)를 설정하는 단순 예:

$$
U_i(t)=C_{i,obs}+u_{i,obs}+g_{i,max}(t-t_{sample}),\qquad
G_{route}(t)=1\{\forall i: U_i(t)\le C_{i,max,d}\}.
$$

u_obs [mg/L]는 보수적 측정오차 상한, g_max [mg/(L·h)]는 검증된 해당 모드 농도 변화 상한, C_max,d는 목적지 d의 규격. t_available≤t인 결과만 사용한다. g_max가 유한하게 확정되지 않으면 임의 숫자로 채우지 않고 미확인 경로로 격리하거나 승인된 저등급 경로로 전환한다. ND는 분석법이 유효하고 검출한계가 규격보다 충분히 낮은지 확인하며 0으로 단정하지 않는다. 실제 변화 상한·분석 지연·불확실성의 팹별 데이터 not found. 이 식은 규정된 통계 신뢰구간이 아니라 안전측 설계의 한 예다. 근거: https://doi.org/10.1021/acsmeasuresciau.5c00021 .

샘플 간격은 계측으로 결정한다. 가상 24시간 중 1시간 농도 100, 나머지 23시간 0 mg/L, 일정 유량에서 하루 평균 4.17 mg/L. 평균이 급등을 감출 수 있음을 보이는 산술 반례이며 실제 팹의 분포는 아니다. Droz 등의 채취 목적 구분은 위 출처.

## 4. 처리능력 및 에너지·비용에서 결론이 역전되는 조건

### 4.1 총 회수량이 아니라 적합수 공급량을 비교한다

[제안] 1일 가동 시간 분율 a, 평균 feed Q_f, 가동 중 회수율 y, 적합 투과수 부피분율 g, 적합 투과수 중 실제 수요에 사용된 부피분율 u:

$$
V_{service}=24aQ_fygu\ [\mathrm{m^3/day}].
$$

a,g,u∈[0,1], Q_f [m³/h]. 시간에 따라 상관되어 변하는 인자의 평균을 무조건 곱하지 않고 실제 시간별 적합 공급량을 적산한다. 가상의 Q_f=100 m³/h, 기준 y=0.75, a=g=u=1; 새 y=0.90, a=0.80, g=u=1이면 기준 1,800 m³/day, 새 정책 1,728 m³/day로 서비스가 4% 감소한다. 동일한 나머지 조건에서 새 정책이 기준을 넘으려면 a>0.75/0.90≈83.33%가 필요하다. 실제 팹 값은 아니다. 산업 오염·교체 사례가 이런 위험의 동기를 제공한다. https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf

공장 내부 재이용의 절수는 동일 생산·품질·서비스·기말 상태에서 외부 신수 적산 V_F,base−V_F,new로 비교한다. 폐수처리를 다음 기간으로 미루거나 탱크 저장수를 소진한 결과는 별도 장부로 정산하지 않으면 개선으로 인정하지 않는다. 보존 및 비교를 위한 판정 계약이다.

### 4.2 체적 용량과 질량처리 용량은 다르다

[제안] 농축수 수용설비의 저장 V_c, 유입 Q_c, 실제 처리 Q_t, 배출/위탁 Q_o:

$$
V_c^{k+1}=V_c^k+\Delta t(Q_c-Q_t-Q_o),\quad 0\le V_c\le V_{c,max},
$$

$$
0\le Q_t\le Q_{t,max},\qquad Q_t C_{c,i}\le L_{t,i,max}.
$$

Q [m³/h], V [m³], L_max [g/h], C [mg/L]. 농축수 체적 용량이 남아도 화학부하·침전 또는 이온교환 용량을 초과하면 처리가 불가능할 수 있다. 침전된 질량은 슬러지 상태에 기록한다. Xian 등의 파과·상분배 관측 https://doi.org/10.1016/j.jhazmat.2026.143576 ; Li 등의 단계별 오염 https://doi.org/10.1016/j.seppur.2024.126333 .

흡착 매체에 M_ads≤M_cap의 용량 제약을 적용한다. M_cap은 경쟁 흡착·수질·수지 이력에 의존할 수 있는 값으로, 시험 없이 일정 보편값을 지정하지 않는다. 초기 제거율을 무한 적용하는 경우 탈락한다. 실제 팹별 경쟁흡착 용량·탈착속도, 슬러지 및 위탁 처리의 kg/h 값은 not found.

### 4.3 전력 경계와 SEC 분모를 맞추지 않으면 경제성 결론이 역전된다

펌프의 단순 에너지 식(단위 변환, 열·보조전력·에너지회수 제외):

$$
P_{pump}=\Delta P_{bar} Q_{m^3/h}/(36\eta)\ [\mathrm{kW}],\qquad
E=\sum_k P_k\Delta t_k\ [\mathrm{kWh}].
$$

η는 무차원 전체 효율, ΔP_bar는 펌프 실제 차압 [bar], Q는 펌프 실제 유량 [m³/h]. 외부 feed와 내부 순환 유량을 혼동하지 않는다. 압력/비용 비교의 실측·설계 사례: https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf ; RO/NF의 압력·에너지 상대 비교: https://doi.org/10.1016/j.seppur.2025.134308 .

[제안] 시설 경계는 펌프·UF·RO·UV/EDI·세척·저장·분배·농축수 처리의 실제 전력 합. SEC_qualified=E_total/V_qualified_delivered [kWh/m³]와 SEC_permeate=E_RO/V_p를 구별한다. V_qualified=0이면 0 kWh/m³가 아니라 정의 불가이고 쓴 에너지는 비용에 남는다. 가상 SEC=0.50 kWh/m³ permeate, 20%가 사용 불가라면 기타 소비 제외 유효 SEC=0.50/0.80=0.625 kWh/m³ 적합수이다.

[제안] 같은 서비스·재고 조건의 비용 비교:

$$
\Delta J=-p_F\Delta V_F+p_e\Delta E+\Delta K_{chem}+\Delta K_{CIP}+\Delta K_{membrane}+\Delta K_{reject}+\Delta K_{downtime}.
$$

ΔV_F=V_F,base−V_F,new [m³], ΔE=E_new−E_base [kWh], p_F [통화/m³], p_e [통화/kWh], 기타 K는 동일 기간 비용 또는 일관된 연가 [통화]. CAPEX는 수명·할인율을 명시해 연가화한다. 생산 정지 비용을 중복 계상하지 않는다. 가격·정지비·폐기비가 주어지지 않아 실제 경제적 최적 회수율은 not found. ΔV_F>0이어도 ΔJ>0일 수 있다. 수질 위반은 절수의 이익으로 상쇄할 수 없는 선행 제약이다. 근거: DuPont Tables 1/3 위 PDF 및 https://doi.org/10.1016/j.scitotenv.2019.134002 .

## 5. 비교용 파일럿·원자료: 재현 가능성과 부재를 구분

### 5.1 회수율 증가와 배제 하락의 공개 데이터 후보

Masters, Nicole A.; Marron, Brian A.; Lau, Adria; Bailey, Whitney G.; Richardson, Stephen D.; Bellona, Christopher L. (2025), Separation and Purification Technology 377(Part 1), 134308, *Investigation of PFAS rejection by closed-circuit reverse osmosis and nanofiltration and sorption to treatment materials during groundwater treatment: a pilot demonstration*. AFFF 영향 지하수 PFAS 약 14.3 μg/L, 80/85/90% 회수 CCRO/NF 비교. NF 배제 97.9–99.8%, RO 개별 종 99% 초과 수준이었으나 85→90%에서 전체 PFAS 배제가 하락했고 개별 채취에서는 87% 이후 하락을 관측했다. RO가 NF보다 압력·에너지를 더 요구했다. 재순환 중 permeability 감소와 plug-flow 후 회복, 처리 소재의 PFAS 흡착도 보고했다. **비반도체 측정**. https://doi.org/10.1016/j.seppur.2025.134308 ; https://www.sciencedirect.com/science/article/pii/S1383586625029053 ; 저자 서지 https://www.clu-in.org/products/tins/tinsone.cfm?id=17814

논문 Data availability는 원시 자료와 그림 생성 R 분석을 Zenodo에 공개했다고 명시한다: https://doi.org/10.5281/zenodo.15243728 ; https://zenodo.org/records/15243728 . 이번 조사에서 두 주소 직접 접근이 실패했다. **공개 명시 / 실제 파일 목록·라이선스·다운로드·해시 확인 not found**. 저자 요청 전용 자료와 구분한다. 접근 성공 시 80–85% 구간으로 보정하고 90% 및 87% 전후 개별 채취 구간을 hold-out한다. 반도체 폐수의 TMAH·Si·불소·pH 복합조성 및 막 계수 검증으로 이전하지 않는다. 실제 kWh/m³ 및 시간별 농도의 원표는 이번 접근에서 not found.

### 5.2 자료·근거 유형별 검증 가능성

| 자료 | 확인 범위 | 접근·독립 재현 상태 | URL |
|---|---|---|---|
| Kang 등 2023 | RO/VUV 불완전 제거 및 램프 조건 | 기관 초록·서지, 농도별 원표/로그 not found | https://doi.org/10.1016/j.jclepro.2023.138714 |
| Li 등 2024 | 실제 미세전자 UF–RO 및 막 부검, 높은 TMAH 제거와 오염 공존 | 출판사 초록/본문 일부, 전체 표 및 raw not found | https://doi.org/10.1016/j.seppur.2024.126333 |
| DuPont 2020 | 팹 조성·초기 운영 Table 2/3, 오염·세척 경과 그림, Table 1 설계 | 공개 PDF, p.1–2 이미지 확인, 원시 시계열 not found | https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf |
| Salvador Cob 등 2015 | 98/99% 회수 성공/실패와 방지제 무효 | 출판사 초록 및 EPA 기록, 독립 로그 not found | https://doi.org/10.1016/j.seppur.2014.11.009 |
| Griffin 등 2024 | 팹 배수 PFAS feed·배제/회수, 양이온 공동오염물의 낮은 배제 | 초록, 개별 제품수 표/첨부 파일 not found | https://doi.org/10.1016/j.watres.2024.122111 |
| Xian 등 2026 | 실규모 PFAS 음의 제거·상분배·연간 부하 추정 | 초록, 전체 시료표·불확실성·raw not found | https://doi.org/10.1016/j.jhazmat.2026.143576 |
| Howe 등 2024 | 공개 저자 원고 수치와 계산, 기존 실험값 비교 | 본문 확인, 페이지 이미지 cache miss, 코드·원자료 다운로드 not found | https://www.osti.gov/pages/servlets/purl/2475588 ; https://doi.org/10.1002/aws2.70000 |
| Fujioka 등 2017/2019 | 오염에 따른 무효/반대 투과 변화 및 막 비교 | 초록, 완전 raw not found | https://doi.org/10.1016/j.watres.2017.03.057 ; https://doi.org/10.1016/j.scitotenv.2019.134002 |
| Masters 등 2025 | 비반도체 80/85/90% 배제 및 흡착 | 원시 자료 및 R 공개 명시, Zenodo 직접 접근 미성공 | https://doi.org/10.1016/j.seppur.2025.134308 ; https://doi.org/10.5281/zenodo.15243728 |
| EPA 2022 | 방류·폐수 특성 및 규제·첨부표 | 공개 보고서, UPW/RO 시간별 동기 데이터 아님 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1016OK1.txt |
| Lee 등 2025 지정 문헌 | 반도체 UF–RO와 후속 실험실 UPW | 요청 시 제공(raw), 실제 요청/획득 안 함 | https://doi.org/10.1016/j.desal.2025.119115 |
| Kim 등 2026 비교 | 실제 배수 spike 실험 | 요청 시 제공(raw), 실제 요청/획득 안 함 | https://doi.org/10.1016/j.dwt.2026.101772 |

공개 파일럿 표·그림은 단위 및 방향 검증에도 유용하다. 그러나 공정별 연속 feed spike와 막 손상 중 C_f/C_p/C_c, Q_f/Q_p/Q_c, 온도·압력·전력·막 오염/CIP의 동기화 자료 전체를 공개한 반도체 파일럿: **not found**. 독립 연구진이 원연구와 동일 장치·막·수원·조건으로 재현한 명시적 성공/실패 보고: **not found**. 다른 수원·구성·물질의 연구는 이전 실패의 반례이지 동일 실험의 replication failure라고 부르지 않는다. 논문의 불완전 제거는 실제 실패 조건이지만 전체 사업 실패 또는 제조 불량 통계와 동일하지 않다.

### 5.3 지정 seed의 비판적 확인

| 지정 출처 | 확인한 주장 | 과대해석 금지 |
|---|---|---|
| Jonghun Lee 등(2025), Desalination 613, 119115, https://www.sciencedirect.com/science/article/pii/S0011916425005910 | 75% 초과 회수와 DOC 0.5 mgC/L, 후속 실험실 UPW ≥18.2 MΩ·cm 및 DOC <1 ppb, 요소·금속-humic 복합체 잔류 | RO 제품수와 실험실 UPW 구별. POU 장기 운전·수율 증거가 아님. request-only raw. https://doi.org/10.1016/j.desal.2025.119115 |
| Glen Sundstrom/Xylem(2024-11-14), https://www.xylem.com/ko-kr/resources/blog-posts/making-waves/liquid-assets-boosting-semiconductor-industry-resilience/ | Silfex 현장의 일부 UPW 폐수 흐름 15% 감소, 배수 최대 80% 회수·재사용 가능이라는 공급자 서술 | 15% 분모는 일부 waste stream, 80% 분모는 배수. 팹 총 신수 절감률이 아님. 연간 신수 장부·시간별 수질·전력·독립 검증 not found. |
| Chulmin Lee, Masamitsu Iiyama, Seong Min Kang(2026), Journal of Water Process Engineering, 109481, https://www.sciencedirect.com/science/article/pii/S2214714426000395 | 특정 UPW 사용 종료 RO막을 강한 세정으로 재생, 수투과성 회복 및 제한적인 염 배제 손실·후속 현장 회복; 온수만으로 원래 성능 회복 불충분 | 팔당호 원수 기반 UPW 계통으로 고농도 팹 폐수막과 다름. 염 배제는 모든 오염물질 배제를 대변하지 않음. 반복 재생 내구성·종별 raw not found. https://doi.org/10.1016/j.jwpe.2026.109481 |

세 출처는 일반 보고서와 의도적으로 겹치는 대조군이다.

## 6. 반증 중심 replay: 보고된 농도·측정값에 비교하고 실패를 기록

### 6.1 실측값을 사용한 제한적인 압력 전이 검산

Howe 등(2024) 공개 저자 원고 Figure 3 설명은 기존 실험 NDP 15.5→5.15 bar에서 벤젠 rejection 80.4→68.0%, 아세톤 61.6→37.4%, vinyl chloride 22.2→10.3%를 제시한다. 원고가 인용한 Breitner 등(2019)의 실험 측정값이며 원논문 전체 raw는 직접 확보하지 못했다. 따라서 실측 전사값에 대한 계산 검산이지 원실험의 독립 재현은 아니다. https://www.osti.gov/pages/servlets/purl/2475588 (원고 p.12, Figure 3 설명); https://doi.org/10.1002/aws2.70000

[계산] R을 고정하는 M0와 2.1의 이상식에서 일정 B_i/A_w를 가정하여 첫 압력으로 보정한 M1을 비교한다. N=ΔP−Δπ [bar], R=N/(N+β_i), β_i=B_i/A_w [bar]. 첫 점으로 β_i=N_1(1−R_1)/R_1, 두 번째 압력 예측 R_2hat=N_2/(N_2+β_i). 정규화 제품 농도 C_p/C_b=1−R이며 절대 농도는 not found. 첫 점과 별개인 두 번째 실험값을 비교하므로 같은 농도를 역산하여 되돌리는 항등식과 다르다. 단일 비교로 유입 조성·계측오차는 미확인이다.

| 물질 | R1 측정 % | R2 측정 % | M0 R 고정 예측 % | M1 단순 압력식 예측 % (약) | M1 Cp/Cb 예측 / 측정 |
|---|---:|---:|---:|---:|---|
| 벤젠 | 80.4 | 68.0 | 80.4 | 57.7 | 0.423 / 0.320 |
| 아세톤 | 61.6 | 37.4 | 61.6 | 34.8 | 0.652 / 0.626 |
| vinyl chloride | 22.2 | 10.3 | 22.2 | 8.7 | 0.913 / 0.897 |

출처: 위 원고의 실험값; M0/M1 본 보고서 계산. M0는 세 물질 모두 저압에서 제품농도를 과소평가한다. M1은 변화 방향을 설명하나 벤젠에 약 10.3%p rejection 오차가 남고 M0의 오차와 큰 차이가 없다. M1도 보편적으로 정확하다고 결론 내리지 않는다. 사후 허용오차를 만들어 합격시키지 않는다. **운전조건 전이의 제한 검산이며 반도체 feed spike와 막 결함의 실측 동적 replay는 아니다.**

### 6.2 실제 반도체 feed spike와 reduced rejection을 구분한 시험

Kim, Deokhwan 등(2026), Desalination and Water Treatment 326, 101772. 실제 반도체 폐수에 5/50/500 mg/L 첨가한 개별 장치 및 순차 실험에서 TMAH는 CF, GAC, AEX, UF에서 제거가 미미하고 CEX/RO는 효과적이었다. B의 이온교환 제거는 제한적이었다. +500 mg/L 조건 최종 TMAH 1.4, Ca 4.1, B 4.3 mg/L가 저자 보고 관측값이다. 일부 recirculation 결과는 계산/예측으로 표현되어 있어 실제 반복 운전 관측으로 취급하지 않는다. https://doi.org/10.1016/j.dwt.2026.101772 . 개별 장치·순차 처리의 결과이며 현장 유입 시간파형은 아니다. 첨가량 500 mg/L를 배경 포함 총농도와 동일시하지 않는다.

| 시험 | 독립 비교 대상 | 틀렸다고 판정할 조건 | 현재 상태 및 출처 |
|---|---|---|---|
| S1 TMAH 급등, B/Ca 별도 | 단계별 C_f/C_p 및 +500 mg/L 조건 최종 1.4/4.1/4.3 mg/L | TMAH 제거율을 모든 단계·물질에 전이, 관측 농도/지연 불일치 | 정적 목표 확인, 시간표 raw not found. https://doi.org/10.1016/j.dwt.2026.101772 |
| S2 고회수 passage 악화 | 80/85/90%, 87% 전후 PFAS 개별 농도 | 90% 모드의 품질이 계속 개선된다고 예측, 부하 불일치 | 데이터 공개 명시, 실제 파일 미획득, 비반도체. https://doi.org/10.1016/j.seppur.2025.134308 ; https://doi.org/10.5281/zenodo.15243728 |
| S3 저압·고압 전이 | 실제 압력별 유기물 R와 정규화 농도 | R을 고정하여 실측 방향과 불일치 | 제한 검산 6.1. https://doi.org/10.1002/aws2.70000 |
| S4 고불소/고TOC 배수 혼입·막 열화/CIP | DuPont 조성 및 60일 이후 압력 변화, 대체 막 3주 차압 변화 | 모든 막 동일 열화, CIP 무비용·수질 자동 초기화, 지속 가동 과대평가 | 공개 표/그림 있음, 동기 농도 로그 not found. https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf |
| S5 음의 제거율/흡착재 파과 | Xian 계통별 PFAS 부하 및 농도 | 음의 R clipping, 미계측 질량 삭제, 무한 흡착 | 집계 목표만 확보, raw not found. https://doi.org/10.1016/j.jhazmat.2026.143576 |
| S6 방지제 무효·고회수 | 98% 안정 및 99% 침착·투과성 저하 | 방지제 존재만으로 침착률 0, 모든 팹의 임계 회수율 동일 | 방향 목표 확보, 연속 raw not found. https://doi.org/10.1016/j.seppur.2014.11.009 |
| S7 낮은 전도도와 남는 중성유기물 | Kang RO/VUV 저제거 및 종별 농도 | TOC/전도도만 정상인 경우 자동 승인 | 개별 원표 not found. https://doi.org/10.1016/j.jclepro.2023.138714 |

필요한 원본: 날짜/경과시각·배수/막/시료 ID·유량 및 농도·검출한계·분석법·화학종 기준·압력·온도·운전모드·유지보수·전력·목적지별 규격. 출판사 대표값을 시간별 raw라고 부르지 않는다. 계수 보정에 사용한 값을 hold-out에 재사용하지 않는다. 물리엔진 snapshot은 막 상태·흡착 포화·탱크 질량·관측 지연 큐·폐수 처리 부채·누적 에너지를 포함한다. 정상 구간의 입력으로 먼저 보정하고, 독립 사건을 가려 사전 등록된 판정으로 평가한다.

### 6.3 합성 반증: 회수율만 최적화하는 후보를 탈락시키는 숫자

아래는 재현 가능한 **합성 수치 시험**. 실제 팹 스펙이 아니다. Q_f=100 m³/h, Δt=1 h, 유효 R 일정, 제품 한도 1 mg/L, 농축수 한도 100 mg/L, 후단 수용 부하 4,000 g/h, 적합수 수요 75 m³/h. R=99%→95%는 막 결함 또는 운전 변화의 추상화이며 실측 막 손상계수로 사용하지 않는다. 수지식은 2.3, 근거 동기는 실제 충격·농축 침착·막 오염: https://doi.org/10.1016/j.dwt.2026.101772 ; https://doi.org/10.1016/j.seppur.2014.11.009 ; https://doi.org/10.1016/j.seppur.2024.126333 .

| 상황 | Cf mg/L | R % | y % | Qp/Qc m³/h | Cp/Cc mg/L | 농축 부하 g/h | 판정 |
|---|---:|---:|---:|---|---|---:|---|
| 기준 | 10 | 99 | 75 | 75/25 | 0.1/39.7 | 992.5 | 통과 |
| 무리한 회수 증가 | 10 | 99 | 95 | 95/5 | 0.1/198.1 | 990.5 | 농축농도 실패, 초과 생산은 서비스 아님 |
| spike | 50 | 99 | 75 | 75/25 | 0.5/198.5 | 4,962.5 | 제품 통과, 후단 두 한도 위반 |
| reduced rejection | 10 | 95 | 75 | 75/25 | 0.5/38.5 | 962.5 | 가상 한도 통과, 막 상태 재평가 |
| spike+reduced rejection | 50 | 95 | 75 | 75/25 | 2.5/192.5 | 4,812.5 | 제품·후단 모두 실패 |
| spike+저회수 | 50 | 99 | 50 | 50/50 | 0.5/99.5 | 4,975 | 농도 통과, 질량부하 실패, 공급 25 m³/h 부족 |

모든 행의 Q_fC_f−Q_pC_p−Q_cC_c=0. 마지막 행은 낮은 회수율이 농축 농도를 줄여도 부하를 줄이지 못하는 경우다. 저회수만으로 해결하지 않고 안전한 feed 분리, 처리 용량 추가, 일시 수요 축소 및 적합 신수 대체를 평가한다. 희석으로 용질 총질량이 감소하지 않는다. 1시간 동안 저장조로 옮기는 경우 탱크 부피·질량 및 다음 시간의 처리 가능성을 보존한다.

### 6.4 거짓 성공을 거부하는 정량 판정

[제안] 농도 오차뿐 아니라 라우팅 결정을 평가한다. 센서 관측은 항상 참값이 아니므로 분석 uncertainty 및 검열된 자료를 기록한다. 실제 팹의 허용오차 숫자는 not found.

- 거짓 승인량 V_FA=∑_k Q_del,k Δt_k 1{모형 승인 AND 참상태 부적합} [m³]. 참상태는 독립 측정 또는 합성 injected truth에서만 제공한다. 규격 초과로 V_FA>0인 경우 승인 보류.
- missed peak_i=max(0,max C_i,obs−max Ĉ_i) [농도 단위]. 피크의 시점 오차와 농도, 부하 오차를 같이 평가하며 관측의 샘플링 편향을 기록한다.
- V_short=∑_k max(0,Q_demand−Q_qualified)Δt [m³]. 생산량을 줄여 취수를 줄인 결과는 다른 시나리오.
- ε_i=(M_start+M_in+M_generated)−(M_end+M_out+M_consumed) [g]. 내부 반응·흡착·전구물질·고체 저장을 경계에 맞게 포함한다. 모델 산술 위반과 실측계의 오차를 구별한다.
- V_debt=max(0,V_c,end−V_c,base,end) [m³] 및 종별 M_debt,i [g]. 적체의 처리 예상 비용·가능한 시각·기말 비교조건을 명시한다. 동일 기말 상태 또는 사전에 인정한 정산 없이는 절수 인정 보류.
- E_total [kWh], ΔV_F [m³], SEC_qualified [kWh/m³]를 동일 서비스 경계에서 비교한다. 분모 0이면 정의 불가.

정책은 동일 feed/demand 이력·막 상태·물 재고·관측 지연·처리 가능 시간에서 비교한다. 고장·농도 spike·분석 지연의 입력 출처를 실측/합성으로 구분한다. 근거: https://doi.org/10.1016/j.dwt.2026.101772 ; https://doi.org/10.1016/j.jhazmat.2026.143576 ; https://doi.org/10.1021/acsmeasuresciau.5c00021 ; https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf .

## 7. 반대 결론이 성립하는 영역과 프로젝트 판정

고회수 자체를 일률적으로 금지하는 것은 위 반증에서 나오지 않는다. Salvador Cob 등의 특정 전처리 지하수·Al 미검출·23일 운전의 98% 결과는 고회수 가능성을 보여준다. 그러나 99% 실패가 있으므로 장기 일반화하지 않는다(https://doi.org/10.1016/j.seppur.2014.11.009). 실제 반도체 배수 NF의 높은 PFAS 배제(https://doi.org/10.1016/j.watres.2024.122111), 촉매 AOP 결합의 UPW 기준 만족(https://doi.org/10.1021/ie500805x)도 물질·구성·목적지별 조건부 성공의 증거다. 동시에 중성유기물, 공동오염물, 수지·스케일·막 상태의 불합격이 가능하다. 일률적 75/90/98% 회수 상한을 새 사실로 지정하지 않는다.

우리 사례의 변경:

1. 단일 RO 회수율을 전공장 절수 레버로 쓰지 않고 단계별 압력·회수, 막의 수리 성능·종별 선택성·결함·가동 모드를 독립 추적하는 축약 모델을 설계한다. 동적 계수가 없으면 보수 시나리오를 사용하되 최적 성능을 확정하지 않는다. 실제 팹별 허용 운전영역·시계열은 not found. 물리엔진의 후보 검색에서 검증 범위 밖의 후보는 외삽 표시하고 승인하지 않는다.
2. 참상태와 센서 관측을 분리한 routing controller. 정상화 flux, 낮은 전도도, 평균 TOC, 재생 후 염 배제가 정상이어도 개별 오염물 실패가 가능하도록 시험한다. 원자료가 없으면 검증 범위를 제한한다.
3. 농축수 체적·오염 부하·흡착재·폐기물 및 기말 처리 부채를 보존한다. 음의 표적 제거율을 데이터 오류라며 일괄 삭제하지 않고 경계·전구물질·상분배·분석 불확실성으로 분해한다. 장비에 실제 전달한 적합수 서비스와 시설 전력은 연결하되 공동 유틸리티 전력 중복 배분을 하지 않는다.
4. 부정 결과를 검증 계약의 필수 사건으로 등록한다. 원시 데이터가 없으면 관측 목표 존재와 검증 미승인을 구별한다. 이번 보고서가 실제 수행한 것은 공개 원고의 전사 압력값에 대한 산술 검산과 합성 물질수지 검산이다. 반도체 현장 실측의 동적 replay·측정 피크 검증·독립 replication·수율 및 에너지 절감의 실제 확인은 하지 못했다. 공통 물리엔진의 정확도 점수를 자동 상향하지 않는다.
5. 모델/정책 비교는 보존·서비스·품질·처리 가능성으로 선행 거부하고 남은 후보의 경제성을 평가한다. 모든 시설에서 보수 정책이 더 경제적이라고 결론 내리지 않으며 실제 가동률·위탁처리비·수원 가격은 현장별 입력이다.

## 8. 최종 매핑 — 반대 시각으로 우리 사례에서 바뀌는 것

| 바뀌는 규칙 / 검증 계약 | 근거 URL |
|---|---|
| C_p와 R_i를 막 위치·운전조건·물질별로 분리하고 저압/고회수 중성유기물 돌파 시험 | https://doi.org/10.1002/aws2.70000 ; https://www.osti.gov/pages/servlets/purl/2475588 ; https://doi.org/10.1016/j.jclepro.2023.138714 |
| 전도도·TOC·NaCl 배제로 미량 용질의 POU 적합을 보증하지 않음 | https://doi.org/10.1016/j.scitotenv.2019.134002 ; https://doi.org/10.1016/j.watres.2024.122111 ; https://doi.org/10.1016/j.desal.2025.119115 |
| 단계별 수리저항·종별 투과·결함 분리 및 세척 시 재시험 | https://doi.org/10.1016/j.seppur.2024.126333 ; https://doi.org/10.1016/j.watres.2017.03.057 ; https://doi.org/10.1016/j.jwpe.2026.109481 |
| 고회수 임계 실패, 농축 농도·부하·침전 한도 및 방지제 무효 시험 | https://doi.org/10.1016/j.seppur.2014.11.009 ; https://doi.org/10.1016/j.seppur.2025.134308 |
| 음의 PFAS 제거·흡착 파과·미계측 전구물질 장부, 제거를 파괴로 계상 금지 | https://doi.org/10.1016/j.jhazmat.2026.143576 ; https://doi.org/10.1016/j.watres.2024.122111 |
| 분석 시점·방법·LOD/LOQ·미계측 상태에 따른 승인 차단 또는 별도 승인 경로 | https://doi.org/10.1021/acsmeasuresciau.5c00021 ; https://www.epa.gov/eg/electrical-and-electronic-components-effluent-guidelines |
| 초기 현장 SEC·설계 추정치·실제 장기 에너지·공장 적합수 SEC의 혼동 금지 | https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf ; https://www.xylem.com/ko-kr/resources/blog-posts/making-waves/liquid-assets-boosting-semiconductor-industry-resilience/ |
| feed spike/rejection 저하 데이터의 공개 명시·요청 전용·실제 replay를 분리 | https://doi.org/10.5281/zenodo.15243728 ; https://doi.org/10.1016/j.dwt.2026.101772 ; https://doi.org/10.1016/j.desal.2025.119115 |
| 동일 생산·품질·기말 물/용질 재고·후단 용량에서만 신수 절감 인정; 품질 불합격을 절수 점수로 상쇄하지 않음 | https://doi.org/10.1016/j.seppur.2014.11.009 ; https://doi.org/10.1016/j.jhazmat.2026.143576 ; https://www.dupont.com/content/dam/water/amer/us/en/water/public/documents/en/RO-Microelectronics-WW-Taiwan-CS-45-D02519-en.pdf |
