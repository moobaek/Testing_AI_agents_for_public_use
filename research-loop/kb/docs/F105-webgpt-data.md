---
id: F105-webgpt-data
question_id: F105
domain: factory-sim
source: webgpt-data
title: 관리값 권고의 비용과 공정 편차
origin: research-loop/context/files/01-FACTORY-SIM-BRIEF.md — 최적값 단계에서 에너지·비용과 대안을 함께 평가
---
# F105 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# F105 연구 보고서 — 공정 목표값 선택을 검증할 수 있는 공개 데이터·벤치마크·오픈소스

조사 기준일: 2026-11-29 (한국 시간). 일반 채팅에서 웹 검색과 원저·공식 데이터 저장소·소프트웨어 문서를 조사했다. Deep Research는 사용하지 않았다.

## 0. 요약: 무엇을 재사용할 수 있는가

**결론: 공정 목표를 조절하는 알고리즘은 공개 벤치마크로 상당 부분 검증할 수 있다. 그러나 그 알고리즘이 실제 반도체 생산라인의 양품당 전기에너지를 낮춘다는 결론은 별도의 실측 개입 시험이 없으면 성립하지 않는다.** 이번 조사에서 특히 유용한 신규 자료는 (1) BOSCH 플라즈마 식각 공정의 장비 센서와 후속 물리 계측 데이터, (2) NIST AM Bench의 조절조건별 실제 형상 계측 및 보정된 레이저 출력, (3) 제조 가공의 명령·전력 시계열과 접합 실험의 설정·실측 강도 데이터, (4) PC-Gym, Siemens Industrial Benchmark, Olympus의 재현 가능한 제어·실험 선택 환경이다.

- 실제 변경 조건과 품질 결과: BOSCH 식각 조건부 데이터, NIST AM Bench, 저항 점용접, MaRoReS 및 적층 제조 실험. 서로 다른 산업의 물리계수는 전용하지 않는다. https://zenodo.org/records/17122442 ; https://www.nist.gov/ambench/chal-amb2018-02-mp-xsection ; https://data.mendeley.com/datasets/rwh8kjzdch/2 ; https://data.mendeley.com/datasets/z9w23xvhbt/1 ; https://doi.org/10.3390/polym15040845
- 전력·에너지 측정 모듈: CNC의 명령/실제 전력 시계열 데이터는 에너지 적산을 검증할 수 있지만 최종 합불 판정 자료가 아니다. https://data.mendeley.com/datasets/gtvvwmz7r7/2
- 지연, 상태 의존성, 제약, 제한된 탐색 예산: PC-Gym, Siemens Industrial Benchmark, Olympus. 합성 또는 측정 기반 에뮬레이터이지 실제 웨이퍼의 인과 결과는 아니다. https://github.com/MaximilianB2/pc-gym ; https://github.com/siemens/industrialbenchmark ; https://github.com/the-matter-lab/olympus
- **이번 조사에서 직접 실행한 계산:** NIST의 실제 형상 측정 10건 중 개발용으로 조건마다 마지막 한 건을 사용하고 나머지를 별도 평가 행으로 분리했다. 가정한 형상 허용범위로 후보를 고르면 광출력 기반 총 에너지 추정량은 약 35.03% 감소하지만 합격 작업당 추정량은 약 29.95% 증가하고 규격 이탈은 0/2에서 1/2로 증가한다. 이 시험에서 선택 정책은 실패했다. 실제 제조 규격이나 설비 전체 전기 측정값이 아니며 분할과 허용대역도 사후에 정의했다. 아래 §5에 원자료 행, 실행 코드, 결과를 수록했다. https://www.nist.gov/ambench/chal-amb2018-02-mp-xsection ; https://www.nist.gov/ambench/amb2018-02-description
- **not found:** 실제 12단계 반도체 생산라인의 동일 제품·동일 조건에 대한 목표값 변경 전후, 결정 당시 정보, 레시피 적용시각, 계측 도착시각, 전체 설비 전력, 필수 검사 및 최종 양품 수를 함께 포함하고 공개 재사용 허가까지 명시한 대조 실험 원자료. 실측 양품당 전기에너지 개선율 및 현재 AMS의 개선폭도 not found. 수치 추정으로 빈칸을 메우지 않는다.

### 0.1 기존 보고서와 이번 보고서의 경계

GitHub master의 기존 일반 보고서(읽기 확인, blob SHA c3966d0697040e4b281e18e58b1aaf0bb46d94aa):
https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/F105/webgpt.md

기존 보고서는 Boning 등의 CMP, Lynn 등의 식각 제어, EWMA, DOE/반응표면, 경제적 MPC, NIST 확인 실험, ISO 50006, PHM 2016 CMP 데이터, 일부 사출·밀링 자료, TCLab 및 자체 합성 반증 예제를 다뤘다. 이번에는 그 이론을 반복하기보다 내려받거나 재생할 수 있는 자료를 추가로 발굴했다. 겹치는 자료는 접근 상태를 정정하거나 상호 비교하는 경우에만 언급한다.

사용자 제공 맥락과 내부 brief의 측정값(공개 연구 결과가 아님): TAKT의 12단계 라인, 62개 고정 시점 및 81개 채점 가능 사건에서 검출 59/65 → 설비 정답 14/71(복수 허용 42/71) → 원인 정답 8/71 → 레버 연결 7/71 → 실제 해결 0/81. 직접 정답 설비를 유지보수한 사례에서는 5/5 물리 해소, 최상위 설비의 정답 16/92. 정밀 what-if 1회 약 79초, 의사결정 예산 120초. 일부 소모품은 이미 승인된 정비가 있어 추가 레버가 없고, 짧은 사건은 자연 종료한다. 서로 다른 분모를 곱해 전체 확률을 만들지 않는다. 위 수치는 사용자 질문 및 내부 01-FACTORY-SIM-BRIEF.md에 따르며 외부 공개 URL은 없다.

이번 보고서는 그중 **실제로 조절할 수 있는 공정 목표값**의 선택을 다룬다. 진단 정확도, 정비 발동, 자연 종료 사건의 해소를 목표값 탐색의 실적으로 합산하지 않는다.

### 0.2 자료의 근거 등급 및 접근 판정

| 등급(본 보고서의 분류) | 필요 조건 | 이번 조사에서 할 수 있는 주장 |
|---|---|---|
| E3 | 실제 개입, 대조 조건, 실제 에너지, 실제 제품 규격·합불 및 결정 시점 정보가 연결된 공개 원자료 | 요청과 정확히 일치하는 자료 not found |
| E2 | 실제 설정·조건 변화 실험 및 물리 결과; 에너지 또는 최종 합불 일부 누락 가능 | 물리 응답, 일부 지표, 설정 후보의 제한된 비교 |
| E1 | 실제 제조 관측 로그; 개입 결과나 입력 의미 불명 | 관측/진단, 예측, 계측 데이터 구조 |
| S | 실행 가능한 시뮬레이터 또는 측정 기반 에뮬레이터 | 제어 로직, 시간 예산, 지연·제약 처리, 테스트 반복성 |
| A | 논문·저장소 메타데이터·집계표만 확보 또는 자료 요청/엠바고 | 규모와 보고 결과의 확인; 원자료 독립 재현은 불가 |

등급은 본 연구의 판정 도구다. 개별 자료는 물리적 근거 수준과 현재 파일 접근 가능성을 별도로 표시한다. 공개 논문, 공개 메타데이터, 공개 다운로드, 상업적으로 재사용 가능한 데이터는 서로 다른 상태다. 원자료 ZIP/NetCDF/대규모 CSV의 실제 다운로드 및 해시 검증은 수행하지 못했다. 공개 HTML 표를 직접 읽어 §5의 숫자 계산만 실행했다. 이 점을 아래 개별 항목에 명시한다.

## 1. 자료를 공통 시험으로 바꾸는 관측 단위와 데이터 계약

### 1.1 데이터가 있어야 결정이 검증된다

다음 정의는 AMS와 공개 자료 사이의 어댑터 계약으로 제안한다. 설정을 변경한 기록이 없는 센서 데이터에서 단순 상관관계만으로 설정 변경 효과를 얻었다고 주장하지 않는다. BOSCH의 실제 조건화 시험 및 NIST AM Bench의 통제된 조절조건과 SECOM의 익명 센서 데이터는 이 구분의 구체적 예다.
https://zenodo.org/records/17122442 ; https://www.nist.gov/ambench/amb2018-02-description ; https://archive-beta.ics.uci.edu/dataset/179/secom

| 항목 | 정의 및 단위 | 공개 자료 대응 사례 |
|---|---|---|
| 결정 k | 장비/챔버 × 제품/재료 × 레시피 버전 × run × 결정시각 | AM Bench의 출력·스캔 속도 조건; BOSCH의 lot/공정 조건 |
| $u_k$ | 실제 조절 가능한 입력, 단위별 벡터 | 레이저 출력 W, 이송 mm/s; 접합 전류 A, 시간 ms |
| $r_k$ | 내부 제어기 또는 운영자가 지정한 출력 목표 | CSTR 농도 설정; 실제 제품 규격과 동일하다고 가정하지 않음 |
| $y_i$ | 고유 제품 i의 실측 품질 | 두께 nm/µm, 폭·깊이 µm, 강도 N/MPa |
| $[L_j,U_j]$ | 품질 항목 j의 승인 규격, y와 같은 단위 | 실제 고객 규격이 없으면 연구용 가정임을 표기 |
| $\mathcal U_k$ | 승인 레시피, 입력 범위·해상도·인터록·상태에 따른 실행 가능 집합 | 실험 범위는 승인된 생산 범위와 다름 |
| $t_i^{apply},t_i^{measure},t_i^{avail}$ | 실제 적용, 물리 계측, 시스템 도착 시각 | 세 시각을 모두 가진 공개 자료는 not found |
| $P_m(t)$ | 계측 경계 m의 전력 W | CNC 전력 시계열; 레이저 광출력은 전기 입력과 다름 |
| $I_i$ | 해당 고유 제품의 모든 필수 검사 통과 여부(0/1) | 익명 SECOM 합불 또는 품질 원자료; 서로 다른 제품군 합산 금지 |

결정 당시의 정보집합을 다음으로 정의한다.

$$
\mathcal I_k=\sigma\{c_k,u_{<k},s(t\le\tau_k),(i,y_i,t_i^{avail}):t_i^{avail}\le\tau_k,\text{ 당시 승인된 제약과 행동}\}.
$$

여기서 $c_k$는 당시 장비·제품·부하·정비 상태, $\tau_k$는 결정시각, $s(t)$는 도착한 관측이다. 정답 설비, 이후에 도착할 metrology, 실제 미래 교란, 최종 고장 종료시간을 정책에 전달하지 않는다. 시뮬레이터 내부 상태는 평가 전용과 정책 가용 상태로 구분한다. Siemens Industrial Benchmark는 부분관측과 시간 의존성을 시험하기 적합하고, PC-Gym은 상태·행동·기준 목표 설정을 공개한다. https://arxiv.org/abs/1709.09480 ; https://maximilianb2.github.io/pc-gym/

**관측 단위의 함정:** 1초 간격 센서 행 1,000개가 1,000개의 독립 생산 실험은 아니다. NIST의 레이저 자국 1건은 형상 계측 위치가 여럿이어도 한 자국이며, BOSCH의 웨이퍼 위 다점 계측을 독립 웨이퍼 개수로 세지 않는다. 홀드아웃은 제품·배치·날짜·장비 단위로 분리한다. 이 분할은 본 보고서의 제안으로, 자료의 계층 구조에 근거한다.
https://www.nist.gov/ambench/chal-amb2018-02-mp-xsection ; https://zenodo.org/records/17122442

### 1.2 재사용 계약과 검증 금지 항목

파일마다 manifest를 만들고 원본 DOI/URL, 버전, 다운로드 시각, SHA-256, 이용허가, 변경 여부, 컬럼/단위, 결측, 고유 run/wafer/lot ID, 센서 주기, 품질 계측 타임스탬프를 기록한다. 증거 등급, 확인한 범위, 누락된 항목 및 학습/검증 분할의 ID 목록도 저장한다. 코드와 데이터의 라이선스는 각각 확인한다. 예컨대 Siemens의 코드 라이선스는 Apache-2.0이지만 이 사실은 반도체 제조 데이터를 재배포할 권리를 주지 않는다. https://github.com/siemens/industrialbenchmark/blob/master/LICENCE.txt

자료가 존재하지 않는 항목은 not found, 파일은 있지만 검증하지 못한 것은 미확인, 원래 관측하지 않은 값은 미측정으로 구분한다. 레시피 변경 후 품질이 좋아졌더라도 대조가 없는 생산 관측 로그는 수요·재료·마모·작업자 효과를 배제하지 못한다. 따라서 임의의 미실행 조절값을 관측 기록에 대입하여 그것을 실제 개입 결과로 간주하지 않는다. 아래 NIST의 실제 조건화 실험과 Olympus의 에뮬레이터를 구분하는 이유다. https://www.nist.gov/ambench/amb2018-02-description ; https://arxiv.org/abs/2010.04153

## 2. 실제 제조 공정: 공개 데이터 및 벤치마크 상세 목록

### D01. BOSCH 플라즈마 식각 — TAKT 전공정에 직접 연결 가능한 데이터

Sayyed, Seifert, Zieger, Schwarzenberg, Deshmukh, Haase, Langer (2025), 연구데이터 Zenodo v1, DOI 10.5281/zenodo.17122442. 데이터 공개 기록:
https://zenodo.org/records/17122442
대학 저장소의 서지·라이선스:
https://www.bibliothek.tu-chemnitz.de/uni_biblio/frontdoor.php?la=de&source_opus=42040

| 항목 | 공개 레코드에 기록된 내용 |
|---|---|
| 접근 및 용량 | 약 7.9 GB, 날짜별 NetCDF 파일 10개(2024년 7~8월), 추가 process data·엑셀·CSV 및 문서 |
| 센서 | OES 185~884 nm, 3,648 채널, 25 Hz; 장비 데이터 31개 파라미터, 5 Hz |
| 품질 | 식각 전후 산화막 두께와 step height, 9지점 및 89지점 계측 |
| 실험 변화 | 척/Si/SiO₂ 웨이퍼에 대한 O₂ 및 O₂/SF₆ 조건화 실행, 횟수 1/3/9 등의 조건 |
| 보조 파일 | Process_data.nc 8.8 MB, Lot_status.xlsx 12 kB, CSV 파일 약 647.8 kB/47 kB, Readme.pdf 약 359.7 kB, 센서 사전 및 위치 관련 자료 |
| 이용허가 | 대학 저장 기록 CC BY 4.0; 원본 버전의 고지 유지, 변경 사항 표시 |
| 확인 상태 | 원본 레코드/서지 및 기술 설명 확인, 파일 재접근 시 HTTP 429 발생; 원시 파일 전체 다운로드·내용/해시 검증 not found |

위 수치 및 파일 구조의 출처는 Zenodo 데이터 설명과 대학 기록이다. 논문 심사 결과를 뜻하지 않는 공개 연구데이터다.

**검증 가능성.** 센서 시점과 실제 물리 계측을 run/wafer 기준으로 연결하여 식각 깊이, 제거율, 균일도 또는 선택비 추정기를 비교한다. 마스크/산화막 두께와 실리콘 step height의 정의 및 양의 방향은 원본 데이터 사전으로 확인한 후 계산한다. 예를 들어 식각 전후 제거량 $\Delta h_i=h_{before,i}-h_{after,i}$, 유효 식각시간 $t_i>0$에 대해 $R_i=\Delta h_i/t_i$ (두께 단위/시간), 위치별 $CV=sd(\Delta h)/mean(\Delta h)$ (무차원; 평균이 0이면 정의하지 않음). 이는 가능한 파생 지표의 정의이지 해당 데이터에서 재산출한 수치가 아니다. 출처: https://zenodo.org/records/17122442

**검증 불가능 또는 유보.** 작성자는 조건화 효과가 명확하지 않았음을 설명한다. 즉 이 자료가 특정 조건화 절차의 개선을 보장하지 않는다. 실제 웨이퍼 수, 총 전기 계측량, 최종 출하 합불, 승인된 레시피 변경 상하한, 품질 데이터의 실제 시스템 도착시각은 이번 확인 범위에서 not found. 장비 파라미터 중 RF 출력의 실제 의미/단위를 사전에서 확인하기 전 전기에너지 계산 금지. OES의 채널 수를 독립 관측 수로 세지 않는다. 웨이퍼 또는 lot 단위로 데이터를 봉인하고 마지막 날짜 또는 별도 조건을 홀드아웃으로 사용한다. 새로운 챔버·재료·가스·레시피에 대한 물리계수의 전이 검증은 not found.

**도입 절차 제안:** 작은 Readme/스키마/lot 파일부터 내려받아 ID 연결, 단위, 과도 구간의 처리 및 품질 누락을 검증한다. 그 후 날짜별 NetCDF를 순차 내려받아 압축 해제 용량을 확인하고 run 분할기를 작성한다. 데이터가 실제로 내려받아지는지 재시험한 뒤만 AMS용 재현 패키지로 편입한다.

### D02. NIST AM Bench 2018 — 실제 제어입력과 품질 형상을 비교할 수 있는 핵심 자료

Lane, Heigel, Ricker, Zhirnov, Khromschenko, Weaver, Phan, Stoudt, Mekhontsev, Levine (2020), “Measurements of Melt Pool Geometry and Cooling Rates of Individual Laser Traces on IN625 Bare Plates”, Integrating Materials and Manufacturing Innovation, 9, 16–30.
https://doi.org/10.1007/s40192-020-00169-1
https://www.nist.gov/publications/measurements-melt-pool-geometry-and-cooling-rates-individual-laser-traces-in625-bare

공식 AM Bench 2018 역사적 공개 문제:
https://www.nist.gov/ambench/benchmark-test-data
실험 조건:
https://www.nist.gov/ambench/amb2018-02-description
실측 단면:
https://www.nist.gov/ambench/chal-amb2018-02-mp-xsection

이 사례는 분말이 없는 IN625 금속판에 레이저 자국을 만들고 용융풀의 폭·깊이·길이 등을 계측한다. 실제 조건 변경과 결과의 연결이 투명하고 표가 공개되어 있어, 데이터의 재사용 측면에서 유용하다. 설정은 세 가지이며 NIST의 AMMT와 상업 장비(CBM)의 결과 및 출력 보정값을 혼용하지 않는다.

| 조건 | 명목 출력 W | AMMT 보정 출력 W | 속도 mm/s | 자국 길이 mm | AMMT 단면 측정 자국 수 |
|---|---:|---:|---:|---:|---:|
| A | 150 | 137.9 | 400 | 16 | 3 |
| B | 195 | 179.2 | 800 | 16 | 3 |
| C | 195 | 179.2 | 1200 | 16 | 4 |

출처: https://www.nist.gov/ambench/amb2018-02-description ; https://www.nist.gov/ambench/chal-amb2018-02-mp-xsection

AMMT의 단면 개별 폭/깊이 측정 불확실성은 공식 표에서 약 0.5 µm로 추정한다. 실험 설명의 빔 FWHM 약 45 µm, 자국 사이 간격 0.5 mm, 냉각 시간 최소 5분 등은 특정 계측 배치의 조건이다. 빔 크기의 계측 시점 등에도 제한이 있으므로 생산 설비의 안전한 입력 범위로 간주할 수 없다. 별도의 용융풀 길이 자료는 동일한 단면 자국 수와 다른 계측 분모를 갖는다. 예컨대 공개 길이 표에서 CBM A/B/C는 각각 659±21, 782±21, 754±46 µm(표의 N은 129, 59, 52), AMMT는 300±12, 359±20, 370±10 µm(N 19, 10, 7)이다. 이는 해당 공식 표의 길이 요약이며 서로 독립인 제품 수 또는 공정 간 일반적 오차 범위로 해석하지 않는다.
https://www.nist.gov/ambench/chal-amb2018-02-mp-length ; https://www.nist.gov/ambench/amb2018-02-description ; https://doi.org/10.1007/s40192-020-00169-1

**접근 및 라이선스:** 웹의 공식 단면 결과 표는 직접 읽을 수 있다. NIST Open Data License 안내상 NIST 직원이 작성한 비-SRD 자료는 미국 내 공공영역이 일반적이며 미국 밖에서도 고지·출처 표시와 변경사항 표시 등의 조건으로 허가된다. 개별 레코드의 예외와 제3자 자료를 별도로 확인해야 한다. 원본 전체 파일 용량·독립 raw 계측 파일의 재배포 조건은 이번 조사에서 not found. 공식 데이터 이용 안내:
https://www.nist.gov/open/license

**가능한 시험:** 물리 형상 응답 예측, 입력 조건별 실제 측정과 비교, 데이터 분리 후 저에너지 후보 선택, 예측 합격과 실측 합격의 불일치, 광학 출력 기반 에너지 모형의 단위 검증. **불가능:** 전원 효율·냉각·퍼지·대기 에너지, 실제 제품 규격, 완성 부품 불량률, 반도체 레이저/플라즈마로의 물리계수 전이. 이러한 정보는 해당 벤치마크에서 not found. §5의 비교는 이 구분을 지킨다.

### D03. NIST AM Bench 2022 — 확대된 홀드아웃 및 외부 모델 비교

공식 문제·결과:
https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results
공개 데이터 카탈로그(레이저 단일 자국 단면 광학 현미경):
https://catalog.data.gov/dataset/am-bench-2022-measurement-results-data-optical-microscopy-of-laser-scanned-single-track-03
읽기 설명:
https://data.nist.gov/od/ds/mds2-2718/2718_README.txt
결과 통합 문서 링크:
https://data.nist.gov/od/ds/ark:/88434/mds2-2718/AMB2022-718-SH1-MeltPool_Cross-Section_Measurement_Results.xlsx

공식 문제는 베어 IN718의 레이저 자국/패드, 출력·속도·빔 관련 조건, 용융풀 형상/열 영상 등 여러 독립 물리 검증 문제를 제공한다. 카탈로그에서 209개의 관련 리소스를 표시한다. 이 수는 파일·체크섬 등의 목록 수이고 독립 실험 수가 아니다. 이번 조사에서는 해당 파일 전체의 바이트 및 실험 수, 직접 다운로드 완료 여부, 승인된 최종 품질규격, 설비 전체 전기에너지는 not found. 라이선스 확인은 NIST 공통 안내 및 개별 자료 고지에서 수행한다. https://www.nist.gov/open/license

2018 결과를 학습하고 2022 결과를 동일 계수로 바로 예측하는 것은 재료와 조건 차이 때문에 독립적인 전이 시험이지 동일 분포 반복 시험이 아니다. 오히려 합격 판단이 깨지는 조건의 발견에 유용하다. 과거 공개 대회 문제를 이용할 수 있다는 사실이 현재 대회 참가 가능 또는 상금의 존재를 뜻하지 않는다.

### D04. CNC 명령·전력·CAD/NC 데이터 — 에너지 적산기 검증용

Brillinger, Abdul Hadi, Trabesinger, Schmid, Lackner (2025), Data in Brief 61, 111814.
https://doi.org/10.1016/j.dib.2025.111814
공개 원문:
https://pmc.ncbi.nlm.nih.gov/articles/PMC12269468/
다운로드 v2:
https://data.mendeley.com/datasets/gtvvwmz7r7/2

- 데이터에는 네 가지 형상, AlCuMgPb 및 PLA 가공 재료, Spinner U5-630 설비의 건식 가공 기록, 500 Hz(2 ms) 샘플 시계열, CAD(STL/STP), NC(.MPF), JSON 기반 명령·실제 위치/속도/전류/토크/전력 변수가 포함된다. 원소재 블록 치수 125.3×19.34×14.52 mm. 데이터의 축 구성과 B/C축 0값 등의 제한은 원문의 데이터 설명을 따른다.
- CC BY 4.0 데이터 기록, Mendeley의 Download All로 취득 가능하도록 공개되어 있다. 다만 이번 채팅에서 전체 ZIP을 받지는 않았다. 정확한 독립 가공 run 수 및 전체 바이트는 not found; 4형상×2재료라는 사실만으로 8회라고 단정하지 않는다.
- 저자가 보고한 누락: 두 개의 전처리 run과 NC 코드 한 건이 누락되며 공구 상세 형상은 공개하지 않는다. 건식 가공이므로 냉각 장치가 포함된 실제 라인 에너지와 다르다.
- 검증: 동일한 NC 입력과 실제 신호를 비교하여 에너지 모델을 검증할 수 있다. 시계열 단위와 표본 간격을 확인한 후 $E\simeq\sum_i P_i\Delta t_i/3.6\times10^6$ [kWh, W·s 기준]을 계산하고 명령 시각과 응답 시각 차이를 연구할 수 있다. 총 설비 전력인지 개별 축의 계산 전력인지 컬럼별 확인이 필요하며 모든 전력을 무조건 합산하지 않는다. 최종 제품의 승인 규격과 품질 합불 라벨 및 상위 유틸리티 에너지 not found.

출처: 위 논문 본문과 Mendeley v2. AMS의 공통 물리 엔진에 대해서는 CAD와 실제 운전 신호의 join, 샘플 주기 변환, 에너지 적산 및 누락 처리 검증에 우선 이용할 것을 제안한다. 이 자료만으로 제품의 품질-에너지 최적화 효과를 주장하지 않는다.

### D05. 저항 점용접 — 조절값 변화와 접합 결과

Domínguez, Rivas-Araiza, Jáuregui-Correa, González-Córdoba, Pedraza-Ortega, Takács (2025), Data in Brief 59, 111373.
https://doi.org/10.1016/j.dib.2025.111373
https://pmc.ncbi.nlm.nih.gov/articles/PMC11893339/
Mendeley:
https://data.mendeley.com/datasets/rwh8kjzdch/2
https://data.mendeley.com/datasets/rwh8kjzdch/3

설정과 실현 결과의 연결이 비교적 직접적인 제조 자료다. 공개 설명에는 용접 전류 A, 용접 시간 ms, 전극 힘 N, 각도 deg, 소재 두께 mm, 파단/인장 시험 힘 N, nugget 직경 mm, 범주형 결과 및 IR/표면 이미지가 포함된다. 압력 psi와 힘 N은 같은 물리량이 아니다. 데이터 v2의 CC BY 4.0 표기를 확인했으며 v3 링크도 논문에서 제공된다. 버전 간 변경 내용·파일 수 및 전체 바이트, 독립 실험 수, 정확한 설정별 최소/최대값과 v3 라이선스의 별도 확인은 not found. 원본을 받은 후 버전별 사전 및 중복 ID를 비교해야 한다.

이 자료는 후공정의 die attach 및 wire bonding에서 **입력-접합 강도·형상 관계를 검증하는 방법의 유사 사례**로 쓸 수 있다. 그러나 금속 점용접과 반도체 접합은 물리 메커니즘, 재료, 하중·열이 다르므로 저항 점용접 수치를 적용할 근거는 없다. 또 단순히 전류 A와 시간 ms를 곱한 값은 전하량이지 에너지가 아니다. 에너지는 $E=\int V(t)I(t)dt$ [J]를 얻기 위한 전압·전류 시계열 또는 검증된 등가 저항과 효율 정보가 필요하다. 전기·냉각 등을 포괄한 실제 에너지 및 반도체 최종 합불은 not found. 제안: 공개된 범주 라벨의 정의를 확인하고 소재/실험 배치 단위로 홀드아웃하여 품질 예측기를 검증한다.

### D06. MaRoReS — 설계된 가공 실험과 다중 품질 반응

Díaz Salamanca 외 (2024), MaRoReS 데이터, Mendeley Data v1.
https://data.mendeley.com/datasets/z9w23xvhbt/1
기관 기록:
https://research.mondragon.edu/documentos/668fc415b9e7c03b01bd3fc8
Data in Brief 56, 110793 (2024):
https://doi.org/10.1016/j.dib.2024.110793

68개 시험편, 42CrMo4+QT 소재, 중심합성계획(CCD) 기반 선삭 데이터. 이송 mm/rev, 절삭속도 m/min, 절입 mm, 인서트 반경 mm 등의 변화와 표면 거칠기 µm, 잔류응력 MPa, 힘·음향·가속도·주 모터 전류 신호를 연결한다. 데이터 CC BY 4.0. 다운로드 링크는 공개되어 있으나 실제 전체 바이트, 파일 무결성 및 전체 값의 범위는 이번 조사에서 not found. 전류만으로 실제 전기에너지를 단정할 수 없고, 최종 제품 규격 이탈 여부는 not found.

검증 가능: 조절 가능한 입력과 다중 실측 반응을 분리하는 DOE 모델, 학습 영역 안의 반응표면, 홀드아웃에서 불확실성을 포함한 품질 대역. 검증 불가능: 전류를 에너지로 대신한 절약률, 표면거칠기만으로 최종 양품 판정, 반도체 공정 물리계수의 이식. 출처: 원본 데이터 기록·DOI. 사용자 지정 사전 승인 대역이 없으면 연구용 대역을 구분하여 부여한다.

### D07. SECOM — 실제 반도체 데이터이지만 목표값 선택 근거가 아닌 음성 대조 자료

McCann & Johnston (2008), UCI Machine Learning Repository, SECOM, DOI 10.24432/C54305.
https://doi.org/10.24432/C54305
https://archive-beta.ics.uci.edu/dataset/179/secom

공식 레코드는 1,567 관측, 591 features, 104 fail, CC BY 4.0을 제시한다. 센서 데이터와 시간·합불 표가 별도 파일이며 라벨 −1/+1의 의미는 원본 사전을 따른다. 다수 결측/무정보 변수, 클래스 불균형, 익명 변수라는 문제가 있다. UCI의 feature 수와 일부 전처리 연구에서 언급하는 열 수가 다를 수 있으므로 원본 파싱 시 라벨/시각 열을 별도로 확인한다. 실제 파일 크기·결측 열별 통계는 원시 파싱하지 않아 not found.

공식 관측 수를 사용한 산술값: fail 104/1,567 ≈ 6.64%, 항상 정상 예측 정확도 1,463/1,567 ≈ 93.36%. 이는 분류 정확도 하나가 현장 가치의 보증이 아님을 보여준다. 하지만 해당 기록에는 조절 가능 센서 이름, 승인 입력 범위, 레시피 개입 로그, 실제 전기에너지, metrology 도착 시간 및 반사실 결과가 제공되지 않는다(not found). 실제 반도체 데이터라는 이름만으로 공정 설정 추천 모델의 검증 자료에 넣으면 안 된다. AMS의 진단·결측 처리·희소 불량 분류용 E1 데이터로 분류한다.

### D08. NIST Smart Manufacturing Systems Test Bed — 데이터 연결 형식용

Helu & Hedberg (2020), NIST AMS 200-2, DOI 10.6028/NIST.AMS.200-2.
https://doi.org/10.6028/NIST.AMS.200-2
공식 시험장:
https://www.nist.gov/laboratories/tools-instruments/smart-manufacturing-systems-sms-test-bed

자료 엔드포인트 안내:
- VDS 관측 스트림: https://smstestbed.nist.gov/vds/sample
- VDS 구조: https://smstestbed.nist.gov/vds/probe
- 질의/저장 계통: https://smstestbed.nist.gov/qdr
- 기술 데이터 패키지: https://smstestbed.nist.gov/tdp

공식 소개와 보고서가 제공하는 CAD/NC/가공/검사 자료의 디지털 스레드, MTConnect 관측 방식은 AMS 데이터 계보에 적합하다. 단, 엔드포인트의 현재 응답, 파일 총 바이트, 목표 설정 변경과 에너지·최종 품질을 완전히 join한 독립 실험은 이번 조사에서 not found. NIST 자료 이용조건은 https://www.nist.gov/open/license 및 각 자료 고지에 따르며 제3자 도구의 라이선스는 별도다. 단순히 동일 시험장에 여러 데이터를 제공한다는 사실로 동일 제품의 에너지와 검사 결과가 연결되었다고 보지 않는다.

### D09. AM-QED — 품질·에너지 동시 계측, 그러나 원자료 요청형

Devito, Gattulli, Impedovo, Musti (2026), Journal of Intelligent Manufacturing, AM-QED 관련 연구.
https://doi.org/10.1007/s10845-026-02905-4
https://link.springer.com/article/10.1007/s10845-026-02905-4

논문은 단층 PLA 시험편 20 mm 정사각, 층 두께 0.225 mm, CreatBot F430에서 4인자의 각 3수준을 3회 반복한 243개 표본($3^4\times3$)을 다룬다. 인자는 유량 설정, 출력/베드 온도, 출력 속도이며 품질은 void 비율, 에너지는 실제 적산값을 사용한다. 저자가 분류한 void 저수준 ≤5%, 고수준 >5%; 에너지 저수준 ≤1328 J, 중간 >1328~2708 J, 고수준 >2708 J이다. 이 경계는 그 연구의 실험 분류이며 모든 부품의 합격 기준 또는 TAKT의 규격은 아니다.

같은 연구 계열의 Devito, Mazzarisi, Dassisti, Lavecchia (2024), Journal of Manufacturing Processes 129, 187–201:
https://doi.org/10.1016/j.jmapro.2024.08.061
https://iris.poliba.it/handle/11589/277260
해당 논문은 실험 에너지 638~8843 J/시험편 및 void 비율 최대 18% 등을 보고한다. 같은 연구 계열을 서로 독립된 두 번의 외부 재현으로 세지 않는다.

**접근:** 논문과 서지/설명은 공개 열람 가능했으나 데이터·코드의 제공은 저자 요청형이다. 공개 원본 다운로드 링크, 원자료 재배포 라이선스, 파일 크기 및 전체 열은 not found. 논문 접근조건과 데이터 접근권은 다르다. 실제 개별 243행을 얻고 이용허가를 확인할 때만 설정→품질+에너지 공동 검증에 이용할 수 있다. 확보 전에는 논문 집계 결과에 한정한다. 실제 양품/불량 판정의 반복별 표본 및 설비 전체 제조 경계는 not found. 저자에게 요청할 가치가 높은 후보이며 현재 내려받을 수 있는 공개 패키지로 분류하지 않는다.

### D10. 적층 제조 PETG 등의 품질-에너지 확인 실험 — 평균값으로 할 수 있는 일과 없는 일

Vidakis, Petousis, Mountakis, Moutsopoulou, Karapidakis (2023), Polymers 15(4), 845.
https://doi.org/10.3390/polym15040845
https://www.mdpi.com/2073-4360/15/4/845
https://pmc.ncbi.nlm.nih.gov/articles/PMC9966017/

논문에는 L25 배열의 각 5회 반복(125개), 별도 확인 조건 2개×5회(10개)로 총 135개 시험편을 사용하는 계획, 실제 프린터 에너지 계측(Rigol DM3058E), ASTM D638 인장 시험 및 다목적 확인 실험이 제시된다. 확인 조건 26과 27의 실측 평균은 다음과 같다.

| 별도 조건(논문 표의 행) | 인장강도 실측 MPa | 실측 에너지 MJ | 예측 강도 MPa | 예측 에너지 MJ |
|---|---:|---:|---:|---:|
| 26 | 65.06 | 0.60 | 56.46 | 0.53 |
| 27 | 28.20 | 0.07 | 32.83 | 0.06 |

출처: 해당 논문의 confirmation runs 표. 별도 입력조건의 비교이며 동일 조건의 무작위 대조나 공장 전체 절약률이 아니다. 예컨대 강도 하한을 가정하여 평균만 비교할 수는 있어도 개별 5개 시험편의 합불은 평균으로 복원할 수 없다. 실제 OOS 빈도, 개별 시험편의 energy-good, 원시 데이터 파일 및 재사용 라이선스는 not found. 논문 열람 가능 여부와 원자료의 상업적 재사용 조건을 분리한다. 방법론적으로는 서로 다른 목적의 실측 확인 시험을 설계할 수 있음을 보여준다.

### D11. 사출성형 데이터의 접근 상태 정정 — 기존 보고서와 연결

Pérez-González 외 (2026), International Journal of Advanced Manufacturing Technology, DOI:
https://doi.org/10.1007/s00170-026-19387-6
https://zenodo.org/records/20309380
https://zenodo.org/records/23684263

기존 F105 보고서가 이미 다룬 이 자료는 설정 1,000조합, 통합판 설명의 26개 컬럼, 5회 유지 cycle에 대한 에너지 Wh, 중량 및 결함면적 집계 등을 제공하는 것으로 설명된다. 이번 조사에서 통합 Zenodo 레코드의 **엠바고 종료 표시 2027-12-31**을 확인했다(조사일 2026-11-29 기준 아직 미래). 따라서 공개 메타데이터가 존재해도 지금 실제 CSV를 받을 수 있는 자료로 세지 않는다. 관련 기록 20309380 역시 접근 제한을 표시한다. 공개 논문·메타데이터와 파일의 현재 허가를 구분하고, 원본 파일의 실제 라이선스 및 바이트/검증은 not found.

추후 공개된다면 768 DOE 조건과 232 maximin 조건을 개발/검증용으로 검토할 수 있으나 데이터 파일과 분할 ID를 확인한 뒤 사용한다. 보관한 cycle의 에너지 범위가 시작/과도 폐기 cycle을 포함하는지 확인하고, 성공적 사출 가능 상태를 곧바로 완전 양품으로 치환하지 않는다. 결함면적 집계만으로 개별 양품 수는 복원 불가할 수 있다. 본 연구에서 다운로드·재현을 실행했다고 주장하지 않는다.

### 2.1 신규 자료의 취득 순위와 비교

| ID | 물리 근거/접근 | 다운로드·허가 | 규모(확인된 것) | 우선 검증 | 대표 한계 |
|---|---|---|---|---|---|
| D01 BOSCH | E2, 메타데이터 확인 | Zenodo, CC BY 4.0, 원본 전체 미다운로드 | 7.9 GB, 날짜 파일 10개 | 반도체 식각 센서→품질 | 조건화 효과 불명확, 전기/합불 없음 |
| D02 AM Bench 2018 | E2, 실측 HTML 표 계산 완료 | NIST, 개별 고지 확인 | 단면 자국 10개, 3조건 | 실제 품질·제약·에너지 대리지표 | 베어 금속판, 광출력 추정 |
| D03 AM Bench 2022 | E2/A, 링크 확인 | NIST, 개별 고지 확인 | 카탈로그 리소스 209개 | 새 재료/조건 전이 | 실험 수/바이트 미확인 |
| D04 CNC | E1/E2, 저장소·논문 | Mendeley v2 CC BY 4.0 | 4형상, 2재료, 500 Hz | 에너지 모듈 | 일부 run/NC 누락, 합불 없음 |
| D05 점용접 | E2, 저장소·논문 | Mendeley v2 CC BY 4.0 | 정확한 파일 수/크기 not found | 접합 품질 반응 | 전압/전체 에너지 및 전이 제한 |
| D06 MaRoReS | E2, 저장소·논문 | Mendeley CC BY 4.0 | 68 시험편 | 다중 품질 DOE | 실제 전기에너지·양품 없음 |
| D07 SECOM | E1 | UCI CC BY 4.0 | 1,567, 104 fail | 진단 음성 대조 | 익명 변수, 개입 없음 |
| D08 SMS Test Bed | E1/A | NIST, 엔드포인트 실동작 미확인 | not found | 제품/계측 계보 | 에너지-품질 join 미확인 |
| D09 AM-QED | E2/A | 저자 요청, 원본 라이선스 not found | 243 시험편 | 에너지-품질 공동 실험 | 공개 원시파일 없음 |
| D10 Polymers 2023 | E2/A | 논문 표, raw 라이선스 not found | 135 시험편 | 다목적 확인 | 집계값, 개별 OOS 없음 |
| D11 사출 | E2/A | 엠바고 표시 2027-12-31 | 1,000 조건, 26열 | 향후 공동 응답 검증 | 현재 원본 접근 불가 |

각 ID의 출처 URL·서지·접근 범위는 위 상세 항목에 기재하였다. 우선도는 우리 프로젝트 목적에 대한 제안이다. 원본의 다운로드 가능 여부가 조사 시점 이후에 바뀔 수 있다.

## 3. 오픈소스 제어 환경, 탐색 벤치마크와 재현 패키지

### S01. PC-Gym — 목표값, 제약 및 폐루프 정책의 공개 시험기

Bloor, Torraca, Sandoval, Ahmed, White, Mercangöz, Tsay, Del Rio Chanona, Mowbray (2026 권호; 2024 preprint), Computers & Chemical Engineering, article 109363.
https://doi.org/10.1016/j.compchemeng.2025.109363
https://arxiv.org/abs/2410.22093
코드:
https://github.com/MaximilianB2/pc-gym
MIT 라이선스:
https://github.com/MaximilianB2/pc-gym/blob/main/LICENSE
설치 및 예제:
https://maximilianb2.github.io/pc-gym/
https://maximilianb2.github.io/pc-gym/env/cstr/
https://maximilianb2.github.io/pc-gym/guides/constraints/

설치 방법은 문서의 pip install pcgym 또는 소스 설치. 버전을 고정하고 환경·의존성을 기록한 후 실행해야 한다. 이번 조사에서는 문서·코드 저장소·라이선스를 확인했으나 실제 패키지 실행 및 저장소 바이트 수는 not found. 문서에는 개발/사전 공개 버전 관련 경고가 있으며 환경 개수를 서술한 문장과 표의 분류가 다를 수 있어 환경 총수를 근거 수치로 삼지 않는다.

CSTR 예제는 100개 step, 모델 시간 25, 농도 기준 0.85(앞 50 step)→0.90(뒤 50 step), 재킷 입력 295~302 K의 예제를 제공한다. 환경 설명의 재킷 범위 290~302 K와 quickstart 설정 범위는 다르며 실제 실험 범위는 configuration으로 결정된다. 농도 수치의 단위와 시간 환산은 실제 환경 버전 문서에서 확인하기 전 임의로 정하지 않는다. 예제의 초기값 배열은 [0.8,330,0.8]. 다른 환경에 동일 숫자를 적용하지 않는다.

CSTR 모델의 전형적인 지배 방정식(공개 환경 모델 참조):

$$
\frac{dC_A}{dt}=\frac{q}{V}(C_{Af}-C_A)-kC_A e^{-E_A/(RT)},
$$
$$
\frac{dT}{dt}=\frac{q}{V}(T_f-T)-\frac{\Delta H_R}{\rho C_p}kC_Ae^{-E_A/(RT)}
+\frac{UA}{\rho C_pV}(T_c-T).
$$

$C_A,C_{Af}$는 탱크/유입 농도(예: mol/m³ 또는 일관된 농도 단위), $q$ 체적유량(체적/시간), $V$ 부피, $k$ 빈도 계수(1/시간), $E_A$ 활성화에너지(J/mol), $R$ 기체상수(J/mol/K), $T,T_f,T_c$ 탱크/유입/재킷 절대온도(K), $\Delta H_R$ 반응 엔탈피(J/mol), $\rho$ 밀도, $C_p$ 비열, $UA$ 열전달 컨덕턴스(W/K 또는 모델 시간에 일관된 에너지/시간/K). 위 식은 단위 일관성을 요구한다. 개별 파라미터의 수치 단위를 문서로 확인 후 실제 코드의 정규화를 재현해야 한다. https://maximilianb2.github.io/pc-gym/env/cstr/

공식 제약 예제는 $g=(319-T,T-331)\le0$ 형태를 사용한다. 이는 해당 예제에서의 온도 대역이지 반도체 안전 규격이 아니다. penalty를 넣었더라도 설정에 따라 위반에서 즉시 종료하지 않을 수 있다(done_on_cons_vio=False 등); 보상함수를 안전 보증으로 간주하지 않는다.
https://maximilianb2.github.io/pc-gym/guides/constraints/

**AMS 활용 제안:**
1. 동일 환경의 초기 상태와 난수 스트림으로 현재 설정 유지, 중앙 목표 추종, 제약 대역 최적화 세 팔을 비교한다.
2. 관측 래퍼를 추가하여 0/1/2/5 step의 고정 또는 변동 지연을 시험한다. 이 지연 수준은 제안 fixture이지 실제 공장 측정 분포가 아니다. 관측 발생과 도착 시각을 따로 기록한다.
3. 실제 전기에너지 대신 모델의 $Q=UA|T_c-T|\Delta t$를 열전달량의 크기(일관된 단위의 J)로 기록할 수 있다. 이는 냉각·가열 장비의 전기 사용량이 아니며 두 종류의 열부하를 동일 효율로 가정하지 않는다. 실제 소비 전력 모델 및 제품 수는 not found.
4. 농도·온도가 대역 안에 있었던 step 비율은 시간 단위 지표다. 생산된 양품 개수 또는 OOS 제품 빈도와 별도 지표로 관리한다.

이 환경은 R2R/EMPC 알고리즘의 안전한 시험 벤치이지 실측 반도체 생산량 벤치마크가 아니다.

### S02. Siemens Industrial Benchmark — 지연 및 상충하는 경제 목적

Hein, Depeweg, Tokic, Udluft, Hentschel, Runkler, Sterzing (2017), IEEE Symposium Series on Computational Intelligence (SSCI), 1–8, “A Benchmark Environment Motivated by Industrial Control Problems”.
https://arxiv.org/abs/1709.09480
코드:
https://github.com/siemens/industrialbenchmark
Apache-2.0:
https://github.com/siemens/industrialbenchmark/blob/master/LICENCE.txt

README의 Python 패키지 설치(pip install industrial_benchmark_python), Java 및 Maven 기반 구현을 이용한다. 문서의 환경(Java 8/Maven 3/Python 3.7 등)은 역사적 의존성 정보이며 현재 버전에서의 설치 성공은 not found. repo 전체 용량 및 이번 조사 실행 결과도 not found.

공개 환경은 연속 조절 입력 3개, 일부 숨겨진 상태, 시간 의존 동특성, 지연된 효과, 상태·행동에 따른 불확실성, consumption과 fatigue의 서로 상충하는 목적을 모델링한다. 외부 setpoint와 제어 입력을 구분한다. 여기서 정의되는 consumption/fatigue/reward는 벤치마크 고유 합성 지표이며 kWh/양품 또는 실제 설비 수명·불량률이 아니다. https://arxiv.org/abs/1709.09480

**AMS 활용 제안:** 관측 지연 및 감춰진 상태 하에서 상태 추정과 행동의 영향을 구분한다. 동일 시드 반복으로 정지/유지 정책, 단일 탐색 정책, 무제한 오프라인 탐색 정책의 차이를 보고한다. 제어 목표가 주어졌다는 이유로 실제 조절 가능한 입력이 존재한다고 간주하지 않는다. 피로도는 대리지표로만 사용한다. 실설비에서의 효과 검증은 not found.

### S03. Olympus — 적은 실험 횟수에서 후보 선택 성능을 비교하는 공개 도구

Häse, Aldeghi, Hickman, Roch, Christensen, Liles, Hein, Aspuru-Guzik (2021), Machine Learning: Science and Technology 2, 035021.
https://doi.org/10.1088/2632-2153/abedc8
https://arxiv.org/abs/2010.04153
코드·README·MIT:
https://github.com/the-matter-lab/olympus

공개 README는 23 planner, 33 실험 기반 벤치마크, 33 해석적 시험 함수 등을 설명한다. 이 수치는 해당 공개 버전 설명의 규모이지 실제 제조공정 수가 아니다. 문서의 pip install olymp 또는 해당 저장소 설치 절차를 사용하되 동명 패키지와 버전을 확인한다. 코드 라이선스 MIT와 개별 원천 데이터의 재배포 허가는 별도로 확인한다. 설치·실행 및 데이터셋별 파일 크기는 이번 조사에서 not found.

핵심은 실측에서 얻은 모델/에뮬레이터와 합성 표면을 이용해 제한된 실험 횟수로 좋은 후보를 찾는 planner를 비교할 수 있다는 점이다. 에뮬레이터가 제공한 미실험점의 출력은 새로운 물리 실측으로 간주하지 않는다. 반도체 장비에 대한 정확한 양품/에너지 값도 not found.

**우리의 시간 예산에 연결:** 사용자 제공 79초/회 및 120초 예산에서 순차 정밀 평가가 두 번이면 158초이므로 한 번만 가능하며 41초가 남는다는 것은 산술적 상한이다. 병렬 실행 성능 및 baseline 재사용 비용은 not found. 실시간 후보 수를 고정된 상위 5개 설비로 정하지 않는다. 오프라인에서만 다수 후보를 평가하여 oracle 비교용 표를 만들고, 제품에서는 승인범위/가용성/불확실성/효과 예측에 기반하여 후보를 선별한다. 대리모델은 1회의 정밀 후보를 고르는 수단이지 실제 장비의 안전 보증이 아니다.

제안한 지표:

$$
r_B=J(a_B)-\min_{a\in\mathcal F}J(a)
$$

$B$는 평가에 쓸 수 있는 실제 쿼리 수, $a_B$는 그 예산에서 선택된 후보, $\mathcal F$는 같은 초기상태에서 확인한 실행 가능·안전 후보 집합, $J$는 사전에 정의한 비용 또는 kWh/양품 등 목적 단위. $\mathcal F=\varnothing$이면 regret는 미정의이며 보류를 기록한다. oracle은 오프라인 비교만 가능하고 온라인 가용 정보에는 포함하지 않는다. Olympus를 이용한 1/2/4회 오프라인 예산 성능을 비교할 수 있으나 이 횟수는 프로젝트 시험 설계값이다.
https://arxiv.org/abs/2010.04153

### 3.1 경쟁/benchmark를 잘못 사용하는 경우

| 자료 | 기본 시험 | 적합한 재사용 방식 | 부적합한 결론 |
|---|---|---|---|
| NIST AM Bench | 예측과 실제 물리 측정 비교 | 지정 조건·측정 단위로 검증, 별도 조건 홀드아웃 | 대회 정확도가 곧 생산라인 절약률이라는 주장 |
| PC-Gym | 모델의 제어·제약·기준 변경 | 지연/구간 제약/동일 시드 폐루프 | 보상값이 곧 실제 양품당 전력이라는 주장 |
| Industrial Benchmark | 부분관측·상충하는 목적 | 숨겨진 상태·지연·강건성 | 합성 피로도 개선이 실제 정비 성과라는 주장 |
| Olympus | 적은 query의 최적화 | 예산별 regret와 실제 후보 확인 | surrogate의 미실험점을 실측으로 주장 |
| PHM 2016 CMP(기존 보고서) | wafer 제거율 예측 | 진단·예측 검증 | 레시피 인과 개입·에너지 검증 |

공식 출처: https://www.nist.gov/ambench/benchmark-test-data ; https://github.com/MaximilianB2/pc-gym ; https://github.com/siemens/industrialbenchmark ; https://github.com/the-matter-lab/olympus ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/

현재 참가 가능한 특정 공정 목표값-양품당 전기에너지 경쟁의 개최 일정은 이번 범위에서 not found. 이 표의 대회는 과거 공개 과제를 활용한다는 뜻이다.

## 4. 공개 데이터로 검증할 방법의 최소 정식화

기존 보고서의 이론을 반복하지 않고, 각 방법이 어떤 데이터 또는 코드에서 시험 가능한지 정리한다. 다음 목적함수와 가드밴드는 AMS에 적용할 제안이며 해당 소프트웨어의 기본 reward를 그대로 옮긴 것이 아니다.

### 4.1 허용대역과 에너지의 동시 최적화

입력 $u\in\mathcal U_k$, 예측 품질 $\hat y_j(u)$, 승인된 출력 대역 $[L_j,U_j]$, 보수적 내부 대역 $[l_j,h_j]\subseteq[L_j,U_j]$를 구별한다. 내부 대역의 거리:

$$
d_j(y)=\max(l_j-y,\ 0,\ y-h_j).
$$

$d_j$의 단위는 해당 품질의 단위다. 중심 목표를 잘 맞추는 것과 대역 안에서 경제적 최적점을 찾는 것은 별개 시험이다. 승인된 입력 집합 및 예측 품질 제약을 만족하는 후보에서 다음을 선택하도록 제안한다.

$$
\min_{u\in\mathcal U_k}\ 
c_e\widehat E(u)+c_s\widehat N_{fail}(u)
+c_r\widehat N_{rework}(u)+c_\Delta\|\Delta\tilde u\|_1
+\sum_j\rho_j[d_j(\hat y_j)/s_j]^2
$$
$$
\text{s.t. }\Pr(\exists j:y_j(u)\notin[L_j,U_j]\mid\mathcal I_k)\le\alpha,\quad
\widehat G(u)\ge G_{\min},\quad \text{안전·승인·변경 한계 충족}.
$$

$E$ kWh, $N_{fail},N_{rework}$는 제품 수, $c_e$ 화폐/kWh, $c_s,c_r$ 화폐/제품, $\tilde u$ 무차원 입력, $c_\Delta,\rho_j$ 화폐, $s_j>0$ 품질 단위, $\alpha$ 공동 불량 위험 허용치, $G$ 양품/시간. 승인 범위 밖의 탐색 결과와 soft penalty가 작은 안전 위반 후보는 채택하지 않는다. 가중치·위험 한계·처리량 하한의 실제 AMS 값 not found.

정적 DOE와 확인 실험 표준 참조: NIST/SEMATECH e-Handbook
https://www.itl.nist.gov/div898/handbook/pri/section5/pri5323.htm
https://itl.nist.gov/div898/handbook/pri/section4/pri46.htm
경제적 MPC의 대역 목적과 경제 목표의 상충: Liu & Liu (2018), Mathematics 6(5), 65.
https://doi.org/10.3390/math6050065
구현 기반: PC-Gym의 제약/목표 설정
https://maximilianb2.github.io/pc-gym/guides/constraints/

D02·D05·D06의 실제 다중 품질에서 제약 모델을 확인할 수 있다. D04는 $E$의 적산 모듈을 별도로 확인한다. 둘을 서로 다른 제품의 실측으로 결합하여 하나의 실제 공동 반응 분포를 만들어서는 안 된다. 공동 분포 검증에는 동일한 실험 단위의 짝지어진 품질과 에너지 관측이 필요하다.

### 4.2 지연된 품질 피드백

기존 R2R과 동일하게, run i에서 발생한 품질 결과는 그 도착시각 이후에만 이용한다.

$$
\mathcal A_k=\{i:t_i^{avail}\le\tau_k,\ i\text{ 미처리}\},\quad
\hat b\leftarrow(1-\lambda)\hat b+\lambda(y_i-\hat A u_i),\ i\in\mathcal A_k.
$$

$u_i$는 결과가 나온 원 run의 입력, $\hat A$는 출력 단위/입력 단위의 응답 이득, $\hat b$ 출력 단위의 편향, $\lambda$ 무차원 갱신 이득(0<λ≤1). 이 식은 단순 지연 처리용 후보이고 역순 도착이나 급변에 대한 일반적인 안정 보증이 아니다. 지연이 일정하거나 변동할 때 별도로 시험한다. 근거: Wang, He, Qin, Bode, Purdy (2005), IEEE Transactions on Semiconductor Manufacturing 18(2), 309–319,
https://doi.org/10.1109/TSM.2005.846819
Good & Qin (2011), Industrial & Engineering Chemistry Research 50(3), 1400–1409,
https://doi.org/10.1021/ie1008053

PC-Gym/Industrial Benchmark에서 관측 도착 래퍼를 적용하고 실제 미래 품질을 정책에서 가린 상태로 비교한다. BOSCH·CNC에서 타임스탬프/ID 기반 결합을 연구하되 실제 도착 지연이 관측되지 않았다면 지연 값을 합성 스트레스 조건으로만 추가한다. https://github.com/MaximilianB2/pc-gym ; https://arxiv.org/abs/1709.09480 ; https://zenodo.org/records/17122442 ; https://data.mendeley.com/datasets/gtvvwmz7r7/2

### 4.3 전력과 양품 분모의 검증

계측된 전력 $P_m(t)$ W를 고정된 경계 $m$에서 적산한다. 시간이 초일 때:

$$
E_m=\frac{\int_{t_0}^{t_1}P_m(t)dt}{3.6\times10^6}\quad[\mathrm{kWh}],\qquad
E=\sum_m E_m
$$

서로 중복되지 않는 계측 경계만 합한다. 열량, RF 출력, 모터 전류, 실시간 출력 %, 연료나 유틸리티 사용량은 단위와 환산계수 없이 전기 kWh에 합산하지 않는다. CNC 실제 관측과 NIST 광출력 사례의 차이를 참조한다.
https://data.mendeley.com/datasets/gtvvwmz7r7/2
https://www.nist.gov/ambench/amb2018-02-description
기준선 및 에너지 성과지표의 권위 있는 참고: ISO 50006:2023.
https://www.iso.org/standard/79367.html

고유 제품 i에 대해 필수 검사 집합 $J_i$와 결과 완료 여부를 사용한다.

$$
I_i=\mathbf 1[\text{모든 필수 검사 완료 및 합격, }\forall j\in J_i:L_{ij}\le y_{ij}\le U_{ij}],
$$
$$
N_{good}=\sum_i I_i,\quad e_{good}=E/N_{good},\quad
q_{OOS}=N_{fail}/N_{tested}.
$$

$N_{tested}$는 필수 검사 완료 고유 제품 수, $N_{fail}$은 그중 규격 이탈 고유 제품 수. $N_{good}=0$이면 $e_{good}$는 정의되지 않으므로 실패 또는 판정 불가로 기록한다. $N_{tested}=0$도 OOS 미정의다. 다음 지표를 함께 기록한다.

$$
q_{unknown}=(N_{pending}+N_{uninspected})/N_{eligible},\quad
Y=N_{good}/N_{eligible},\quad G=N_{good}/T_{obs}.
$$

$N_{eligible}$은 고정된 관측 코호트의 진입 제품 수, $N_{pending},N_{uninspected}$는 서로 배타적 미완료/미검사 제품 수, $T_{obs}$는 관측기간 h. 폐기 또는 미생산 수와 재작업 에너지를 별도 기록하고 제품 코호트 경계를 사전에 고정한다. 종료시점 검사 대기분을 합격으로 바꾸거나 이탈이 많은 제품을 검사에서 제외하지 않는다. 양품당 에너지의 분모에는 한 제품을 한 번만 세며 에너지는 불량과 재작업까지 포함한 공통 경계를 유지한다. 수식은 ISO 성과지표와 공개 자료의 품질/에너지 관측 경계를 참고한 AMS 제안이다. https://www.iso.org/standard/79367.html ; https://doi.org/10.3390/polym15040845 ; https://doi.org/10.1007/s10845-026-02905-4

## 5. 실제 측정 표를 사용한 재현 가능한 비교 — NIST AM Bench 2018

### 5.1 시험의 질문과 한계

**질문:** 실측 품질의 소수 개발 표본에서 합격한 후보 중 에너지가 가장 작은 후보를 선택하면 별도 관측에서도 기준보다 합격 작업당 에너지가 작아지는가?

이 시험은 기존 F105의 가상 EWMA 수치와 달리 NIST 공식 단면 표에 기록된 실제 형상 관측을 사용한다. 단, 에너지 항목은 AMMT 보정 광출력에서 계산한 이상화된 자국당 전달 에너지로서, 시설 전기에너지 실측이 아니다. 형상 허용규격은 연구자가 가정한 대역이고 실제 고객 규격이 아니다. 개발/홀드아웃을 자료를 열어 본 뒤 정의했으므로 사전 등록된 블라인드 시험이라고 부르지 않는다. 이는 작은 재현 예제이며 채택 실험으로는 불충분하다. 출처:
https://www.nist.gov/ambench/chal-amb2018-02-mp-xsection
https://www.nist.gov/ambench/amb2018-02-description

### 5.2 원자료 및 에너지 정의

NIST의 실제 폭·깊이 표(AMMT). 출처 표시: NIST AM Bench, 위 공식 URL; 본 보고서는 표를 가공하고 추가적인 가정·계산을 수행하였다. NIST 원자료 또는 기관의 공식 합격 판정이 아니다.
https://www.nist.gov/open/license

| 조건 | 자국 ID | 폭 µm | 깊이 µm | 본 시험 분할 |
|---|---:|---:|---:|---|
| A | 5 | 144.0 | 44.4 | 평가 |
| A | 6 | 151.3 | 41.0 | 평가 |
| A | 7 | 148.5 | 42.1 | 개발 |
| B | 8 | 116.4 | 38.2 | 평가 |
| B | 9 | 129.1 | 34.8 | 평가 |
| B | 10 | 124.9 | 34.9 | 개발 |
| C | 1 | 104.4 | 29.0 | 평가 |
| C | 2 | 107.7 | 29.2 | 평가 |
| C | 3 | 106.6 | 30.0 | 평가 |
| C | 4 | 105.4 | 30.2 | 개발 |

가정한 연구용 품질 허용대역은 폭 [120,155] µm, 깊이 [33,47] µm이다. 출처에서 승인된 규격 not found이므로 본 보고서의 시험 fixture로만 사용한다. 레이저 스캔 속도 $v$ [mm/s], 자국 길이 $L=16$ mm, 보정 광출력 $P$ [W=J/s]에 대해

$$
t=L/v,\quad E_{\mathrm{opt}}=Pt=PL/v\quad[\mathrm{J/track}].
$$

실제 전체 전기에너지 $E_{electric}$는 전원 효율, 대기/냉각 및 보조설비 등의 측정 없이는 $E_{\mathrm{opt}}$에서 구할 수 없다. 이 모델은 일정 보정 출력과 일정 주행 속도를 가정한 계산값이다. 가감속 구간이나 스캔 전후 동작의 적산은 not found. 원래 조건 및 출력값은 NIST 실험 설명에서 취했다.

- 기준: A, 고정.
- 개발: A7, B10, C4만 정책에 제공.
- 선택법: 개발 자국이 가정한 두 개 대역을 모두 만족한 조건 중 자국당 광에너지가 가장 작은 조건.
- 평가: 남겨 둔 A5, A6, B8, B9와 스트레스 비교 C1, C2, C3.
- 판정: 후보의 양품당 광에너지 추정량이 기준보다 줄고 OOS가 악화하지 않아야 성공. 검사 항목 하나라도 대역 밖이면 실패. 실증 규모가 작은 이 예제의 판정은 단순 결정 규칙이며 통계적 유의성 판정이 아니다.

### 5.3 코드 — 이 채팅에서 실제 실행한 계산

표준 Python으로 실행할 수 있으며 외부 라이브러리를 사용하지 않는다. 원자료 행과 단위를 위 표 그대로 기입했다. 가정 및 분할을 변경하면 결과가 바뀔 수 있다.

~~~python
# Data source:
# https://www.nist.gov/ambench/chal-amb2018-02-mp-xsection
# https://www.nist.gov/ambench/amb2018-02-description
# NIST data transcribed; acceptance window and split added by this report.
# P is corrected optical power, not measured machine electricity.
D = {
    "A": (137.9, 400, [
        (5, 144.0, 44.4), (6, 151.3, 41.0), (7, 148.5, 42.1)
    ]),
    "B": (179.2, 800, [
        (8, 116.4, 38.2), (9, 129.1, 34.8), (10, 124.9, 34.9)
    ]),
    "C": (179.2, 1200, [
        (1, 104.4, 29.0), (2, 107.7, 29.2),
        (3, 106.6, 30.0), (4, 105.4, 30.2)
    ]),
}
L = 16  # mm
ok = lambda row: 120 <= row[1] <= 155 and 33 <= row[2] <= 47

# Last row of each condition is development only.
feasible = [k for k, (p, v, rows) in D.items() if ok(rows[-1])]
candidate = min(feasible, key=lambda k: L * D[k][0] / D[k][1])

for k in ["A", candidate, "C"]:
    p, v, rows = D[k]
    test = rows[:-1]  # evaluation-only rows
    n = len(test)
    good = sum(map(ok, test))
    E = n * L * p / v
    print(k, n, good, E, E/good if good else None, (n-good)/n)
~~~

### 5.4 결과

개발 표본:

| 조건 | 개발 자국 | 대역 만족 | 광에너지 추정 J/자국 |
|---|---:|---|---:|
| A | 7 | 예 | 5.516000 |
| B | 10 | 예 | 3.584000 |
| C | 4 | 아니오 | 2.389333 |

정책은 B를 선택한다.

평가 표본:

| 팔 | 평가 자국 수 | 합격 수 | OOS 수/평가 수 | 총 광에너지 추정 J | 합격 자국당 J |
|---|---:|---:|---:|---:|---:|
| A 기준 | 2 | 2 | 0/2 (0%) | 11.032 | 5.516 |
| B 선택 | 2 | 1 | 1/2 (50%) | 7.168 | 7.168 |
| C 스트레스 대조 | 3 | 0 | 3/3 (100%) | 7.168 | 미정의 |

B/A 총량 비 $7.168/11.032\simeq0.64975$, 약 35.03% 감소. 반면 합격 자국당 비 $7.168/5.516\simeq1.29949$, 약 29.95% 증가. OOS 차이는 +50 percentage points. 이러한 결과는 위 원자료·가정·코드에 따른 산술 결과이며 NIST가 발표한 정책 성능 결과가 아니다.

왜 실패했는가? B8의 폭 116.4 µm는 가정한 하한 120 µm를 충족하지 않는다. A와 B의 합격률 분모는 각 2개뿐이며 통계적 독립성과 생산 현장 재현성을 보장하지 못한다. C는 에너지 추정량이 가장 낮아도 합격이 한 건도 없으므로 후보로 유효하지 않다. $N_{good}=0$을 0 J/양품으로 표시하면 완전히 잘못된 순위가 만들어진다.

일반적인 산술 조건: $E_A,E_B,N_{good,A},N_{good,B}>0$일 때 $e_B<e_A$와 $N_{good,B}/N_{good,A}>E_B/E_A$는 동치다. 따라서 일정 비율의 총 에너지 감소만으로 합격 작업당 에너지 감소를 추론할 수 없다. 이 관계는 위 지표 정의에서 직접 도출된다.

### 5.5 무엇을 반증했으며 무엇을 반증하지 못했는가

**반증한 것:** 이 작은 고정 데이터·가정에서 개발 표본 한 개만 보고 고른 최소 광에너지 조건 B는 별도 평가 행에서 기준 A를 이기지 못했다. 품질 대역과 에너지 둘을 독립 확인해야 한다.

**반증하지 못한 것:** 모든 대역 최적화 방법, NIST의 실험 목적, AMMT의 실생산 능력, 다른 물리 모델 및 실제 반도체의 전기 kWh/양품. 서로 다른 조건의 관측이므로 정책 적용 전후의 완전한 개입 대조 시험으로 일반화하지 않는다. 평가 행은 이미 열람했으므로 후속 모델 개발에 사용하면 새로운 미사용 자료를 따로 확보해야 한다.

통계적 주의: 독립 Bernoulli 시험에서 실패 0/n의 단측 정확 상한은 $1-\alpha^{1/n}$이다(이항확률 $(1-p)^n=\alpha$의 역산). n=2에서 α=0.05일 경우 상한은 약 77.6%이다. 본 예제처럼 같은 시험판의 자국이 독립인지 불명확하면 이 계산조차 공식 추론에 사용할 수 없다. 희소 불량의 검출력을 사전에 설계한다. 근거: NIST 통계 핸드북의 비율 신뢰구간 설명
https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm
및 NIST AM Bench의 시험판 조건
https://www.nist.gov/ambench/amb2018-02-description

## 6. TAKT에 편입할 재현 시험 설계

다음은 조사 결과를 바탕으로 한 신규 시험 설계이며 실제 시스템 코드 수정, 원시 파일 대량 취득, 소프트웨어 실행 또는 실설비 시험까지 수행한 것이 아니다.

### 6.1 자료 라이브러리와 단계별 채점

| 시험 ID | 자료 | 판정 단위 | 측정량/실패 조건 |
|---|---|---|---|
| R1 | D01 BOSCH | wafer/run/lot | 실측 두께·식각량 예측 오차, 미사용 lot의 예측구간 coverage |
| R2 | D02/D03 AM Bench | 자국/독립 조건 | 입력에 따른 폭/깊이·안전범위, 낮은 광에너지 후보의 OOS |
| R3 | D04 CNC | 가공 run | 전력 적산 오차, 단위·시각 연결, 신호 결측에 따른 실패 |
| R4 | D05/D06 | 시험편/설정 블록 | 조절값-접합강도·형상·다중 품질 예측 |
| R5 | D07 SECOM | 고유 wafer/관측 | 진단 불균형·결측 처리, 추천 효과 점수와 분리 |
| R6 | S01/S02 | episode/seed | 지연, 제약 위반, 상태 전환, 응답 시간 |
| R7 | S03 Olympus | 초기 상태/쿼리 예산 | regret, 유효 후보 선택률, 무효 추천 및 보류 |
| R8 | 자체 TAKT 실측/검증된 시뮬레이터 | 고유 생산 코호트/시드 짝 | 실제 에너지와 최종 합불, 생산량, 비용, WIP; 공개 실측 일치 자료는 not found |

출처: https://zenodo.org/records/17122442 ; https://www.nist.gov/ambench/benchmark-test-data ; https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results ; https://data.mendeley.com/datasets/gtvvwmz7r7/2 ; https://data.mendeley.com/datasets/rwh8kjzdch/2 ; https://data.mendeley.com/datasets/z9w23xvhbt/1 ; https://archive-beta.ics.uci.edu/dataset/179/secom ; https://github.com/MaximilianB2/pc-gym ; https://github.com/siemens/industrialbenchmark ; https://github.com/the-matter-lab/olympus

단계별 승인 근거를 합산 점수로 덮지 않는다. R1의 물리 정확도와 R7의 탐색 성능을 통과하더라도 R8의 실제 에너지-양품 동시 검증은 별도다.

### 6.2 현재 기준과 팔 구성

- A: 현재 AMS 및 활성화된 조절/정비 정책. 물리적으로 안전한 유지 행동을 원칙적으로 포함한다.
- B: 동일한 진단 입력과 승인된 레버 후보에 대해 중앙 목표 추종.
- C: 동일 입력으로 허용대역·에너지·품질 위험을 함께 고려하는 제한 탐색.
- O: 오프라인 전수 또는 충분히 촘촘한 feasible 후보 탐색; 실시간 채택 팔이 아니라 후보 선택의 성능 상한 비교.
- 선택적으로 정답 설비를 제공하는 oracle 진단 팔은 효과 분석에만 사용한다. 사용자 제공 내부 결과의 5/5 유지보수 해소가 온라인 설비 진단 성공을 의미하지 않음을 구분한다.

모든 팔에서 승인 범위, 제품의 합격 규격, 전력 측정 경계, 시작 상태, 교란/수요/재료, 시간 예산, 고유 제품 코호트 및 평가 시점은 동일하게 둔다. 쌍별 seed의 초기값뿐 아니라 사건·장비별 난수 소비를 대응시킨다. Glasserman & Yao (1992), Management Science 38(6), 884–908, CRN의 조건에 관한 원저:
https://doi.org/10.1287/mnsc.38.6.884
https://business.columbia.edu/faculty/research/some-guidelines-and-guarantees-common-random-numbers
이는 분산 감소의 일반적 도구이지 모든 정책 쌍에서 양의 공분산을 보장하지 않는다.

기존 성과의 분모는 유지한다. 추가로 실행 가능 사건 수, 후보가 실제 정밀 검증된 사건 수, 물리 해소·경제 통과의 별도 수, 미관측 결과 수, 시간 초과 수를 기록한다. 자연 종료 사건에 동일한 종료시간을 얻었으면 조치 효과를 0으로 기록하는 것을 제안한다.

### 6.3 데이터 분할·미사용 사례·누락 처리

1. 데이터 원본 및 버전 manifest를 동결한다. 데이터 취득 가능 여부 및 라이선스 확인이 실패하면 그 자료의 판정을 접근 불가로 기록한다.
2. 전체 run 단위 개발 분할을 만든다. 동일 웨이퍼/lot의 센서 행을 무작위로 섞어 학습과 검증에 넣지 않는다.
3. 개발에서만 계수, 대역, 가드밴드, 후보 생성, 지연 처리 및 fallback을 선택한다. 실제 품질 규격이 없는 자료는 대리지표라고 명시한다.
4. 다른 날짜/배치 또는 재료/장비를 별도 홀드아웃으로 봉인한다. 의도적으로 승인 운전범위 경계 및 장시간 지연·급변을 포함한다. 2018/2022 AM Bench는 재료가 다른 전이 시험으로 분류한다.
5. 검증 중 원인/결과를 열람한 사례는 더 이상 독립 미사용 자료로 부르지 않는다. 개발에 추가했다면 새 평가 사례를 확보한다.
6. 제품 폐기·미검사·모델 실행 실패·후속 품질 누락은 별도 상태로 남긴다. 알려진 결측을 모두 정상으로 처리하지 않는다. energy-good 분모가 0인 경우 수치를 0으로 대체하지 않는다.

이 절차의 실측 확인 근거: NIST/SEMATECH 확인 실험 지침
https://itl.nist.gov/div898/handbook/pri/section4/pri46.htm
실제 다수 계측 단위 및 조건:
https://zenodo.org/records/17122442
https://www.nist.gov/ambench/amb2018-02-description
코드 검증 근거:
https://github.com/MaximilianB2/pc-gym
https://arxiv.org/abs/2010.04153

### 6.4 판정 계약 및 반증 조건

쌍 s의 지표 차이:

$$
D_{e,s}=e_{good,C,s}-e_{good,A,s},\quad
D_{q,s}=q_{OOS,C,s}-q_{OOS,A,s},\quad
D_{g,s}=G_{C,s}-G_{A,s}.
$$

$D_e$ kWh/양품, $D_q$ 비율(percentage points는 ×100), $D_g$ 양품/h. 적절한 독립 쌍 및 근사 조건을 만족할 때 평균 차이의 쌍 t 구간:

$$
\bar D\pm t_{1-\alpha/2,n-1}s_D/\sqrt n.
$$

$n$은 독립 시드 짝/블록 수, $s_D$ 차이의 표본 표준편차, $t$는 Student t 분위수. 희소 불량 및 작은 n에서는 정확 이항/적합한 블록 추론을 따로 검토한다. 0을 포함하는 구간은 동등성이 증명되었다는 의미가 아니다. 출처: NIST
https://itl.nist.gov/div898/handbook/prc/section3/prc312.htm

제안하는 승격 계약(실제 수치 not found):
$UCB(D_e)<-\delta_e$ (최소 절약),
$UCB(D_q)\le\delta_q$ (품질 비열등),
$LCB(D_g)\ge-\delta_g$ (처리량 비열등),
신규 안전·승인 위반 0, 미검사 및 WIP 한도 충족, 정밀 의사결정 시간 120초 이내. $\delta_e,\delta_q,\delta_g$는 사전에 승인할 margin이며 각각 해당 지표의 단위를 가진다. 실제 사업 기준과 필요한 표본 수는 not found. 다중 판정에서 요구되는 신뢰수준은 사전 정의한다.

| 결과 | 판단 |
|---|---|
| 총 에너지는 낮지만 실제 양품당 에너지 증가 또는 허용 이상 OOS 증가 | 후보 실패; §5의 실측 형상 대리지표에서 이미 예시 확인 |
| 학습 구간에서는 좋지만 미사용 lot/새 물리 조건에서 예측 제약 위반 | 모델 전이/가드밴드 실패 |
| 센서 오차·품질 지연으로 제약 위반, 불가능한 입력 생성 | 자동 조절 적용 중지, 가용성 및 정보 시각부터 교정 |
| 허용대역 만족이 예측되나 정밀 물리 실행이 재현되지 않음 | 후보 선택 또는 물리 모델 실패 |
| 검사 미완료가 증가하거나 처리량을 희생해 수치가 개선됨 | 비교 무효 또는 계약 실패 |
| 가용 레버가 없거나 120초 예산 초과 | 추천 보류; 해결로 기록하지 않음 |
| 정답 설비/원인이 주어질 때만 성공 | 진단 병목과 제어 선택 병목 분리, 제품 개선 주장 불가 |
| 신뢰구간이 개선/비열등 기준을 구분 못 함 | 미확정; 추가 독립 검증 필요 |

표의 판정은 본 연구의 제안이다. 관련 근거는 지연 안정성 연구 https://doi.org/10.1021/ie1008053 ; NIST 확인실험 https://itl.nist.gov/div898/handbook/pri/section4/pri46.htm ; 실제 제조 결과 https://www.nist.gov/ambench/chal-amb2018-02-mp-xsection ; 에너지 성과지표 https://www.iso.org/standard/79367.html 이다.

### 6.5 79초 병목에 맞춘 벤치마크 실행 전략

현재 약 79초 what-if를 무조건 여러 번 돌리는 방법은 120초 제한에 맞지 않는다(사용자 측정, 외부 공개 URL 없음). 제안하는 분리:

- 오프라인: 현재 모델과 공통 물리 엔진의 저장·복원 상태에서 승인된 입력 후보를 탐색하여 물리적 후보 표를 만든다. 저장/복원 동등성, seed 대응, 실측 오차를 먼저 검증한다.
- 온라인: 승인·현재 상태·정비 충돌·고장과 레버의 연결 여부로 가능한 입력 집합을 좁힌 뒤, 저비용 응답/위험 추정으로 1회 정밀 평가에 넣을 후보를 선택한다. 단순히 PCA 상위 센서나 정답 설비 순위를 조절값의 효과 순위로 치환하지 않는다.
- 모델이 확신하지 못하거나 feasible set이 비면 유지/보류 사유를 출력한다. 레버가 없던 소모품 및 짧은 사건은 제어 탐색의 실패를 숨기기 위한 평가 제외가 아니라 별도 분모로 남긴다.
- 정밀 what-if로 baseline을 재사용한다면 초기 스냅샷·외생 사건·레시피/시드·모델 버전 동일성을 검증해야 한다. 전체 episode의 시간을 측정하여 최적화 오버헤드, 데이터 접근, replay 및 화면 표시를 포함한다.

기술적 시험 기반: Olympus의 제한된 실험 예산 https://arxiv.org/abs/2010.04153 ; Siemens Benchmark의 시간 의존성 https://arxiv.org/abs/1709.09480 ; PC-Gym의 제약환경 https://maximilianb2.github.io/pc-gym/guides/constraints/ . 현재 프로젝트에서 1회 정밀 평가로 양품당 전력이 실제 얼마나 감소할지는 not found.

## 7. 전이 가능 범위, 미발견 자료 및 실제 도입 우선순위

### 7.1 확립된 것, 일반 실무, 검증되지 않은 것

| 판정 | 내용 |
|---|---|
| 확립된 공개 사실 | NIST의 여러 출력/속도 조건에서 실제 용융 형상이 계측됨; BOSCH의 실험 및 센서 데이터가 기록됨; 여러 제조 자료와 MIT/Apache 공개 제어 코드가 존재함 |
| 특정 조건의 실측 | NIST의 IN625·AMMT 137.9/179.2 W, 400/800/1200 mm/s, 폭·깊이 표; BOSCH OES 185~884 nm 및 25 Hz 등; 적층 제조 실험의 실제 강도/에너지 보고값 |
| 일반적인 시험 관행 | 실험 입력·출력 구분, 학습/확인 시험, 측정 경계·단위 명시, 고유 제품 기준 평가; NIST DOE/ISO 지침을 참고 |
| 이번 보고서에서 반증한 제안 | 개발 자국 1개씩으로 최소 광출력을 고른 조건이 별도 평가 표의 합격 작업당 에너지 및 OOS를 개선한다는 단순 선택법 |
| 검증되지 않은 일반화 | 타 산업 물리계수를 반도체 12단계에 전용, PC-Gym 보상을 전기에너지로 변환, OES/전류를 전력으로 간주, 시험편 평균을 개별 OOS로 환산, AMS 전체 해결률 개선 추정 |

공개 사실과 수치: https://www.nist.gov/ambench/amb2018-02-description ; https://www.nist.gov/ambench/chal-amb2018-02-mp-xsection ; https://zenodo.org/records/17122442 ; https://doi.org/10.3390/polym15040845 ; https://github.com/MaximilianB2/pc-gym ; https://github.com/siemens/industrialbenchmark . 시험 관행: https://itl.nist.gov/div898/handbook/pri/section4/pri46.htm ; https://www.iso.org/standard/79367.html .

### 7.2 자료별 전이 조건

- D01 식각: 같은 챔버/센서 스펙트럼 교정, 레시피와 물리 계측 기준, 웨이퍼 재료/마스크, 조건화·정비 상태를 확인한다. 다른 플라즈마 장비로 계수 전이는 별도 시험.
- D02/D03: 소재 IN625/IN718, 광학 출력 보정, 빔 형상, 주사 속도, 분말 유무, 열 경계·측정 불확실성을 구분한다. 목표값 선택 로직만 가져오고 반도체 식각 수치로 옮기지 않는다.
- D04: 전력 신호가 어느 물리 경계에서 측정되었는지, 기계 축별 또는 전체 입력인지 확인한다. 샘플 적산 방식만 공통화한다.
- D05/D06: 시험편 소재, 공구/전극 형상, 작업의 반복 및 실제 검사법을 유지한다. 반도체 접합의 물리계수를 대신하지 않는다.
- S01~S03: 환경 버전과 초기 상태, 난수, 지연, 행동 해상도, 제약 정의, reward의 단위를 고정한다. 합성 benchmark 통과는 실제 현장 인과효과 검증과 구분한다.

근거 URL: https://zenodo.org/records/17122442 ; https://www.nist.gov/ambench/amb2018-02-description ; https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results ; https://data.mendeley.com/datasets/gtvvwmz7r7/2 ; https://data.mendeley.com/datasets/rwh8kjzdch/2 ; https://data.mendeley.com/datasets/z9w23xvhbt/1 ; https://github.com/MaximilianB2/pc-gym ; https://github.com/siemens/industrialbenchmark ; https://github.com/the-matter-lab/olympus

### 7.3 미발견 목록

| 요구 근거 | 조사 결과 |
|---|---|
| 실제 반도체 생산라인의 목표값 개입, 실시간 정보와 지연, 설비/유틸리티 전력, 제품별 최종 합불을 포함한 공개 대조 원자료 | not found |
| TAKT 12단계 실제 승인 입력 범위와 가드밴드, 비용 계수, 지연 분포, 최종 제품 규격 | not found |
| 원시 BOSCH NetCDF 전체 다운로드와 파일별 해시 검증, 실제 에너지/도착시각 | not found |
| NIST AM Bench에서 전체 설비 전기 실측 및 승인 제품 합불 | not found |
| AM-QED 공개 raw 파일과 코드의 데이터 라이선스 | not found; 저자 요청형 |
| 사출 데이터 23684263의 현재 파일 접근 및 라이선스 확인 | not found; 엠바고 종료 표시 2027-12-31 |
| 공개 코드의 본 채팅 내 설치 성공 및 runtime 성능 | not found; 실행하지 않음 |
| 우리 생산 환경에서의 R2R/EMPC 양품당 전기 개선률 및 AMS 해결률 상승폭 | not found |

검색 범위는 반도체 식각, 공개 제조 DOE/실측 에너지·품질, 공정 제어 벤치마크, 제한 예산 실험 최적화, NIST 자료 및 데이터 저장소다. 본 보고서의 결론은 확인한 공개 원문/메타데이터에 한정되며 인터넷 전체에 그러한 자료가 존재하지 않는다는 주장으로 읽지 않는다.

### 7.4 재현 패키지에 실제로 넣을 순서

1단계: D02의 공개 표와 §5 Python을 단위 테스트로 편입(광학 에너지라는 별도 단위 경계, 가정한 규격 및 사후 홀드아웃을 명시). D07은 진단 데이터로만 사용한다. 2단계: D01의 스키마 및 파일 접근 재확인, D04의 전력 적산기와 D05/D06의 실측 다중 응답 예측기. 3단계: S01/S02/S03을 버전 고정하여 지연·제약·query budget 테스트에 사용한다. 4단계: D09의 데이터를 저자에게 요청하고 D11 공개 시점을 이후 별도 확인하며, 실제 에너지-품질 공동 측정이 있는 현장 실험을 자체 설계한다.

오픈소스 환경을 제품 코드에 병합하라고 확정하는 것이 아니라 검증기 또는 독립 어댑터 후보로 제안한다. 파일별 원천 라이선스 및 사용 목적을 확인한 다음 통합한다.

## 8. 최종 권고 — 이번 시각이 우리 사례를 바꾸는 것

| 우리 사례에서 바꿀 점 | 지지하는 원자료/코드/표준 URL |
|---|---|
| 식각 모델의 실제 센서→품질 검증을 최우선 확보하되 조건화 효과·가용 시각·결측을 구분 | https://zenodo.org/records/17122442 ; https://www.bibliothek.tu-chemnitz.de/uni_biblio/frontdoor.php?la=de&source_opus=42040 |
| 최소 총 에너지 후보가 실제 합격 작업당 에너지까지 낮추는지 별도 홀드아웃에서 검사 | https://www.nist.gov/ambench/chal-amb2018-02-mp-xsection ; https://www.nist.gov/ambench/amb2018-02-description ; https://www.iso.org/standard/79367.html |
| 실측 전력 적산기 및 품질 반응 모델을 각각 독립적으로 검증하고 공동 관측이 없으면 공동 개선을 주장하지 않음 | https://data.mendeley.com/datasets/gtvvwmz7r7/2 ; https://data.mendeley.com/datasets/rwh8kjzdch/2 ; https://data.mendeley.com/datasets/z9w23xvhbt/1 |
| 진단 데이터와 개입 효과 데이터를 분리; 반도체라는 이유만으로 익명 센서에서 레버 효과 추정 금지 | https://archive-beta.ics.uci.edu/dataset/179/secom ; https://zenodo.org/records/17122442 |
| 제약대역, 지연 관측, 상태 변화, 보류 정책을 버전 고정된 환경에서 재현 | https://github.com/MaximilianB2/pc-gym ; https://maximilianb2.github.io/pc-gym/guides/constraints/ ; https://github.com/siemens/industrialbenchmark |
| 79초의 정밀 평가 예산 때문에 오프라인 oracle 및 제한 query의 탐색 효율을 분리 채점 | https://github.com/the-matter-lab/olympus ; https://doi.org/10.1088/2632-2153/abedc8 |
| 실제 에너지·품질 동시 관측 후보는 권리를 확인하고 요청형/엠바고를 공개 다운로드로 세지 않음 | https://doi.org/10.1007/s10845-026-02905-4 ; https://zenodo.org/records/23684263 |
| 실제 채택은 동일 기준판과 독립 홀드아웃, 양품당 kWh와 OOS·처리량·미검사율 공동 판정 | https://itl.nist.gov/div898/handbook/pri/section4/pri46.htm ; https://doi.org/10.1287/mnsc.38.6.884 ; https://www.iso.org/standard/79367.html |
