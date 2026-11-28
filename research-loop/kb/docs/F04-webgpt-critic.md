---
id: F04-webgpt-critic
question_id: F04
domain: factory-sim
source: webgpt-critic
title: 짧게 끝나는 사건(사람 · 사고 · 차량 오염) — 무엇으로 줄이고 어떻게 재나
origin: AMS 정조준 시험 — 사람 4 · 사고 3 · 차량 2 건은 지금 레버로 활성 시간이 안 줄어듦
---
# F04 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 짧은 자기종료 오염 이벤트의 제어와 계측: 표준적인 설명이 실패하는 조건과 TAKT/AMS의 반증 시험

조사일: 2026-11-29. 이 보고서는 F04의 일반 조사에 대한 비판적 보완이다. 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F04/webgpt.md 를 GitHub에서 읽었으며, 기존에 제시한 가운 평균 방출률, 단순 회복식, FFU 및 FOUP의 일반적 장점은 가능한 한 되풀이하지 않는다. 대신 그러한 근거의 전이 가능성, 반례, 무효 결과, 측정의 맹점과 잘못된 점수의 역효과를 검토한다. Deep Research는 사용하지 않았다.

## 1. 핵심 판정: 사건의 자연 종료와 피해 감소는 서로 다른 결과다

**반증 대상은 두 가지다.** 첫째, “사람이나 차량이 자연히 사라지므로 효과적인 레버가 없다.” 둘째, “노출 적분으로 지표를 바꾸기만 하면 유효한 레버를 확보할 수 있다.” 첫 번째는 오염원의 지속시간과 제품의 피해를 동일시하므로 부적절하고, 두 번째는 계측과 침착, 실제 레버의 물리적 효력에 대한 독립 검증이 없으면 역시 부적절하다. ISO 14644-3:2019의 적용 범위는 시설의 성능시험이며 제품·공정의 직접 측정은 제외한다. 따라서 회복시험에 합격했다고 수율 효과가 입증된 것은 아니다. https://www.iso.org/standard/14644-3

프로젝트 제공 수치(외부에서 검증된 실험값이 아님): 62개 고정 시점, 평가 가능 사건 81개, 탐지 59/65, 설비 정답 14/71(복수 허용 42/71), 원인 8/71, 레버 연결 7/71, 최종 resolved 0/81. 별도 표적 시험에서 사람 4건 중 물리적 cleared 1건, 사고 3건 중 0건, 차량 2건 중 0건이며 경제 조건 통과는 세 유형 모두 0건이다. 실제 설비에 직접 유지보수를 수행한 사례는 5/5 cleared였다. 한 후보 평가 약 79초, 의사결정 예산 120초, 상위 의심 설비 적중 16/92라는 현재 제약이 있다. 출처: 사용자 제공 F04 조건과 프로젝트 내부 브리프 01-FACTORY-SIM-BRIEF.md, 2026-11-28; 브리프의 외부 공개 URL은 not found. 각 분모가 다르므로 이 수치를 하나의 연쇄 확률로 곱하거나, 0/81을 오염 제어의 보편적인 무효율로 해석하지 않는다.

이 시각에서 판정해야 할 것은 아래 네 단계다.

| 반증 질문 | 관측해야 할 결과 | 잘못된 성공 판정 |
|---|---|---|
| 실제 발생원을 바꾸었는가? | 오염원 방출량·이동 경로·사건률 | 통과 객체가 사라지면 성공 |
| 제품에 도달하는 경로를 바꾸었는가? | 위치·입경별 농도, FOUP 내부, 표면 입자 | 센서 한 개의 회복으로 성공 |
| 피해를 바꾸었는가? | 동일 웨이퍼 기회에 대한 입자 추가·결함 위험 | 총생산량을 줄여 총 오염만 감소 |
| 운용할 수 있는가? | 작동 지연, 에너지, 대기, 안전, 비용 | 물리적으로 유효해도 비용이 들면 무조건 실패 또는 그 반대 |

표는 TAKT의 판정 제안이다. 시설·제품 지표의 분리는 ISO 14644-3 및 ISO 14644-17의 범위 구분을 근거로 한다. https://www.iso.org/standard/14644-3 ; https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-17%3Aed-1%3Av1%3Aen

근거 표기: **측정**=원 논문의 실험/현장 계측; **조건부**=특정 실험·CFD·산업 사례에서만 관찰; **규범**=표준의 요구/범위이지 효과 크기가 아님; **제안·도출**=본 보고서가 제시하는 수학적 반례 또는 TAKT 설계로서 문헌의 직접 실측값이 아님; **not found**=이번 공개 자료 조사에서 해당 근거를 확인하지 못함(부재가 입증된 것은 아님).

## 2. 사람·가운: 방출률의 평균을 상수로 쓰면 실패한다

### 2.1 신규 정량 근거: 가운 자체 발진과 가운을 입은 사람 발진은 다른 시험

Han Meng, Angus Shiue, Chenhua Wang, Junjie Liu, Lizhi Jia, Graham Leggett (2024), “Particle and bacterial colony emissions from garments and humans in pharmaceutical cleanrooms,” Journal of Building Engineering 97, 110829. 제약용 body-box와 Helmke drum 실험이다. https://doi.org/10.1016/j.jobe.2024.110829 ; 저자 소속기관의 연구 결과 및 원 논문 초록 재현 https://rnd.ntut.edu.tw/p/404-1042-146771.php?Lang=en

| 조건/비교 | 실제 보고값 | 반대 증거로서의 의미 |
|---|---:|---|
| 분리형/일체형 가운, 0.5 μm 채널 | 2.0–3.5배 | 하나의 gowning multiplier로 모든 입경을 처리할 수 없다 |
| 분리형/일체형 가운, 5.0 μm 채널 | 7.0–22.7배 | 큰 입자에서 차이가 더 클 수 있다 |
| 분리형 100회 세탁 후 무릎 굽힘, 0.5 μm | 654,603 particles/min | 평균 걷기 값과 격렬한 동작의 최대를 혼용하면 안 된다 |
| 위 조건, 5.0 μm | 27,185 particles/min | 누적 채널인지 차분 채널인지 실제 장비의 정의를 확인해야 함 |
| 가운 자체의 방출이 사람 방출에서 차지하는 비율 | 최대 3.89% | 가운 소재 자체의 발진만 줄인다고 전체 방출이 같은 비율로 줄지 않는다 |
| 가운 세탁 직후, 0.5 μm의 가운 자체 발진 감소 | 일체형 91.1%, 분리형 51.3% | 세탁의 초기 효과와 반복 세탁 열화가 다른 방향일 수 있다 |
| 세탁 1→100회 후 가운 자체 0.5 μm 방출 | 각각 4,137 및 5,085 particles/min까지 증가 | 수명과 세탁 이력에 따른 상태 전이 필요 |

출처: 위 논문의 출판사 공개 초록·본문 발췌 https://www.sciencedirect.com/science/article/pii/S2352710224023970 및 기관 페이지 https://rnd.ntut.edu.tw/p/404-1042-146771.php?Lang=en . 원문 페이지 접근은 403으로 제한되었으므로 표의 수치를 넘어 각 반복의 신뢰구간, 정확한 누적/구간 채널 구분은 not found. 제약용 실험이지 특정 반도체 팹의 실측은 아니다.

또한 Shota Endo (2024), Journal of Japan Air Cleaning Association 61(6), 394–398, “Study on particle generation and three-dimensional motion analysis during operation in cleanroom”은 클린부스에서 광학 모션캡처와 입자 측정을 병행했다. 변위와 가속도로 정의한 동작 강도 증가에 따라 신체·호흡 유래 발진이 증가하는 경향, 정지 상태에서 호흡 유래 입자가 전체의 절반 이상인 조건을 보고했다. 단순 보행속도만으로 정지·팔 동작·호흡·무릎 굽힘을 모두 설명하기 어렵다는 독립 증거다. https://doi.org/10.69348/jaca.61.6_394 ; https://www.jstage.jst.go.jp/article/jaca/61/6/61_394/_article/-char/en

Angus Shiue 등의 2016년 Data in Brief 데이터 논문 “Validation and application of the personnel factor for the garment used in cleanrooms”은 정적 풍동, Helmke drum, dispersal chamber를 별개 시험으로 취급하며, 1 μm 미만 입자의 직물 통과가 face velocity 증가와 입경 감소에 따라 커지는 문제를 제시한다. 직물 시험 통과와 작업자가 입었을 때의 누설·발진을 동일시하지 말아야 한다. https://doi.org/10.1016/j.dib.2015.12.031 ; https://pubmed.ncbi.nlm.nih.gov/26870761/

**규범과 수치의 구별.** ISO 14644-5:2025는 2004판을 대체하며 운영관리 프로그램, 영향평가, 사람·물류 이동, 가운 프로그램, 청소, 유지보수 및 계측을 요구한다. IEST의 공식 설명에서도 이 변경이 확인된다. IEST-RP-CC003은 가운 시스템의 선정·유지·시험 프레임이며, IEST-RP-CC027은 인원 행동과 절차에 관한 것이다. 다만 공개 설명에서 특정 가운을 사용하면 모든 입경이 일정 비율로 감소한다는 보증은 not found. https://www.iso.org/standard/88599.html ; https://www.iest.org/Standards-RPs/ISO-Standards/ISO-14644-Series/ISO-14644-5 ; https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC003/BKctl/ViewDetails ; https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC027

### 2.2 무효 사례: 에어샤워의 존재만으로 발진 감소를 가정할 수 없다

W. Whyte, D. McGeorge (1994), Microcontamination, 39–41, 69, “Evaluating the effects of a cleanroom air shower on particle dispersion.” 저자 업로드 초록은 입실 에어샤워의 인원 입자 방출 저감 효과가 작았다는 결론을 제시한다. Glasgow 저장소는 Whyte 명의와 서지사항을 확인해 주지만 전문은 공개하지 않는다. 이 때문에 실험의 정확한 평균 차이·표본수·신뢰구간은 not found. 모든 에어샤워가 무효라는 결론도 아니다. 외부 옷에 느슨하게 붙은 먼지 제거와 입실 뒤 지속적으로 생성되는 발진은 서로 다르다는 반례로 사용한다. https://eprints.gla.ac.uk/224047/ ; https://www.researchgate.net/publication/374630671_Evaluating_the_effects_of_a_cleanroom_air_shower_on_particle_dispersion

**TAKT 반증 시험:** air_shower=true를 방출량 50% 감소 같은 임의 상수로 연결하지 않는다. (i) 입실 직후 표면 부착 입자, (ii) 입실 이후 표준 활동 중 방출률, (iii) 에어샤워 유무에 따른 wafer adder를 각각 측정한다. 현장 보정 전에는 효과 미상 또는 스트레스 시나리오로만 사용한다. 근거: 위 무효 결과 및 Meng 등의 시험 분리.

### 2.3 느리게 걸으면 무조건 안전하다는 가정의 반례

기존 F04의 Yao 등 (2024, Journal of Building Engineering 96, 110409) 및 doorway 연구는 속도 감소의 이점을 보여주지만, 전자는 움직이는 인원을 모델링한 CFD이고 후자는 오염된 에어록에서 입자가 유입되는 실험이다. 같은 이동거리에서 느려지면 체류시간이 늘어난다. 실내 한 지점에서 방출·전달되는 총량까지 감소한다고 자동으로 결론 낼 수 없다. https://doi.org/10.1016/j.jobe.2024.110409 ; https://www.sciencedirect.com/science/article/abs/pii/S0360132320305771

[도출] 경로 길이 L [m], 일정 속도 v [m/s], 입경 구간 d에 대한 방출률 q_d(v)=a_d+b_d v^p [particles/s], a_d≥0, b_d≥0, p>0라고 가정하면 한 번 통과의 방출량은

$$
M_d(v)=q_d(v)L/v=L(a_d/v+b_d v^{p-1}).
$$

미분은

$$
\frac{dM_d}{dv}=L[-a_d/v^2+b_d(p-1)v^{p-2}].
$$

p≤1이면 (a_d>0인 경우) 느리게 걸을수록 총 방출이 오히려 증가할 수 있다. p>1이면 a_d=b_d(p-1)v^p에서 내부 최솟값이 생길 수 있다. 이는 모델의 반례이지 현장 최적속도의 측정값이 아니다. 대안 속도가 실제 노출을 줄이는지는 q(v), 경로, wake 전달, 취약 웨이퍼의 시간적 겹침까지 측정해야 한다. 인원 동작이 오염 수송을 바꾸는 근거: Wu-Shung Fu, Shih-Fa Chen, Suh-Jenq Yang (2001), Aerosol and Air Quality Research 1, 37–45, 움직이는 사람 주위 및 작업대의 순환영역에 관한 수치해석. https://doi.org/10.4209/aaqr.2001.06.0004

**not found:** 반도체 팹 전체에 공통인 속도 상한(m/s), 사람별 확정 q(v)의 지수 p, 작업자 동선 제한과 실제 수율 변화의 재현된 인과 추정치. 이 값은 공정·가운·레이아웃별 실험 없이 입력하지 않는다.

## 3. 차량·AMHS: 외부 발진, 흔들림, 반송 용기 오염을 혼동하지 않는다

### 3.1 실제 운반 실험에서 무효와 피해가 동시에 관찰됨

Akira Tanaka, Yoko Suzuki, Tomonori Ohashi (2004), “Wafer Ambient Control Box / ウェーハ保管・搬送用環境ボックス,” エバラ時報 No. 205, 2004-10, HALCA/NEDO 개발 보고. 제조사 기술보고이며 현대 300 mm 양산 OHT 독립 실험은 아니다. 원문 4-2~4-4 및 Fig. 2–6. https://ebara.com/jihou/archive/year/detail/__icsFiles/afieldfile/2021/09/21/205_05.pdf

| 시험 | 조건 | 관측 결과 |
|---|---|---|
| 보관 | ≥0.1 μm 약 100,000 particles/ft³, 피크 1,000,000/ft³, 3개 환경박스, 7일, 팬·제습기 연속운전 | 평가 웨이퍼 입자 증가 미관측 |
| 팬 일시 정지 | 30초 정지/30초 운전 10회; 또는 30분; 또는 120분 정지 | 세 조건에서 입자 증가 미관측 |
| 대차 이동 | ≥0.3 μm 외기 1.3–2.0×10^6 particles/ft³, 약 10분, 수직 진동 약 0.4g | ≥0.1 μm 표면 입자 증가 미관측 |
| 대차 이동 | 동일 유형의 시험, 약 0.7g | 하부 슬롯 1, 2에서 최대 11개 증가; 저자는 도어 실링부 유입 추정 |
| 반송 인터페이스 | ≥0.1 μm 외기 100,000 particles/ft³ 이상, 2개 박스, 200회씩 3회 도어 개폐 | 평균 PWP 1×10^-5 particles/(cm²·pass), 평균+2SD 4×10^-5 particles/(cm²·pass) |

주: 위 값은 보고서 본문에 제시된 결과다. 200 mm SMIF 대응 환경박스 개발 문서에 300 mm 개발 자료도 포함되므로 이를 현대 300 mm FOUP의 일반값으로 사용하지 않는다. 0.4g와 0.7g 사이의 보편적 임계가속도는 not found. 증가 미관측은 검출한계 이하 가능성을 배제하지 않는다. 표의 입자 수는 웨이퍼 표면 부착 또는 주변 공기 농도이며 대차 방출률(particles/vehicle/min)이 아니다. PDF 본문 텍스트는 확인했으나 페이지 이미지 조회는 캐시 오류로 실패하여 그림의 개별 점을 추가로 추출하지 않았다.

이 사례는 **외부 농도가 높아도 용기 보호에 따라 피해가 거의 없을 수 있고, 같은 운반 시간이라도 진동·밀폐 조건 변화로 피해가 발생할 수 있음**을 보여준다. 단기 이벤트 종료시간은 두 경우를 구별하지 못한다.

### 3.2 진동 저감은 입자 저감 측정과 다르다

Jiajie Qiu, Hongjin Kim, Fangzhou Xia, Kamal Youcef-Toumi (2023), Machines 11(2), 125, “Disturbance Rejection Control for Active Vibration Suppression of Overhead Hoist Transport Vehicles in Semiconductor Fabs”에서 OHT 가속 프로파일을 모사한 시험장치의 peak vibration amplitude가 870 μm에서 230 μm로 낮아졌다. 약 73.6% 감소는 이 수치에서 계산한 진동 변위 변화이지 입자 방출·수율 개선율이 아니다. 실제 PWP의 대응 감소율은 not found. 기존 F04에서도 사용한 연구이나 그 수치의 잘못된 전이를 명시하기 위해 다시 인용한다. https://doi.org/10.3390/machines11020125

TSMC 관련 특허 US11183409B2 (2021)는 OHT 레일과 차륜/롤러 마찰에 의한 낙하성 오염 및 차량 세척을 다룬다. 차량 하나의 수동 청소에 한 시간이 걸릴 수 있고 청정도에 미달할 수 있다는 기술적 문제 진술이 있지만, 특허는 독립 대조시험이나 정량 효과의 입증이 아니다. 경로별 낙진과 청소 비용을 후보로 등록할 단서이지 정량 기본값이 아니다. https://patents.google.com/patent/US11183409B2/en

JIS B 9926:1991의 공개 재현본은 로봇과 반송기구 등 운동기구의 발진을 실제 운동상태에서 시험할 수 있도록 규정한다. 수평·수직·회전·요동 등을 분리한다. 최신 유효 상태는 별도로 확인하지 못했으므로 역사적 시험방법으로만 참조한다. ISO 14644-14:2026은 공기 중 입자 관점에서 장비의 적합성을 평가하며 정전기, 청소 가능성, 공정 성능 최적화, 통계방법 선정 등은 적용범위에서 제외한다. 장비의 대표 운전 모드를 명시하여 시험하라는 요구는 유용하지만, 차량의 표준 방출계수나 설비 하류의 제품 오염을 보장하지 않는다. https://kikakurui.com/b9/B9926-1991-01.html ; https://www.iso.org/standard/91615.html ; https://www.iteh.us/catalog/standards/iso/fa5c4a1c-d164-414c-9e66-91ab36ddf755/iso-14644-14-2026

**장비 자체의 발진량 실측(권고, 질량/개수 수지).** 입경 d의 well-mixed 시험 챔버에서 체적 V [m³], 유출량 Q [m³/s], 유입·유출 농도 C_in,C_out [particles/m³], 벽 침착 등 손실률 k_s [s^-1]를 알면

$$
q_{veh,d}= V\,dC_d/dt + Q(C_{out,d}-C_{in,d}) + k_{s,d}VC_d.
$$

무차량 대조의 q를 차감한다. 정상상태 및 손실 무시가 확인될 때만 q≈QΔC. 1회 통과 방출량 M=∫q dt [particles/pass], 거리당 M/L [particles/m]를 별도 저장한다. 운전 모드는 정속, 가속, 감속, 곡선, 정지, 부하 유무, 차량·레일 유지보수 이력으로 나눈다. OHT 외부 낙진, AMHS 진동에 의한 내부 재비산, 바닥 대차 바퀴의 접촉·재비산을 별개 소스로 둔다. 이 식은 보존법칙에서 도출한 제안이며 시험의 근거는 위 JIS/ISO 범위다.

**not found:** 실제 양산 OHT/AGV의 공개 반복 실험으로 검증된 particles/vehicle/min 또는 particles/m 계수, 바퀴/레일 재질별 범용 감소율, 운반 경로 변경으로 인한 절대 수율 향상. 기존 MISUMI 캐스터 자료는 캐스터 시험실 농도이지 대차 전체의 방출계수가 아니다. https://uk.misumi-ec.com/pdf/fa/2014/P2_1095-1096_F47_EN_001.pdf

### 3.3 청소·동선 정책 자체가 새 오염원을 만들 수 있음

Tim Sandle (2012), European Journal of Parenteral and Pharmaceutical Sciences 17(3), 110–119, “Examination of air and surface particulate levels from cleanroom mats and polymeric flooring.” 제약시설에서 신발 및 덧신의 표면 입자 변화를 계측했다. 신발의 경우 6종 접착 매트 제거율은 20.1–52.1%, 폴리머 바닥은 기존 77.5%, 신규 84.5%였다. 접착 매트의 사용층을 제거할 때도 0.5 및 5.0 μm 채널의 공중 입자가 발생했고, 더 더럽고 빠르게 벗길 때 증가하는 경향을 보고했다. 덧신의 결과는 별도이며 이것은 차량 바퀴나 웨이퍼 수율의 실측이 아니다. https://research.manchester.ac.uk/en/publications/examination-of-air-and-surface-particulate-levels-from-cleanroom-/ ; https://www.researchgate.net/publication/289458428_Examination_of_air_and_surface_particulate_levels_from_cleanroom_mats_and_polymeric_flooring

W. Whyte, T. Shields, T. Prvan (1996), Journal of the Institute of Environmental Sciences 39(4), 19–27, “Cleanroom mats: An investigation of particle removal”은 제거율이 접착력, 입자 크기·분포, 매트 재질에 의존하고, 다량의 크기가 다른 입자에는 최대 네 차례의 매트 접촉이 필요할 수 있음을 실험적으로 보고했다. https://eprints.gla.ac.uk/214856/

[제안] 매트/바퀴 청소와 route restriction을 무조건 단조 감소 레버로 만들지 말고, 오염저장량 B_d [particles] 및 정비 시 발생 pulse를 둔다. 제한 경로로 기존 민감 구역의 노출이 줄어도 다른 구역, 병목·대기시간, 정비 빈도의 피해가 늘면 전체 효과는 역전할 수 있다. 위 자료는 접촉·청소의 조건 의존성을 지지하지만 실제 팹 동선 정책의 이러한 역전량은 not found. 경로별 전체 웨이퍼 노출·완료량을 동일 판에서 비교한다.

## 4. FFU, 회복, 압력: ACH를 국부 제거 상수로 고정하면 틀린다

### 4.1 직접 측정으로 확인된 국부 회복률 불일치

W. Whyte, S. Ward, W.M. Whyte, T. Eaton (2014), International Journal of Ventilation 13(3), 1–10, “Decay of airborne contamination and ventilation effectiveness of cleanrooms.” 원문 https://eprints.gla.ac.uk/100819/1/100819i.pdf ; 서지 https://eprints.gla.ac.uk/100819/

논문은 비단방향류 cleanroom의 회복시험을 개선하기 위해 공기교환 유효성(ACE)을 평가했다. 저자들은 작은 시험 입자의 농도 감쇠로 얻은 국부 교환률과 공급풍량/실 체적으로 얻은 평균 교환률이 같지 않음을 측정했다. 주요 수치(논문 §3.1–3.2):

| 실험/공간 | 측정 ACE | 조건 |
|---|---:|---|
| 디퓨저 없는 실, 공급구 아래 | 1.80 | 같은 실의 국부 위치 |
| 같은 실, 작업대 위 | 0.87 | 위와 동일 |
| 같은 실, 작업대와 배기구 사이 | 0.68 | 위와 동일 |
| 4-way diffuser 설치 뒤 세 위치 | 1.09 / 1.04 / 1.02 | 유동 분포 변경 |
| 양압실 11곳 | 평균 0.93, 범위 0.67–1.28, SD 0.18 | at-rest, 중앙 작업 높이에서 측정 |
| cascade형 5곳 | 평균 1.27, 범위 0.90–1.82 | 다른 구역에서 유입되는 공기 고려 |

$$
ACE_z=\frac{k_{local,z}}{Q_{supply}/V}.
$$

분자·분모는 같은 시간 단위의 역수이며 ACE는 무차원이다. 공급풍량 기반 분모가 배기 기반 분모와 다를 경우 해석도 달라진다. 논문의 시험실은 가동 중인 첨단 반도체 팹 그대로가 아니므로 표의 범위를 팹의 보편적 prior로 확정하지 않는다. PDF 본문과 표의 텍스트를 확인했으나 페이지 이미지 조회는 캐시 오류로 실패했다.

[도출] 동일한 실 평균 ACH에서 위의 ACE 1.8 위치와 0.68 위치가 각각 같은 초기 초과농도를 갖고 단일 지수감쇠를 한다고 가정하면 100:1 회복시간 및 무한 꼬리 노출은 후자에서 전자의 1.8/0.68≈2.65배다. 이것은 계수 차이의 의미를 보여주는 계산이지 독립 실측 노출비가 아니다.

### 4.2 환기량을 계속 늘려도 효과가 보장되지 않는다는 증거

Detlef Behrens, Jens Schaefer, Cornelia M. Keck, Frank E. Runkel (2021 권호, 2022 온라인 출판), Drug Development and Industrial Pharmacy 47(10), 1643–1655, “Effects of different air change rates on cleanroom ‘in operation’ status.” 제약 모의공정의 네 환기율·네 가운·두 반복, 총 32시험에서 해당 청정요건을 유지하는 데 20 h^-1이 필요하지 않고 10 h^-1도 충분하다고 결론 내렸다. 이는 입자 감소가 전혀 없었다는 등가성 증명이 아니라, 그 실험의 목표에 대해 추가 환기가 불필요할 수 있다는 결과다. 팹용 최저 ACH로 전이할 수 없다. https://doi.org/10.1080/03639045.2022.2043352 ; https://pubmed.ncbi.nlm.nih.gov/35232324/

Abiyeva Guldana, Sayat Niyetbay, Arman Zhanguzhinov, Gulbanu Kassabekova, Dilyara Jartayeva, Kulyash Alimova, Gulnaz Zhakapbayeva, Khalkhabay Bostandyk (2025), Buildings 15(13), 2264, “Impact of Airflow Disturbance from Human Motion on Contaminant Control in Cleanroom Environments: A CFD-Based Analysis.” 특정 소스 위치와 인원 통과 시점의 수치해석에서 0.2 m/s 기류가 0.3 m/s보다 입자를 빨리 제거하는 사례를 제시했다(Fig. 10 관련 본문). **CFD 반례**이며 현장 효과 또는 일반적인 낮은 유속의 우월성을 입증하지 않는다. https://doi.org/10.3390/buildings15132264 ; https://www.mdpi.com/2075-5309/15/13/2264

[제안] FFU boost의 사전 조건은 가동 상태, 구역 간 흐름, 필터·압력 상태, 인원·장애물 위치다. 전역 ACH만 증가시키는 레버를 그대로 채택하지 않고, FFU 변경 때 k_local 및 구역 간 이동계수까지 새로 보정한다. 이미 제한 아래이고 제품이 격리되어 있다면 FFU 증강의 한계편익이 0에 가까울 수 있다. 이는 Behrens와 Whyte의 결과에서 착안한 시뮬레이터의 검정 가설이다.

### 4.3 ISO 14644-3 회복시험의 중요한 제한

ISO 14644-3:2019 §4.2.4는 회복시험을 **단방향류에 권장하지 않는다.** 인공 에어로졸의 잔류오염 위험도 고려해야 한다. §4.2.3은 유동방향 및 가시화의 운전 상태 시험을 다룬다. ISO 공식 적용범위는 제품 또는 공정 측정을 제외한다. 즉, downflow/mini-environment를 가진 팹 전체를 완전혼합 방으로 간주하여 회복시간 하나로 합격을 선언하는 것은 규격 적용의 오류다. https://www.iso.org/standard/14644-3 ; https://ecommerce.sist.si/catalog/standards/cen/5a2331a7-a3a7-409f-9ed1-d1a853f2f613/en-iso-14644-3-2019

[도출] 배경농도 C_b [particles/m³]가 일정하고, 단일 지수감쇠가 성립하는 구역에서 x=C−C_b를 사용한다.

$$
\dot{x}=q(t)/V-kx,\quad
r=\ln(x_0/x_1)/(t_1-t_0),\quad
t_{100}=\ln(100)/k.
$$

t는 s, r,k는 s^-1, q는 particles/s, V는 m³. 이상적 완전혼합·완전여과에서 k=ACH/3600이다. 실제 ISO 회복시험의 원 농도비와 여기서의 배경 보정 초과농도 모델을 구별한다. 절대 목표농도 C_*의 도달 시간은 C_*>C_b이고 C(0)>C_*일 때

$$
t_*=\frac1k\ln\frac{C(0)-C_b}{C_*-C_b}.
$$

C_*≤C_b이면 양의 초과농도가 있는 한 유한 회복시간은 없다. 또한 100:1 시험은 초기농도를 100분의 1로 낮추는 비율 시험이지 피해 허용수준을 정하는 제품 규격이 아니다. 근거: Whyte 등의 감쇠식 및 ISO 범위 위 링크.

[수학적 반례] 같은 k에서 초기 초과농도 x0가 100배 다른 두 사건은 t100이 같지만 ∫_0^∞x dt=x0/k가 100배 다르다. 동일한 이벤트 지속시간·같은 회복시간이 다른 피해를 가릴 수 있다. 반대로 사건이 웨이퍼가 없는 시간에 끝났다면 회복시간이 길어도 실제 제품 노출은 작을 수 있다. 이 반례는 실측값이 아니라 모델의 성질이다.

더 중요한 반례: 공기 중 제거는 실제로 필터로 포집되었을 수도 있고, 웨이퍼나 바닥에 침착되었을 수도 있다. 두 경우 C는 똑같이 감소할 수 있다. 따라서 k를 단순히 '피해 회복률'이라고 부르면 안 된다. ISO 14644-17:2021은 표면 침착률을 별도 측정하도록 다룬다. https://www.iteh.us/catalog/standards/iso/de26f6c5-905a-4f9a-8233-0138361b4183/iso-14644-17-2021

## 5. FOUP와 미니환경: 외부 보호가 내부 오염을 가릴 수 있다

S. Kobayashi, K. Tokunaga, Y. Kobayashi, K. Kato, T. Minami (2000), IEEE Transactions on Semiconductor Manufacturing 13, 259–263, “Particle characteristics of 300-mm minienvironment (FOUP and LPU).” 실제 비교 실험에서 외부 공중 입자 증가에 따라 PWP가 증가하며, 도어 개방 속도를 낮추면 개선되고, 특히 최상단 슬롯의 PWP가 높았다고 보고했다. 전체 원문에 대한 접근은 제한되어 정확한 슬롯별 입자 수와 최적 도어 속도는 not found. https://doi.org/10.1109/66.857933 ; https://cir.nii.ac.jp/crid/1870306494070159616

위 Tanaka 등 2004년 운반 시험에서는 진동 조건에서 하단 슬롯 피해가 두드러졌다. 서로 다른 기기 및 실험이므로 두 연구가 상호 재현 실패라고 할 수는 없다. 오히려 도어 개방 유입, 실링 누설, 내부 발진·대류는 취약 슬롯 위치까지 바꿀 수 있다는 반증 설계의 근거다. https://ebara.com/jihou/archive/year/detail/__icsFiles/afieldfile/2021/09/21/205_05.pdf

[도출] FOUP 농도 C_f는 단순히 C_room에 일정 차폐율을 곱하는 대신, 다음처럼 독립 상태를 둘 필요가 있다.

$$
V_f\dot C_{f,d}=Q_{leak}(C_{room,d}-C_{f,d})+q_{internal,d}-\eta_f Q_{purge} C_{f,d}-k_{dep,f}V_fC_{f,d}.
$$

V_f[m³], Q[m³/s], q[particles/s], η_f[무차원], k[s^-1]. 이상적으로 깨끗한 purge 공급 및 균일혼합을 가정한 제안식이다. 외부 오염이 0이어도 q_internal>0이면 내부 오염은 존재하며, 도어 개폐 때에는 Q_leak와 전달계수를 바꾼다. 실제 필터·입구/출구 유량 수지를 별도 확인한다. 닫힌 FOUP에서 가열 웨이퍼가 유도하는 내부 대류 및 침착의 기존 근거: Lee & Yook (2015), Journal of Aerosol Science 88, 148–158. https://doi.org/10.1016/j.jaerosci.2015.06.005

높은 purge 유량이 입자와 진동 문제를 유발할 수 있다는 산업적 제약도 보고되었다. “Humidity Control for Front Opening Unified Pod after Opening Its Door in a Mini-Environment” (2018), Applied Sciences 8(7), 1149는 실무에서 purge를 130 L/min 또는 그 이하로 제한하는 사례를 기술한다. 이는 습도 제어 연구의 설계 설명이며, 입자 피해가 발생하는 보편적 한계 유량의 계측 결과는 아니다. https://doi.org/10.3390/app8071149 ; https://www.mdpi.com/2076-3417/8/7/1149

### 5.1 AMC와 오염 기억: 사건 종료 뒤에도 다른 웨이퍼가 피해를 입을 수 있다

Thi Quynh Nguyen, H. Fontaine, Y. Borde, V. Jacob (2013), Microelectronic Engineering 105, 124–129, “Identification and quantification of FOUP molecular contaminants inducing defects in integrated circuits manufacturing.” 두 실제 제조 공정 흐름에서 FOUP 내 HF, 아세트산, 포름산이 수 ppbv~수십 ppbv 수준으로 확인되었으며 결정 성장·부식 불량 사례를 분석했다. 공정 후 웨이퍼에서 방출된 분자가 용기 고분자에 흡착된 후 다른 웨이퍼에 전달될 수 있다. 유기물도 검출되었지만 조사한 특정 유기 조성이 공정 또는 결함과 연결되지 않은 결과도 보고했다. 이 수치를 spill 발생 농도로 혼용하지 않는다. https://doi.org/10.1016/j.mee.2012.04.008 ; https://hero.epa.gov/reference/2670125/ ; https://www.sciencedirect.com/science/article/pii/S0167931712001451

P. González-Aguirre, H. Fontaine, S.I. Moon, C. Beitia, J. Lundgren, J. Ohlsen (2018), Microelectronic Engineering 194, 19–24, “FOUP decontamination solutions to control AMCs in semiconductor fabs: Gas purge or wet cleaning?”은 오염된 여러 재질의 FOUP와 구리 코팅 웨이퍼를 이용해 실험했다. wet cleaning은 고분자 표면 가까이의 오염을 제거하지만 세척 전 대기시간에 따라 효율이 달라지고, 단순 막 모델에서는 누적 잔류에 따른 비가역적 오염이 예측됐다. FOUP 교체만으로 충분하지 않을 수 있다는 설명도 있다. 정확한 고분자별 잔류계수와 본 TAKT 사고에 적용할 시간상수는 not found. https://doi.org/10.1016/j.mee.2018.03.002 ; https://www.cea.fr/cea-tech/leti/english/Lists/Publications/StructuredDisplayForm.aspx?ID=751

**반대 결론:** mini-environment의 문을 닫거나 주변 particle count가 회복돼도 이미 내부에 오염 물질이 존재하면 피해가 계속될 수 있다. 반대로 내부가 오염되지 않고 잘 밀폐되어 있는 경우 외부 이벤트는 실제 웨이퍼에 아무 추가 손상을 주지 않을 수 있다. 이 두 조건을 구분하지 못하는 단일 보호율은 AMS의 레버 효과를 왜곡한다.

## 6. 스필: 공기 입자 회복모델로 대체하면 안전과 제품오염을 동시에 놓친다

**확립/규범:** OSHA의 semiconductor device fabrication 지침은 화학물질 취급, 국소 배기, 밀폐, 비상설비 등을 다룬다. HAZWOPER 대응 지침의 적용 조건은 관할·물질·사건에 따라 별도로 판단해야 한다. ISO 14644-5:2025는 청정도 운영 프로그램이며 그 자체가 화학물질 사고 안전 프로그램을 대체하지 않는다. https://www.osha.gov/semiconductors/silicon/device-fabrication ; https://www.osha.gov/emergency-preparedness/hazardous-waste-operations/preparedness ; https://www.iso.org/standard/88599.html

[제안] 물의 물리적 누출, 분말 낙하, 산·용제 등 위험물질 누출은 분리한다. 액체 스필의 잔류량 M_l [kg], 공기 분자 오염 C_g [kg/m³], 표면 잔류 M_s [kg]를 두는 보존 수지의 예:

$$
\dot M_l=-\dot m_{contain}-\dot m_{evap}-\dot m_{contact},
$$

$$
V\dot C_g=\dot m_{evap}-Q_{ex}C_g-k_{ads}VC_g+k_{des}M_s,
$$

$$
\dot M_s=k_{ads}VC_g-k_{des}M_s+\dot m_{contact}-\dot m_{clean}.
$$

각 질량유량 kg/s, Q_ex m³/s, k_ads,k_des s^-1. 반응·공급·기타 구역 이동을 생략한 예시이며 실제 물질별 상수는 not found. Nguyen과 González-Aguirre의 FOUP AMC 사례는 저장·재방출을 무시할 수 없다는 간접 근거이지 스필 실험이 아니다. 실제 위험물 사고에서 대응방법·배기 변경은 승인된 현장 절차와 안전 담당자 권한에 종속하며 게임 최적화가 이를 변경해서는 안 된다. 격리, 노출 방지, 안전 승인, 재가동을 서로 다른 상태로 저장한다.

**not found:** 실제 반도체 cleanroom spill 전후의 대응시간별 wafer-adders·수율을 통제한 공개 비교시험, 어떤 물질에도 적용할 수 있는 spill duration/오염 피해 공식, 보편적인 30초 단축 효과. 물질 미상의 incident를 임의 particle pulse 하나로 구현한 경우에는 현실 정량 검증 불가로 표시한다. 유해 화학물의 안전 대응은 시간·비용·수율 점수와 교환할 수 없는 제약으로 둔다.

## 7. 계측의 실패: 검출되지 않았다고 오염이 없는 것은 아니다

### 7.1 ISO 등급과 사건 검출의 차이

ISO 14644-2:2015의 모니터링 계획은 시설의 공기 중 입자 청정도에 관한 것이며, 초미세 입자(0.1 μm 미만) 및 진동 등 일반 상태감시는 범위에서 제외한다. 연속·순차·주기 측정과 위험 기반 계획이 필요하다. ISO 21501-4:2018은 광산란 공기 입자 계수기의 크기 오차, 계수 효율, false count, 최대 농도, 샘플 유량·시간 등의 교정 조건을 다룬다. 일반적인 크기 범위는 0.1–10 μm이며, 최대 농도에서 coincidence loss의 허용 상한은 10%, 샘플 유량 MPE는 5%, 샘플링 시간 MPE는 1%로 명시된다. 이 조건을 넘은 극단 이벤트에서 센서 수치가 실제 최대치를 과소표현할 수 있다. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-2%3Aed-2%3Av1%3Aen ; https://www.iso.org/standard/58073.html ; https://www.iteh.asia/catalog/standards/iso/a551ca9a-550c-41c6-9e5a-ab77663bd57f/iso-21501-4-2018

[도출] ideal counter에서 입경별 실제 농도 C_d(t) [particles/m³], 샘플 유량 Q_s [m³/s], 계수 효율 η_d, 배경 false rate b_d [counts/s], 샘플 구간 T [s]라면

$$
n_d\sim Poisson(\mu_d),\quad
\mu_d=\int_0^T [Q_s\eta_d C_d(t)+b_d]dt.
$$

Poisson 독립 계수는 단순 모형 가정이다. 희소한 펄스, 계수 포화, 입자 군집, 이동 프로브 및 배관의 입경별 손실에서 깨질 수 있다. ISO 21501-4:2018/Amd 1:2023의 공개 설명은 큰 입자의 침강·관성 충돌로 전달 손실이 중요해짐을 지적한다. https://www.iteh.us/catalog/standards/iso/f91c07af-4534-4219-97c0-08b8a961f77c/iso-21501-4-2018-amd-1-2023

[수학적 반례] 1초 동안 초과농도가 300 units인 펄스를 30초 평균으로 기록하면 10 units다(가상의 단위·시간을 사용한 계산으로 TAKT의 실제 틱 가정이 아님). 두 펄스의 평균이 같아도 웨이퍼 개방 시점과의 중첩은 다를 수 있다. μ=0.2인 이상적 Poisson 계수에서는 0개 관측 확률 e^-0.2≈0.819이다. 즉 평균 기대 입자가 작은 조건에서는 무검출이 빈번할 수 있다. 실제 factory tick 길이는 별도 계측에서 확인하며 물류 판의 30초를 자동으로 이식하지 않는다.

**권고 계측:** 원시 타임스탬프, integration time, 위치·높이, 샘플 유량, 입경 채널, saturation flag, 검출한계, 보정 이력, FOUP/도어/장비 상태를 수집한다. 공기 센서의 임계초과 종료를 사건 객체 종료나 제품 피해 종료와 동일시하지 않는다. 노출 추정치는 여러 센서와 wafer proxy/witness 표면에 교차 검증한다.

### 7.2 노출 적분조차 충분한 피해 지표가 아닌 이유

B.Y.H. Liu, K.H. Ahn (1987), Aerosol Science and Technology 6, 215–224, “Particle Deposition on Semiconductor Wafers”: 확산·침강 계산에서 입경 약 0.2 μm 부근의 침착속도 최솟값은 웨이퍼 크기, 유속, 배치에 따라 0.2×10^-3~0.7×10^-3 cm/s(2×10^-6~7×10^-6 m/s)였다. **계산값**이며 범용 상수가 아니다. https://doi.org/10.1080/02786828708959135

D.Y.H. Pui, Y. Ye, B.Y.H. Liu (1990), Aerosol Science and Technology 12(4), 795–804는 지름 3.8 cm 웨이퍼, 수평 배치, 0.20 m/s 수직 층류, 형광 단분산 입자를 사용했다. 0.15–8.0 μm에서 기존 이론과 좋은 일치를 보였으며 약 0.25 μm에서 침착속도 최소가 나타났다. 제한된 조건에서의 긍정적 재현 사례다. https://doi.org/10.1080/02786829008959393 ; https://experts.umn.edu/en/publications/experimental-study-of-particle-deposition-on-semiconductor-wafers/

Yoshio Otani, Hitoshi Emi, Chikao Kanaoka, Kaoru Kato (1989), Journal of Aerosol Science 20(7), 787–796, 0.03–0.8 μm, 유속 0.02–0.5 m/s, 수평·수직 웨이퍼의 실험에서는 입자와 웨이퍼가 모두 대전되었을 때 기존 식에 Coulomb drift 항을 더해야 실험과 맞았다. https://doi.org/10.1016/0021-8502(89)90090-6 ; https://www.sciencedirect.com/science/article/abs/pii/0021850289900906

이 세 연구를 종합할 때 입경, 전하, 표면 배치 및 유동을 무시한 농도 적분은 침착량 순위를 보장하지 않는다. 특히 정전기 조건이나 초미세 입자에 대해 가운/환기 측정에서 사용한 ≥0.5 μm 한 채널만 점수화하면 검증 범위 밖이다.

[정의·도출] 웨이퍼 w의 크기별 초과 농도 노출을 E_{w,d}=∫I_w(t)x_d(t)dt [particles·s/m³]라 하자. 침착 기대 개수는

$$
B_{w,d}=\int A_w(t)\,v_{dep,d}(t)\,I_w(t) C_{local,d}(t)\,dt,
$$

여기서 A_w [m²]는 노출면적, v_dep [m/s]는 침착속도, I_w는 노출상태(무차원)다. 전체 농도를 사용하면 전체 침착, no-event 기준과의 차이를 사용하면 사건 기여분을 얻는다. C_b를 임의로 빼거나 음의 차이를 모두 0으로 만들면 정책이 배경을 낮추는 이점을 잃을 수 있으므로 사건 전용 초과노출과 전체 노출을 별도 보존한다.

[수학적 반례] 정책 B가 E를 절반으로 줄여도 v_dep가 세 배가 되면 예상 침착은 1.5배가 된다. 이 숫자는 예시이며 특정 FFU가 3배 침착을 만든다는 실측이 아니다. 따라서 exposure integral은 초기 구현의 유용한 중간 지표일 뿐, 침착의 독립 검증을 대체하지 않는다.

## 8. 점수 지표: 예방과 완화, 관측 기회, 피해, 경제를 분리

### 8.1 조건부 피해와 전체 정책 효과의 구분

[TAKT 평가 계약 제안] 동일 시드의 동일 외생적 사건 기회와 생산 수요를 기준으로 비교하되, 정책이 사건을 예방하거나 이동시키는 경우 그 결과까지 허용한다. 사건이 실제 발생한 경우만 분석하면 잘 예방하는 정책은 저위험 사건이 제거되고 고위험 사건만 남아 조건부 평균이 나빠질 수 있다. 같은 현상을 반대로 이용해 사건 발생 분모 자체를 삭제하면 예방 점수가 인위적으로 좋아진다.

| 지표 | 정의 및 단위 | 실패 방지 규칙 |
|---|---|---|
| 발생률 λ | N_events / H, events/운전시간 또는 events/고정 통과 기회 | 사람·차량·스필 분리, 분모 명시; 외생 기회와 실제 발생을 각각 기록 |
| 총 노출 | Σ_w E_{w,d}, particles·s/m³의 웨이퍼별 합 | 무사건/예방된 기회 0을 포함; 입경별 결과 유지 |
| 기회당 노출 | Σ_w E_{w,d}/N_opportunity | 두 정책에 같은 외생 수요·기회 사용 |
| 조건부 노출 | Σ_e E_e/N_realized | 발생한 사건의 완화 효과만 비교; 예방 성과와 별개 |
| 침착/adder | Σ_w B_{w,d} 또는 ΔN_{w,d} / pass | 단순 농도와 구별; 측정한계, 제거, 면적 표시 |
| 피해 노출꼬리 | 분위수 및 max, 지정된 취약 lot/zone | 평균이 같아도 최악 피해를 놓치지 않도록 함 |
| 운영 | 완료 wafer/시간, backlog, 지연, 에너지, 비용 | 생산을 줄여 오염만 줄이는 점수 편법 금지 |
| 안전 | 승인 위반 여부 | 화학물질 안전은 비용과 상쇄하지 않음 |

근거: ISO 14644-2 모니터링 범위 https://committee.iso.org/standard/14644-2 ; ISO 14644-17 표면 측정 https://www.iteh.us/catalog/standards/iso/de26f6c5-905a-4f9a-8233-0138361b4183/iso-14644-17-2021 ; 실제 wafer-pass 사례 https://ebara.com/jihou/archive/year/detail/__icsFiles/afieldfile/2021/09/21/205_05.pdf . 표의 지표 조합·판정 규칙은 프로젝트용 제안이지 표준의 의무사항이 아니다.

한 사건 e의 점수를 단일 ratio로 먼저 합치지 않는다. 시드 s의 고정 평가 구간에 대해서

$$
\Delta D_{s,d}=D_{s,d}^{baseline}-D_{s,d}^{policy},\quad
\Delta N_{s}=N_s^{baseline}-N_s^{policy}.
$$

D는 사전에 선택한 노출 또는 침착 총량이다. 양수는 개선. 전체 시드의 상대감소율은 분모가 양수일 때만

$$
\eta_d=1-\frac{\sum_sD_{s,d}^{policy}}{\sum_sD_{s,d}^{baseline}}.
$$

기준값 0인 사례의 상대감소율은 NA(not applicable)로 남기고 절대 차이는 유지한다. 사건률 × 조건부 평균 피해라는 분해는 전체 위험의 설명에는 유용하지만, 사건이 겹쳐 비선형 반응이 나오는 경우 개별 사건 피해를 단순 합산하지 않는다. 중복 attribution을 하지 않는 전체 판 지표를 우선한다.

### 8.2 PWP 단위의 함정

SEMI E14-93은 공정·지원 장비를 통과한 silicon wafer의 particle adders 수와 크기분포 측정 방법을 다루었지만 **2003년 철회된 표준**이다. 현행 강제 규격인 것처럼 인용하면 오류다. https://store-us.semi.org/products/e01400-semi-e14-measurement-of-particle-contamination-contributed-to-the-product-from-the-process-or-support-tool

Tanaka 등 2004년은 area-normalized PWP를 사용했다. 반면 particles/wafer/pass는 면적 보정을 하지 않는다. 프로젝트에서 두 정의를 명시적으로 분리한다.

$$
PWP_N(d)=\frac{\sum_i N_{added,i,d}}{\sum_i p_i},
\quad
PWP_A(d)=\frac{\sum_i N_{added,i,d}}{\sum_i A_i p_i}.
$$

p_i=웨이퍼 i의 통과 횟수, A_i=검사면적 cm². 단위는 각각 particles/(wafer-pass), particles/(cm²·pass). N_added는 동일 웨이퍼의 위치 매칭 검사에서 새롭게 나타난 입자 수로 정의한다. 단순 N_after−N_before는 제거된 입자와 새로 추가된 입자의 차이인 순 변화이므로 N_added와 구분한다. 측정 오차와 검사 감도 변화 및 배경을 별도 기록한다. 이 정의는 TAKT 제안이며 Tanaka의 면적당 순 증가 방식과 목적에 따라 구별한다. https://ebara.com/jihou/archive/year/detail/__icsFiles/afieldfile/2021/09/21/205_05.pdf ; https://doi.org/10.1109/66.857933

**not found:** 특정 TAKT 공정의 적정 PWP 한계와 해당 한계의 실제 제품별 수율 검증값. 2004년 SMIF 환경박스 목표치를 모든 팹의 허용 오염으로 지정하지 않는다.

### 8.3 0건·희소 사건·같은 난수의 통계적 함정

J.A. Hanley & A. Lippman-Hand (1983), JAMA 249(13), 1743–1745, “If Nothing Goes Wrong, Is Everything All Right? Interpreting Zero Numerators.” 희소 결과에서 0건의 관찰은 위험 0과 동일하지 않다. https://doi.org/10.1001/jama.1983.03330370053031

[도출] 독립적 동일 확률 Bernoulli 시험 n회에서 0건일 때 한쪽 95% 상한 p_U=1−0.05^(1/n), 큰 n에서 약 3/n이다. 가상의 독립 20회에서 0건이면 약 13.9%, 81회에서는 약 3.63%까지 가능하다. 그러나 TAKT의 81건은 같은 판·시드·lot 및 서로 다른 유형·가능성에 묶여 있을 수 있어 이 상한을 현 데이터에 그대로 적용하면 안 된다. 반대로 resolved=0/81은 경제조건과 실제 레버 부재까지 합친 결과이므로 물리적 효과의 부재를 의미하지 않는다.

발생횟수에 독립 일정률 Poisson 과정이 적합하다는 가정에서는 관측시간 H 동안 0건일 때 한쪽 95% 발생률 상한 λ_U=−ln(0.05)/H. 발생이 교대·정비·시간대에 집중된다면 이 가정도 검증해야 한다. 고장 주입 표본으로 자연발생률을 추정하지 않는다.

같은 시드 비교는 양의 상관이 있을 때만 분산을 낮춘다. 두 정책 결과 Y_0,Y_1의 차이 분산은

$$
Var(Y_0-Y_1)=Var(Y_0)+Var(Y_1)-2Cov(Y_0,Y_1).
$$

정책 때문에 사건·난수 소비 순서가 달라지면 동일 seed 문자열이어도 외생 충격이 정렬되지 않을 수 있다. 사건 기회 ID, 시간, 외생 난수 스트림(사람·차량·스필·기타)을 명시해 공통 시나리오를 유지한다. 정책 결과는 자연스럽게 분기하도록 한다. 기존 F04가 인용한 CRN 문헌의 한계에 대한 추가 적용: https://pubsonline.informs.org/doi/10.1287/mnsc.34.1.65 ; https://pubsonline.informs.org/doi/abs/10.1287/mnsc.25.7.649?journalCode=mnsc

시드/판 단위 독립성이 확인되는 경우 paired difference의 평균, 신뢰구간, 불리한 시드, 사건 유형별 결과를 보고한다. 같은 시드 내 다수 웨이퍼를 독립 표본처럼 세지 않는다. 임의의 효과크기 및 표본수 목표는 not found; 파일럿의 분산과 의사결정에 필요한 최소효과를 기준으로 사전 표본설계를 한다.

### 8.4 종료시간이 오히려 적합한 조건

“시간까지 cleared”를 모든 평가에서 제거하는 것도 과도하다. 오염원 차단·격리가 실제 안전 요구이고, 작업 재개가 청정도 기준 도달에 의존하며, 허용 수준이 정해져 있고, 제품 피해를 따로 평가한다면 time-to-isolate, time-to-recover, time-to-release는 운영상 중요한 지표다. ISO 14644-3의 시설 회복시험, ISO 14644-5의 운영 프로그램, OSHA 대응 지침을 지지 근거로 삼는다. https://www.iso.org/standard/14644-3 ; https://www.iso.org/standard/88599.html ; https://www.osha.gov/emergency-preparedness/hazardous-waste-operations/preparedness

따라서 사건 자체가 끝나는 시간 T_source, 공기 회복 T_air, 표면/용기 재오염 가능성이 사라지는 시간 T_surface, 안전 승인 T_release를 다른 변수로 둔다. 동선 예방 또는 FOUP 보호 정책은 T_source가 불변이어도 피해 감소로 성공할 수 있다. 반대로 처리 지연이나 에너지 사용이 악화되면 경제적 선택이 아닐 수 있다.

## 9. 수율과 kill ratio: 오염 개수 하나로 수율을 자동 산출하면 실패한다

### 9.1 Poisson의 공간 가정과 군집의 반례

Suk Joo Bae, Jung Yoon Hwang, Way Kuo (2007), IIE Transactions 39, 1073–1083, “Yield prediction via spatial modeling of clustered defect counts across a wafer map.” 실제 wafer map의 예제로 Poisson, negative-binomial 및 spatial zero-inflated 모형을 비교했다. 공간 정보를 고려하면 예측을 개선할 수 있고, 전역 군집 계수 하나도 공간 배치를 설명하지 못한다. 연구 예제의 400개 칩에서 평균 결함수 0.6475/chip, 표본분산 3.0509, 분산계수 ζ=5.733을 사용한 비공간 NB 모델의 추정 수율은 76.31%였지만 결함수가 큰 칩의 확률 추정에는 오류가 있었다. https://doi.org/10.1080/07408170701275335 ; https://www.tandfonline.com/doi/abs/10.1080/07408170701275335

[도출] 평균 μ개의 독립 Poisson 치명 결함이 die당 발생한다면 Y_P=e^-μ. 평균 μ가 같고 gamma mixture의 shape α>0일 때

$$
Y_{NB}=(1+\mu/\alpha)^{-\alpha}.
$$

α가 무한대이면 Poisson이 된다. 위 0.6475가 모두 치명 결함이라고 단순 가정하면 Poisson 예측은 약 52.3%이며, 위 논문의 NB 예제와 차이가 크다. 이 계산은 모델 비교를 설명하는 것으로 관측 수율이나 TAKT 예측값이 아니다. 같은 평균에서도 군집이 커지면 무결함 die가 늘 수 있지만 일부 die에 피해가 몰린다. 공간 군집, 공정 단계, 제품별 critical area를 고려하지 않은 Poisson 모델의 결과를 절대 수율 보증으로 사용하지 않는다.

### 9.2 kill ratio의 이중계상과 생존자 편향

기존 F04에서 제시한 Bell Labs의 kill ratio는 특정 크기·검사 단계의 결함이 디바이스 실패를 일으킬 확률이다. 이 값은 단계·레이아웃·재료에 종속한다. https://www.nokia.com/bell-labs/publications-and-media/publications/a-mathematical-model-for-defect-impact-based-on-in-line-vs-test-data-correlations/

[제안] d 입경별 검사 추가입자가 N_adder,w,d라면 특정 die j의 치명 확률 κ_{d,layer,product,j}를 통해

$$
\mu_j=\sum_d \mathbb E[N_{adder,j,d}]\kappa_{d,layer,product,j}
$$

를 계산한다. κ는 0~1의 무차원 조건부 확률이다. Poisson thinning 가정에서 die yield=e^-μ_j. 대안으로 입경별 면적밀도 D_d [particles/cm²]와 critical area A_c,j,d [cm²]로 μ_j=ΣD_d A_c,j,d를 사용할 수 있다. A_c가 이미 치명 확률과 결함 유형을 내포한다면 여기에 같은 kill ratio를 다시 곱하지 않는다. 칩별 수율을 전체 웨이퍼의 모든 입자수에 직접 적용하는 것도 피한다. 설계·검사·테스트 매칭과 검출 감도 및 누락을 별도 검증한다. 위 Bell Labs 정의와 Bae 등의 공간 모형이 근거이며 이 계산은 TAKT 제안이다.

[수학적 반례] 100개 칩에 치명 결함 100개가 서로 다른 칩에 하나씩 떨어지면 수율은 0%이고, 같은 100개가 한 칩에만 떨어지면 99%다(가상의 극단 예시, 모든 결함이 치명이라고 가정). 총 입자/기대 결함 수만 같은 두 정책이 수율까지 같다는 결론은 틀린다. 반면 lot 전체의 피해 집중 정도, scrap 및 재작업 비용은 달라질 수 있다.

Nguyen 등 2013년 FOUP 사례에서 특정 유기물 조성은 결함에 연결되지 않았지만 휘발성 산 관련 불량은 보고된 점 또한 '모든 검출 오염 = 치명 불량' 가정에 대한 반증이다. 분자 오염과 입자 오염의 kill model은 서로 다르다. https://doi.org/10.1016/j.mee.2012.04.008

**not found:** 12-step TAKT 공정별 0.1/0.3/0.5/1/5 μm 등 입경-bin에 대응하는 실제 kill ratio 표, 사람/차량/스필 이벤트별 수율 곡선, 현대 양산 제품에 직접 이식 가능한 검증 데이터셋. 보정 전에는 'expected killer-defect proxy'라는 표현도 계수 가정에 종속한다는 경고를 표시하고, 계수가 없으면 침착 proxy까지만 산출한다.

## 10. 구현용 반증 모델과 계측 계약

### 10.1 최소 물리 구조: 공기·표면·보호 용기 상태

[제안] 모든 크기 bin을 누적 채널에서 차분 bin으로 변환하여 중복 합산을 방지한다. 구역 z의 체적 V_z, 농도 C_z,d, 공기유량 Q_ij [m³/s], 포집 제거율 k_f,z,d [s^-1], 침착 표면적 A_z,j [m²], 침착속도 v_z,j,d [m/s], 표면 저장량 B_z,j,d [particles], 재비산율 r_z,j,d [s^-1]를 사용한다.

$$
V_z\dot C_{z,d}
=q_{z,d}+\sum_iQ_{iz}C_{i,d}-\sum_j Q_{zj}C_{z,d}
-k_{f,z,d}V_zC_{z,d}
-\sum_jA_{z,j}v_{z,j,d}C_{z,d}
+\sum_j r_{z,j,d}B_{z,j,d}.
$$

$$
\dot B_{z,j,d}=A_{z,j}v_{z,j,d}C_{z,d}-r_{z,j,d}B_{z,j,d}-q_{clean,z,j,d}.
$$

q는 particles/s. 외기 공급·배출, 필터의 중복계상 여부, 이동 표면의 상태 이전은 명시해야 한다. 단방향류에서는 구역 전체의 균일혼합이 성립하지 않을 수 있으므로 공정 주변/통로/FOUP를 분리하고 전달계수를 tracer 시험 또는 실제 측정으로 보정한다. 근거: Whyte 등 국부 회복률 실측, Pui/Otani 침착 실험, Tanaka 운반 실험. https://eprints.gla.ac.uk/100819/ ; https://doi.org/10.1080/02786829008959393 ; https://doi.org/10.1016/0021-8502(89)90090-6 ; https://ebara.com/jihou/archive/year/detail/__icsFiles/afieldfile/2021/09/21/205_05.pdf

고정 q,k의 구간에서는 단일 상태식의 exact update를 사용하여 짧은 사건과 긴 tick을 구분한다. x_n은 초과농도, s=q/V [particles/(m³·s)], Δt [s].

$$
x_{n+1}=x_ne^{-k\Delta t}+\frac{s}{k}(1-e^{-k\Delta t}),
$$

$$
E_n=\frac{x_n(1-e^{-k\Delta t})}{k}+\frac{s}{k}\left(\Delta t-\frac{1-e^{-k\Delta t}}k\right).
$$

k=0이면 x_{n+1}=x_n+sΔt, E_n=x_nΔt+sΔt²/2이다. q·보호상태·이동구역이 tick 중간에 바뀌면 구간을 분할한다. 이는 보존 모델의 해를 직접 도출한 것이며 ISO 규격의 소프트웨어 구현 지시가 아니다. 시간 끝에서 농도를 한 번 샘플링하여 E≈x_endΔt로 대체하는 방식의 오차를 테스트한다. 시뮬레이션 종료 시점 이후의 잔류는 공통 평가 창 또는 명시된 terminal residual로 비교하여 꼬리 절단 편향을 피한다.

### 10.2 레버 후보를 실제 기능 및 증거 수준으로 분리

| 레버 | 수정 대상 | 역효과/무효 시험 | 현재 판정 |
|---|---|---|---|
| 가운/착의 확인/교체 | q_d, 가운 세탁·수명, 상태별 누설 | 노후·격렬 동작에서 개선 없음; 변경 후 검사 | 공개 실험의 방향성, 현장계수 미검증 |
| 에어샤워 | 입실 시 부착 오염 | 입실 후 사람 발진 불변 | 저감효과 기본 상수 금지 |
| 속도 제한 | q(v), 체류 L/v, 구역전달 | 더 느려도 총 노출 증가 가능 | 비단조 시나리오 필요 |
| restricted zone/동선/예약 | 사건 기회, 공간 및 시간 중첩 | 오염을 다른 구역으로 이동, 생산 병목 | 경로 전체 검정 |
| 국부 FFU/압력 | Q_ij, k_f, 국부 ACE | 사각구역, 재순환, 에너지 증가 | 운전 상태별 실측 필요 |
| FOUP/도어/퍼지 | 보호상태, Q_leak, q_internal | 도어 유입, 실링 누설, 내부 저장·재방출 | 보호율 0/1 단정 금지 |
| 대차·AMHS | 마찰 발진, 진동, 청소, 통과 경로 | 차량 외부와 내부 웨이퍼 피해의 분리 | 범용 차량계수 not found |
| 스필 대응 | 위험물별 containment, 노출 격리·승인 | particle count만 정상, 화학물질 남음 | 안전 hard constraint |

위 표의 근거는 각각 Meng https://doi.org/10.1016/j.jobe.2024.110829 ; Whyte 에어샤워 https://eprints.gla.ac.uk/224047/ ; Fu https://doi.org/10.4209/aaqr.2001.06.0004 ; ISO 14644-5 https://www.iso.org/standard/88599.html ; Whyte 회복 https://eprints.gla.ac.uk/100819/ ; Kobayashi https://doi.org/10.1109/66.857933 ; Tanaka https://ebara.com/jihou/archive/year/detail/__icsFiles/afieldfile/2021/09/21/205_05.pdf ; OSHA https://www.osha.gov/semiconductors/silicon/device-fabrication 이다. 레버가 제품에서 실제로 조정 가능한지 여부는 코드·현장 권한에서 별도 판정한다.

### 10.3 AMS에서 사전 예방과 사건 발생 후 제어를 구분

79초의 한 what-if 평가가 120초 예산에서 한 후보밖에 평가하지 못하게 한다는 것은 프로젝트 수치다(내부 브리프). 이 계산 벽시계 시간이 사건의 simulated time과 같다는 근거는 not found. 오염 이벤트가 짧다는 이유로 무조건 사후 추천이 늦었다고 판단해서도, 평가 시간이 충분하다고 가정해서도 안 된다. 다음 지연을 개별 저장한다.

- t_detect, t_decide, t_command, t_effective [모두 동일한 공정 시간좌표].
- L_detect=t_detect−t_event_start, L_decide=t_decide−t_detect, L_actuate=t_effective−t_command.
- 실제 개입은 t_effective 이후의 상태에만 영향을 준다. 평가 wall time은 실시간 연결이 있는 경우에만 해당 지연과 연결한다.
- 사전 정책(가운·동선·예방 정비)과 사후 동작(격리·웨이퍼 보류·승인된 국부 환기)에는 별도 후보 목록을 둔다. 안전 관련 즉시 동작은 이미 승인된 절차를 따른다.

[도출] q=0이 된 뒤의 단일 지수감쇠 x(t)=x0e^-kt에서 시각 ℓ≥0에 k를 k'>k로 변경하고 웨이퍼가 계속 노출된다고 가정할 때, 줄일 수 있는 무한 꼬리 노출은

$$
\Delta E=x_0e^{-k\ell}(1/k-1/k').
$$

늦어질수록 가능한 감소량이 지수적으로 작아진다. 이미 침착된 입자를 FFU가 없애 주는 것은 아니다. 이 식은 AMS의 빠른 후보 제외를 위한 조건부 상한이며 현장의 기동 지연이나 공간유동을 반영한 실측식은 아니다. 회복률 근거: https://eprints.gla.ac.uk/100819/

따라서 사후 사건의 발생원에 레버를 걸 수 없고 잔류·웨이퍼 보호도 바꿀 수 없다면 '현재 조건에서 제어 불가'가 올바른 결과다. 실패 점수를 피하기 위해 가상의 레버를 만들지 않는다. 한편 사전 예방 정책이 있거나 잔류 피해를 줄일 수 있으면 별도의 성공 기준을 둔다. 프로젝트 설계 원칙대로 정해진 top-N 설비를 무조건 선택하지 않고 노출 전달 경로와 실제 작동 가능성에 따라 후보를 생성한다.

### 10.4 검증 순서 및 반증 시험

| 시험 ID | 고정/변경 | 독립 관측 | 기각/보류 조건 |
|---|---|---|---|
| V1 가운 | 동일 사람·동작, 가운/세탁 이력 변경 | 입경별 방출량·반복 편차 | 평균만 맞고 활동/노화별 차이 미재현 |
| V2 차량 | 동일 거리·부하, 정속/가감속/회전/청소 변경 | 공중 입자, 진동, witness wafer before/after | 진동을 입자로 잘못 대체; 정량자료 미확보면 보류 |
| V3 회복 | 여러 위치·운전 상태·FFU 조건 | decay curve, 유동 가시화, 위치별 ACE | 단일 지수/전역 ACH가 국부 곡선을 재현 못함 |
| V4 용기 | 닫힘/개방/운반, slot·실링·purge | 내부 농도와 slot별 PWP | closed 상태에서 내부 소스 영향 불가 |
| V5 스필 | 물질별 승인된 모의실험/비위험 대체 | 표면 잔류, 농도, 승인된 격리와 재개 | 단순 particle count로 안전 또는 제품 합격 선언 |
| V6 검출 | 알려진 pulse, 샘플 주기·위치 | reference counter, 원시 타임스탬프 | saturation/aliasing/누락을 무오염으로 판정 |
| V7 개입 | 동일 외생 시나리오에 no-action / 사전예방 / 사후완화 | 전체 노출·침착, 비용·완료량, 안전 | 대조군 대비 실제 피해 감소 없음, 혹은 검증 불충분 |

출처/설계 근거: Meng https://doi.org/10.1016/j.jobe.2024.110829 ; Tanaka https://ebara.com/jihou/archive/year/detail/__icsFiles/afieldfile/2021/09/21/205_05.pdf ; Whyte https://eprints.gla.ac.uk/100819/ ; ISO 14644-3 https://www.iso.org/standard/14644-3 ; Kobayashi https://doi.org/10.1109/66.857933 ; OSHA https://www.osha.gov/emergency-preparedness/hazardous-waste-operations/preparedness ; ISO 21501-4 https://www.iso.org/standard/58073.html . 시험 설계와 기각 규칙은 이번 보고서의 제안이다.

보정용 사건과 검증용 사건을 분리한다. 반증 기준은 intended use에 맞춰 오차 허용 및 최소 의미 있는 효과를 사전 등록한다. 수치 허용오차는 현장 데이터 없이 확정하지 않는다. 계측 검증은 AMS의 추천 검증과 별개다. 모델을 고친 다음 그 모델로 학습한 AMS가 같은 모델에서만 성공하는 것을 독립 물리 검증으로 세지 않는다.

## 11. 조사 한계 및 공개 자료에서 찾지 못한 항목

본 보고서는 기존 F04 대비 새 근거를 우선한 비판적 문헌 조사이며 정식 체계적 문헌고찰이나 메타분석은 아니다. 검색은 영어 및 일본어 용어(인원 발진, garment laundry, air shower null, cleanroom recovery/ACE, moving mechanisms, AGV/OHT, wafer PWP, FOUP AMC, particle deposition, clustered yield 등)를 사용했다. ISO와 IEST 공식 범위, 대학·기관 저장소, 학술 논문 공개 초록, 일부 공개 전문, 제조사 기술보고, 특허를 구분했다. 접근 제한이 있던 출판사 원문(403/429), IEST 상세 유료 전문, PDF 이미지 조회 오류는 확인 가능한 부분까지만 인용했다. 논문의 독립 재현 실패를 입증한 현대 반도체 팹 대조시험은 not found. 대신 직접 측정된 무효·조건부 효과와 다른 기작의 반례를 제시했다. 효과 미상은 0효과와 다르다.

| 요구 항목 | 조사 결과 |
|---|---|
| 보편적 인원 방출률 및 안전 속도 상한 | not found; 조건·가운·활동별 실험 존재 |
| AMHS/차량 particles/vehicle/min 또는 particles/m의 공개 반복 양산 데이터 | not found; 운반 전후 웨이퍼 계측 사례 및 장비 시험 규격 존재 |
| 제한동선/구역의 범용 개선율 | not found; 기류·동선·방출 경로 의존 |
| 에어샤워 무효 연구의 상세 통계 및 현대 팹 재현 | not found; 1994년 저자의 실험 결론은 확인 |
| ISO/IEST 최신 유료 전문에 규정된 모든 조건 및 허용기준 | not found; 공식 공개 범위 및 일부 공개 조항만 확인 |
| spill 대응시간과 wafer defect 사이 공개 dose-response | not found; AMC 오염·교차전달 사례는 있으나 스필 실험 아님 |
| 현대 제품·층·입경별 kill ratio와 event별 yield | not found; 침착의 조건부 물리 모델과 wafer map 예제만 확인 |
| 현재 TAKT의 레버 실제 연결·독립 정확도·자연 발생률 | not found; 내부 브리프의 잠정 수치만 사용 |

범위의 한계에도 불구하고 기존 F04의 일반 결론에 중요한 수정은 가능하다. 사건 자체의 조기 종료가 아니라 피해 감소를 보는 방향은 유지하되, **노출 적분 하나로 대체하는 것이 아니라 발생·공중 농도·침착/AMC·제품 위험·경제·안전이라는 독립 결과를 유지하고 실제 반례를 통과할 때만 레버의 효력을 인정**해야 한다. 모델 설계는 이번 조사자의 권고이며 코드 변경은 수행하지 않았다.

## 12. 이 관점이 우리 사례에서 바꾸는 것 → 근거

| TAKT/AMS 권고 | 뒷받침하는 출처 |
|---|---|
| 가운 발진을 단일 상수가 아닌 동작·세탁·입경별 상태로 보정 | Meng et al. (2024), https://doi.org/10.1016/j.jobe.2024.110829 ; Endo (2024), https://doi.org/10.69348/jaca.61.6_394 |
| 에어샤워와 느린 동작의 효과를 사전 보장하지 말고 무효/역전 조건 시험 | Whyte & McGeorge (1994), https://eprints.gla.ac.uk/224047/ ; Fu et al. (2001), https://doi.org/10.4209/aaqr.2001.06.0004 |
| AMHS의 발진·진동·FOUP 입자 추가량을 구분; PWP를 직접 계측 | Tanaka et al. (2004), https://ebara.com/jihou/archive/year/detail/__icsFiles/afieldfile/2021/09/21/205_05.pdf ; Qiu et al. (2023), https://doi.org/10.3390/machines11020125 ; ISO 14644-14:2026, https://www.iso.org/standard/91615.html |
| 동선 및 청소 레버에 오염 이동·새로운 발진·생산 병목 반증 시험 | Sandle (2012), https://research.manchester.ac.uk/en/publications/examination-of-air-and-surface-particulate-levels-from-cleanroom-/ ; ISO 14644-5:2025, https://www.iso.org/standard/88599.html |
| ACH=국부 k 가정 폐기, UDAF에는 회복시험 일률 적용 금지, FFU 증량의 무효·역효과 허용 | Whyte et al. (2014), https://eprints.gla.ac.uk/100819/ ; ISO 14644-3:2019, https://www.iso.org/standard/14644-3 ; Guldana et al. (2025), https://doi.org/10.3390/buildings15132264 ; Behrens et al. (2021/2022), https://doi.org/10.1080/03639045.2022.2043352 |
| FOUP 내부 상태 및 slot별 피해, 잔류 AMC 별도 저장; 스필 안전은 비용과 상쇄하지 않음 | Kobayashi et al. (2000), https://doi.org/10.1109/66.857933 ; Nguyen et al. (2013), https://doi.org/10.1016/j.mee.2012.04.008 ; González-Aguirre et al. (2018), https://doi.org/10.1016/j.mee.2018.03.002 ; OSHA https://www.osha.gov/semiconductors/silicon/device-fabrication |
| 원시 계수와 감도·포화·노출·침착을 분리하고 가동 중 취약 위치에서 검증 | ISO 21501-4:2018, https://www.iso.org/standard/58073.html ; ISO 14644-2:2015, https://committee.iso.org/standard/14644-2 ; Otani et al. (1989), https://doi.org/10.1016/0021-8502(89)90090-6 |
| 사전 예방률과 조건부 완화 효과, 무사건 분모, 꼬리 피해, 생산량을 별도 보고; 0건을 무위험으로 해석 금지 | Hanley & Lippman-Hand (1983), https://doi.org/10.1001/jama.1983.03330370053031 ; CRN, https://pubsonline.informs.org/doi/10.1287/mnsc.34.1.65 |
| 결함 분포·입경·공정의 독립 검증 전에는 수율 단정 금지 | Bae, Hwang & Kuo (2007), https://doi.org/10.1080/07408170701275335 ; Bell Labs kill ratio, https://www.nokia.com/bell-labs/publications-and-media/publications/a-mathematical-model-for-defect-impact-based-on-in-line-vs-test-data-correlations/ |
