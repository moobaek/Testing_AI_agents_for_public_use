---
id: S115-webgpt-practice
question_id: S115
domain: semiconductor-processes
source: webgpt-practice
title: 와이어 본딩의 접합 강도와 공정창
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WIRE_BOND 행의 공정 모델·실측 연결 한계
---
# S115 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S115 보완 연구 보고서 — 와이어 본딩 공정창의 실무 계측, 규격 시험, 양산 판정 및 검증 계약

- 조사 기준일: 2026-11-29.
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S115/webgpt.md (master에서 읽음, blob b88c3df50fb91c89927d256d989fe6a27fef540d). 기존 보고서는 Mayer–Schwizer 접합분율, Shah의 마찰 일률 측정, 산화막 모델, Zhou의 강도표, IEC/JEDEC와 NASA 자료를 이미 다루므로 여기서 재조사하지 않는다. 필요한 연결만 한다.
- 범위: TAKT의 die attach 이후, molding 이전 와이어 본딩. 우선 미세 열초음파 Cu/Al ball-stitch. Al wedge 및 굵은 Cu power device는 별도 프로파일로만 비교한다. Aging과 decapsulation은 별도 시험 상태이며 본딩 직후 강도와 혼합하지 않는다.
- 방법: Deep Research 미사용. 제조사 발표·응용 노트, 장비 벤더, 발행기관의 규격 페이지, 반도체 업체 또는 장비 업체가 참여한 원 실험, 산업 특허의 공개 계측자료를 우선했다. PDF는 본문과 가능한 페이지 이미지를 확인했다. 수치 표는 원자료의 집계값을 인용하며 개별 raw data인 것처럼 표시하지 않는다.
- 표기: [확립] 물리·통계 정의 또는 확인한 원자료/규격의 해당 판에 명시된 사실. [관행] 해당 공급자 또는 업계 지침의 실무. [조건부/논쟁] 특정 시험·제품에 국한되거나 인과 해석이 확정되지 않은 주장. [제안] 우리 엔진을 위해 새로 설계하는 규칙·모델·실험. not found는 이번 조사에서 확인할 수 없음을 뜻하며 부존재 주장이 아니다.

## 0. 결론 — 최대 강도 대신 적정 접합과 손상 회피

**추천: 기존 접합 성장 블록에 실제 장비 이력과 패드 재료 손실 상태를 연결하고, 표준 시험별 관측 모델 및 공정창 제약을 추가한다.** 생산 데이터만 있는 장비에서는 국소 DOE 응답면을 저비용 대리모델로 쓰되, 독립 계수로 검증한 물리 모델과 동일하게 취급하지 않는다.

가장 유용한 새로운 증거는 K&S 장비 업체의 공동 실험이다. 동일한 볼 지름 목표를 유지하는 Cu/Al 13개 DOE 조건에서 최대 전단 응력의 조건이 반드시 좋은 접합 조건은 아니었다. 2018년 Texas Instruments의 양산 기술 발표도 같은 문제를 설명한다. STMicroelectronics 자동차 제품 그룹이 참여한 시험에서는 pull의 파단 위치가 shear 수치만으로 발견하기 어려운 취약성을 드러냈다. 출처: Qin, Shah, Huynh, Meyer, Mayer, Zhou (2011), Microelectronics Reliability 51, 60–66, https://doi.org/10.1016/j.microrel.2010.04.001 ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2011_qin.pdf ; Mukul Saran (2018), NASA NEPP Electronics Technology Workshop, https://nepp.nasa.gov/docs/etw/2018/18JUNE18/1315%20Saran%20-%20Cu-Wirebond%20NASA_NEPP_Jun2018_Saran.pdf ; Mazzei, Madia, Beretta, Mancaleoni, Aparo (2014), Microelectronics Reliability 54, 2501–2512, https://doi.org/10.1016/j.microrel.2014.04.004 .

| 실무에서 필요한 결정 | 판정 |
|---|---|
| 장비 레시피의 BF, USG, time만 있으면 강도를 물리적으로 예측할 수 있는가 | 아니오. 장비별 접촉/충격 이력, 실제 US 전달량, 패드·공구 조건이 필요하다. https://doi.org/10.1016/j.microrel.2010.04.001 |
| 접합과 손상을 각각 관측할 수 있는가 | 가능. 전단력, pull 및 파단 위치, pad splash, 단면 잔여 금속, 본딩 중 센서 계측을 조합한다. https://doi.org/10.1016/j.microrel.2010.04.001 ; https://doi.org/10.1016/j.microrel.2014.04.004 |
| 생산 현장에서는 전체 접합의 파괴강도를 직접 잴 수 있는가 | 파괴시험 표본과 본딩 중 비파괴 신호를 구분해야 한다. Hesse PiQC는 접합별 신호 기반 품질지수를 제공한다. https://www.hesse-mechatronics.com/en/piqc/ |
| 보편적인 재료별 형성/손상 계수가 독립 측정돼 있는가 | not found. 마모식의 참고 계수와 인장시험 물성은 있으나 동일 접합 조건의 독립적 손상 보정에 충분하지 않다. |
| 실무에서 검증할 공정창 | 제품·장비별 중앙 및 모서리의 접합 강도, 불량 모드와 계측 시스템을 함께 평가. AEC Q006 Rev B Appendix 1 참조. https://www.aecouncil.com/Documents/AEC_Q006_Rev_B.pdf (공식 PDF 접근 실패, 공개 사본에서 확인; §2 참조). |

## 1. (a) 현장 공정 경계와 실제 입력의 계측

### 1.1 접촉 전/후의 레시피를 분리

[제안] 공정 단계는 FAB 준비 → 접근 및 pre-bleed → touchdown/impact → 본딩 유지 → US off/하중 해제 → 루프 및 두 번째 접합 → 본딩 직후 검사다. 물리 시간은 초 단위로 기록하고 공장 이벤트 시계와 별도로 접점 내부 적분을 수행한다. 동일한 유지시간이라도 pre-bleed가 다르면 같은 입력으로 간주하지 않는다. 근거: Qin 등(2011) Fig. 3, 6, Tables 1, 4; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2011_qin.pdf .

| 필드 | 단위 | 현장 계측 및 저장 방법(제안) | 근거 |
|---|---|---|---|
| bond force 명령과 실측 수직력 | N, 원본 gf/장비 단위 | 교정된 load cell, force zero, 정적 교정과 동적 추종 오차 구분, peak/plateau 기록 | https://www.hesse-mechatronics.com/en/bondjet-bj931/ ; https://doi.org/10.1016/j.microrel.2010.04.001 |
| impact/접촉 | N, m/s, s, 원본 contact threshold | touchdown 이벤트, 전환 시각 및 충격 peak를 BF와 독립 기록. 장비 threshold는 N과 동일하지 않음 | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2011_qin.pdf |
| ultrasonic | mA, V, Hz, Ω, W, m | 발생기 전류·전압, 주파수/위상, 전력, 변위 신호; 각 지령/측정 위치/진폭 정의와 장비 calibration 보존 | https://www.hesse-mechatronics.com/wp-content/uploads/2024/01/Doc-VE-White_Paper_Sensorverstaerkung-20240111-final.pdf |
| dwell 및 단계별 US | s | pre-bleed on/off, main US on/off, force ramp, 실제 타임스탬프; nominal dwell과 실측 dwell 분리 | https://doi.org/10.1016/j.microrel.2010.04.001 |
| 변형 | m | Z 변위, FAB 직경, bonded ball diameter/height, capillary imprint, 금속 돌출량 | https://www.hesse-mechatronics.com/en/piqc/ ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2011_qin.pdf |
| 재료 및 기판 | 재료 ID, m, K | 와이어 spool/합금/코팅/지름/열이력, 패드 합금·두께·하부 dielectric·활성회로 여부, workholder 강성, 실측 접점 온도 | https://doi.org/10.1016/j.microrel.2014.04.004 ; https://www.nxp.com/docs/en/white-paper/MCCUWIREWP.pdf |
| 장비·소모품·환경 | ID, 횟수, K | 장비/본딩 헤드/툴/버전, 공구 사용량, 청정도, FAB 분위기, 배치 | https://nepp.nasa.gov/docs/etw/2018/18JUNE18/1315%20Saran%20-%20Cu-Wirebond%20NASA_NEPP_Jun2018_Saran.pdf ; https://www.aecouncil.com/Documents/AEC_Q006_Rev_B.pdf |
| 시험 메타데이터 | N, m, m/s, 각도 | hook 위치·방향, shear height·방향·속도, sensor serial/calibration, 시험 전후 사진, failure code 및 검사자 | https://www.xyztec.com/knowledgecenter/pull-tests/wire-pull/ ; https://www.xyztec.com/blog/how-do-you-achieve-repeatable-results-in-wire-bond-testing/ |

[확립: 특정 장비] Qin 등의 시험에서 160 °C heater setpoint와 138 °C 패드 온도가 달랐다. 동일 BF와 USG 설정을 사용해도 Au와 Cu의 충격 peak 및 볼 형상이 달랐다. 따라서 장비 지령을 재료 표면의 실제 물리 입력으로 바로 넣지 않는 이유가 명확하다. 출처: https://doi.org/10.1016/j.microrel.2010.04.001 , §2, Fig. 3.

### 1.2 장비에서 실제로 얻는 것: 인라인 품질지수

[관행, 벤더 명시] Hesse GmbH PiQC는 transducer 내부 센서의 신호에서 접합별 품질지수를 계산하고 제품별 reference를 학습할 수 있다. 기계 진동, 계면 마찰 관련 신호, 전류, 공진 주파수 변화, 와이어 변형을 모니터링한다. BJ855/BJ885의 공개 사양에는 fine wire wedge용 Al/Au/Ag/Pt 12.5–75 µm 및 Cu 12.5–50 µm, ball-wedge용 Au 15–50 µm, 디지털 PLL 주파수 내부 분해능 1 Hz 미만, 특정 wedge 조건에서 최대 7 wires/s가 제시된다. 이것은 장비의 적용 가능 범위/처리 속도이지 실제 접합 강도에 대해 인증된 운전 범위가 아니다. https://www.hesse-mechatronics.com/en/piqc/ ; https://www.hesse-mechatronics.com/en/fine-wire-bonder-for-semiconductor-manufacturing-bondjet-bj855-885/ .

Matthias Hunstig (2024-01-11), Hesse white paper, *Adaptive Sensor Signal Amplification for Ultrasonic Welding and Wire Bonding*, §1: 전류와 전압, 전력, 에너지 등 서로 종속된 신호를 독립 관측으로 중복 계산하면 안 된다. 기존 신호만으로 일부 불량을 구별할 수 없어 추가 센서의 역할이 있다. 장비 품질지수가 정량 파괴력 N으로 변환되는 보편 공식, 신뢰구간 및 모든 제품의 검출 민감도: not found. https://www.hesse-mechatronics.com/wp-content/uploads/2024/01/Doc-VE-White_Paper_Sensorverstaerkung-20240111-final.pdf .

[제안] 관측 채널을 (1) 물리 입력 추정, (2) 장비 상태 감시, (3) 제품 품질 예측으로 분류. 같은 전류로부터 만든 전력·에너지와 전류 자체를 독립적인 AMS 원인으로 계산하지 않는다. PiQC-like 품질지수는 제품별 reference 비교용이며 시험 강도 추정과 별도 출력한다.

## 2. (b) 시험 및 생산 관리 규격: 실제 합격과 물리 모델 정확도의 구별

### 2.1 어떤 규격이 무엇을 보증하는가

| 규격/판 | 확인한 범위 및 실제 적용 | 공개 근거/한계 |
|---|---|---|
| AEC-Q100 Rev J, 2023-08-11, Table 2 Group C | 자동차 IC의 조립 무결성 C1 WBS, C2 WBP. 최소 5 devices에서 30 bonds; WBS Cpk > 1.67; WBP Cpk > 1.67 또는 온도 사이클 후 0 fails 경로. C1은 Q100-001, C2는 MIL-STD-883 Method 2011 Condition C/D. 1 mil 이상 Au의 TC 후 3 gf 기준. | https://api.eestar.com/article/share/2024/08/4cda620240826141050529.pdf (AEC 원문 사본). Rev J1 공식 파일 https://www.aecouncil.com/files/Documents/AEC%20Q100-Rev%20J1.pdf 은 timeout. J1에서 같은 조항 유지되는지 not found. |
| AEC-Q006 Rev B, 2025-06-30, §§5–7, Appendix 1 | Cu wire 추가 qualification. 제품·패키지 변경 영향, 스트레스 이후 물리 분석, force/US 모서리에서 신뢰성 자료, unmolded 생산 감시 및 공구/재료 관리 등을 별도로 고려. | https://www.aecouncil.com/Documents/AEC_Q006_Rev_B.pdf (공식 URL 접근 실패); 공개 사본 https://www.scribd.com/document/968180179/Aec-q006-%E6%8E%A1%E7%94%A8%E9%8A%85-Cu-%E7%B7%9A%E4%BA%92%E9%80%A3%E7%9A%84%E5%85%83%E4%BB%B6%E7%9A%84%E8%B3%87%E6%A0%BC%E8%A6%81%E6%B1%82-Rev-b . 공식 배포본 동일성 독립 확인 not found. |
| MIL-STD-883L Change 1, 2025-06-27 | DLA에서 active. 기계 시험 Part 2 목록에 2011.10 파괴 pull, 2023.7 비파괴 pull, 2019.10 die shear(볼 shear와 다른 시험). | https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=36028 ; https://quicksearch.dla.mil/Transient/8FDA71AC82674CFD9A651EEBD85DD6D7.pdf (DLA 목록; 세부 2011.10 최신 전문 not found). |
| IEC 60749-22-1/-22-2:2025 | pull/shear 시험 및 failure code, 시험 위치, 시험 전 처리 등. 기존 조사에 있음. | https://webstore.iec.ch/en/publication/102234 ; https://webstore.iec.ch/en/publication/102623 |
| JEDEC JESD22-B116/B120 | 볼 shear 및 wire pull 시험; 해당 판과 고객 요구 확인 필요. 기존 조사에 있음. | https://store.accuristech.com/products/preview/1974683 ; https://standards.globalspec.com/std/14574249/jesd22-b120 |
| DVS 2811, Feb 2017 German/May 2017 English, Test Procedures for Wire Bonded Joints | 표준 발행기관 목차에 광학검사, 파괴/비파괴 pull·shear, 인라인 감시, 단면·cratering 등이 구분되어 있음. | https://www.dvs-regelwerk.de/download-pdf/546 (공개 목차; 수치 reference 전문 not found). |
| ASTM F219-96(2018), F205-94(2020), F459-13(2018) | 미세 와이어 시험, 질량 기반 지름, 와이어 접합 pull 측정의 역사적 참조. ASTM 목록상 세 규격 모두 2023년 철회. | https://store.astm.org/products-services/standards-and-publications/standards/electronics-standards.html ; https://store.astm.org/f0219-96r18.html . 현행 규격이라고 표기하면 안 됨. |
| ISO/SEMI/VDA/VDI/SAE | 이번 검색에서 동일한 와이어 재료별 force/US/dwell → pull/shear 강도 함수와 계수를 정하는 현행 공개 규격은 not found. | 해당 시험에는 위의 IEC, JEDEC, AEC, MIL, DVS가 직접적인 근거. 다른 분야 품질관리 문서의 존재와 본딩 물리 모델 표준의 존재를 혼동하지 않는다. |

[관행] AEC-Q006 Rev B Appendix 1의 관점은 Cu 배선에서 공정창 모서리 신뢰성, 패드 적층 취약성, 산화/코팅, capillary 유지관리, unmolded 감시와 스트레스 후 검사까지 함께 살피는 것이다. 이 자료는 공개 사본을 읽은 것이므로 실제 제품 적용 전에 공식 통제본을 확보할 필요가 있다. https://www.aecouncil.com/Documents/AEC_Q006_Rev_B.pdf ; https://www.scribd.com/document/968180179/Aec-q006-%E6%8E%A1%E7%94%A8%E9%8A%85-Cu-%E7%B7%9A%E4%BA%92%E9%80%A3%E7%9A%84%E5%85%83%E4%BB%B6%E7%9A%84%E8%B3%87%E6%A0%BC%E8%A6%81%E6%B1%82-Rev-b .

### 2.2 SPC와 qualification 수치의 올바른 분모

[확립: 정의] NIST Engineering Statistics Handbook §6.1.6:
$$
C_{pk}=\min\left(\frac{USL-\mu}{3\sigma},\frac{\mu-LSL}{3\sigma}\right),\quad
C_{pl}=\frac{\mu-LSL}{3\sigma}.
$$
$\mu,\sigma$는 안정 공정의 해당 관측량 평균·표준편차(힘이면 N), USL/LSL은 제품 명세 상·하한(N), 지수는 무차원. 표본에서는 $\bar x,s$ 사용. 단측 최소 강도만 규정하면 단측 지수 $C_{pl}$로 표시한다. 일반적인 정규분포 기반 지수 해석에는 분포와 표본 독립성 가정이 필요하다. 출처: https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm .

[제안] 1.67이라는 AEC 수치는 제품 qualification의 특정 판정 기준이지 시뮬레이터 RMSE의 상한이나 기계 물성치가 아니다. 예를 들어 모드 혼합 분포에서 평균 강도가 높아 Cpk가 커 보이더라도, pad lift 발생률을 별도 판단한다. 동일 device 내 여러 bond는 공통 변동이 있을 수 있으므로 검증은 lot/device를 묶어 평가한다.

$$
p_{\rm NSOP}=n_{\rm NSOP}/n_{\rm attempt},\qquad
p_{{\rm mode},r}=n_{{\rm mode},r}/n_{{\rm valid},r},\qquad
p_{\rm invalid}=n_{\rm invalid}/n_{\rm scheduled}
$$

NSOP(non-stick on pad)는 모든 본딩 시도 중 비율. $r$은 pull 또는 shear 시험. 각 파단 모드의 분모는 해당 시험의 유효 결과 수이며, 준비 실패·측정 오류·결측은 각각 별도 기록. 통과 시도만 강도 회귀 대상으로 쓰더라도 NSOP 발생 수를 버리지 않는다. 이 분모는 우리 연구용 제안이다. 근거: Qin 등 Table 5, https://doi.org/10.1016/j.microrel.2010.04.001 ; AEC-Q100 Rev J Appendix 3, https://api.eestar.com/article/share/2024/08/4cda620240826141050529.pdf .

## 3. (b–c) 공정창 내부의 축약 모델 — 장비 이력과 손상량 연결

### 3.1 권장 물리 블록: 기존 형성 상태 + 마모 체적 + 손상 관측

[제안] 일반 보고서의 접합분율 식을 그대로 후보로 사용하고 다음 실무 상태를 추가한다. 모든 접합에 적용되는 검증된 ODE라는 주장은 아니다.

$$
\dot\gamma=\beta P_u/S,\quad 0\le\gamma\le 1,
\quad P_u\ge0
$$

$\gamma$는 유효 접합 면적 분율, $S$는 명목 접촉면적(m²), $P_u$는 미접합 영역에서의 마찰 일률(W), $\beta$는 면적/에너지 계수(m²/J). 기존 연구의 출처는 Mayer–Schwizer (2003), EPTC, https://doi.org/10.1109/EPTC.2003.1271615 및 van Gogh 등(2020), IMAPS, https://imapsource.org/api/v1/articles/57001-an-oxide-wear-model-of-ultrasonic-bonding.pdf . 실무 데이터는 이 형성식의 $\beta$를 직접 독립 식별하지 못한다.

**새로 추가할 수 있는 관측 가능한 손상 대리량:** K&S의 Qin 등(2011), p.63 Eq. (3), sliding wear 모델에서 Al 패드 변위 체적 $W$:

$$
W=\frac{k F_N D}{3H},\qquad
\Delta W_j =\frac{k_j F_{N,j}\Delta D_j}{3H_j}.
$$

$W$는 마모/소성변위의 등가 체적(m³), $k$는 무차원 마모계수, $F_N$은 수직 하중(N), $D$는 계면 누적 미끄럼 거리(m), $H$는 연한 쪽 재료 경도(Pa). 원 논문에서 $L$을 g로 기재했으므로 SI 구현에서는 gf를 N으로 변환해야 차원이 맞는다. 원문의 계수를 수치 환산 없이 g·Pa 혼합식에 그대로 대입하지 않는다. 단일 정현파 상대 운동이 주기마다 완전히 미끄러질 때 $\Delta D_j\approx4f A_{\rm rel,j}\Delta t$ (m), $f$ Hz, $A_{\rm rel}$ zero-to-peak m, $\Delta t$ s. 부분 sticking이면 실제 slip을 추정하여 넣거나 불확실로 둔다.

$$
W_{j+1}=W_j+\Delta W_j,\quad
d_{\rm loss,eq}=W/S_{\rm ref},\quad
r_W=W/(S_{\rm ref}h_{\rm pad}).
$$

$S_{\rm ref}$는 정의된 패드 기준면적(m²), $h_{\rm pad}$ 초기 금속 두께(m), $d_{\rm loss,eq}$ 등가 평균 두께(m), $r_W$ 무차원. $r_W$는 국소 최소 잔여 두께나 크랙 확률이 아니다. 금속이 측방으로 이동하는 현상을 체적 손실의 대리량으로 표현했으므로 질량이 실제 소멸한 것처럼 재료 장부에서 제거하지 않는다. $r_W>1$일 경우 임의 clip으로 정상 상태로 만들지 않고 out-of-domain을 내보낸다.

독립 관측량은 원 논문 Fig. 7의 $S_{\rm Al}=SD-BDC$ (µm), $SD$ 최대 splash 직경, $BDC$ capillary imprint 위치 볼 직경. 단면에서 잔여 금속 최소 두께(m)도 측정한다. $S_{\rm Al}$은 체적 $W$가 아니다. 둘 사이의 형상 의존 함수, cratering 임계와 독립 측정된 손상 성장률: not found. 근거: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2011_qin.pdf , Eq.3, Figs.7–9 ; https://doi.org/10.1016/j.microrel.2014.04.004 .

### 3.2 경쟁 파단 하중과 장비 시험 모델

[제안] 시험별 최대 하중은 별도의 잠재 내력 중 작은 값으로 표현한다.

$$
\widehat F_r=\min_m F_{r,m},\qquad \widehat m_r=\arg\min_m F_{r,m}.
$$

$r$은 pull/shear 및 그 하위 시험 방식, $m$은 계면, wire neck/heel, pad metal, dielectric/substrate 등 물리 파단 후보. $F_{r,m}$은 해당 시험 기하에서의 하중(N). 예를 들어 전단에서 $F_{\rm sh,interface}=\tau_{\rm eff} S\gamma$ ($\tau_{\rm eff}$ Pa)이고 wire tension 후보는 $F_{\rm wire}=\sigma_{\rm UTS}A_w$ ($A_w=\pi d_w^2/4$, m², $\sigma_{\rm UTS}$ Pa)에서 실제 neck 단면/가공 상태 및 시험 기하 보정을 적용한다. 패드의 잔여 내력은 $F_{r,pad}=F_{r,pad,0}g_r(r_W,D_p)$, $g_r$는 무차원, $D_p$는 별도 pad 구조 손상 상태. $g_r$의 독립 측정값과 보편 함수: not found. pull에서는 hook의 힘이 각 접합부에 그대로 가해지지 않으므로 시험 geometry를 이용한다.

[조건부] STMicroelectronics 참여 연구의 특정 루프에서 hook을 볼 neck 근처($\varepsilon\ge0.95$)에 수직으로 둔 경우 ball에 전달되는 힘이 hook 하중의 0.96 이상으로 계산됐다. 다른 루프의 자동 보정값으로 채택하면 안 된다. 출처: Mazzei 등(2014), Fig.1, Eq.1–2, §2, https://re.public.polimi.it/bitstream/11311/868362/4/Analysis%20of%20Cu-wire%20pull%20and%20shear%20test%20failure_11311-868362_Beretta.pdf .

파단 위치가 와이어인 경우 실제 계면 파단 강도는 직접 측정된 값이 아니라 시험상 하한 정보로 취급해야 한다. 반대로 pad shear/crater는 접합 계면 강도 대신 패드 쪽 강도에 의해 제한될 수 있다. 출처: https://www.xyztec.com/knowledgecenter/shear-tests/wedge-shear/ ; https://www.xyztec.com/knowledgecenter/pull-tests/wire-pull/ ; https://doi.org/10.1016/j.microrel.2014.04.004 .

### 3.3 물리 계수와 생산 DOE의 역할 분리

| 수량 | 공개 수치/방법 | 근거 수준 및 제한 |
|---|---|---|
| fretting wear $k$ | Au–Al 0.33×10^-4, Cu–Al 1×10^-4 | Qin §3.2의 타 문헌 인용 예, 원 fretting 시험 조건 및 실제 bonding 계수 독립 확인 not found. 원저자도 불확실성을 지적. https://doi.org/10.1016/j.microrel.2010.04.001 |
| Vickers 경도 | FAB Au 60 HV, Cu 80 HV; bonded ball Au 70–80 HV, Cu 100–128 HV; Al pad 70–80 HV | Qin Table 3의 인용 문헌 수치. 직접 측정된 동일 DOE 시편 값 아님. 압입 하중·시간·막 두께 영향에 대한 원 데이터 not found. HV 수치와 Pa 단위 혼용 금지. https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2011_qin.pdf |
| 와이어 탄성/인장 | Freescale Table 1에서 4N Au 80–95 GPa, >240 MPa, 연신 2–6%; Cu 60–90 GPa, 160–220 MPa, 연신 7–15% | Stephen Lee, Trent Uehling, Leo Higgins III (2011-04-25), Freescale white paper, 공개자료 취합값이지 개별 spool 측정값 아님. 지름·변형이력 특정하지 않아 model default 금지. https://www.nxp.com/docs/en/white-paper/MCCUWIREWP.pdf |
| 와이어의 직접 인장시험 | 산업 특허 EP2927955A1에서 Instron-5300, 속도 1 inch/min, gauge 10 inch, ASTM F219-96 인용. 해당 합금의 인장강도 약 225 MPa, 비교 4N 약 245 MPa. | 특허 신청인의 시험 서술, 독립 재현 아님. https://patents.google.com/patent/EP2927955A1/en ; ASTM F219 철회 확인 https://store.astm.org/f0219-96r18.html . |
| $\beta,\tau_{\rm eff},g_r$ 및 패드 크랙 임계 | not found | 동일 공정·동일 패드에서 독립 식별한 수치 없음. |
| 본딩기 명령 USG → tip amplitude/상대 slip | not found (이 조사에서 산업 장비의 공개 전체 교정 표) | 사용자의 장비에서 LDV 또는 적절한 센서로 교정. 제품 사양의 Hz 분해능과 계면 변위 교정을 혼동하지 않음. https://www.hesse-mechatronics.com/en/piqc/ |

[제안] 공정창을 당장 재현하는 데 사용할 저비용 국소 대리 모델은 DOE 기반 2차 응답면이다. 입력 $z_i=(x_i-x_{i,0})/s_i$ (무차원), $s_i$는 DOE에서 미리 정의한 입력 스케일. 각각 pull, shear, Al splash의 평균을 다음 식으로 추정한다.

$$
\hat y_r=b_{r,0}+\sum_i b_{r,i}z_i+\sum_i b_{r,ii}z_i^2+\sum_{i<j}b_{r,ij}z_iz_j.
$$

$b$는 해당 출력 단위(N, MPa, µm), 물성치가 아닌 경험 회귀 계수. 파단 범주는 별도의 다항 확률 모델 $p_m=\exp(a_m+c_m^Tz)/\sum_l\exp(a_l+c_l^Tz)$ (무차원) 또는 경쟁 내력의 확률 분포로 적합. Qin의 13개 셀은 일정 볼 지름을 목표로 다른 입력이 함께 조정되므로 독립적인 전 요인 배치가 아니다. 이를 이용해 force/US 효과를 모두 독립 식별하거나 시간변화 모델로 외삽하지 않는다. 실제 파형을 바꿀 what-if에는 물리 모델을 사용하거나 미검증이라고 표시한다. 장비 변수 DOE와 복수 품질 관측량의 실무 근거: Daniel T. Rooney, DeePak Nager, David Geiger, Dongkai Shanguan (2005), Microelectronics Reliability 45, 379–390 (공개 초록/부분 본문), https://doi.org/10.1016/j.microrel.2004.06.008 ; https://doi.org/10.1016/j.microrel.2010.04.001 .

## 4. (c–d) 숫자로 보는 공정창과 공개 산업 데이터

### 4.1 K&S + Waterloo 원 실험: 가장 직접적인 새 검증 후보

I. Qin, A. Shah, C. Huynh, M. Meyer, M. Mayer, Y. Zhou (2011), Microelectronics Reliability 51, 60–66; K&S 및 Waterloo 공동 연구. DOI https://doi.org/10.1016/j.microrel.2010.04.001 ; 공개 원문 https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2011_qin.pdf .

측정 조건: K&S IConn, Heraeus 25.4 µm Au/Cu wire, capillary 414FE-2063-R35, 명목 heater 160 °C/실측 pad 약 138 °C. Cu FAB 형성 분위기 95% N2, 5% H2, 0.62 L/min. K&S 테스트 칩 Al pad 0.8–1 µm, passivation 없음, pad lift에 민감한 시험편. 이 시편의 절대 불량률을 양산품 불량률로 옮기지 않는다. 출처: 원문 §2, pp.61–62.

**동일 지령 비교**: Table 1의 contact threshold 10(machine unit), BF 14 gf, USG 84 mA, 10 ms. Table 2의 평균±표준편차:

| wire | 볼 지름 µm | 볼 높이 µm | shear gf | pull gf | pull 파단 |
|---|---:|---:|---:|---:|---|
| Au | 44.3 ± 0.3 | 6.8 ± 0.6 | 16.0 ± 0.5 | 9.5 ± 0.2 | neck break 전부 |
| Cu | 42.4 ± 0.6 | 12.2 ± 0.6 | 13.8 ± 0.5 | 10.9 ± 3.1 | pad lift 8건(33.3%) |

TI의 2018 발표 slide 24(표 2/3, 페이지 인쇄번호 24)에도 이 연구의 앞선 EPTC 2009 결과가 인용되었다. 독립 반복 실험으로 중복 카운트하지 않는다. 출처: https://nepp.nasa.gov/docs/etw/2018/18JUNE18/1315%20Saran%20-%20Cu-Wirebond%20NASA_NEPP_Jun2018_Saran.pdf . 이 예의 Cu pull 평균이 Au보다 큰데 pad lift가 존재하는 점이 중요하다.

**공정창 DOE**: 원문 pp.63–65, Tables 4–5(인쇄 p.64, PDF 5번째 페이지 이미지 확인). 모든 셀 bond time 10 ms, 각 24회 반복, 목표 BDC 44±1 µm. Table 4–5의 셀 번호를 join하여 연구 라이브러리에 아래 대표 비교를 저장한다. 값은 개인별 원시 데이터가 아니라 셀 집계이며 각 시험의 정확한 시험별 분모는 원문 확인 범위에서 완전하지 않다.

| 셀 | contact threshold (장비단위) | BF gf | USG mA | pre-bleed % | EFO µs | BDC µm | 높이 µm | shear/area gf/mil² | pull gf | ball lift % | pad lift % | splash µm |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 20 | 25 | 75 | 50 | 196 | 44.3 | 12.1 | 4.8 | 10.2 | 62.5 | 0 | 0 |
| 4 | 10 | 25 | 90 | 50 | 196 | 44.1 | 12.6 | 7.3 | 13.2 | 0 | 0 | 2.4 |
| 5 | 10 | 16 | 105 | 50 | 196 | 43.6 | 12.0 | 8.3 | 12.8 | 0 | 8.3 | 5.0 |
| 6 | 10 | 7.5 | 120 | 50 | 196 | 44.3 | 12.4 | 8.0 | 12.5 | 0 | 8.3 | 2.7 |
| 8 | 16 | 16 | 100 | 50 | 196 | 44.0 | 11.8 | 7.3 | 13.0 | 0 | 0 | 2.9 |
| 10 | 16 | 16 | 105 | 0 | 196 | 44.4 | 12.8 | 6.8 | 12.7 | 0 | 4.2 | 3.0 |
| 13 | 16 | 16 | 90 | 100 | 196 | 45.0 | 11.3 | 7.2 | 13.0 | 0 | 0 | 0.8 |

모든 숫자: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2011_qin.pdf , p.64 Tables 4–5. 나머지 셀 2,3,7,9,11,12도 같은 원표에 있으므로 추후 정확한 전체 DOE 추출 시 함께 등록한다. 시험된 범위: BF 7.5–25 gf, USG 75–120 mA, contact threshold 10–20 장비단위, pre-bleed 0–100%, EFO 192–200 µs. 이 직사각형 내부 전 조합이 검증된 것은 아니다.

관측 단위: 1 mil=25.4 µm, 1 gf=9.80665 mN, 따라서 1 gf/mil²≈15.20 MPa. 원문 shear/area의 면적 정의와 개별 force/area 쌍은 검증 전 확인이 필요하다. 개별 관측 없이 평균 직경으로 평균 shear force를 역산하면 정확하지 않다. 따라서 DOE 응답의 단위는 원문 gf/mil² 혹은 MPa로 보존. SI 환산 출처: https://www.nist.gov/pml/special-publication-811/nist-guide-si-appendix-b-conversion-factors/nist-guide-si-appendix-b9 ; 수치는 단위 정의에서 계산.

[확립: 자료의 한계] Table 5와 본문 사이에 pad lift 셀 개수 차이가 있다. 표에서 양의 pad lift는 2,3,5,6,10,11 여섯 셀인데 본문에는 13 중 8로 적혔다. 원표와 본문을 별도 저장하고 정오표는 not found. 또한 Table 5의 전단 파단 위치, 개별 raw force, 교정성적서, 개별 시험기 불확도, full time-series 파일: not found. Fig.3은 대표 계측 곡선, Fig.6은 설명용 파형, Figs.7–9는 영상으로서 trace 원시 파일과 다르다.

[해석] 셀 1의 미접합 계열 실패, 셀 5의 높은 shear와 pad 손상, 셀 8 및 13의 비교는 성장과 손상이 단일 단조 증가식이면 안 되는 이유다. 셀 10→13의 변화는 pre-bleed 증가와 main USG 감소가 함께 일어났다. 이 결과만으로 순수 pre-bleed 독립 효과를 수치화하지 않는다. 이 장비의 실제 권장 최적값이나 모든 장비 공통 임계값으로 일반화 금지.

### 4.2 실제 공정 최적화 절차: International Rectifier 응용 노트

Richard Clark, International Rectifier Application Note AN-1061, *Bare Die: Die Attach and Wire Bonding* (발행연도 원문 표기 not found; Infineon 공개 보관), pp.8–10. https://www.infineon.com/assets/row/public/documents/cross-divisions/42/an-1061.pdf . p.9 이미지 확인.

[관행: 해당 제품/방식] 상온 Al wedge 공정 설정의 예로 처음 BF를 와이어 지름 1 µm당 1.5–2.0 cN, time 50 ms로 두고 US를 미접합에서 과변형까지 스윕한다. 10 단계, 설정마다 10 bonds, 그 중 5개 초기 pull, 나머지 aging 비교, 20 ms 조건도 시험하는 절차가 제시된다. 저자가 권고하는 것은 제품·설비마다 중앙 조건을 찾아 검증하는 과정이지 보편 본딩 지령이 아니다.

예를 들어 25 µm Al wedge라면 초기 탐색 BF=37.5–50 cN(0.375–0.500 N; 해당 경험식에서 계산). 25 µm Cu/Al 볼에 적용하면 안 된다. [제안] 동일한 탐색 구조를 TAKT 레버 생성기로 쓰되, 숫자는 대상 프로파일의 실제 승인된 설정에서만 로드한다. underbond/overdeformation과 신뢰성 판정의 기준을 레시피 최적화에 함께 둔다.

### 4.3 산업 와이어 특허: 공급 재료에 따라 공정창이 달라짐

특허공개 EP2927955A1 (2015) / US20160078980A1 (2016-03-17), *Copper bond wire and method of making/manufacturing the same*. 특허 공개 서지 및 검색된 표: https://patents.google.com/patent/EP2927955A1/en ; https://patents.google.com/patent/US20160078980A1/en ; https://patents.justia.com/patent/20160078980 . 전체 페이지 재열람은 cache miss였으므로 아래는 검색된 원 특허의 해당 표 및 시험 설명을 확인한 결과로 제한한다. 발명자 명단/세부 dwell, 시험별 불확도: not found.

20 µm Cu 계열 wire, Al pad, K&S iConn 비교에서 Table 8은 다음과 같은 1차 접합창을 제시한다.

| wire | USG mA | BF gf | 창 면적 gf·mA |
|---|---:|---:|---:|
| 비교 4N Cu | 80–94 | 20–28 | 112 |
| 샘플 2 | 76–95 | 20–28 | 152 |
| 샘플 3 | 74–95 | 20–28 | 168 |
| 샘플 4 | 74–95 | 22–28 | 126 |

특허의 정의:
$$
A_{\rm window}=(I_{\max}-I_{\min})(F_{\max}-F_{\min}).
$$
이는 장비 파라미터 공간의 사각형 면적(mA·gf)이지 접합 물리 면적이나 J 단위 에너지가 아니다. 특허의 강도 및 non-stick 조건 예시(3 gf pull)는 해당 시험 기준이며 모든 제품 합격 하중이 아니다. 실제 비직사각형 공정창에 이 숫자를 그대로 사용할 수 없다. 공급업체의 비교 주장이므로 독립 재현 또는 제3자 인증은 not found. 출처: https://patents.google.com/patent/US20160078980A1/en , Table 8, Figs.11–13. [제안] 공급 wire 변경을 새로운 profile version으로 관리하고 동일한 보정값 재사용을 금지한다.

### 4.4 STMicroelectronics 자동차 제품의 pull/shear failure 위치 비교

S. Mazzei, M. Madia, S. Beretta, A. Mancaleoni, S. Aparo (2014), Microelectronics Reliability 54(11), 2501–2512, STMicroelectronics Automotive Product Group + Politecnico di Milano + BAM; https://doi.org/10.1016/j.microrel.2014.04.004 ; 공개 원문 https://re.public.polimi.it/bitstream/11311/868362/4/Analysis%20of%20Cu-wire%20pull%20and%20shear%20test%20failure_11311-868362_Beretta.pdf .

조건: smart-power package, AlSiCu 3.1 µm, oxide stack 2.7 µm, Cu 4N, 240 °C 본딩. 56 units에 1120 bonds. 2 mil nominal과 2.5 mil upper corner 비교, 볼 지름 목표 140/150 µm, 높이 35 µm. 후자는 단위 면적당 force/US power 약 40% 증가. 와이어 지름과 공정조건이 동시에 달라 순수 over-excitation 인과 효과로 해석할 수 없다. 절대 BF/US/dwell 파형 not found. 2 mil의 pull 44–47 gf, loop center/neck 파단. 출처: 원문 §2–3.

원문 Table 3의 분류: pull FM2/3 wire break, FM1 ball lift, FM9 pad lift/peeling, FM0 cratering; shear FM1 pad shear, FM9 pad lift, FM0 cratering. 같은 FM1 숫자라도 시험 종류에 따라 뜻이 다르다.

| 2.5 mil 그룹 | pull 비허용 모드 % (FM1/9/0) | shear 비허용 모드 % (FM9/0) |
|---|---:|---:|
| unmolded | 약 30 | 약 17.7 |
| HTS+TC | 약 84.7 | 약 27.5 |

Fig.3 그래프에서 읽은 근사값이며 raw specimen 수치와 다르다. Fig.4a,b는 파단별 평균 하중과 산포를 보여준다. 예: unmolded pull wire break 약 75 gf, pad lift 약 48 gf; shear 정상 pad shear와 pad lift가 모두 약 215 gf로 비슷한 위치. 그림 이미지 렌더링 cache miss로 본문 및 도표 추출값에 의존했으므로 정밀 디지타이징 검증 전에는 참고 수치로만 사용한다. 출처: 위 공개 원문 Fig.3–4. 원 그림에서 수치 판독 재검증 필요.

이 시험의 hook은 볼 neck 근처, shear height 4 µm(칩 표면 기준), pull 속도 100 µm/s. 중도 정지 실험의 load curve 겹침을 위해 shear speed를 100에서 10 µm/s로 바꿔 비교했다(Fig.2). 따라서 시험 속도와 공구 위치는 입력 계약의 일부여야 한다. 이 값은 해당 연구의 시험 조건이지 IEC/JEDEC 모든 시험의 표준 속도가 아니다. 시편별 raw force, 시험기 교정 불확도: not found.

[조건부/논쟁] cratering은 본딩 중의 선행 손상과 파괴시험에서 유도된 파단을 구별해야 한다. 해당 연구는 중도 정지 시험 및 단면으로 crack 시작 위치를 살폈다. 단순히 crater 코드 한 번 관측했다고 본딩 중의 latent crack이 이미 존재했다고 단정하지 않는다. 이 연구도 미세 CMOS 저유전율 적층에 직접 적용되지 않는다고 범위를 제한했다. 출처: https://doi.org/10.1016/j.microrel.2014.04.004 .

### 4.5 TI와 Freescale 사례의 현장적 의미

Mukul Saran (Texas Instruments, 2018), NASA NEPP Electronics Technology Workshop, slide 24–26 및 결론: Cu에서 높은 shear 값도 pad 손상을 가릴 수 있고 초기 강도는 노화 후 robustness의 충분한 대리량이 아니다. Slide 25는 capillary 1/2의 BST 분포와 wire pull LFML 차이를 보고한다. 원자료는 슬라이드의 quantiles 표 및 그래프이며 개별 데이터와 단위의 독립 확인, absolute recipe, 계측 불확도 not found. https://nepp.nasa.gov/docs/etw/2018/18JUNE18/1315%20Saran%20-%20Cu-Wirebond%20NASA_NEPP_Jun2018_Saran.pdf .

Lee, Uehling, Higgins III (Freescale, 2011), 공개 white paper Figs.10–13: Cu 와이어의 몰딩 제거 시 금속이 손상되면 pull 결과와 파단 위치가 바뀔 수 있다. 따라서 제조 직후 모델에서 aged/decapped 결과를 그대로 학습하면 시험 준비 영향이 물리 계수에 섞인다. https://www.nxp.com/docs/en/white-paper/MCCUWIREWP.pdf .

[제안] 생산 최적화의 목표는 max shear가 아니라 요구 최소강도 이상 + pad damage/미접합 제한 + cycle time/원가의 공동 만족으로 둔다. 시뮬레이터 내 패드 손상은 molding 이후 aging 상태의 초기조건으로 넘기되, aging을 검증한 것처럼 처리하지 않는다.

## 5. (d) 힘과 형상 계측 불확도 — 사양을 실제 불확도로 대신하지 않는다

| 자료 | 실제 공개 숫자/조건 | 사용 제한 |
|---|---|---|
| IEC 60749-22-1:2025 §4.3 공개 미리보기 | pull 장비 허용 정확도 intended breaking load의 ±5% 또는 ±2.9 mN(±0.3 gf) 중 큰 값 | 시험기의 요건이지 개별 측정의 표준불확도나 모델 허용오차 아님. https://cdn.standards.iteh.ai/samples/iec/iec-60749-22-1-2025/d273b3625a1e42a3889810a68feaef4e/iec-60749-22-1-2025.pdf |
| Xyztec Sigma 공개 사양 | accuracy 0.075%, ADC 24 bit, sampling 10 kHz, shear step-back ±1 µm | 센서 사양. 실제 시편의 uncertainty/범위/교정 조건은 장비 성적서로 확인해야 함. https://www.xyztec.com/products/specifications/ |
| Xyztec Nano control shear sensor | 높이 precision 200 nm (절대 bias+3σ), 100 gf 및 1 kgf shear 센서 옵션 | 높이 제어 기능, 강도 정확도 보증과 다름. https://www.xyztec.com/features/nano-control-shear-sensor/ |
| Xyztec 실무 안내 | hook/tool alignment, 높이·속도·landing force·고정 상태·툴 마모 및 failure grading을 관리 | Isa Lenders (2026-09-30), https://www.xyztec.com/blog/how-do-you-achieve-repeatable-results-in-wire-bond-testing/ ; https://www.xyztec.com/blog/how-do-you-compare-bond-test-results-across-different-operators-or-labs/ |
| Qin 및 Mazzei 데이터의 시편별 교정 불확도 | not found | Table 2의 표준편차, Fig.4의 산포는 측정 반복성+시편 변동 등의 혼합일 수 있음. https://doi.org/10.1016/j.microrel.2010.04.001 ; https://doi.org/10.1016/j.microrel.2014.04.004 |

[확립: 계산 정의] 명목 원형 접촉면 $S=\pi d_b^2/4$로 정의한 평균 shear stress $\tau=F/S$ (Pa), $F$는 힘(N), $d_b$ 직경(m). 힘과 직경이 독립이고 작은 불확도라고 가정하면
$$
u_\tau^2 \simeq (\tau u_F/F)^2+(2\tau u_d/d_b)^2.
$$
상관이 있으면 covariance 항을 포함한다. 이 예는 시험 면적 정의를 결정한 뒤 사용하는 오차전파이며 실제 interface 응력의 측정은 아니다. NIST TN1297 §5: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

[제안] 파괴시험의 gauge study는 같은 접점을 다시 파괴하는 대신 동등한 시편의 nested 반복 및 표준 힘 artifact 검교정으로 수행한다. 비교 가능한 단위의 힘과 형상 reference, 측정 범위, operator/fixture/day, 파단 코드의 평가자 불일치를 각각 기록한다. 정밀 센서 하나만으로 시편 전체의 신뢰구간을 산출하지 않는다. 벤더의 반복성 및 실험 오류 설명: https://www.xyztec.com/blog/how-do-you-compare-bond-test-results-across-different-operators-or-labs/ ; https://www.xyztec.com/blog/what-are-the-most-common-sources-of-measurement-error-in-shear-testing/ .

## 6. (e) 독립 검증 프로토콜 — 공개 재현과 진짜 held-out 분리

### 6.1 공개 검증 후보 P-QIN13

기존 보고서의 Zhou 자료 대신 K&S 공동 DOE를 신규 벤치마크로 등록한다. 13개 셀 전체를 원본에서 추출하되 교육용 코드에는 공개 결과 중 holdout 열을 감춘다. 예를 들어 셀 12를 recipe row holdout으로 설정하고 나머지 셀로 경험 회귀를 적합할 수 있다. 다만 이번 조사에서 결과를 이미 읽었으므로 이는 retrospective 재현일 뿐 true blind가 아니다. 물리 모델의 독립 계수는 이 데이터만으로 확정할 수 없다. 원자료: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2011_qin.pdf , Tables 4–5.

### 6.2 신규 실측 blind case S115-P-H1

[제안, 미실행] 대상: 동일 K&S IConn 계열, 25.4 µm Cu wire, 대상 Al pad/공구와 계측 설정을 명시하고 동일 DOE 방식에서 새 lot를 확보. 기존 p.61 test chip과 동일하지 않으면 새 프로파일로 간주하며 교정부터 수행한다. Qin 자료의 설정을 재현하는 아래 세 arm은 시험을 위한 후보이지 생산에 승인된 레시피가 아니다.

| arm | contact threshold | BF | pre-bleed | main USG | dwell | EFO |
|---|---:|---:|---:|---:|---:|---:|
| H1-C (기준) | 16 machine unit | 16 gf (156.91 mN) | 50% | 100 mA | 10 ms | 196 µs |
| H1-A (초기 here 약화 대비) | 16 | 16 gf | 0% | 105 mA | 10 ms | 196 µs |
| H1-B (pre-bleed 대비) | 16 | 16 gf | 100% | 90 mA | 10 ms | 196 µs |

Qin 셀 8,10,13의 지령을 사용: https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2011_qin.pdf , Table 4, Fig.6. 과도 손상 유발 가능성이 있는 조건은 생산품이 아닌 검증 coupon 및 승인된 장비 창에서만 시험한다. 별도 모서리 arm은 승인 범위 확인 후 추가. 수치 허용오차 및 새 실험 결과는 not found.

입력 이력의 계약:

1. EFO와 초기 FAB 치수, lot, capillary ID를 기록. pre-bleed 시작 $t_{pb}$ 및 종료/전환 시각, actual current waveform 기록.
2. $t=0$을 touchdown으로 정의. 동기화된 실측 normal force peak/ramp, 계면 온도, US 주파수/진폭 또는 보정 가능한 대리 신호를 기록.
3. main US가 시작된 실제 시각 $t_s$부터 10 ms 명목 유지, 이후 US off 및 force release의 실제 시간을 기록. 원 논문의 정확한 pre-bleed 길이, transition ramp, frequency 및 actual amplitude 전체 수열은 not found. 이 값들을 모른 채 임의 직사각형 입력을 real history라고 하지 않는다.
4. 형성/마모 내부 적분은 물리 입력이 유효한 시간 구간에서 실시. 제안 초기 내부 step 0.1 ms, 0.05 ms, 0.025 ms로 수렴 시험; 주기 평균 모델일 경우의 후보이며 실시간 초음파 주기 직접 해석 step으로 사용하는 것이 아니다. 기기 bandwidth 및 실제 phase duration에 맞춰 더 줄인다.
5. input trace는 실험 담당자가 전달하지만 결과 측정치 및 사진은 가린다. 모델 파라미터, 초기 상태, 테스트 도구/속도/각도, 코드 commit, 입력 hash, random seed, 수치 적분 설정과 예측 파일을 봉인한다. 그 뒤 파괴시험 결과 공개.

계측 설계 제안: 각 arm에 여러 독립 device/lot, 예를 들어 최소 3 lot, lot당 arm별 30 pull 및 30 shear를 각각 별도 접합에서 추출. 별도 단면 표본과 no-stick 횟수도 보존한다. AEC의 30 bonds/최소 5 devices는 해당 Rev J qualification 예이며 여기의 3 lot 설계는 독립 검증을 위한 자체 제안이다. 검정력과 실제 편차에 따라 샘플 수를 먼저 산출한다. 근거: https://api.eestar.com/article/share/2024/08/4cda620240826141050529.pdf , Table 2 Group C ; https://doi.org/10.1016/j.microrel.2010.04.001 . destructive pull과 shear를 같은 개별 bond에서 모두 측정했다고 기록하지 않는다.

### 6.3 예측할 관측량, 오류와 허용치

| 예측값 | 실제 측정 및 오류 단위 |
|---|---|
| 최대 pull, shear | N 또는 mN; 각 시험 별도. raw shear와 shear/area는 별도 관측량. |
| BDC/높이/splash/잔여 금속 두께 | µm, 또는 SI m; 각 측정 위치 고정. |
| NSOP, ball lift, pad lift, cratering, neck/heel break | 시험 및 시도별 분모, 확률의 percentage-point 오차; critical pad damage false-negative도 별도. |
| 본딩 중 force peak/plateau, US 관련 신호 | mN, mA, Hz, µm 등 채널 정의별 단위; probe 위치와 동기화 메타데이터 필요. |
| 최종 qualification | 별도 제품 합격 규격. 위의 예측 오차와 혼동하지 않음. |

$$
e_i=\hat y_i-y_i,\qquad
{\rm MAE}=\frac1n\sum_i |e_i|,\qquad
{\rm RMSE}=\sqrt{\frac1n\sum_i e_i^2},\qquad
{\rm Bias}=\frac1n\sum_i e_i.
$$

$n$은 유효하고 사전에 정의된 동일 관측값 비교 수; 단위는 원 관측량. 개별 입력 이력과 개별 측정이 없는 경우에는 arm×lot 평균의 오차를 계산하고 per-bond RMSE라고 부르지 않는다. 범주 오차는 예측 확률과 관측 비율 차이에 100을 곱한 pp. critical damage miss rate=실제 critical damage 중 정상으로 판정된 수/실제 critical damage 수. 분모 0은 not evaluable.

[제안] tolerance를 정하는 순서:
- intended use를 먼저 승인한다. 예: 공정조건 두 후보의 위험 순위 비교인지, 제품 출하 판정인지. 후자의 근거는 현재 부족하다.
- 제품 엔지니어가 최소 의사결정 의미차 $\Delta_{\rm decision}$과 각 제품의 LSL/USL, 허용 pad lift/NSOP 비율을 제공. 제품별 수치 not found.
- 실제 시험기의 표준불확도 $u_c$, 교정성적서, operator/lot 효과를 독립 측정. 확장불확도 $U=k_c u_c$ (N, µm 등; $k_c$ coverage factor)는 사전 계약. NIST TN1297 §6 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .
- 예시로 제품 담당자가 최소 의미차를 20 mN로 확정한 경우, 후보 2개 각각의 평균 예측 및 측정 합성 오차 예산을 10 mN 미만으로 배정할 수 있다. 예시만이며 AEC/IEC 기준이 아님. 보수적 계약으로 평균 bias 절대값의 상한 + 측정불확도 예산이 허용 bias 이하이고, lot-blocked RMSE 상한이 사전 $\delta_R$ 이하인지 확인할 수 있다. 중복 uncertainty 합산은 사전 모델에서 피한다.
- 안전 측면에서 pad damage와 NSOP 검출을 별도의 gate로 둔다. 불량 모드가 거의 없으면 성공률을 주장하지 않고 판별 표본을 확보한다. 장비 또는 패드가 바뀌면 transfer test. 허용치·샘플 수·결측 제외 기준을 결과 공개 후 조정하지 않는다.

이 계획은 실제 모델 fit/prediction을 생성하거나 실험을 수행한 것은 아니다. 진정한 신규 held-out 결과, 모델 오차 허용치의 제품 담당자 승인 및 독립 gauge study 결과는 not found / not performed.

## 7. 구현과 실무 사이의 간극

| 현장 산출물 | 공통 물리 엔진에서 받을 형태 | 금지 사항 |
|---|---|---|
| recipe 및 장비 로그 | command_history + measured_history, 물리 시각, 단위/교정 provenance | 서로 다른 bonder의 mA/%를 같은 W로 취급 |
| 패드/와이어/툴 certificate | material_profile 및 lot/asset binding | 특정 문헌 경도를 모든 패드에 적용 |
| 센서 품질지수 | observation_index, reference_id, signal_id | 무조건 N 단위 파괴강도로 변환 |
| DOE pull/shear | measurement_method, force_N, normalized_stress, geometry, failure_mode | 강도 큰 조건을 무조건 채택 |
| 단면/금속 돌출 | separate wear/damage observables | splash를 실제 crater 및 손실 질량과 동일시 |
| qualification 및 SPC | limits_version, sampling_plan, lot/device ID, capability | Cpk를 모델 오차 또는 독립 물성으로 사용 |
| 신규 holdout | sealed_input_hash, frozen_prediction, acceptance_contract, uncertainty | 공개 결과를 이미 본 검증을 blind라 칭함 |

[제안] 채택 상태는 다음 세 가지를 분리한다. (A) simulator 구조 채택: 접합 형성·마모·구조 손상·시험 응답 분리, 저장/복원과 단위 검증. (B) 문헌 재현 채택: K&S DOE의 특정 장비 프로파일에서만 수치 비교. (C) 생산 정확도 승인: 독립 물성, 대상 장비의 계측 이력 및 gauge study, 신규 lot blind 검증이 모두 완료되어야 가능. 현재 C는 보류.

운전 영역(도메인)은 입력별 min/max 사각형 하나가 아니라 승인된 장비/재료/접촉방식과 실제 DOE 영역의 조합으로 둔다. Qin의 미세 Cu ball, IR Al wedge, ST의 굵은 smart-power Cu 사례, Hesse 기계 사양은 서로 다른 도메인이다. 근거: https://doi.org/10.1016/j.microrel.2010.04.001 ; https://www.infineon.com/assets/row/public/documents/cross-divisions/42/an-1061.pdf ; https://doi.org/10.1016/j.microrel.2014.04.004 ; https://www.hesse-mechatronics.com/en/fine-wire-bonder-for-semiconductor-manufacturing-bondjet-bj855-885/ .

## 8. 발견하지 못한 증거 및 조사 한계

- 보편 $\beta$, 독립 측정된 Cu/Al bonding wear coefficient, pad-crack initiation/성장·heel 손상 계수와 신뢰구간: not found.
- 해당 제품의 제조사 승인 recipe 및 전체 actual time series, 시편별 paired raw strength/모드/uncertainty: not found. Qin의 공개 셀 평균표와 대표 신호, ST의 도표, TI 발표는 이를 대신하지 않는다.
- Q100 Rev J1 및 Q006 Rev B 공식 발행본 접근은 timeout; Q100 Rev J 사본, Q006 Rev B 공개 전재본의 해당 절만 확인. MIL-STD-883L의 상태와 시험 목록은 DLA 확인, Part 2 최신 2011.10 전문은 not found. DVS 전문 수치 not found. 실제 고객 계약 시 통제본 확인 필요.
- 산업 특허의 검색 추출은 확인했지만 원 페이지 재열람 cache miss. 수치 채택 시 원문 표 재확인 필요. Qin Tables 4–5, Eq.3, TI slide 24 및 IR p.9는 이미지 확인 성공; ST, AEC, DVS, Hesse white paper, Freescale 등의 일부 PDF 이미지는 실패하여 텍스트/도표 추출에 의존했다.
- Qin Table 5의 pad lift 셀 수 불일치 및 ST 그래프 근사 읽기 한계는 위에 표시했다. 원시 점 디지타이징, 피팅, 장비 계측/시험, 실제 held-out prediction은 수행하지 않았다.
- 내가 선택한 설계: 미세 Cu/Al 우선, 기존 학술 성장식은 유지하되 pad 마모 체적을 독립 상태로 추가하고 현장 DOE surrogate는 별도 사용. 검증 arm 및 time step/샘플 설계는 연구 제안이며 사용자가 승인한 숫자가 아니다.

## 9. 이 시각이 우리 사례를 바꾸는 것 → 근거 URL

| 변경/권고 | 근거 URL |
|---|---|
| Force/US/time 레시피에 impact, pre-bleed, 실제 패드 온도, FAB geometry를 추가 | https://doi.org/10.1016/j.microrel.2010.04.001 ; https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2011_qin.pdf |
| 성장식과 별개로 pad wear 등가 체적 및 splash/단면 관측을 추가, 독립 계수 전 생산 승인 금지 | https://doi.org/10.1016/j.microrel.2010.04.001 ; https://doi.org/10.1016/j.microrel.2014.04.004 |
| 최대 shear 대신 강도 하한, pad 손상, 미접합, 시간/원가 공동 최적화 | https://nepp.nasa.gov/docs/etw/2018/18JUNE18/1315%20Saran%20-%20Cu-Wirebond%20NASA_NEPP_Jun2018_Saran.pdf ; https://doi.org/10.1016/j.microrel.2010.04.001 |
| 제품별 인라인 reference 및 실제 센서 신호를 AMS에 연결하되 품질지수와 파괴력을 구별 | https://www.hesse-mechatronics.com/en/piqc/ ; https://www.hesse-mechatronics.com/wp-content/uploads/2024/01/Doc-VE-White_Paper_Sensorverstaerkung-20240111-final.pdf |
| 실험 라이브러리에 K&S의 13-cell DOE를 추가, 표본 raw/불확도/코드 불일치 명시 | https://uwaterloo.ca/centre-advanced-materials-joining/sites/default/files/uploads/files/2011_qin.pdf |
| pull/shear에 시험 방식별 failure code와 hook/shear 위치, 속도를 보존 | https://re.public.polimi.it/bitstream/11311/868362/4/Analysis%20of%20Cu-wire%20pull%20and%20shear%20test%20failure_11311-868362_Beretta.pdf ; https://www.xyztec.com/knowledgecenter/pull-tests/wire-pull/ ; https://www.dvs-regelwerk.de/download-pdf/546 |
| 제조 직후와 decapsulation/aging 상태 분리 | https://www.nxp.com/docs/en/white-paper/MCCUWIREWP.pdf ; https://api.eestar.com/article/share/2024/08/4cda620240826141050529.pdf |
| 자동차 qualification 기준과 모델 prediction tolerance 분리, 규격 판본 관리 | https://api.eestar.com/article/share/2024/08/4cda620240826141050529.pdf ; https://www.aecouncil.com/Documents/AEC_Q006_Rev_B.pdf ; https://quicksearch.dla.mil/qsDocDetails.aspx?ident_number=36028 ; https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm |
| 센서 accuracy와 실제 시편 시험 불확도 분리, 독립 교정 및 사전 계약 | https://www.xyztec.com/products/specifications/ ; https://www.xyztec.com/features/nano-control-shear-sensor/ ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty |
| 재료·툴·장비 변경 시 공정창 재검증 및 철회 ASTM 판본 주의 | https://patents.google.com/patent/EP2927955A1/en ; https://www.infineon.com/assets/row/public/documents/cross-divisions/42/an-1061.pdf ; https://store.astm.org/products-services/standards-and-publications/standards/electronics-standards.html |
| 새로운 lot에서 H1-C/A/B 실측을 봉인 검증, 수치 예측 정확도 승인 전까지 보류 | https://doi.org/10.1016/j.microrel.2010.04.001 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
