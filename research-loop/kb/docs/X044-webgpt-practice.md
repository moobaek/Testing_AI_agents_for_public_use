---
id: X044-webgpt-practice
question_id: X044
domain: semiconductor-processes
source: webgpt-practice
title: 최종검사 합격품의 잠재 수명 불량
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #21 — 최종검사 합격률과 출하 이후 신뢰성을 분리해야 공정 선택의 장기 비용을 평가할 수 있다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X044 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X044 실무 연구보고서 — 전기검사 합격품에 잠재 조립 손상과 수명 위험을 남기는 방법

조사일: 2026-11-28. 조사 범위: 반도체 후공정 다이싱·다이 부착·본딩·몰딩·최종 전기검사·포장, 출하 후 임무 환경, 산업 적격성 평가 및 보드 수준 신뢰성. 딥리서치 미사용.

## 0. 기존 조사와의 관계 및 실무 결론

기존 일반 조사본(직접 GitHub 열람, master의 blob SHA 89ff0e152c6e8611fef09107ced57b49e6389b60): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X044/webgpt.md . 기존 보고서의 NASA CCGA/CBGA, NIST 생존통계, Shohji, Mi, SAC 가속식 및 NASA CBGA holdout 결과를 다시 상세히 설명하는 대신, 이번 보고서는 실제 산업의 자격시험과 고장까지의 특성평가의 차이, 공급사 변경관리, ZVEI 임무 프로파일, JEDEC/IPC의 계측 조건, iNEMI의 QFN 실험과 NASA–DoD 컨소시엄의 제조 결함·재작업 실험에 초점을 맞춘다.

**판정: TAKT에서 최종 전기 PASS는 출하 자격으로만 사용하고, 물질 개체의 공정 손상 상태와 임무별 조건부 생존함수는 유지한다. 표준 적격성 PASS는 모집단·공정 family·시험 조건에 대한 별도의 증거이며 개체의 남은 수명은 아니다.** 현장에서도 전기시험, 환경 스트레스, 파괴적 접합 강도, 내부 박리 분석을 구별한다. TI의 실제 PCN은 TC 500/1000회와 그 후 SAM, 단면, 본드 pull/shear를 별도 행으로 보고한다. ZVEI는 규격 충족 시험뿐 아니라 기구를 확인하면서 고장까지 시험하는 접근을 제시한다. 출처: https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/PCN_5F00_20221013001.2_5F00_Change_5F00_Notification_5F00_NCC.pdf ; https://www.zvei.org/en/subjects/robustness-validation-general?cHash=0507a4a7a5c770c034cf6918bf404b18&l=1 .

이번 시각에서 추가되는 결정:

- 적격성(qualification), 양산검사(screening), 수명특성평가(characterization), 현장 추적(field monitoring)을 서로 다른 원장으로 저장.
- 적격성에서 무고장이라는 사실은 시험 종료 시점의 우측검열 정보로 활용하되, 적격성 통과가 양산 모든 제품의 수명보증 또는 Weibull 모수 추정으로 바뀌지 않게 함.
- 공정 family에 대한 시험 결과를 참조할 때 패키지·다이·본드 재질·공정 위치·변경 이력·보드 구조·고장 종점을 묶은 적용 키를 사용.
- 보드 외부 접합부와 IC 내부 접합부의 모형을 분리. 보드 접합부가 없는 출하품에는 아직 장착되지 않은 PCB의 피로 손상을 미리 부과하지 않음.
- 현장에서 쓰이는 가속지수는 시험계획의 가정인지, 실험에서 확인한 값인지 구분. iNEMI 데이터로 한 고스트레스 보정 → 저스트레스 대조를 별도로 수행한 결과, 동일한 bulk solder fatigue라도 단일 지수로 모든 패키지/기판 조합을 설명하기 어렵다.
- 공개 자료만으로 실제 TAKT 조립 손상의 크기에서 필드 DPPM으로 변환하는 계수는 not found. 따라서 절대수명 숫자는 미검증 상태로 둔다.

위 설계 결론은 본 보고서의 권고이며 규격의 강제 요구사항을 그대로 옮긴 것은 아니다. 직접 근거: https://webstore.iec.ch/en/publication/66370 ; https://webstore.iec.ch/en/publication/67111 ; https://www.ipc.org/TOC/IPC-9701B_TOC.pdf ; https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf .

판정 표기: [확립] 공식 문서에서 확인한 범위 또는 특정 실험의 관측 사실, [관행] 현장의 시험계획·벤더 예시(제품마다 달라질 수 있음), [한계/논쟁] 일반화가 성립하지 않거나 검증 미완료, [제안] 시뮬레이터 설계 또는 이 보고서의 재계산. not found는 이번 공개자료 조사에서 미확보라는 뜻이며 자료 자체가 존재하지 않는다는 뜻이 아니다. 제품별 패키지 구성·재료·목표 시장·온도이력·검사 레시피가 제공되지 않았으므로, 본 문서의 수치를 기본 물성 또는 실제 공장 성능으로 채택하지 않는다.

## 1. 현장에서는 무엇을 각각 합격시키는가

### 1.1. 네 종류의 판단과 출하 시점

| 판단 층 | 실제 근거와 범위 | simulator에서 저장할 값 | 하지 말아야 할 추론 |
|---|---|---|---|
| 양산 최종 전기검사 | 해당 개체에서 그 시험 조건으로 기능/파라미터를 평가. 삼성의 EDS 설명도 전기 측정, 웨이퍼 burn-in, 온도별 검사를 구별한다(EDS는 웨이퍼 검사이므로 최종 패키지 검사와 동일하지 않음). https://semiconductor.samsung.com/support/tools-resources/fabrication-process/eight-essential-semiconductor-fabrication-processes-part-8-eds-electrical-die-sorting-for-the-perfect-chips/ | 개체 ID, bin, 최초/재검, 측정값·한계, 검사 레시피·온도·시각 | PASS를 모든 물리적 손상 부재로 해석 |
| 공정/제품 적격성 | NXP는 의도된 임무 환경과 고장기구를 기반으로 스트레스·시간·qualification 계획을 선정한다. https://www.nxp.com/products/nxp-product-information/quality/product-qualification:QUALITY__QUALIF | qualification_id, family, 구조와 재료, 시험 로트, 스트레스, 종점, 결과, 유효일 | 시험한 로트의 결과를 근거 없이 다른 조립재/라인으로 이전 |
| 수명특성평가 | IPC-9701B(2022)는 실장 솔더 접합의 피로수명을 특성화하며 적격성 자체는 범위 밖이다. https://www.ipc.org/TOC/IPC-9701B_TOC.pdf | 개별 고장/검열 주기, 원인, 생존 모형 및 적용범위 | PASS까지 시험한 결과에서 wear-out 분포를 임의 생성 |
| 양산 추적·변경관리 | TI 실제 PCN은 공정기술·다이 개정·BOM 변경에 대한 qualification matrix 및 여러 시험 종점을 제공한다. https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/PCN_5F00_20221013001.2_5F00_Change_5F00_Notification_5F00_NCC.pdf | PCN, 재료/공장/recipe 버전, 양산 모니터링, RMA/후속 데이터 | 구버전 제품의 수명 파라미터를 신제품에 무조건 승계 |

[제안] 시간 0은 해당 출하 관문 이후로 정의한다. 그 전에 가한 실제 온습도·burn-in·재작업 스트레스는 별도로 이력에 남긴다. 출하 당시 사용할 수 있는 정보 I_s={공정 이력, 그때까지의 검사 결과, 적용 가능한 qualification record, 고객이 정의한 임무 프로파일}이다. 미래 수명시험·RMA·미래 시드 고장 결과는 그 시점의 의사결정에 넣지 않는다. 동일 개체의 내부 참 손상은 시뮬레이터 검증층에서만 알 수 있는 값이다. 관련 실무 기반: https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2006/Dezember/Robustness_Validation/Device-Level/2015-05_Robustness-Validation-Semiconductor_3rd-Edition.pdf ; https://www.nxp.com/products/nxp-product-information/quality/product-qualification:QUALITY__QUALIF .

### 1.2. 실제 벤더 qualification에서 보이는 숫자

Texas Instruments, PCN#20221013001.2, 공장/공정/다이 개정/BOM 옵션 변경 qualification, 벤더 직접 PDF(개별 시험 날짜의 상세 이력 not found). 특히 TPIC6A596DWRG4 관련 별도 표에 1000-cycle 조건의 실제 결과가 있다. 아래 수치는 보고서의 lot/tested/failed 형식이며, 단위가 wires인지 device인지 따로 보존한다.

| 시험 및 조건 | 공개 결과 | 대상/해석 |
|---|---:|---|
| TC -65~150°C, 500 cycles, JESD22-A104 | 3/231/0 (공개 qualification matrix의 해당 열들) | 제품/공정 조건별 표본, 종료 시 고장 0 |
| TC -65~150°C, 1000 cycles, TPIC6A596DWRG4 | 3/210/0 | 실제 시험 수 210; 요구 표본수와 실제 수가 다를 수 있으므로 둘 다 저장 |
| TC 후 단면, 1000 cycles | 3/3/0 | 단면 검사; 전기 TC의 동일 분모 아님 |
| TC 후 SAM, 1000 cycles | 3/66/0 | 음향 검사; TC 전기 종점과 구분 |
| TC 후 wire bond shear, 1000 cycles | 3/90/0 | wires 단위 |
| TC 후 stitch 및 ball pull, 1000 cycles | 각각 3/90/0 | wires 단위 및 파괴 계측 |
| PTC -40~125°C, 1000 및 2000 cycles | 각각 1/45/0 | 전력 인가 온도 사이클, 수동 TC와 구별 |

출처(위 표 전체): https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/PCN_5F00_20221013001.2_5F00_Change_5F00_Notification_5F00_NCC.pdf .

다른 실제 벤더 자료: TI F2800152QPHPRQ1의 qualification summary는 ELFR에 최소 3로트×800개, wire bond shear/pull에 1로트×30 및 Cpk > 1.67, 볼 전단에 3로트 및 기기 10개에서 볼 5개라는 조건을 표시한다. 이 자료는 검색 인덱스에서 표 확인, 직접 열기는 cache miss. 실제 원시 강도값 및 합격품별 수명 not found. Cpk는 이 사례의 제시 조건이며 전 패키지 공통 규격으로 정하지 않는다. https://www.ti.com/quality-reliability-packaging-download/ko-kr/report?opn=F2800152QPHPRQ1 .

Cpk = min((USL−μ)/(3σ), (μ−LSL)/(3σ)). USL/LSL은 상·하 규격한계, μ는 측정량 평균, σ는 동일 단위의 표준편차, Cpk는 무차원; 단측 규격은 해당 항만 계산한다. 본 식은 일반적인 공정능력 지표 정의이며 위 벤더의 Cpk 조건을 해석하기 위한 것이다. 강도 합격과 수명 사이의 확률 연결 계수는 위 자료에서 not found. 공정능력 지표의 분포·공정 안정성 가정은 별도로 확인. 참고: https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm .

[제안] 초도 합격률 FPY = 최초 검사 PASS 고유 개체 수 / 최초 검사 대상 고유 개체 수. 출하합격률 Y_ship = 출하 승인 개체 수 / 대상 개체 수(재작업 경계 사전 명시). 임무 H에서 출하품 조건부 고장확률 F_ship(H)=P(T≤H | PASS,I_s,mission). 예상 DPPM(H)=10^6 F_ship(H), 분모는 출하품이며 H를 명시한다. ELFR, FIT, 장기 열피로 누적고장률을 같은 열에 합치지 않는다. TI의 실무 예시 reliability estimator는 ELFR-DPPM, MTBF 및 FIT(10^9 device-hour당 고장)와 시험량/신뢰수준을 별도 열에 제시한다. https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/MTBF_5F00_FIT-data-TPS53355DQPR.pdf . 시험시간 기반 평균 FIT는 고정된 mission에서 시간 가변 wear-out hazard와 같지 않다.

### 1.3. 0 failures가 의미하는 범위

[확립/산술] 동일한 시험 조건과 종료 C에서 독립 n개가 모두 생존하고 동일 생존확률 S(C)라고 두면 P(0 failures)=S(C)^n. 단측 신뢰수준 1−α에서 고장확률 상한 p_U=1−α^(1/n). 이것은 특정 시점의 이항 한계이지 수명곡선 전체 또는 field DPPM 추정이 아니다. 통계적 기준 및 현장 자료의 샘플 수 근거: https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm ; https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/PCN_5F00_20221013001.2_5F00_Change_5F00_Notification_5F00_NCC.pdf .

| 가상의 동일조건 0고장 표본수 | 단측 95% p_U(본 보고서 계산) | 1,000,000개 기준 환산(시험 조건/종점에 한정) |
|---:|---:|---:|
| 30 | 9.503% | 95,034 |
| 77 | 3.816% | 38,159 |
| 231 | 1.288% | 12,885 |
| 2400 | 0.1247% | 1,247 |

서로 다른 로트, 한 개체의 여러 wire, 같은 PCB에 장착된 여러 package는 독립성을 점검해야 한다. 위 숫자는 실제 TI 부품에 대한 필드 추정이 아니다. 출하품 위험을 0으로 설정하는 것과 통계적 상한을 표시하는 것은 다르다. 독립 동질 시험 가정에서 Weibull 우도에 고장 관측이 전혀 없으면 유한한 η와 β를 동시에 신뢰성 있게 추정할 수 없다. 따라서 qualification-only 상태의 수명분포는 not found 또는 별도 보정자료 필요로 표시한다.

## 2. 표준·가이드 지도: 시험을 정의하는 문서와 수명을 정의하는 문서를 구분

| 문서/기관, 판본 | 확인된 역할 | TAKT에서 적용 | 직접 근거 URL |
|---|---|---|---|
| IEC 63287-1:2021, IEC TC47 | IC 적격성 계획, family 및 Weibull을 포함한 시험설계 접근. 군사/우주 제외 | family 키와 시험 설계/표본수 기록, 절대 수명은 별도 | https://webstore.iec.ch/en/publication/66370 |
| IEC 63287-2:2023 | 임무 프로파일 기반 적격성 계획; 군사·우주 제외 | mission profile 없으면 현장 수명 예측 미승인 | https://webstore.iec.ch/en/publication/67111 |
| IEC 63287-3:2026 / -4:2026 | 각각 전력반도체 모듈 적격성, 초기 고장 평가. 공식 카탈로그 범위 확인, 유료 원문 상세 조건 not found | power module 및 early life 별도 모델/규격 영역 | https://webstore.iec.ch/en/publication/73287 ; https://webstore.iec.ch/en/publication/91114 |
| JESD22-A104F.01, JEDEC, 2023-04 | 온도 사이클의 표본 온도, soak, ramp, 시험 프로파일/종점 정의. 공개된 표준 PDF 사본 확인(발행처 사이트 차단) | thermal_cycle_profile 스키마 및 챔버/표본 온도 분리 | https://file.globalso.com/file_manage/3034/20250321/jedec-jesd22-a104f-01-2023-temperature-cycling-1.pdf |
| AEC-Q100, AEC 자동차 IC, Rev J(2023) | 환경·수명·조립 건전성·전기 검증의 규격 체계 | qualification matrix, 온도 grade·시험 판본 구별 | https://www.guerrilla-rf.com/includes/pdfs/general/AEC_Q100_Rev_J_Base_Document.pdf ; TI 실사용 https://www.ti.com/quality-reliability-packaging-download/ko-kr/report?opn=ISO7710QDRQ1 |
| IPC-9701B, IPC, 2022-02 | 보드 실장 솔더 접합의 열피로 수명 특성평가, 적격성은 적용범위 밖. 공개 scope/목차 확인 | BLR 피로의 별도 표본·모수·보고서; 내부 wire와 혼동 금지 | https://www.ipc.org/TOC/IPC-9701B_TOC.pdf |
| ZVEI Robustness Validation Handbook, 3rd ed. 2015, ZVEI Working Group | 의도된 사용조건의 기구별 내구성 여유, 고장까지의 시험, 공급망 협업 | 보정 H와 낮은 stress holdout L, 기구 일치, 예측여유의 근거 | https://www.zvei.org/en/press-media/publications/handbook-for-robustness-validation-of-semiconductor-devices-in-automotive-applications-3rd-edition ; https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2006/Dezember/Robustness_Validation/Device-Level/2015-05_Robustness-Validation-Semiconductor_3rd-Edition.pdf |
| SAE J1879-2007, SAE(ANSI catalog) | 자동차 반도체 robustness validation, 기구를 바꾸지 않는 EOL 시험; JEDEC/AEC 보완 | test-to-pass와 test-to-fail 분리. 2014 개정 언급은 카탈로그 확인, 최신판 조항 not found | https://webstore.ansi.org/standards/sae/sae18792007j1879 |
| MIL-STD-883 method 2011, AEC Q100-001/-010 | 벤더의 wire pull, shear, ball shear 시험에 인용 | 결과 단위·시료·파단 위치 및 판본 저장 | https://www.ti.com/quality-reliability-packaging-download/ko-kr/report?opn=F2800152QPHPRQ1 ; https://www.ti.com/quality-reliability-packaging-download/ko-kr/report?opn=ISO7710QDRQ1 |

AEC 발행처 문서 목록 https://www.aecouncil.com/AECDocuments.html 직접 접근 실패. Rev J1(2026-03-24)로 표기된 제3자 문서 목록은 https://max.book118.com/html/2026/0331/7114135122011065.shtm 에서 발견했으나 공식 J1 원문/조항·최신판 확인 not found. J1의 시험별 숫자를 단정하지 않는다. ISO, SEMI, VDA, VDI, ASTM에서 완성 IC의 initial PASS→개체별 assembly damage→임무 조건부 수명까지 직접 연결하는 공개 규격/계수 not found. 일반 품질시스템 또는 재료 쿠폰 규격을 해당 수명시험 대용으로 추가하지 않았다.

IPC-9701B에서 특히 중요한 범위 제한: 정상적인 금속학적 접합이 형성된 솔더의 피로특성화라는 전제에 주목한다. 즉 초기 불량·공정 이상에 의한 조기고장 모집단을 정상 솔더 fatigue의 수명곡선에 무차별 합치는 방식은 정당화되지 않는다. 공개 본문 scope/§3.1: https://www.ipc.org/TOC/IPC-9701B_TOC.pdf . 초기 불량이 실장 후 TC에서 처음 드러났다면 그것을 단순 제외하는 대신 별도 extrinsic mechanism으로 계수화할 수 있는지 평가한다(제안).

### 2.1. JEDEC 시험 조건을 엔진 입력으로 바꾸기

JESD22-A104F.01 공개 사본 §2, §5 및 Table 1: https://file.globalso.com/file_manage/3034/20250321/jedec-jesd22-a104f-01-2023-temperature-cycling-1.pdf ; 검색 가능한 동일 판본 텍스트 https://studylib.net/doc/28063349/jesd22-a104f.01-2023 .

| 조건 코드 | 명목 표본 Tmin/Tmax (°C) | ΔT (K, 계산) |
|---|---|---:|
| A | −55/85 | 140 |
| B | −55/125 | 180 |
| C | −65/150 | 215 |
| G | −40/125 | 165 |
| H | −55/150 | 205 |
| J | 0/100 | 100 |

표준 사본의 전형적인 component cycle rate는 1–3 cycles/hour, 솔더 interconnect fatigue는 1–2 cycles/hour; interconnect ramp는 일반적으로 ≤15°C/min, 선호 10–14°C/min. 특정 조건·기구·부하에 종속되며 절대 운영 제한은 아니다. 표본의 온도와 soak를 열전대 등으로 확인하고 과도한 온도 구배 또는 Tg를 넘어서 새로운 파괴 기구가 나타나는 조건을 피한다. 열충격 시험과 정상 열사이클 시험을 interchangeable로 처리하지 않는다. 출처: 동일 A104F.01 §5.1–5.7, https://studylib.net/doc/28063349/jesd22-a104f.01-2023 .

[제안] 다음 수식은 실제 계측량의 축약 정의다.

ΔT_s = T_s,max − T_s,min [K]; f = 60/t_cycle [cycle/hour] (t_cycle는 min/cycle); r=(T_90%−T_10%)/(t_90%−t_10%) [°C/min], cooling은 부호 또는 절대값 여부 명시. dwell_hot 및 dwell_cold는 표본 온도가 정의된 허용범위에 있는 실제 시간[min]. 온도 역수식은 T[K]=T[°C]+273.15를 사용한다. 온도범위·ramp·dwell은 장비 setpoint가 아니라 표본의 측정 이력에서 계산해야 한다. 정의 근거: A104F.01 §2.4–2.16, https://file.globalso.com/file_manage/3034/20250321/jedec-jesd22-a104f-01-2023-temperature-cycling-1.pdf .

## 3. 내부 공정 손상 계측 계약: 공정별 독립 확인값

아래는 현장 계측 원장에 넣을 후보이며, 표준의 범용 합격 한계라고 주장하지 않는다. NASA/벤더의 확인 항목과 TAKT의 공정 모델을 연결하는 설계이다.

| 공정 | 독립 측정 입력/출력(단위) | 결과의 소속 및 제한 | 근거 |
|---|---|---|---|
| 다이싱 | die thickness [µm], edge crack length [µm], optical/단면 image, 휨 또는 파단력 [N], dicing recipe | 내부 die 손상. 샘플 파괴강도는 출하품 개체의 직접 관측이 아님. 크랙→수명 연결계수 not found | iNEMI QFN의 saw singulation/구조 기록의 예 https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf ; 내부 크랙 계수는 별도 측정 필요 |
| 다이 부착 | 접합재·두께 [µm], reflow/cure T(t), void/박리 면적, die shear [N], thermal impedance [K/W] | 내부 접합부. 보드 solder joint의 η를 대입 금지 | ZVEI handbook Table 9.2의 die attach 기구 구별 https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2006/Dezember/Robustness_Validation/Device-Level/2015-05_Robustness-Validation-Semiconductor_3rd-Edition.pdf |
| 본딩 | 재질·직경 [µm], loop 형상, 장비 파라미터, shear/pull [N], 파단 위치, continuity/저항 [Ω] | lot의 표본 분포; ball, stitch, wire 구별; 사전/사후 검사 분리 | TI PCN의 TC 후 본드 검사 https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/PCN_5F00_20221013001.2_5F00_Change_5F00_Notification_5F00_NCC.pdf |
| 몰딩 | EMC 재료/경화 이력, mold-interface 박리, SAM 대상 면적, 수분 노출, wire sweep | 검사 가능한 현물 상태와 관측 불확실성을 분리. 모든 제품 공통 박리 허용면적 not found | TI PCN SAM 및 단면 https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/PCN_5F00_20221013001.2_5F00_Change_5F00_Notification_5F00_NCC.pdf |
| 최종 전기검사/스크리닝 | 핀 및 시험 벡터, parametric/functional bin, 온도 [°C], 전압 [V], 시간 [s], 실제 스트레스 및 결과 | PASS가 물리 손상이나 미래 실패 시점을 제거하지 않음. 손상 정도별 검출률 not found | https://www.nxp.com/products/nxp-product-information/quality/product-qualification:QUALITY__QUALIF ; https://semiconductor.samsung.com/support/tools-resources/fabrication-process/eight-essential-semiconductor-fabrication-processes-part-8-eds-electrical-die-sorting-for-the-perfect-chips/ |
| 포장·출하 | lot, device, 변경이력, 환경/포장 상태, customer mission, qualification evidence | 출하 이후 board reflow·온습도·전력 주기는 미래 이력으로 분리 | https://www.ipc.org/TOC/IPC-9701B_TOC.pdf ; https://webstore.iec.ch/en/publication/67111 |
| 고객 PCB 실장 | paste/ball 합금, PCB 두께 [mm], CTE [ppm/K], reflow·peak·TAL, 보드 ID | 외부 접합부는 이 시점에 생성. 시험 보드의 영향을 별도 보존 | https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf |
| 신뢰성/FA | DUT ID, board_id, 시험 시작점, L/R cycle, failure code, readout, SAM/단면/SEM/pull, censor reason | 기구별 종점 구별; 고장 후 계속 가열한 단면은 최초 고장 순간의 형상과 다를 수 있음 | https://www.dau.edu/sites/default/files/Migrated/CopDocuments/NASA%20DoD%20Lead%20Free%20Electronics%20Project%20Joint%20Test%20Report%20Final%20Dec%202011.pdf |

제안하는 정의: 박리 면적비 = 박리로 검출된 투영면적 / 해당 인터페이스의 측정 대상 투영면적 [무차원]. void 면적비 = void로 검출된 투영면적 / 지정된 접합 면적 [무차원]. 열저항 R_th=ΔT/P [K/W], 정상상태 및 정의된 열경로; 과도 열임피던스와 구분한다. crack 길이·면적·파단력은 직접 계측할 수 있는 값이지만 그 자체가 수명확률은 아니다. 보정은 정상과 통제된 손상군의 독립 표본에서 수행해야 한다. 계측 방식의 실제 사례: https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf ; https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/PCN_5F00_20221013001.2_5F00_Change_5F00_Notification_5F00_NCC.pdf .

## 4. 임무 기반 가속식: 산업에서 쓰는 숫자의 성격

### 4.1. Coffin–Manson 형태의 기구별 시험계획

ZVEI Working Group(2015), Handbook for Robustness Validation of Semiconductor Devices in Automotive Applications, 3rd ed., Table 9.1–9.3 및 §15.3. 실무에서 시험량을 임무에서 변환하는 대표식이다.

$$AF_{u/t}=N_u/N_t=(\Delta T_t/\Delta T_u)^m,\quad N_{t,eq}=\sum_k n_{u,k}(\Delta T_{u,k}/\Delta T_t)^m.$$

N_t, N_u: 동일 고장 정의까지의 시험/사용 주기 수 [cycle]; ΔT_t, ΔT_u: 시험/사용의 표본 온도차 [K]; m: 기구·재료별 무차원 지수; n_u,k: 임무의 k번째 온도 구간에서 완결된 사이클 수; N_t,eq: 시험조건 환산 노출 [cycle]. AF 방향은 사용 수명/시험 수명으로 정의한다. 합산은 동일기구, 손상 선형 합산이 타당하다는 가정이다. ΔT 사용식은 변형률을 직접 측정하는 원래 Coffin–Manson 식 N_f=C(Δε_p)^(-m)과 다르며 온도차가 구동 변형률의 적절한 대리량일 때만 쓸 수 있다. C는 cycle, Δε_p는 무차원 소성 변형률 범위. 출처: https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2006/Dezember/Robustness_Validation/Device-Level/2015-05_Robustness-Validation-Semiconductor_3rd-Edition.pdf ; https://doi.org/10.1016/j.microrel.2003.08.015 .

| 출처/기구 | 재료·사용/시험 범위 | 문서에 쓰인 계수 | 지위 |
|---|---|---|---|
| ZVEI 2015 Table 9.2 | Au-Al intermetallic wire bond fracture; 사용 ΔT 76K, 시험 −55/150°C | m=4; 임무 54,750 cycles를 시험 약 1,034 cycles로 환산 | 가정/예시, 실제 제품 fit의 CI not found |
| ZVEI Table 9.2 | die attach solder fatigue; 사용 접합부 ΔT 50K, 시험 −40/125°C | m=2; 54,750 cycles를 약 5,028 cycles로 환산 | 기구별 가정, 솔더 합금/정밀 물성 not found |
| ZVEI Table 9.3 | board-level solder fatigue, 사용 ΔT 80K, 시험 −40/125°C | 수정 Norris–Landzberg a=2.65, dwell 관련 b=0.136, c=2185 K(인용된 Pan 등 2005, SMTA) | 실무 예시, 원연구의 전체 데이터/CI not found |
| ZVEI §15 | 연성 재료(soft solder) | m 대략 1–3; 경질 합금의 예 4, 기구에 따라 문서가 언급한 범위 1–9 | 참고 범위, 독립 계수 분포/신뢰구간 아님 |
| Infineon vendor knowledge-base, 자동차 MOSFET | 시험 −55/150°C (ΔT=205K), 1,000 cycle 시험과 사용 profile 비교 | m=4 및 T0=273.15 K를 명시하는 모델 사례 | MOSFET/해당 제품 기술에 한정, 본 보고서의 단순 CM과 식 형태가 동일하다고 가정하지 않음 |
| Micron TN-00-18 Rev G, 2020, vendor technical note | SnPb solder joint 온도 사이클, Tmax/빈도 포함 | ΔT 지수 약 1.9, 주파수 지수 1/3, 최고온도차 항 0.01/°C | application note의 모델식; 재료·profile별 독립 fit 불확실성 not found |

ZVEI 행 출처: 위 handbook 전문 URL. Infineon 행: https://community.infineon.com/t5/Knowledge-Base-Articles/Mission-profile-assessment-for-Automotive-MOSFETs/ta-p/1097771 . Micron 행: https://www.spiritelectronics.com/wp-content/uploads/2020/04/TN0018.pdf (벤더 문서 공개 사본). 이 지수들은 동일한 기구에 대한 추정치들의 공통 신뢰구간이 아니다.

Micron 문서의 수정식(벤더 표기 정규화):
$$AF_{u/t}=(\Delta T_t/\Delta T_u)^{1.9}(f_u/f_t)^{1/3}\exp[0.01(T_{max,t}-T_{max,u})].$$
f는 같은 단위의 주파수[cycle/h], 최고온도차는 °C 또는 K 차이, 0.01은 역온도차 단위[1/K]. 다른 문헌의 Arrhenius 역절대온도 형태 exp[B(1/T_max,u−1/T_max,t)]의 B[K]와 0.01/K를 동일 파라미터로 저장하면 안 된다. Dwell을 별도 계수로 쓰는 모델은 주파수 모델과 구별. 출처: https://www.spiritelectronics.com/wp-content/uploads/2020/04/TN0018.pdf ; https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2006/Dezember/Robustness_Validation/Device-Level/2015-05_Robustness-Validation-Semiconductor_3rd-Edition.pdf .

### 4.2. 실제 임무 스펙 예시를 환산하면

ZVEI §15.3은 차량 에어컨 IC의 예로 9,000회 ΔT=110K, 7,500회 80K, 3,000회 70K를 제시한다. 이 숫자는 설계 예시이며 모든 차량의 실측 주기 분포가 아니다. https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2006/Dezember/Robustness_Validation/Device-Level/2015-05_Robustness-Validation-Semiconductor_3rd-Edition.pdf .

[제안/재계산] ΔT_t=205K, 위 임무의 각 구간 합산, 온도차 외 영향은 생략한 순수 민감도 예시:
- m=2이면 N_t,eq ≈4,083 cycles.
- m=4이면 N_t,eq ≈961 cycles.
- 1,000 cycle 시험을 가정하면 exposure margin(정의: 시험 종료 cycle / 환산 임무 cycle)은 각각 약 0.245 및 1.041. 이는 적격성 시험량과 임무의 단순 비교이며 생존확률 여유나 실제 제품 사용 허가가 아니다.

계산은 위 공개 임무·지수 예시를 사용한 본 보고서 산술. m의 선택에 따라 결론이 반대로 바뀌므로 제조사의 실무 m=4를 가져와서 임의 패키지의 보증수명을 확정할 수 없다. 시험 내 고온·습도·실제 패키지 온도·임무 순서도 확인해야 한다. 관련 임무 계획 공식 범위: https://webstore.iec.ch/en/publication/67111 .

### 4.3. 합격품 조건부 생존과 현장의 기구 구분

[제안] 생산 이상으로 생긴 잠재 손상 상태 D∈{정상, 손상}, 확률 π=P(D=손상|공정이력 x), 검사 합격확률 a=P(PASS|정상,x), b=P(PASS|손상,x). Bayes 관계에서

$$p_{latent|pass}={\pi b\over (1-\pi)a+\pi b},\quad
S_{ship}(n)=(1-p_{latent|pass})S_{normal}(n)+p_{latent|pass}S_{damaged}(n).$$

모든 확률은 [0,1], n은 출하 이후 임무 cycle. S_normal,S_damaged는 각 클래스에서 초기 합격한 집단의 생존함수. 실제 전기검사로 걸러지는 정도 b, 정상/손상군의 η·β, π의 제품별 실측은 not found. 본 수식은 확률 항등식과 설계 제안이지 벤더 제공 회귀식은 아니다. 실무에서 초기 합격 뒤 물리 시험과 환경시험이 별도 존재한다는 근거: https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/PCN_5F00_20221013001.2_5F00_Change_5F00_Notification_5F00_NCC.pdf .

피로기구 j를 와이어/다이 부착/몰드계면/외부 접합부 등으로 분리하고, 조건부 독립 가정하에서 Weibull로 축약하면:

$$S_j(n)=\exp[-(n/\eta_j)^{\beta_j}],\quad
S_{all}(n|D)=\exp[-\sum_j H_j(n|D)],\quad
F_j(n)=\int_0^n S_{all}(u|D)h_j(u|D)\,du.$$

η [cycle]는 63.2% 누적고장에 해당하는 scale, β>0 무차원 shape, H_j=−ln S_j 무차원, h_j=dH_j/dn [cycle^-1], F_j는 최초 고장이 해당 원인일 누적확률. 공유 로트/재료/손상으로 의존성이 있는 경우 그 상태로 조건화하고 적분하거나 독립 가정을 풀어야 한다. IPC 수명 지표와 IEC 적격성 설계에서 Weibull 사용의 근거: https://www.ipc.org/TOC/IPC-9701B_TOC.pdf ; https://webstore.iec.ch/en/publication/66370 ; 경쟁위험 통계 정의 https://www.itl.nist.gov/div898/handbook/apr/section1/apr181.htm .

[제안] 이산 갱신에서는 기구별 기준시험 등가 cycle A_j에 구간 Δn/AF_j를 더한다. 이미 기준 노출 A_j에서 생존한 개체는 ΔH_j=((A_j+Δn/AF_j)/η_j)^β_j−(A_j/η_j)^β_j; 구간 고장확률 1−exp(−ΣΔH_j). 초기 조립 결함을 등가연령 A_0로 환산할지, 별도 손상 클래스로 η를 변경할지는 식별 실험이 있어야 결정한다. 두 효과를 중복 적용하지 않는다. 수식의 Weibull 근거 https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm , 임무 노출 환산의 실무 근거 https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2006/Dezember/Robustness_Validation/Device-Level/2015-05_Robustness-Validation-Semiconductor_3rd-Edition.pdf .

## 5. 새로운 공개 산업 컨소시엄 자료: iNEMI QFN의 두 스트레스 셀

### 5.1. 실험 설계와 직접 측정한 계수

Richard Coyle (Nokia Bell Labs), David Ihms (Delphi Technologies), Neil Hubble (Akrometrix), Charmaine Johnson, Jesse deWitt, Jagadeesh Radhakrishnan (Intel), Jeffrey Lee, Greg Wu, Ranilo Aranda, Grace O'Malley (iNEMI), 2018, Proceedings of SMTA International, Oct 14–18, Rosemont, IL, “The Influence of Printed Circuit Board Thickness on the Thermal Fatigue Reliability of Quad Flat No-Lead Packages.” 원문 PDF, Table 1–5/Fig. 7–11 직접 검토, Table 5와 단면은 페이지 이미지도 확인: https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf .

실험은 2종 QFN의 PCB 외부 접합부에 대한 것이다. STD1은 10×10mm, 68 pin, die 6.5×6.5mm; AO2L은 9×9mm, 64 pin, die 4×3mm. 두 부품 모두 C194 leadframe, Ni/Pd/Au finish, 0.5mm pitch. 1.2/1.6/2.4mm의 6층 Cu PCB(Panasonic R-1566 laminate, OSP 표면), SAC305 paste, 명목 peak reflow 245°C 및 time above liquidus 60s. 조립 후 모든 카드에 전기 연속성 시험과 X-ray를 수행했다고 보고한다(개별 IC 기능시험 PASS와 각 카드의 exact verdict not found). 두 시험은 IPC-9701A에 따른 single-zone chamber, 0/100°C 및 −40/125°C, 10min dwell; 두 시험에서 사용한 연속 모니터 장치 종류가 다르다. 정확한 개체별 온도 로그와 event threshold 동일성은 not found. 출처 위 원문 Table 1–2와 Experimental.

독립 DIC 계측 결과(Table 3, 위 원문):

| 물체 | CTE (ppm/K) |
|---|---:|
| STD1 QFN | 14.4 |
| AO2L QFN | 16.7 |
| PCB 2.4mm | 14.9 |
| PCB 1.6mm | 15.3 |
| PCB 1.2mm | 15.4 |
| PCB 평균 | 15.2 |

DIC에서 온도 25→245°C, QFN 유형마다 9개, PCB 두께마다 3개를 측정. CTE α=(ΔL/L_0)/ΔT [K^-1], 1 ppm/K=10^-6 K^-1. 실제 재료별 전체 온도 의존 α(T)·국부 변형률 계수의 공개 원시 파일 not found. 평균 PCB CTE 대비 불일치 크기는 각각 0.8/1.5 ppm/K지만 수명 순위가 이 수치만으로 정해지지 않았다. 기판과 패키지의 상대 강성 및 형상, 변형 등을 고려해야 한다. 연구팀은 warpage 계측도 하고, SAC305 Anand viscoplastic model 기반 FEA에서 국부 비탄성 변형에너지 밀도를 계산했다. 출처 위 원문 §CTE and Dynamic Warpage Measurements, Table 3, Discussion. [제안] TAKT에서도 재료 독립 계측(CTE, 형상, 열이력)과 lifetime fit을 다른 증거로 보존한다.

### 5.2. 공개 고장 주기 통계

표 5 및 Fig. 7–8에서 읽은 값(η 단위 cycle, β 무차원). n/s는 그림의 표기 그대로 옮겼으며 n=표본수, s=중도/미고장 표본 표시로 해석하는 경우에도 원시 검열 시점·사유는 not found. 동일 보드에 다수 부품이 존재하므로 독립 표본으로 단정하지 않는다.

| 패키지/PCB 두께 | H: −40/125 η, β, n/s | L: 0/100 η, β, n/s |
|---|---|---|
| STD1 / 2.4mm | 539, 5.0, 35/0 | 1228, 7.2, 30/0 |
| STD1 / 1.6mm | 971, 4.4, 35/0 | 1805, 7.5, 30/0 |
| STD1 / 1.2mm | 1390, 10.0, 35/0 | 2758, 10.3, 30/0 |
| AO2L / 2.4mm | 2452, 5.6, 35/0 | 6712, 5.8, 28/0 |
| AO2L / 1.6mm | 2930, 4.7, 35/1 | 7337, 4.8, 30/0 |
| AO2L / 1.2mm | 4761, 7.7, 35/27 | 14005, 4.9, 30/15 |

원문 Table 5 이미지로 η·β를 확인하였다. Fig. 9–11 단면/SEM은 두 시험에서 bulk solder thermal fatigue 및 Ag3Sn 조대화에 대한 근거를 제공한다. 다만 보드 수준 fatigue라는 동일 기구 안에서도 패키지/기판 강성 차이 및 모니터 차이 때문에 동일 파라미터 이전은 자동 승인할 수 없다. 공개된 것은 요약 통계와 plotting points이지 개체별 CSV가 아니다. https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf .

### 5.3. H 셀만 보정하고 낮은 L을 예측하는 실무 검증

[제안/실제 공개 통계 재계산] 기존 보고서의 NASA CBGA 대조와 다른 사례다. H=−40/125°C, L=0/100°C. H의 발표 η_H,β_H를 사용하여 보정한 것으로 간주하고, L은 예측에 쓰지 않는다. 순수 CM의 m=2와 m=4는 위 ZVEI 기구별 예시에서 가져온 사전 후보이다(같은 QFN 외부 접합부에서 독립 계측한 값은 아님). 이 계산은 공개 결과를 본 뒤 구성한 retrospective holdout 대조이지 실제 블라인드 시험이 아니다.

$$\widehat{\eta_L}=\eta_H(165/100)^m,\quad
\widehat{S_L}(n)=\exp[-(n/\widehat{\eta_L})^{\beta_H}].$$

H와 L 모두 bulk solder fatigue의 증거가 있으므로 기구 gate의 예비 검토에 적합하다. 동일한 β를 유지하는 AFT 가정도 함께 시험한다. AF_obs=η_L/η_H. 사후 진단용 effective exponent m_eff=ln(AF_obs)/ln(165/100); 다른 온도·dwell·관측차까지 섞일 수 있으므로 물성값이 아니고 L에서 얻은 값으로 보정한 뒤 L 검증 성공이라고 주장하면 안 된다.

| 패키지/기판 | 관측 η_L | AF_obs | 사후 m_eff | m=2 예측 η_L | m=4 예측 η_L |
|---|---:|---:|---:|---:|---:|
| STD1 2.4mm | 1228 | 2.278 | 1.644 | 1467 | 3995 |
| STD1 1.6mm | 1805 | 1.859 | 1.238 | 2644 | 7197 |
| STD1 1.2mm | 2758 | 1.984 | 1.368 | 3784 | 10303 |
| AO2L 2.4mm | 6712 | 2.737 | 2.011 | 6676 | 18174 |
| AO2L 1.6mm | 7337 | 2.504 | 1.833 | 7977 | 21717 |
| AO2L 1.2mm | 14005 | 2.942 | 2.155 | 12962 | 35289 |

원데이터 https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf ; 후보 m 출처 https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2006/Dezember/Robustness_Validation/Device-Level/2015-05_Robustness-Validation-Semiconductor_3rd-Edition.pdf . 본 표는 이 두 자료의 재계산. m_eff 약 1.24~2.15는 이 실험의 apparent range이며 표본/기구/온도 제한을 벗어나지 않는다. AO2L 1.2mm은 다수 미고장 표본을 포함하므로 특성수명 추정의 불확실성이 크다.

생존 대조 예시(2000 cycles, H 기반 예측 vs 공개 L 적합):

| 조합 | L 공개 fit S(2000) | H→L m=2 예측 | H→L m=4 예측 |
|---|---:|---:|---:|
| STD1 2.4mm | 약 2.8×10^-15 | 0.0091 | 0.9690 |
| STD1 1.6mm | 0.1155 | 0.7460 | 0.9964 |
| STD1 1.2mm | 0.9641 | 0.9983 | 0.9999999 |
| AO2L 2.4mm | 0.9991 | 0.9988 | 0.999996 |
| AO2L 1.6mm | 0.9981 | 0.9985 | 0.999986 |

위 숫자는 발표된 Weibull fit으로 계산한 값이며 observed fraction 또는 신뢰구간 자체가 아니다. 특히 2.8×10^-15은 확률의 정확한 현장 실측이 아니라 fit의 꼬리 외삽이다. 초기 구간에서 모두 생존에 가까운 AO2L 행만 보고 검증을 통과시키면 안 된다. 실제로 실패가 나타나는 구간을 평가해야 한다. 예측과 비교 대상의 β도 차이가 있다. 출처 위 iNEMI Table 5 및 Fig. 7–8.

**생존구간 gate (보수적 공개 그림 기반):** STD1 2.4mm의 낮은 스트레스 Fig. 7 붉은 plotting points는 2,000 cycle까지 표본의 적어도 절반이 실패했다는 보수적 판독을 뒷받침한다(정확 고장시간/개별 원장 not found). 전 표본 30개가 해당 시점까지 관측되고 독립이라는 가정하에서 최소 15 failures의 단측 95% 이항 생존 상한 S_U를 다음 식으로 계산하면 약 0.66이다.

$$\sum_{k=15}^{30}{30\choose k}(1-S_U)^k S_U^{30-k}=0.05.$$

따라서 m=4 후보의 S_pred(2000)=0.969는 이 보수적 상한조차 벗어난다. **이 QFN/2.4mm PCB 외부 솔더 피로의 고정 m=4 모형은 운영 채택 거절**. m=2는 이 특정 점에서는 상한을 벗어나지 않지만 STD1 1.6mm의 큰 편차 때문에 전체 조건에 승인하지 않는다. 동일 보드에 5개씩 해당 부품이 존재하는 실제 구성(원문 Fig. 1)으로 인해 개체 독립 가정은 엄밀하지 않다. 그림 판독 및 군집을 고려하면 위 수치는 정식 95% 모델 기각이 아니라 보수적 점예측 반증의 예시이다. 원문 Fig. 12–13에는 90% confidence limits가 있으나 정확한 수치 경계와 군집보정 방식 not found. Fig. 12 페이지 이미지 접근 실패. 원시 데이터와 board_id 기반 CI로 정식 재검증하기 전까지 어떤 후보도 해당 기구의 검증완료로 표시하지 않는다. 근거: https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf .

이 결과에서 실무적으로 중요한 점은 동일 재료명과 동일 파괴기구 확인만으로는 충분하지 않다는 것이다. geometry 및 PCB 조건이 맞아야 하며 H/L의 관측 장치 및 종점 등가성도 검증해야 한다. 또한 이 보드의 시험을 TAKT 내부 wire/die attach의 절대수명 검증으로 승격시키지 않는다.

## 6. NASA·DoD 현장 연합 실험: 잠재 제작 결함과 재작업

### 6.1. 기존 seed를 다시 확인한 범위

Ramesham, Rajeshuni(2012), SPIE Photonics West, NASA NTRS 20130010581: 80Pb/20Sn column, polyimide PWB, CCGA1152/1272, X-ray 및 데이지체인 저항 모니터. NTRS 직접 열기 403, 검색 인덱스의 NASA 서지·초록 확인. 일반 조사에서 이미 상세히 사용했으므로 여기서는 공개 출처 확인과 보드 수준이라는 적용범위만 남긴다. https://ntrs.nasa.gov/citations/20130010581 .

Ikuo Shohji, Hideo Mori, Yasumitsu Orii(2004), Microelectronics Reliability 44(2), 269–274, Sn–37mass%Pb CSP, 통상 최고 약 100°C에서 조대화와 fatigue 및 수정 CM 적용. 출판사 직접 열기 403, 인덱스의 초록 및 서지 확인. 완전한 저온 조건 원자료 not found. 일반 보고서에서 이미 활용. https://www.sciencedirect.com/science/article/pii/S0026271403004268 ; https://doi.org/10.1016/j.microrel.2003.08.015 .

### 6.2. NASA–DoD Lead-Free Electronics Project Joint Test Report (최종판 2011-12)

NASA TEERM / DoD 공동 프로젝트, 산업체·정부 참여 실험 보고서. Kessel, Kurt(2011), SMTA International 및 NASA NTRS draft 서지: https://ntrs.nasa.gov/citations/20110014574 . 최종 공개판(미 국방획득대학 DAU 보관): https://www.dau.edu/sites/default/files/Migrated/CopDocuments/NASA%20DoD%20Lead%20Free%20Electronics%20Project%20Joint%20Test%20Report%20Final%20Dec%202011.pdf . Draft와 final을 구별한다. 최종판의 §5.4 및 §5.5, Table 29/32/43, 관련 figure caption을 확인. PDF 표 페이지 이미지 요청은 cache miss로 실패했다. 아래는 공개 텍스트에서 확인한 사실이다.

고스트레스 H는 −55~125°C, 5–10°C/min ramp, high dwell 30min, low dwell 10min, 연속 전기연결 모니터, 종료 4068 cycles. CLCC-20, QFN-20, PBGA-225, CSP-100, TSOP-50 등 여러 패키지 및 SnPb/SAC305/SN100C 등의 조합을 시험. 최종보고서 §5.4.2가 제시한 전체 고장 비율은 그룹별 차이가 크다.

| 패키지 유형 | 4068 cycles 시점의 보고된 고장비율 | 해석 |
|---|---:|---|
| CLCC-20 | 92% | immersion Ag 보드 조건들에서 N63=952~1954 cycles |
| QFN-20 | 4% | 많은 우측검열; 대부분의 조합에서 η를 적합할 수 없었다고 보고 |
| PBGA-225 (제작) | 83% | 재료 조합 영향; reworked 그룹은 73% |
| CSP-100 (제작) | 68% | reworked 그룹은 37%; 동일 무작위 처리 효과로 해석하지 않음 |
| TSOP-50 (제작) | 99% | reworked 그룹 100% |
| PDIP-20 (제작) | 38% | 제작 보드 결함 발견; 과거 다른 조사와 차이 |

출처: 최종판 §5.4.2.1–5.4.2.7, 동일 DAU URL. 이 비율의 원시 분모는 해당 보고서의 표 및 test vehicle 구성별로 확인해야 하며 여기서 합쳐 평균 실패확률을 계산하지 않는다. 개별 전기적 최초 통과 로그 전체 not found. 부품이 고장한 뒤에도 다른 부품을 교란하지 않기 위해 계속 챔버에 남겨 놓아 단면 조직이 최초 고장 시점보다 더 변화했을 수 있다는 보고서의 경고도 보존한다.

보고서 Figure 118–121의 일부 실제 개체 failure cycles(예시, 무작위 전체 자료 아님; CLCC-20, 동일 H profile):

| Board / component | 보고서의 solder/finish 조합 표기 | 최초 기록 고장 cycle |
|---|---|---:|
| 5 / U14 | SnPb/SnPb | 2625 |
| 43 / U14 | SAC305/SAC305 | 513 |
| 164 / U14 | SAC305/SnPb | 1248 |
| 126 / U14 | SnPb/SAC305 | 2064 |
| 103 / U22 | SN100C/SnPb | 828 |
| 104 / U14 | SN100C/SAC305 | 304 |

출처: 동일 최종보고서 Figure 118–121. caption 기반 원문 숫자이고 전체 생존분포에 넣을 대표 표본이라고 주장하지 않는다. 고장 사진 선정에 따른 selection bias가 있기 때문이다. Board 164 / U18 PBGA-225, 처음 SAC305/SAC405, 1 rework SnPb/SAC405는 Figure 157에서 DNF로 표시(종료 노출 및 정확한 검열 사유는 원시기록 not found). DNF를 4068번째 실패로 쓰지 않는다.

### 6.3. 제조 결함이 같은 초기 기능군의 후속 수명을 바꾸는 실무 사례

가장 중요하게 볼 결과는 Table 32/§5.4.2.7.2이다. 일부 PCB 제조 중 solder mask 아래에 화학물이 갇혀 copper trace 일부가 얇아졌고 TC 중 해당 부위에서 균열이 발생했다. 일부 로트 F/G/I의 PDIP-20이 영향을 받았다. 정상 솔더 피로로만 모형화하면 실험 자체가 잘못 분류된다. 동일 최종보고서 Table 32와 Fig. 186–193: https://www.dau.edu/sites/default/files/Migrated/CopDocuments/NASA%20DoD%20Lead%20Free%20Electronics%20Project%20Joint%20Test%20Report%20Final%20Dec%202011.pdf .

Immersion Ag board, SN100C solder, Sn component finish 그룹의 보고치: 결함 있는 test vehicle 46개, 실패율 96%, 첫 실패 1024 cycles; 결함 없는 test vehicle 36개, 실패율 8%, 첫 실패 2454 cycles. 반올림된 비율이므로 본 보고서는 정밀 실패 수를 역산하여 원자료처럼 쓰지 않는다. 이 두 그룹은 무작위 손상 주입 대조가 아니며 제조 편차와 시험 보드 결함이 교란될 수 있다. 이 사례의 결함은 IC 내부가 아니라 시험 PCB 제작에 있었다. 그러나 동일한 전기적 종점이 서로 다른 위치/기구에서 발생할 수 있고 공정 결함을 이력에 남겨야 한다는 직접적 실무 증거이다. 상세 초기 개체별 전기 PASS 기록과 정확한 결함 깊이/수명 대응값 not found. 출처 위 Table 32, §5.4.2.7.2.

[제안] 원인 식별 시 기록할 필드: failed_electrical_path, package_internal, external_joint, PCB_trace, fixture_or_connector, ambiguous. 모델 미승인 기구의 데이터를 정상 피로 계수에 적합하지 않고 원인 불명은 unknown으로 남긴다. 시험 결과를 제거할 때 원시 기록은 삭제하지 말고 exclusion_reason과 규칙 버전을 남긴다. NASA 최종판은 일부 1-cycle failure를 분석 그래프에서 제외했다고 기술한다. TAKT에서는 특히 초기손상 모델을 검증하는 데 이런 조기 고장이 중요할 수 있으므로 원본을 별도 보존한다. 출처: 위 §5.4.2 및 Table 32.

### 6.4. NASA–DoD 저스트레스 시험은 왜 아직 정식 holdout이 아닌가

같은 프로젝트의 낮은 조건은 −20~80°C, 5–10°C/min ramp, 30min hot/10min cold dwell. 최종보고서 §5.5는 해당 시험이 진행 중이라 완결 결과를 추후 발행한다고 명시한다. Jim Blanche/Jacobs ESTS Group, NASA MSFC, NEPP Electronic Technology Workshop 2011-06-28~30 발표는 2011-05-17 기준 약 11,000 cycles와 Pb-free BGA/CSP 고장 없음이라고 보고한다. 이것은 미고장 검열 증거이며 수명 무한의 증거가 아니다. Thomas A. Woodrow, Boeing Research & Technology(2011), SMTA International 13(1) 427–449, DOI 10.37665/smYHGAO36541의 공개 초록에는 11,676 cycles 진행 상태가 나온다. 최종 완결 원표, 개별 시료 분모 및 high/low 재료 조합의 완전 대응은 not found.

출처:
- 최종보고서 §5.5/Table 43: https://www.dau.edu/sites/default/files/Migrated/CopDocuments/NASA%20DoD%20Lead%20Free%20Electronics%20Project%20Joint%20Test%20Report%20Final%20Dec%202011.pdf
- Blanche 발표: https://nepp.nasa.gov/docs/etw/2011/Wednesday/1430%20-%20NEPP%20Program%20at%20MSFC%20-%20Advanced%20Packages%20and%20CAVE%20Consortia.pdf
- Woodrow 2011 DOI: https://doi.org/10.37665/smYHGAO36541 ; 공개 서지/초록: https://www.researchgate.net/publication/398212378_NASADoD_Lead-Free_Electronics_Project_-20AC_To_80AC_Thermal_Cycle_Test

따라서 이 자료를 H→L 실제 holdout의 후보로 등록하되, 고스트레스의 여러 패키지를 합친 83% 실패율과 저스트레스 Pb-free BGA의 0 failures를 직접 나누어 AF를 역산하지 않는다. 선행 JCAA/JG-PP 프로젝트의 Woodrow 2006 IPC 자료(−20~80°C, 서로 다른 합금 구성, 5700 cycles 진행 시점)도 동일 실험이 아니다. https://www.electronics.org/system/files/technical_resource/E16%26S20-01.pdf . 정식 저스트레스 holdout은 §5 iNEMI 사례를 우선 사용하며 NASA–DoD는 추가 원자료 확보 과제로 둔다.

## 7. 추가 벤더/산업 데이터 라이브러리 및 공개 여부

| 자료 | 관측값·공개 형식 | 활용/제한 | URL |
|---|---|---|---|
| Coyle 등 2018 iNEMI/SMTA | Table 1–5, 두 stress profile, Weibull, 독립 CTE, FA images | H→L 대조 우선; 개체/보드별 원시 CSV not found | https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf |
| NASA–DoD 2011 final | 고장률, 일부 board/component별 failure cycles, 재작업, failure analysis | 결함/재료/기구 분리, 저스트레스 완결 자료 not found | https://www.dau.edu/sites/default/files/Migrated/CopDocuments/NASA%20DoD%20Lead%20Free%20Electronics%20Project%20Joint%20Test%20Report%20Final%20Dec%202011.pdf |
| TI PCN#20221013001.2 | 시험별 actual N, 실패수, stress, 단면 및 SAM | qualification 종료 검열과 family 변경 계약; raw data not found | https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/PCN_5F00_20221013001.2_5F00_Change_5F00_Notification_5F00_NCC.pdf |
| Texas Instruments, MicroStar Junior BGA Design Summary SCET004, 56GQL(발행연도 not found) | 32개 표본으로 표시한 BLR, −40/125°C, no underfill, 두께/표면 조합별 cycle count table, 1.6mm board first failure 951 cycles | 시간별 누적 계수 후보. 0.8mm/no Au 행이 1750 cycle의 1에서 2000 cycle의 0으로 보이는 표기 불일치가 있어 원본 확인/교정 전 정식 생존자료로 등록하지 않음 | https://www.ti.com/lit/po/scet004/scet004.pdf?ts=1794124654537 |
| Analog Devices AN-772, A Design and Manufacturing Guide for the Lead Frame Chip Scale Package (발행년 명시 not found) | 7×7mm LFCSP의 Sn63/Pb37 및 Sn95.5/Ag4.0/Cu0.5 사례, ramp/dwell 각 15min, open 300Ω 초과, Table XI η=1697 cycles, β=9.6031, B0.1=827, B50=1634 | 벤더의 Weibull 및 mission projection 예시; Table X의 수만 cycle은 projected use condition, 독립 관측 holdout 아님. 표의 정확 시험 스트레스와 개별 raw time not found | https://www.analog.com/en/resources/app-notes/2020/05/24/02/09/an-772.html |
| Henshall, Fehrenbach, Shea, Chu, Wable, Pandher, Hubbard, Ramakrishna, Syed(HP/Jabil/Cisco/Amkor 등), IPC 기술자료 “Low-Silver BGA Assembly Phase II – Reliability Assessment Seventh Report” (연도 not found) | 0/100, −40/125°C, nominal 종료 10068/3556 cycles, 20 packages/cell, 20% 저항 상승·10번째 사건 기준, full 및 13 failures 절단 적합 | censoring과 outlier 규칙 검증 후보; 연구 당시 FA 진행 중이라 동일 피로기구 가정 미확정, 즉시 채택 금지 | https://www.ipc.org/system/files/technical_resource/E6%26S32_03.pdf |
| NASA seed Ramesham 2012 | 공개 서지 및 별도 저자 공개 원고 | 일반 보고서에 이미 수록; 원시 시간표 not found | https://ntrs.nasa.gov/citations/20130010581 |
| NASA PCoE IGBT accelerated aging | 공개 ZIP 데이터 카탈로그 | 기존 일반 조사에 이미 수록. power/thermal overstress 대리자료, 일반 IC 수동 TC와 구분. 이번 조사에서 ZIP 내용 재분석 안 함 | https://data.nasa.gov/dataset/insulated-gate-bipolar-transistor-igbt-accelerated-aging ; https://data.nasa.gov/docs/legacy/IGBTAgingData_04022009.zip |

공개 PDF의 표/그림은 접근 가능한 evidence이지 반드시 machine-readable 원시 dataset이 아니다. 제조사가 제공하는 qualification database는 중요한 실무 자료이지만 직렬번호별 출하 시점 손상과 고장시간을 포함하지 않는 경우를 위 사례에서 확인했다. 이번 시각에서 신규로 확보한 **정확한 개체별 초기 기능 PASS + 독립 초기 손상 + 두 스트레스의 시간별 고장/검열 + 파손기구 + board/lot ID**를 모두 만족하는 공개 dataset은 not found. 원자료 요청 시 이 항목을 명시한다. 출처 및 사례 범위는 위 표 각각의 URL.

## 8. 현장 데이터의 검열·종점·검증 계약

### 8.1. 실제 현장 자료를 통계 입력으로 변환

[제안] qualification sample의 마지막 정상 검사 cycle C, 이후 데이터 없음: 우측검열 contribution S(C). 연속 모니터 정확 실패 n: f(n)=−dS/dn(이산 cycle 기준 S(n−1)−S(n)). 마지막 정상 L, 첫 비정상 R: 구간검열 S(L)−S(R). 단면을 위해 중도 제거한 경우 전기적 정상 기록이 실제로 있으면 그 종점에 대해 우측검열 가능하지만, 이미 알려진 이상에 따라 제거한 표본은 정보성 검열 여부를 확인한다. 단면 자체의 손상 판정은 별도 구조 종점/current status 데이터이며 1−S_struct(C) 또는 S_struct(C). 우도 정의 출처: https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm .

현장 event detector에서 얻은 전기 failure criterion은 기록할 가치가 있다. 예를 들어 위 Henshall IPC 자료는 20% resistance increase 기준에 열 번째 발생을 사용했고, ADI AN-772에서는 300Ω 초과를 open으로 분류했다. 이러한 서로 다른 기준을 동일한 lifetime endpoint처럼 합치지 않는다. 보드 접합부 이벤트 감시와 최종 기능시험의 합격기준 역시 다르다. 출처: https://www.ipc.org/system/files/technical_resource/E6%26S32_03.pdf ; https://www.analog.com/en/resources/app-notes/2020/05/24/02/09/an-772.html .

### 8.2. 고장기구 확인 및 구간 대조의 실제 승인 순서

ZVEI의 산업 원칙은 응용 환경에 맞춰 고장까지 시험하면서 관련 기구를 확인하고 robustness margin을 평가하는 방식이다. SAE J1879의 공개 범위 역시 잘못된 기구를 도입하지 않는 test-to-failure를 강조한다. https://www.zvei.org/en/subjects/robustness-validation-general?cHash=0507a4a7a5c770c034cf6918bf404b18&l=1 ; https://webstore.ansi.org/standards/sae/sae18792007j1879 .

본 프로젝트용 판정 계약(표준의 직접 요구사항이 아니라 제안):

| 게이트 | 현장 계약 | 실패 판정 |
|---|---|---|
| P1 범위 일치 | IC 내부와 보드 외부, 구조/재료, 공정 family/변경, 온도와 온습도·전력 상태 일치 | 다르면 proxy만 허용; 절대수명 out_of_domain |
| P2 계수 독립성 | 고스트레스 H에서 초기 PASS의 분포 fit; m 등 가속지수는 별도의 독립 재료/다중 셀 근거로 사전 고정 | 단일 H에서 η, m, dwell 지수, B 모두 식별할 수 없음 |
| P3 시험 계측 | 실제 DUT Tmin/Tmax/dwell/ramp, 모니터 분해능, event rule, board_id, lot_id 및 표본 개수 | 불일치/누락 시 holdout 비교 보류 |
| P4 물리 기구 일치 | H와 L의 단면·SEM·파단 위치·전기 경로를 맹검으로 비교; 예기치 않은 crack location, delamination, Tg 이상 등 확인 | 새로운 기구가 지배하면 해당 AF 기각; 복합기구 분리 |
| P5 생존 예측 | 보정 후 frozen η/β/AF, 저스트레스 L의 검열보정 생존곡선과 사전에 정의한 cycle grid에서 비교 | 예측 구간과 사전 정의한 관측 구간/허용차가 합치지 않으면 채택 거절; 불충분한 표본은 inconclusive |
| P6 제품별 연결 | 정상과 통제된 assembly damage의 초기 PASS 표본, 여러 lot, 동일 임무/검사 | p_latent|pass 및 손상-수명 링크 미식별이면 절대 위험 발급 보류 |
| P7 변경관리 | 재료, assembly site, 레시피, PCB 또는 failure criterion 변경 시 기존 evidence scope 비교 | 재검증 필요/신뢰성 보류; 과거 출하 기록은 보존 |

근거: IEC mission profile https://webstore.iec.ch/en/publication/67111 ; JEDEC 시험 조건 https://file.globalso.com/file_manage/3034/20250321/jedec-jesd22-a104f-01-2023-temperature-cycling-1.pdf ; ZVEI 고장기구 https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2006/Dezember/Robustness_Validation/Device-Level/2015-05_Robustness-Validation-Semiconductor_3rd-Edition.pdf ; 산업 실제 대조 https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf ; 제작 결함 사례 https://www.dau.edu/sites/default/files/Migrated/CopDocuments/NASA%20DoD%20Lead%20Free%20Electronics%20Project%20Joint%20Test%20Report%20Final%20Dec%202011.pdf .

실제 확률 예측 검증에서는 사전 지정 임무 기한 H* 및 B10/B50/η 등 관심 종점을 명시한다. Weibull B_p=η[-ln(1−p)]^(1/β), p는 고장확률, B_p 단위는 cycle. 점별 신뢰구간과 동시 신뢰밴드 구별, H와 L의 계수 추정 오차 모두 포함하고 board/lot cluster 단위 resampling 또는 모델 기반 predictive interval을 고려한다. 고장이 너무 적으면 B10 또는 η의 정확한 범위는 not found/추정 불가로 둔다. 각 스트레스에서 동일한 기구의 cause-specific CIF까지 검증한다. 식과 검열 근거 https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm ; https://www.itl.nist.gov/div898/handbook/apr/section4/apr412.htm . 특정 허용 오차나 신뢰수준을 사용자가 정한 것은 아니므로 현재는 사전 계약의 예시이다. 실제 TAKT product holdout을 수행한 것은 아니다.

## 9. 엔진·AMS 구현 계약과 현장 효과

### 9.1. 데이터 설계(제안)

기존 조사에서 물리 참 상태와 관측을 분리하는 구조를 제안했다. 이 실무 보고서의 추가 핵심은 evidence scope와 실제 시험 기록, qualification/family 이력이다.

~~~yaml
package:
  package_id: stable_id
  lot_id: stable_id
  construction_id: versioned
  assembly_site_recipe_bom: versioned
  process_events: []
  physical_damage:                 # 숨은 참 상태, 또는 미측정
    die_crack: unknown
    die_attach: unknown
    wire_bond: unknown
    mold_interface: unknown
  external_mount:
    board_id: null
    board_joint_state: not_yet_mounted
  final_test:
    initial_verdict: untested
    final_verdict: untested
    test_recipe_id: null
    measured_values: []
    exposure_events: []
  qualification_evidence:
    family_id: null
    pcn_id: null
    standard_revision: null
    scope_match: unknown
    records: []
  reliability:
    target_endpoint: null
    mission_profile_id: null
    conditional_survival: unknown
    confidence_interval: null
    calibration_id: null
    holdout_id: null
    failure_mechanism_scope: []
    status: uncalibrated
    as_of: null
  shipment:
    eligible: false
    timestamp: null

reliability_trial:
  trial_id: stable_id
  specimen_id: stable_id
  parent_lot: stable_id
  board_id: null
  construction_id: versioned
  entry_pass_definition: null
  profile_measured_ref: null
  observation_protocol: null
  endpoint: null
  last_good_cycle: null
  first_failed_cycle: null
  event_type: unknown
  censor_reason: null
  fa_mechanism: unknown
  raw_ref: null
  inclusion_rule_version: null
~~~

상태에 qualification_passed와 electrical_passed를 둘 수 있지만 reliability_validated를 별도 조건으로 둔다. 시험 출처의 최소 단위가 wire라면 device로 변환하지 않는다. 수명 계산기는 근거의 scope_key와 일치할 때만 숫자를 반환한다. 단위/고장 시점 및 실제 근거: https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/PCN_5F00_20221013001.2_5F00_Change_5F00_Notification_5F00_NCC.pdf ; https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf .

### 9.2. 회귀시험 및 승인 단계

[제안]
1. 동일한 전기 PASS인 두 물질 개체의 잠재 손상을 다르게 설정해 후속 생존 차이를 유지하는 단위시험. 관측 결과를 바꿔도 물리 손상은 초기화되지 않아야 한다.
2. 시험 종료 231/0 표본을 모두 우측검열로 넣고 무고장 상한을 표시하는 단위시험. η 및 β를 근거 없이 발급하지 않는다.
3. JEDEC 조건 코드와 measured profile을 별도 필드로 보존. 같은 ΔT여도 ramp/dwell/실제 표본 온도 또는 기구가 다르면 다른 calibration scope.
4. iNEMI Table 5의 6가지 H/L 셀 재현, m=2 및 m=4 사전 후보의 수치 예측/오차 및 STD1 2.4mm 반증 확인. 공개 표본 수/검열 여부의 한계를 상태에 명시한다.
5. NASA–DoD Table 32의 PCB trace 제작결함을 정상 solder fatigue와 다른 원인으로 기록. DNF 및 one-cycle failure의 원자료를 보존하고, 보고서가 제외한 경우 모델 포함 여부와 별도 저장.
6. 제품별 새 실험: 정상/통제 손상군에서 실제 생산검사 통과, 독립 로트의 H calibration 및 L holdout, 해당 기구 FA. 본드/다이 부착/몰딩별로 실제 치수·재료·계측 방법을 계약.
7. AMS 레버 추천은 시점 t_s에서 관측 가능한 계측값과 승인된 모형으로 산정. 임무 손실 E[cost]를 생산 수율과 분리해 보고하고 미래 실제 실패를 사전에 참조하지 않는다. 제품의 현장 비용·DPPM 목표값은 not found.

회귀시험의 출처: https://www.ipc.org/TOC/IPC-9701B_TOC.pdf ; https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf ; https://www.dau.edu/sites/default/files/Migrated/CopDocuments/NASA%20DoD%20Lead%20Free%20Electronics%20Project%20Joint%20Test%20Report%20Final%20Dec%202011.pdf ; https://webstore.iec.ch/en/publication/67111 .

승인 순서: 즉시 채택(PASS/손상/qualification 분리, 검열·재료/로트/기구 원장) → 공개 대리 데이터의 모델 수학 회귀(검증 범위 표시) → 제품 독립 물성·손상 계측 → 제품별 스트레스 holdout 및 현장 추적. 제품별 보정 전에는 ‘잠재위험 있음/미검증’ 등 상태만 제공하고 정확한 수명 수치나 DPPM의 자동 계산은 비활성화한다.

### 9.3. 실무와 학술 접근의 차이

| 현장 실제 | 일반 수명 연구의 요구 | 이번 프로젝트에서 해결할 점 |
|---|---|---|
| 일정 스트레스 종료에 합격을 요구하고 0고장 결과를 보고하는 qualification/PCN | 고장분포의 모수 추정에는 실패 및 검열자료 필요 | qualification 기록을 분포 추정과 구분 |
| family 및 부품별 변경관리/재검증 | 형상·재료·failure mechanism을 고정한 통제 실험 | 보정 ID에 제품 construction과 변경 이력을 묶음 |
| 기구 기반 mission-profile test 계획 | 가속지수의 독립 식별·holdout에서 검증 | 지수의 지위를 test-plan assumption/measurement로 구별 |
| 시험 보드의 실제 전기 failure 및 사후 단면 분석 | 정확한 개체별 시간·원인·검열·군집 | raw log·board_id·FA 시점의 연결을 요구 |
| 공급사 문서는 표본수·PASS·요약 Weibull 위주 | 시계열·공정 손상·실패 데이터의 개방성 | not found를 정직하게 유지, 숫자를 추측하지 않음 |

이 표는 본 보고서의 실무-방법 비교이며 현장 전체에 대한 전수 조사 결과가 아니다. 실무 근거: TI PCN https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/PCN_5F00_20221013001.2_5F00_Change_5F00_Notification_5F00_NCC.pdf ; ZVEI https://www.zvei.org/en/subjects/robustness-validation-general?cHash=0507a4a7a5c770c034cf6918bf404b18&l=1 ; IPC https://www.ipc.org/TOC/IPC-9701B_TOC.pdf ; iNEMI https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf .

## 10. 조사 한계와 임의로 정한 사항

- 기존 일반 조사본을 읽고 내용 중복을 줄이기 위해 신규 iNEMI QFN, NASA–DoD, TI PCN, IEC, ZVEI, JEDEC, IPC-9701B, ADI 및 Micron을 중심으로 선정했다. 자료 선정은 이 보고서의 판단이며 완전한 표준 전수조사가 아니다.
- JEDEC 원 발행처 접근 차단, AEC 공식 문서 목록 timeout, NASA seed와 ScienceDirect 직접 열기 403. JEDEC 표준 사본과 출판사/기관 검색 결과에서 확인 가능한 부분만 사용했다. IEC의 유료 상세 조항과 AEC 최신 J1 공식 원문 not found.
- PDF는 iNEMI Table 5 및 Fig. 9–11 이미지를 확인했다. NASA–DoD 최종판 및 ZVEI, NEPP 일부 이미지 요청은 cache miss, 다른 PDF는 스크린샷을 얻지 못했다. 텍스트에서 확인한 표/조건으로 범위를 제한했다. iNEMI Fig. 12–13의 정확한 수치 신뢰한계, NASA 저스트레스의 완결 원자료, TI/ADI 개체별 원시 파일 not found.
- 공개 데이터의 H/L 조건이 이미 알려져 있으므로 수치 대조는 사후적 검증이다. H의 발표된 Weibull fit을 사용했지 원자료로 신규 추정하지 않았다. m=2와 4를 외부 표준 예시에서 고정하고 2000-cycle을 진단 시점으로 선택했다. 이는 실제 사전 등록된 검증 조건이 아니다. Figure 7 기반의 최소 실패수 및 이항 상한은 독립성 가정과 그림 판독을 포함하므로 정식 통계 기각을 주장하지 않는다.
- 다이싱·다이 부착·본딩·몰딩의 실제 물리적 손상-검사 민감도-출하 후 수명 연결과 그 재료/공정 조건별 계수, field DPPM은 not found. 공개 보드 수준 데이터를 내부 IC 모델에 승격하지 않았다.
- 수명 위험 자료의 적용 계약, 데이터 스키마, 모델 승인 단계, 점검 gate는 본 연구의 제안이며 사용자가 이미 승인한 사양이나 실제 공장 검증 결과가 아니다.

## 11. 최종 대응표 — 이 실무 시각으로 무엇이 달라지는가

| ID | 우리 사례에 적용할 변경/판정 | 출처 URL |
|---|---|---|
| X044-P01 | 전기검사, 적격성, 물리 검사, 수명 특성화의 상태/분모 분리. PASS가 손상을 지우지 않음 | https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/PCN_5F00_20221013001.2_5F00_Change_5F00_Notification_5F00_NCC.pdf ; https://www.ipc.org/TOC/IPC-9701B_TOC.pdf |
| X044-P02 | 시험 로트/실제 표본수·미고장 종료·재검 및 변경관리 원장, 0고장을 영구 생존으로 해석 금지 | https://webstore.iec.ch/en/publication/66370 ; https://e2e.ti.com/cfs-file/__key/communityserver-discussions-components-files/196/PCN_5F00_20221013001.2_5F00_Change_5F00_Notification_5F00_NCC.pdf ; https://www.itl.nist.gov/div898/handbook/apr/section1/apr131.htm |
| X044-P03 | 표본 온도 기반 Tmin/Tmax, dwell, ramp, cycle, 관측 종점 기록, 열충격 분리 | https://file.globalso.com/file_manage/3034/20250321/jedec-jesd22-a104f-01-2023-temperature-cycling-1.pdf |
| X044-P04 | mission profile 및 기구별 m/AF; 지수의 측정/가정 구분. m=4 범용 적용 금지 | https://webstore.iec.ch/en/publication/67111 ; https://www.zvei.org/fileadmin/user_upload/Presse_und_Medien/Publikationen/2006/Dezember/Robustness_Validation/Device-Level/2015-05_Robustness-Validation-Semiconductor_3rd-Edition.pdf ; https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf |
| X044-P05 | iNEMI H/L QFN 회귀, CTE/기판/형상 및 failure mechanism 보존; 고정 m=4의 STD1 2.4mm 외삽 채택 거절 | https://thor.inemi.org/webdownload/2018/SMTAI_2018/Coyle-QFN.pdf |
| X044-P06 | 제조 결함·재작업·PCB trace와 정상 솔더 피로 분리; 조기 실패 및 DNF 원장 보존 | https://www.dau.edu/sites/default/files/Migrated/CopDocuments/NASA%20DoD%20Lead%20Free%20Electronics%20Project%20Joint%20Test%20Report%20Final%20Dec%202011.pdf |
| X044-P07 | 낮은 스트레스의 완결 생존자료 확보 및 기구/구간 gate. NASA–DoD 저스트레스 발표는 우측검열 후보로만 등록 | https://nepp.nasa.gov/docs/etw/2011/Wednesday/1430%20-%20NEPP%20Program%20at%20MSFC%20-%20Advanced%20Packages%20and%20CAVE%20Consortia.pdf ; https://webstore.ansi.org/standards/sae/sae18792007j1879 |
| X044-P08 | 공개 대리 사례와 실제 내부 assembly damage의 절대수명 검증 분리; 제품 계수·field DPPM은 not found로 보류 | https://www.nxp.com/products/nxp-product-information/quality/product-qualification:QUALITY__QUALIF ; https://www.ipc.org/TOC/IPC-9701B_TOC.pdf ; https://ntrs.nasa.gov/citations/20130010581 |
