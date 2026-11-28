---
id: S119-webgpt-data
question_id: S119
domain: semiconductor-processes
source: webgpt-data
title: 웨이퍼 프로빙의 접촉 불량과 재검 판정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_PROBE 행의 공정 모델·실측 연결 한계
---
# S119 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S119 보완 연구 보고서 — 웨이퍼 프로브 접촉 가성 불량 모델의 재사용 가능한 검증 자산

- 조사일: 2026-11-29
- 대상: wafer sort / wafer probe에서 간헐적 접촉으로 발생하는 가성 불량(false reject), 재접촉, 지속 전기 결함의 구별.
- 시각: 공개 데이터, 벤치마크 인스턴스, 공개 코드, 재현 패키지, 대회 자료에 한정. Deep Research 미사용.
- 선행 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S119/webgpt.md (master에서 GitHub 플러그인으로 읽음, blob SHA 1a6b84e04a8b68bee3faf8c6545468566d60cdde). 이미 조사된 Holm 접촉식, Broz 1998/2017, Stalnaker 2003, Brophy 2013, Liu 2006/2007, Banke 2010, 재검 최적화 문헌, NIST 일반 계측 가이드는 중복 정리하지 않고 연결 근거로만 활용한다. 아래의 신규 자산은 기존 자료의 수치와 섞지 않는다.
- 근거 표시: **[확립]** 수학·계측의 일반 원리, **[실측]** 특정 실험의 관측, **[관행]** 자료 처리 및 검사 관행, **[미확정]** 검증·일반화·인과 식별이 부족함, **[제안]** 본 연구의 데이터 계약·실험 또는 모델 설계. **not found** = 이번 공개 웹 검색으로 요구 조건을 충족하는 자료를 확인하지 못함. 존재 자체를 부정하는 표현이 아니다.
- 접근 수준: 원문 HTML, PDF 텍스트, 자료 등록 페이지, 다운로드 명세 및 코드 README를 확인했다. 일부 페이지의 재열람, PDF 화면 및 외부 ZIP은 접근 제한이 있었으며, 파일 다운로드 후 수치 재계산이나 물리 검증은 실행하지 않았다. 데이터 라이선스와 코드 라이선스는 별도로 구분한다.
- 가정: 대상은 저주파/DC 저항성 접촉에 민감한 제품의 웨이퍼 검사 단계이며 제품 시험 규격은 고정한다. RF 계측, 웨이퍼 재료 비저항, 패드 손상과 최종 검사 결과는 서로 다른 관측량이다. 조립 이후의 결함을 웨이퍼 검사 당시 진실로 소급하지 않는다. 실제 운전 레시피 및 공정별 허용오차는 제공되지 않았으므로 임의 생산 기본값을 만들지 않는다.

## 0. 핵심 판정: 공개 자료로 무엇을 검증할 수 있는가

**결론: 기존의 고정 다이 진실 상태 + 실제 touchdown(TD)마다 갱신하는 두 접촉 상태 + 전기 시험 관측 모델은 유지할 수 있다. 그러나 공개 자료만으로 접촉 전이 확률 및 진실 양품에 대한 가성 FAIL 확률을 검증 완료 처리할 수 없다.** 이번 추가 조사는 공개 재접촉 측정 데이터와 실제 재현 가능한 계측 불확도 사례, 파일 파싱/재검 정책용 합성 자산을 확보하는 방향이다.

특히 기존 보고서에는 없던 다음 세 종류의 자산을 추천한다.

1. **실제 재접촉 파일:** Ausden 등의 NPL/MPI/Anritsu 계측 데이터는 VNA 포트의 lift/reland 반복 측정을 파일로 제공한다. 공개 ZIP과 CC BY 4.0을 확인했다. RF의 복소 S-parameter 재접촉 변동을 다룰 수 있지만 wafer-sort false reject의 정답 데이터는 아니다. https://zenodo.org/records/22658069
2. **실측 불확도와 반복 측정 표:** NIST의 실리콘 웨이퍼 비저항 gauge study에는 웨이퍼, probe, 일자, 온도, 반복 평균과 SD가 공개돼 있다. 실제 검증 데이터 파이프라인 및 분산 성분 분석의 기준으로 삼을 수 있다. 접촉 자체의 Ω와 비저항 Ω·cm는 단위부터 다르다. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm
3. **재검 및 로그 회귀시험:** tsmap의 합성 retest CSV, STDF/ATDF 샘플, Semi-ATE-STDF 및 PySTDF 등의 파서를 사용한다. 시험 횟수와 고유 die 수, first/last-pass 정책 및 결측 처리 등을 소프트웨어 수준에서 검증할 수 있다. 합성 파일은 물리적 확률의 외부 검증이 아니다. https://wafertools.github.io/tsmap/web/ ; https://github.com/Semi-ATE/STDF ; https://github.com/cmars/pystdf

### 0.1 증거의 층위

| 층위 | 합격 조건 (본 연구 제안) | 이번 조사 판정 |
|---|---|---|
| E0 구현 검증 | 고정 입력 및 알려진 정답에 대해 산술, 이벤트, 파싱, 재현성이 맞음 | 공개 합성 자산과 수학적 정답 인스턴스로 수행 가능, 실제 엔진 실행은 미실시 |
| E1 계측 검증 | 반복성/재현성 및 독립적인 불확도 계산 | NIST 비저항 공개 표를 이용한 독립 계측 소프트웨어 시험 가능 |
| E2 접촉 하위모델 검증 | 실제 접촉 이력과 저항/전기 응답의 실측 | RF 재접촉 파일, 카드 CRES 실험 도표로 일부 가능, DC 전용 식의 RF 적용 금지 |
| E3 제품 검사 검증 | 동일 다이별 반복 TD, 제품 시험 결과, 접촉 진단, 독립 최종 참조, 기기 불확도 | not found |
| E4 공장 정책 검증 | 다른 lot/card에서 false reject, escape, 재검 자원/시간 및 손상까지 재현 | not found |

출처: E0 https://wafertools.github.io/tsmap/web/ ; E1 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; E2 https://zenodo.org/records/22658069 ; https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf . E3/E4는 본 검색 결과에 따른 판정이다.

이 구분은 물리 엔진의 공개 benchmark 통과와 제조 공정 모델의 실증 완료를 구별하기 위한 것으로, 새 물리 정확도 점수를 자의적으로 부여하지 않는다.

## 1. (a) 재사용 관점의 공정 경계 및 데이터 계약

### 1.1 최소 공정 경계

[제안] 웨이퍼의 실제 전기 상태와 장비가 관측한 판정은 별도 저장한다. 원시 사건 단위는 실제 mechanical touchdown, 같은 landing 내 electrical measurement, test-program attempt, clean/card replacement, independent-reference-test이다. 동일 기계 TD에서 여러 site가 검사되어도 한 card TD와 다수 die TD는 별개다. 제품 전기 시험 시도에는 물리적 재접촉이 없을 수 있다.

공개 재사용 근거: NI의 STDF 구현에서는 시도별 결과 레코드와 마지막 재검 결과만 반영하는 요약 레코드를 구별한다. https://www.ni.com/docs/my-MM/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html (기존 보고서 출처, 로그 대조용). IBM의 Akiko F. Balchiunas, 2013, 유럽 특허 EP1769257B1의 Fig.2–5는 두 번의 검사 결과를 좌표 및 sort로 연결하는 예이다. https://patents.google.com/patent/EP1769257B1/en

| 정규화 테이블 | 필요한 필드와 단위 | 공개 자료로 채울 수 있는가 |
|---|---|---|
| specimen | lot, wafer, die x/y, pad/pin, card/site, 재료/stack, 제품 규격 버전 | tsmap 합성 자료의 die/wafer, IBM 예시의 lot·좌표; NIST는 wafer/probe만 |
| contact_event | touchdown_id, parent_event, event_time [s], 실제 lift/reland 여부, 청소 이후 TD [회], OD command/measured [µm], force [N] | RF 자료는 P1/P2 reland 구분; 정확한 TD 시간·OD·힘 전체 이력 not found |
| instrument | calibrated device ID, source current [A], voltage [V], range, compliance, sense 경계, bandwidth [Hz], 온도 [°C 또는 K], 각 불확도 | NIST 비저항 사례의 probe/온도와 불확도; RF 데이터의 교정 방식. 실제 ATE 전체 uncertainty not found |
| electrical_attempt | test_id, attempt_id, touchdown_id, die_id, measured value/unit, limits, PASS/FAIL/INVALID/OPEN, elapsed [s] | 공개 합성 STDF/CSV 가능, 실제 제품의 연속 전압 및 per-TD CRES 동시 자료 not found |
| reference | die_id, independently measured truth, test method, uncertainty, 시점, unknown reason | 요구되는 전체 결합 자료 not found |
| policy | allowed_retries, stop reason, first/last/any-pass 등 규칙, queue/clean/card event | 공개 코드/예시를 이용한 운영 회귀시험 가능 |
| provenance | URL, 파일 경로, 라이선스, 버전/해시, raw/summary/synthetic 구분, 추출 방식 | 공개 자료마다 생성할 연구 메타데이터 |

근거 URL: https://zenodo.org/records/22658069 ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://wafertools.github.io/tsmap/web/ ; https://patents.google.com/patent/EP1769257B1/en ; https://github.com/Semi-ATE/STDF .

### 1.2 물리량의 공통 단위와 변환

[확립/제안] 다음은 자료를 공통 엔진에 연결하기 위한 최소 식이며 기존 보고서의 물리 설명을 재작성하는 목적이 아니다.

$$
R_{\rm path}=\frac{V}{I}, \quad R_c=R_{\rm path}-R_{\rm fixture}-R_{\rm coupon}
$$

$R_c$ [Ω]는 지정 sense 경계에 있는 접촉 저항의 합, $V$ [V], $I$ [A], $R_{\rm fixture},R_{\rm coupon}$ [Ω]는 독립 측정한 경로 기여이다. 측정 전류가 0이거나 compliance 상태라면 관측을 검열/무효로 분리한다. 2개 접촉의 합을 개별 핀 실측으로 바꾸지 않는다. 출처: Keithley, Low Level Measurements Handbook, 7판(기존 보고서의 계측 근거) https://download.tek.com/document/LowLevelHandbook_7Ed.pdf .

$$
o_{p,k}=\max(0,z_{\rm test,k}-z_{\rm first,p,k}),\qquad
r_i=\max(0,A_i-1).
$$

$o_{p,k}$ [µm]는 핀 $p$의 실제 접촉 이후 접근 방향 변위, $z$ [µm]는 동일 축의 위치, $A_i$ [회]는 die $i$의 유효 전기 시험 시도 수, $r_i$ [회/die]는 재검 수다. $r_i$는 실제 lift/reland 수와 동일하다고 간주하지 않는다. 온도는 $T_{\rm chuck,set}$, $T_{\rm chuck,obs}$, $T_{\rm wafer,obs}$로 별도 기록하며 측정 위치/안정화 시점도 보존한다. 측정 가능한 OD/force 예는 Steger 등 2016 slide 8, 실제 생산 로그의 OD와 chuck temperature 필드 예는 Chang 등 2024 §4.2이다. https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf ; https://doi.org/10.3390/electronics13204075

**변환 금지 규칙:** 비저항(Ω·cm)은 접촉저항(Ω)이 아니며, RF S11/S21은 무차원 복소수다. 비저항을 Ω로 바꾸려면 해당 구조의 전류 경로와 기하가 필요하고, S11을 DC 접촉저항으로 바꾸려면 회로·주파수·reference plane·de-embedding에 대한 별도 근거가 필요하다. 따라서 아래 공개 자산은 관측량별 adapter에 연결하며 하나의 CRES 표에 합치지 않는다. 근거: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://catalog.data.gov/dataset/test-scattering-parameter-calibration-data-for-on-wafer-measurements-from-10-mhz-to-110-gh ; https://scikit-rf.org/

## 2. (d) 신규 공개 실측 자산 — 무엇을 다운로드할 것인가

### 2.1 D01 — 반복 lift/reland의 RF 계측 원자료 (가장 유용한 신규 하위 벤치마크)

**저자 및 서지:** Liam Ausden, Nick Ridler, Andrej Rumiantsev, Jon Martens, Xiaobang Shang, 2025, 105th ARFTG Microwave Measurement Conference, pp.1–4, Comparison of Broadband Single-Sweep and Conventional Banded System On-Wafer S-Parameter Measurements up to 220 GHz. DOI https://doi.org/10.1109/ARFTG65332.2025.11168146 ; 논문 공개본 https://zenodo.org/records/17425562 .

**자료 취득 및 명세** (등록 메타데이터 확인, ZIP 미실행):

| 항목 | 값 |
|---|---|
| 데이터 DOI | https://doi.org/10.5281/zenodo.22658069 |
| 취득 위치 | https://zenodo.org/records/22658069 의 data.zip 및 readme.txt |
| 버전 | v1 (등록 화면의 발행일 2025-09-25; 생성 메타데이터는 2026-09-08로 표시됨. 버전·DOI를 우선 기록) |
| 크기 | data.zip 3.1 MB, readme.txt 2.5 kB |
| 공개 체크섬 | data.zip MD5 3580300746156d05dbc5de8957f0b911 |
| 라이선스 | CC BY 4.0 International |
| 실제 관측 | VNA로 측정한 교정된 S2P 파일, multiline TRL |
| 위치 | Main Results/ — 논문 Fig.2–5; Repeatability Assessment/ — Fig.6 |
| 반복 식별 | 파일명 장치 유형·ID, CORR, P1/P2(해당 포트 lift/reland), RA |
| 장치 | 논문 설명: commercial calibration substrate의 CPW attenuator 3개와 load 2개 |
| 조건 | 최대 220 GHz; 단일 sweep 및 banded system 비교 |
| 개별 반복 횟수 및 주파수 그리드 | ZIP 내부 미열람으로 not found |
| VNA별 전체 불확도 예산, OD/온도/전류 로그 | not found |
| 독립 최종 die 판정 | not found (대상 자체가 수동 RF 구조) |

근거: https://zenodo.org/records/22658069 ; https://zenodo.org/records/17425562 . **[실측]** 실제 포트의 재접촉이라는 입력 변화가 파일명에 보존되어 있다는 점에서 기존 공개 도표보다 데이터 재사용성이 높다. 단, 파일을 실제로 추출하고 스키마·반복 수를 확인하기 전에는 포트별 집계 결과를 주장하지 않는다.

[제안] 먼저 고정된 주파수 $f_j$ [Hz]와 동일 장치 $d$ 및 동일 S-parameter $S_{ab}$의 복소수 변화를 비교한다. 기준 측정 $S^{(0)}_{d,ab}(f_j)$와 반복 $S^{(k)}$의 차이로

$$
\delta_{d,k,j}=|S^{(k)}_{d,ab}(f_j)-S^{(0)}_{d,ab}(f_j)|,\quad
E_S=\sqrt{\frac{\sum_{d,k,j}\delta_{d,k,j}^2}{M}}
$$

를 정의한다. $a,b$는 포트 인덱스, $M$은 정확히 정렬한 device × reland × frequency 조합 수, $\delta,E_S$는 무차원. 서로 다른 장치나 포트와 주파수를 무조건 pooling하지 않는다. magnitude를 dB로 비교하려면 $20\log_{10}|S|$를 사용하되 0 근방 제외 규칙을 사전에 정하고 오차 단위는 dB로 바꾼다. 위상 오차는 $\arg(S^{(k)}\overline{S^{(0)}})$ [rad]로 정의할 수 있고 phase wrap을 처리한다. S-parameter 자료의 의미와 처리 도구: https://scikit-rf.readthedocs.io/en/latest/ ; 데이터 자체: https://zenodo.org/records/22658069 .

검증 가능: 파일 파싱, 재접촉 변동량 계산, 포트와 장치별 비교, 반복 측정과 전기적 참조 plane 관리, RF 전용 관측 noise 모델. 검증 불가: wafer sort의 제품 양품/불량, DC CRES 절댓값, $p,q$ 전이율, probe cleaning 효과, 재검으로 인한 escape. **우리의 DC 접촉 모델이 맞았다는 근거로 사용 금지.**

### 2.2 D02 — 공개 웨이퍼 반복 계측 gauge study와 불확도 산술 정답 (NIST)

**서지:** C. M. Croarkin, 2003, NIST/SEMATECH Engineering Statistics Handbook, Chapter 2, Measurement Process Characterization, §2.6.1 및 §2.6.3. 장·서지: https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process . 기존 보고서는 일반 gauge study 방법을 인용했으나 이 절은 실제 데이터와 공개 결과를 별도 채택한다.

| 항목 | 취득·규모 |
|---|---|
| 표/설계 | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm |
| 원본 텍스트 링크 | https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT |
| 관련 불확도 데이터 | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6311.htm |
| 배선 비교 표 | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6312.htm |
| 정답 산술 | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm |
| 명목 설계 | 실리콘 웨이퍼 5개(138–142), probe 5개(1, 281, 283, 2062, 2362), run 2회, 각 run 6일, 일별 중앙 6회 측정 |
| 규모 | 설계상 300개의 wafer×probe×run×day 평균/SD 그룹, 1,800 underlying 측정치에 해당(설계 곱셈; 실제 단건 값은 공개 표에 없고 레코드 수 재계산 미실시) |
| 명목 시편 | 인 도핑 실리콘, 100 Ω·cm level |
| 컬럼 | Run, Wafer, Probe, Month, Day, Op, Temp, Average, Std Dev |
| 공개 라이선스 | NIST 공개 사용 정책 https://www.nist.gov/open/license ; 개별 구판 DAT의 별도 명시 라이선스 not found |
| 파일 바이트수 | not found |
| 실제 TD, OD, 접촉저항, die final label | not found |

**[실측]** NIST가 공개한 오차 예산(§2.6.3.2)에서 표준편차 성분은 반복성 0.0729, 일간 재현성 0.0362, run 간 0.0197, probe #2362 관련 0.0162 (모두 Ω·cm)이며, A형 불확도 계산 사례의 합성 표준불확도는 0.0388 Ω·cm, 확장불확도 0.078 Ω·cm (자유도 42, coverage factor 2.018)이다. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm

[확립/재현 산술] 이 사례의 원문과 동일한 estimand 및 가중치를 사용하는 회귀시험은 다음과 같다.

$$
u=\sqrt{(5/6)s_{\rm day}^2+s_{\rm run}^2+(1/10)s_{\rm probe}^2}
$$

$s_{\rm day}=0.0362,\;s_{\rm run}=0.0197,\;s_{\rm probe}=0.0162$ [Ω·cm]. 원문에서 반복성 성분의 가중치가 0인 것은 그 사례에서 정의한 추정량/예산의 특수성이다. 일반적인 probe 검사 불확도에서 반복성을 0으로 설정하라는 의미가 아니다. 위 산술을 이용하여 원문 반올림에 맞게 $u$와 $U=2.018u$ [Ω·cm]를 재현하도록 단위 테스트한다. 정답은 이미 공개되었으므로 독립 blind 평가가 아니다. 근거: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm .

[제안] 일별 반복 SD를 모아 동일 조건의 분산을 pooling할 때

$$
s_{\rm within}^2=\frac{\sum_g (n_g-1)s_g^2}{\sum_g(n_g-1)}
$$

로 구현한다. $g$는 wafer/probe/run/day 그룹, $n_g=6$인 그룹이 명시된 설계, $s_g$ [Ω·cm], 분모는 유효 그룹의 자유도 합, 결과 [Ω²·cm²]. 실제 6개 raw 관측값이 없이 그룹 평균과 SD만 있는 경우 임의로 6개 시계열을 역생성하여 실측 TD라고 저장하지 않는다. 계측 자료와 설계: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm .

**[확립/한계]** 평균/SD는 접촉의 시간 순서를 보존하지 않는다. 이 자료로 $N_{GB}$와 $N_{BG}$를 세거나 서로 다른 원인의 분산을 자동으로 접촉 간헐성에 귀속할 수 없다. 실제 production probe resistance의 계수로는 채택 금지. 다른 카드의 bias·반복성·일자 성분을 처리하는 공통 계측 엔진 검증에는 적합하다.

### 2.3 D03 — 장기 check standard 시계열: 센서 드리프트와 카드 상태 변동을 혼동하지 않는 검증

**서지:** Croarkin, 2003, NIST/SEMATECH E-Handbook §2.6.2.1–2.6.2.1.1. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc621.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6211.htm .

[실측] 웨이퍼 #137을 check standard로 사용하고 NIST probe #2362로 각 날 중앙의 6회 측정을 집계하는 사례다. 설계 설명은 25일이며, 표의 컬럼에는 일시, 작업자, 습도, probe ID, 온도, 평균, 단기 SD, 자유도가 있다. 날짜별 여러 레코드가 있으므로 25일을 실제 표의 행수라고 해석하지 않는다.

- 취득: 위 §2.6.2.1.1의 데이터 텍스트 다운로드 및 본문 표. NIST Dataplot 데이터 목록의 MPC62.DAT: https://www.itl.nist.gov/div898/software/dataplot/datasets.htm . 개별 파일의 크기/별도 라이선스 표기 not found; NIST 공개 사용 정책 https://www.nist.gov/open/license .
- 규모: 1개 check wafer, 1개 probe, 25일 설계, 측정 평균별 6개 반복; 총 레코드 수와 실제 TD 순번 not found.
- 검증 가능: 센서 안정성 감시, 시간 축으로 정렬한 baseline control chart, 같은 reference에 대한 관측 분산, 교정 이력 관리.
- 검증 불가: OD 반응, 접촉이 실패했던 실제 시도, 제품 결함의 진실, 일별 원시 파형, contact hazard.
- 알려진 제약: 원문의 일별 또는 occasion별 집계는 독립 TD 자료가 아니며 작업자·환경 변화가 기록되어도 접촉 변화만을 고립시키지는 못한다.

[제안] 평가 시 $x_t$는 check standard 평균 [Ω·cm], 학습 기간 평균 $\bar{x}_0$와 예측 SD $s_0$로 $z_t=(x_t-\bar{x}_0)/s_0$ (무차원)를 만들되, 알람 정책은 학습기간에만 고정한다. 장기적 변동의 이상징후를 탐지하는 시험으로 제한하고 contact fault label로 바꾸지 않는다. 근거 데이터: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6211.htm .

### 2.4 D04 — 공개 교정용 Touchstone 파일 (NIST Calnet)

기관: National Institute of Standards and Technology, 2024, Test scattering parameter calibration data for on-wafer measurements from 10 MHz to 110 GHz – Calnet, identifier ark:/88434/mds2-3404. https://data.nist.gov/od/id/mds2-3404 ; 공식 카탈로그 https://catalog.data.gov/dataset/test-scattering-parameter-calibration-data-for-on-wafer-measurements-from-10-mhz-to-110-gh .

| 항목 | 값 |
|---|---|
| 다운로드 | https://data.nist.gov/od/ds/mds2-3404/V2.zip |
| 설명 | https://data.nist.gov/od/ds/mds2-3404/3404_README.txt |
| 라이선스 | 공식 카탈로그 명시 https://www.nist.gov/open/license |
| 크기 | 파일명 열거 기준 14개 Ref_*.s2p (전체 ZIP 바이트수 및 행수 not found) |
| 주파수/형식 | 10 MHz–110 GHz, # GHZ S RI R 50, reference impedance 50 Ω |
| 원자료 종류 | calibration standards 및 관련 전자기 특성 |
| 계측 불확도, TD별 반복 label | 이 자료의 공개 카탈로그에는 not found |
| independent product classification | not found |

[제안] RF 데이터 importer의 단위 변환, 복소수 값, 기준 impedance, calibration fixture 및 주파수 범위 검사를 수행할 독립 정적 입력으로 사용한다. D01과 동일한 기기/제품의 반복 자료라는 가정은 금지. RF 포트 데이터를 DC CRES로 환산하거나 저항 threshold를 직접 추출하지 않는다. 근거: 위 공식 데이터 명세. 파일을 실제로 읽은 결과가 아니므로 계산 성공 여부는 미실행이다.

### 2.5 D05 — DC/저항성 접촉에 더 가까운 장기 수명시험 공개 도표

**서지:** Franz Steger(Texas Instruments), Alessandro Antonioli, Raffaele Vallauri(Technoprobe), 2016, SW Test Workshop, A new approach to low pin count products test found Vertical Probes for to be superior to Cantilever. https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf

[실측/산업 사례] slide 12는 vertical probe의 TD에 따른 저항 산점도와 청소 레시피를 제공한다. 보고된 장기 집계는 250,000 TD에 걸쳐 평균 1.2 Ω, SD 0.06 Ω이다. 동일 slide의 조건은 test OT 80 µm, cleaning interval 35 TD, cleaning OT 85 µm, 상온 1 stroke/고온 2 strokes, MIPOX WA6000 SWE이다. slide 5에는 서로 다른 제품의 최대 시험 온도 25/85/125 °C가 제시되지만 이를 slide 12의 매 점의 실제 온도로 연결할 수 없다. slide 8의 힘-OT 그림은 약 25 µm 이후 비교적 평탄해지는 형상을 나타낸다. slide 13은 서로 다른 probe 구조의 세 핀 저항 분포를 비교한다.

| 취득 | 위치 | 규모 | 라이선스 | 검증 가능 | 공백 |
|---|---|---|---|---|---|
| 위 PDF | slide 8, 12–13 | 발표 집계 250k TD; 개별 raw table의 수 not found | 공개 열람; open-data/재배포 라이선스 not found | 같은 카드/레시피에서 평균·SD, 힘-OT 형태, 저항 분포 차이 | per-pin per-TD 순서, 그림의 점별 표, ATE 측정 불확도, 독립 final classification not found |

수치 출처: https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf#page=12 ; https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf#page=8 ; https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf#page=13 . PDF 텍스트와 도표 설명 확인, slide 12 화면 재열람은 cache miss. 제조사 공동 발표이며 independent peer-reviewed raw dataset에 해당하지 않는다.

**[제안]** 이 자료를 사용한다면 summary-only bench로 등록한다. 관측 저항 $\bar R=1.2$ Ω 및 $s_R=0.06$ Ω에 대해 동일 조건에서 모델의 평균·표준편차를 비교할 수 있는 후보이지만, $250{,}000$을 독립 CRES 표본 수로 사용한 표준오차 계산은 금지한다. 실제 측정 sampling interval과 상관 구조를 알 수 없기 때문이다. 그림을 digitize하더라도 원저자의 라이선스를 확인하고 축·픽셀 오차를 별도 기재한다. OD 80 µm와 35 TD 청소 간격을 타 카드의 권장 기본값으로 전용하지 않는다.

### 2.6 D06 — 재접촉 위치 감지 및 측정 잡음 비교 (RF 실험 원문)

**서지:** F. Mubarak, C. D. Martino, R. Toskovic, G. Rietveld, M. Spirito, Automated Contacting of On-Wafer Devices for RF Testing, CPEM 공개 저자본. 정확한 발표 연도 및 DOI는 본 검색으로 확정하지 못함(not found); Zenodo record 4276095. https://zenodo.org/record/4276095/files/onwafer_contacting_cpem_v06_openaccess.pdf .

[실측] CPW short 표준에 접근하는 GSG probe와 translation stage의 실험. Fig.2는 접근 거리와 reflection coefficient의 변화를, Fig.3은 접촉 감지 통계량을, Fig.4는 자동/수동 probing 반복성 비교를 보여준다. 높이 분해능 0.5 µm, 접근 감지 실험은 10 µm와 2 µm step, 위치별 주파수당 100개 관측, 반복 접촉 실험 10회. 비교 시험은 150 µm pitch probe, 5 µm 접근 step, 1 GHz 접촉 감지, 100 MHz–50 GHz broadband 자동/수동 각 10회이며 저자들은 자동 방식의 측정 SD가 약 1/5로 줄었다고 보고한다. 수치 출처: 위 원문 §II–III. 0.5 µm는 장비 분해능이지 OD 또는 저항의 총 표준불확도가 아니다.

원문의 Eq.(1)의 통계량(그림에서는 phase component를 사용):

$$
d_n=\frac{|g_n-g_{n-1}|}{\sqrt{s_n^2+s_{n-1}^2}}.
$$

$g_n$은 위치 $n$에서 측정한 같은 종류의 reflection quantity(예: phase [rad]), $s_n$은 그 반복값 SD(같은 단위), $d_n$ 무차원. 원문은 threshold 1000의 사례를 제시한다. 이는 RF에서 최초 접촉을 감지하는 통계량이지 DC wafer probe의 제품 FAIL threshold가 아니다. $\sqrt{s_n^2+s_{n-1}^2}$는 위치 간 공분산 무시의 계산으로 해석하며 평균의 표준오차와 혼동하지 않는다. 출처: 위 PDF Eq.(1), Fig.2–4.

취득은 위 PDF; 정확한 파일 크기, 실제 100개씩의 raw Γ table, 공개 executable code 및 데이터 라이선스 not found. 그림으로는 접근 검출 모듈의 사례를 검토할 수 있으나 제품의 가성 불량 판정이나 정상/불량 상태 전이계수는 검증 불가. PDF 화면 열람은 cache miss였으므로 읽은 텍스트의 수치만 기록한다.

### 2.7 D07 — 실제 프로브 OD/chuck temperature/접촉 수가 있는 연구의 재현 패키지 후보

**서지:** Bao Rong Chang, Hsiu-Fen Tsai, Yi-Ru Wu, 2024, Electronics 13(20), 4075, Detection and Prediction of Probe Mark Damage in Wafer Testing. https://doi.org/10.3390/electronics13204075 ; https://www.mdpi.com/2079-9292/13/20/4075 .

이 논문은 우리 문제와 입력은 유사하지만 **출력이 probe mark damage**라는 점이 다르다. §4.2–4.3의 입력에는 누적 접촉 수, OD, chuck temperature, needle tip 높이 관련 값, cleaning 관련 변수 등이 포함된다. 보고된 학습/검증용 자료 규모는 상온 1,452 및 고온 1,261 data points, 별도의 평가 입력은 상온 및 고온 각각 2,000 data points이다. §3.2의 설명 중 첫 문장에서 2,713개를 상온으로 표현한 부분과 뒤의 상온/고온 구분은 일관되지 않으므로 §4.2의 세부 구분을 기록한다.

- 자료 취득 후보: Data Availability Statement의 Sample Code.zip 링크 https://drive.google.com/file/d/1EHHIRz-jZ3UObaXWTb_1FAbvkfhsUA3w/view?usp=sharing . 원 논문 HTML의 검색 색인 본문에서 확인했으며 ZIP 내용은 열람하지 않았다. 원문 직접 재접근 시 HTTP 429가 발생했다.
- ZIP의 실제 크기, 라이선스, 원시 로그 포함 여부, 참조 판정 라벨 방식 및 계측 불확도: not found. 링크에 코드라는 이름이 붙어 있다는 이유로 오픈소스 또는 재현 가능한 전체 원자료로 등재하지 않는다.
- 알려진 제약(논문 §4.6): 일부 장비 로그 결측에 수동 처리가 필요했고 고온 자료가 더 적으며 관찰 기간이 두 달로 제한됨. 동일 product/lot의 train-test 분리가 독립적인지 추가 확인 필요.
- 사용 가능: 물리 damage 부가 모듈을 위한 계측 항목의 후보 및 보조 사례.
- 사용 불가: 실제 지속 전기 결함과 접촉 간헐성 구분, CRES 기반 false reject 확률의 수치 검증. 저자의 damage 예측 성능을 우리 모델의 정확도로 표시하지 않는다.

## 3. (b) 재검 데이터 원장 및 오픈소스: 사용할 자산과 보류 자산

### 3.1 O01 — tsmap/wafermap: 합성 데이터와 재검 정책의 대조 구현

**출처:** Paul Robins, wafertools 프로젝트, 공개 저장소(정식 논문 venue/연도 not found). https://github.com/wafertools/tsmap ; https://github.com/wafertools/wafermap ; https://wafertools.github.io/tsmap/web/ ; https://wafertools.github.io/tsmap/user-guide/ .

| 자산/취득 | 크기·내용 (공식 문서) | 사용 목적 |
|---|---|---|
| tsmap-retest.csv, 웹 페이지의 Try it with sample data | 합성 3 wafers, 일부 다이 반복 probe/회복, 정확한 행·바이트수 not found | 고유 die 수, first/last/any-pass, 재검 집계의 회귀시험 |
| tsmap-sample.stdf / .atdf / .csv / .json / .parquet | 합성 3 wafers, wafer당 약 500 dies, 20 tests | 파일 포맷별 동일 관측 비교 |
| tsmap-validity.csv | 합성 3 wafers, validity limits 및 clamp 사례 | 유효/무효/검열 구분 |
| tsmap-coordless.stdf | 합성 3 wafers, 좌표 없는 die 포함 | 키 결측, 좌표 없는 시도를 안전하게 보류 |
| PVT-LOT-05.zip / splits CSV, repository sample_data | 합성 25 wafers, 5 process corners, 4-site card, 6 parametric/8 functional tests | 다수 세션과 온도·tester 등 메타 조인 시험 |
| scripts/generate_stdf_large.py | 합성 25 wafers, 50 tests, 약 10k dies/wafer, README 기준 341 MB | 파서 메모리·시간 및 처리 중단 복구 스트레스 시험 |

라이선스: tsmap 및 wafermap 코드 MIT (https://github.com/wafertools ; https://github.com/wafertools/wafermap). 개별 샘플 파일에 대한 독립 라이선스 표기 not found; 배포 전에 저장소 LICENSE의 적용 범위를 확인한다. 사용법: 웹 샘플을 내려받거나 저장소를 clone하여 sample_data 및 generator를 활용. 파서 소스는 README에 명시된 packages/parsers/src/parse_stdf.rs 등의 파일과 테스트 코드가 시작점이다. tsmap은 기본적으로 마지막 재검 결과를 선택하는 표시 정책을 제공한다(README). 라이선스 및 명세: https://github.com/wafertools/tsmap ; https://wafertools.github.io/tsmap/web/ .

**[제안]** 대조 도구의 화면 수율을 진실 라벨로 사용하지 않는다. 동일 입력, 동일 bin mapping, 좌표/lot 조합과 retest policy에서 우리 importer와 비교한다. 별도의 손으로 검산한 작은 CSV도 작성하여 두 구현이 같은 오류를 공유하지 않도록 한다. 파서가 동일 landing 전기 반복과 새로운 touchdown을 구별하려면 외부 prober 로그가 필요하며 이 도구만으로 독립 물리 계수는 얻을 수 없다.

### 3.2 O02/O03/O04 — STDF 읽기/쓰기 및 파서의 독립 비교

| 자산, 출처 | 취득, 라이선스 | 기능·크기 | 알려진 제한 / 본 프로젝트 적용 |
|---|---|---|---|
| Tom Hören/Semi-ATE, Semi-ATE-STDF; https://github.com/Semi-ATE/STDF ; https://pypi.org/project/Semi-ATE-STDF/ | pip install Semi-ATE-STDF, MIT | V4, V4-2007 읽기/쓰기, ATDF, gzip/lzma/bz2 등; 전체 소스 크기 not found | README는 V3 deprecated, Memory:2010.1 미구현, PyPI 개발상태 Alpha; 파서 관행 및 vendor 변형을 fixture로 확인할 것 |
| Casey Marshall, PySTDF; https://github.com/cmars/pystdf | clone / 패키지 설치, GPL v2 (README), 독점 제품 배포는 라이선스 별도 검토 | STDF V4의 record event callback, stdf2text 등; 자료/소스 바이트수 not found | 저자가 vendor별 규격 해석 차이를 경고; production parser의 정확도 보장 아님, 독립 비교/내부 개발 검증 후보 |
| Asachoo/pystdf4; https://github.com/Asachoo/pystdf4 | clone, 별도 라이선스 확인 not found | README의 PIR/PRR, PTR, WIR/WRR, RDR 등 레코드 구현표; 소스 크기 not found | MPR/FTR/GDR 미완성 표시; 제품 기능 시험을 포함한 전면 채택 보류. 실제 레코드 지원을 fixture로 검증 |

[관행] NI의 구현 문서는 PIR/PRR/PTR/FTR가 각 재검의 시도별 결과를 보존하는 반면 일부 lot/wafer/bin summary에는 마지막 결과만 포함됨을 명시한다. 따라서 parser API가 반환하는 WIR/WRR/PCR와 시도 레코드의 수가 다르다고 즉시 오류로 판단하지 않고 원본 의미와 구현 규칙을 점검한다. https://www.ni.com/docs/my-MM/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html .

[제안] acceptance fixture에는 동일 (wafer,x,y)의 재검 시도 2개, 다른 wafer의 동일 좌표, 다중 HEAD_NUM/SITE_NUM, 중간 abort, PTR의 invalid/clamp, 마지막 summary와 최초 시도 수의 차이, 좌표 없는 부품, 온도와 시험 프로그램 변경을 포함시킨다. STDF 파일을 소비한 뒤 원본 SHA256 및 byte offset을 남기고 unknown record를 정규화에서 삭제하지 않고 원본과 연결한다. 파서가 지원한다고 표기하지 않은 레코드는 unknown으로 남기는 규칙이 필수다.

### 3.3 O05 — 공개 특허의 retest 행·분모 사례

Akiko F. Balchiunas (IBM), 2013, EP1769257B1, Increase productivity at wafer test using probe retest data analysis. https://patents.google.com/patent/EP1769257B1/en .

- 취득: 원문의 Fig.2(첫 검사), Fig.3(재검), Fig.4(조인 데이터), Fig.5(실패 sort별 재검 요약), Fig.8(회복 자료) 및 본문 설명. 행 단위 파일/정확한 표의 행수/크기 not found.
- 라이선스: 공개 특허 문서 열람 가능; 표의 별도 open-data 또는 코드 라이선스 not found. 구현 코드는 not found; 특허 공개를 오픈소스 허가로 해석하지 않는다.
- 출처의 제약: 원문이 실시 예시임을 명시하고 첫 검사 합격은 재검하지 않는 구조다. 실제 독립 최종 참조 시험이 아니며, 지속 FAIL을 진실 불량으로 가정하는 서술에는 불확실성이 있다. contact fail 외 다른 시험 유발 실패가 포함될 수 있다.
- 사용: first FAIL→retest PASS, 제한적 기능의 category 2 good, no-retest 표시, sort/bin별 분모를 구별하는 원장 예제. 원문 그림의 모든 셀을 디지털화하거나 수치 검산한 것은 아니다.

### 3.4 O06 — 수치 라이브러리 (모델을 검증하는 계산 도구이지 데이터 아님)

| 도구 | 취득 및 라이선스 | 적용·규모 | 한계 |
|---|---|---|---|
| scikit-rf, Alex Arsenovic 및 기여자; https://scikit-rf.org/about ; https://github.com/scikit-rf/scikit-rf | pip install scikit-rf, BSD | RF Touchstone parsing, network/calibration; 코드 크기 not found | RF 계측용; DC 접촉 전이 모델이나 die reference label 제공 안 함 |
| hmmlearn, 기여자 공개 Python 라이브러리; https://github.com/hmmlearn/hmmlearn | pip install hmmlearn, BSD-3-Clause | HMM 기준 계산 및 합성 sequence 학습 시험; 소스 바이트수 not found | 일반 HMM API이지 OD/온도/clean 개입형 wafer-probe 모델의 검증된 구현이 아님 |
| tsmap의 TS/Rust 파서와 wafermap | https://github.com/wafertools/tsmap ; https://github.com/wafertools/wafermap , MIT | 사용자 앱 내 wafer 지도와 재검 비교, 별도 benchmark scripts | 표시상 bin과 물리 진실을 구별해야 함 |

[제안] 공통 물리 엔진에 무조건 모든 라이브러리를 의존성으로 추가할 필요는 없다. TD 전이 행렬 및 forward recursion은 두 상태라면 독립적인 짧은 reference 구현을 만들어 hmmlearn의 고정 transition baseline과 비교할 수 있다. OD·온도 조건에 따라 변하는 전이 행렬, 청소 이벤트, 관측 검열, known truth는 자체 명시적 구현으로 둔다. scikit-rf는 D01/D04용 오프라인 evidence adapter에 제한한다. 실제 실행 환경에서 라이브러리 버전 및 Python 호환성을 잠그고 GPL 코드 배포 조건을 검토한다.

## 4. 공개 벤치마크·대회 중 제외할 자료도 명시

대량 공개 자료라는 이유만으로 적절한 공정의 외부 검증 자산이 되는 것은 아니다. 본 표의 소프트웨어/알고리즘 보조 자료와 직접 접촉 물리 검증을 구별한다.

| 공개 자료 및 서지 | 취득 / 규모 / 라이선스 | 실제 과제 및 제약 | S119 판정 |
|---|---|---|---|
| McCann & Johnston, 2008, SECOM, UCI Machine Learning Repository, DOI https://doi.org/10.24432/C54305 | https://archive.ics.uci.edu/dataset/179/secom ; 1,567 instances, 591 features, 1.9 MB ZIP, CC BY 4.0 | 반도체 공정 센서 분류, NaN과 불필요 변수 포함; per-pin touchdown, OD, CRES, 독립 다이 진실을 갖춘 자료 아님 | AMS의 결측·불균형 처리 보조; S119 물리 보정 제외 |
| Furnari, Vattiato, Allegra, Milotta, Orofino, Rizzo, De Palo, Stanco, 2021, Sensors 21(16), 5465, ST-AWFD; https://doi.org/10.3390/s21165465 | https://github.com/STMicroelectronics/ST-AWFD ; D1 602,108×20, D2 126,795×25 rows/cols; 5,105/1,157 MaterialID, 라이선스 별도 확인 not found | lot-level abnormal label, normalized features/time, 공정 단계 시계열. 원 단위의 CRES·OD 및 반복 die 판정 없음 | 공정 상태 분류 및 lot 단위 split의 보조 |
| Wu, Jang, Chen, 2015, IEEE TSM, Wafer Map Failure Pattern Recognition and Similarity Ranking for Large-Scale Data Sets; https://doi.org/10.1109/TSM.2014.2364237 | https://www.kaggle.com/datasets/qingyi/wm811k-wafer-map ; 811,457 maps, 172,950 labeled로 공개 재현 프로젝트가 보고; mirror별 바이트수 상이, 원 배포 라이선스 미확인(not found) | 공간 bin pattern label; 미라벨 다수, 좌표 grid 자체가 contact vs true defect 원인 참조가 아님. 원본 통계 대조 https://github.com/seunghyun949-dot/wafer-map-defect-classification | map renderer/공간 회귀시험용 후보, contact 모델 보정 제외 |
| Bosch Production Line Performance, 2016, Kaggle 대회 | https://www.kaggle.com/competitions/bosch-production-line-performance/overview ; data https://www.kaggle.com/c/bosch-production-line-performance/data ; 규칙 https://www.kaggle.com/competitions/bosch-production-line-performance/rules ; 공식 data 페이지에서 정확한 다운로드 크기 확인 not found; Subject to Competition Rules | 생산 라인의 부품 실패 분류, MCC metric, 반도체 probe card 연구가 아님 | 불균형 분류 대회 설계 참고에 한정 |

WM-811K의 공개 배포 접근은 가능하더라도 데이터 이용 허가와 안전한 pickle 역직렬화는 별도 검토한다. 오픈소스 map 코드 MIT 라이선스가 원 wafer 데이터의 이용 허가를 자동으로 부여하지 않는다. 근거: https://github.com/wafertools/wafermap ; https://www.kaggle.com/datasets/qingyi/wm811k-wafer-map . 실제 S119 전용 공개 대회(동일 die repeated touchdown + independent reference, OD/temperature/CRES 및 uncertainty 포함)와 leaderboard: **not found**. 따라서 대회 성능 수치로 공정 물리 검증을 대체할 수 없다.

## 5. (b,c) 축약 모델 계수와 공개 자산의 식별 가능성

### 5.1 최소 모델 및 식별식

[제안] 기존 모델 구조를 그대로 두되 검증 데이터의 출처별로 fit 가능한 계수를 제한한다. 실제 touch 순번 $k$, 고정 reference defect $D_i\in\{0,1\}$, 동적 접촉 상태 $C_k\in\{G,B\}$를 사용한다. $D=0$은 규격상 참조 양품이다. 기존 이론 참고: L.R. Rabiner, 1989, Proceedings of the IEEE, https://doi.org/10.1109/5.18626 ; 기존 S119 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S119/webgpt.md .

$$
P_k=\begin{pmatrix}1-p_k&p_k\\q_k&1-q_k\end{pmatrix},\quad
b_{k+1}=b_k(1-q_k)+(1-b_k)p_k .
$$

$p_k=P(B\mid G,u_k)$, $q_k=P(G\mid B,u_k)$, $b_k=P(C_k=B)$, 모두 무차원이며 물리 TD당 정의한다. $u_k$는 OD [µm], 실제 wafer 온도 [K 또는 °C], 청소 후 TD [회] 및 site/material 등의 입력 이력. 청소 및 교체에는 별도 전이 연산을 둔다. 동일 landing의 전기 반복에 TD 상태를 중복 갱신하지 않는다. idle에서 상태가 시간에 따라 변하는 별도 모델의 공개 계수는 not found.

실제 데이터에서 독립 contact-state label이 존재하면

$$
\hat p=\frac{N_{GB}}{N_{GG}+N_{GB}},\qquad
\hat q=\frac{N_{BG}}{N_{BB}+N_{BG}}.
$$

$N_{xy}$는 동일 조건, 동일 entity의 연속된 실제 TD 상태쌍 개수. 분모는 해당 시작 상태의 관측 가능한 전이 수. clean, card replace, 누락 TD, 정의되지 않은 상태는 전이 간격을 끊거나 별도 likelihood를 사용한다. 표본 부족 또는 상태가 관측되지 않는 경우 직접 측정으로 기록하지 않는다.

[제안] $Y$를 유효한 전기 시험 결과(F=FAIL, P=PASS)로 두면 $f_c=P(Y=F\mid D=0,C=c)$와 $e_c=P(Y=P\mid D=1,C=c)$를 독립 참조 집단에서 추정해야 한다. 저항 조건별 기준으로 사용할 때는 단순 접촉 경로 $R_{\rm path}=R_0+A_F F^{-1/2}+B_F F^{-1}$를 적용할 수 있는지 확인한다. $R_0$ [Ω], $A_F$ [Ω·N$^{1/2}$], $B_F$ [Ω·N], $F$ [N]이며 $F>0$ 조건이다. Holm 이론과 기존 S119가 제공하는 후보식으로, 공개 신규 데이터의 독립 물성값이라는 뜻은 아니다. 출처: https://link.springer.com/book/10.1007/978-3-662-06688-1 ; https://www.swtest.org/swtw_library/2003proc/PDF/S06_02_Stalnaker.pdf .

### 5.2 공개 수치로 채울 수 있는 항목과 not found 목록

| 항목 | 실제 출처로 확인된 값/범위 | 식별 가능성, 운전 영역 및 제약 |
|---|---|---|
| CRES 장기 분포 중심/SD | Steger 2016 slide 12: 1.2/0.06 Ω, 250k TD 집계 | 특정 vertical probe와 명시 cleaning 조건. 상태별 정상/불량 혼합비 not found. https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf#page=12 |
| 시험/청소 OD 및 interval | 위 실험 80/85 µm, 35 TD 간격 | published recipe이지 보편 운전 허용범위 아님. https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf#page=12 |
| 힘-변위 curve | slide 8의 비선형 force vs working OT 그래프 | raw table, 독립 force 센서 불확도 not found. 원점 선형 강성으로 치환 금지. https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf#page=8 |
| probe 접근 재현성 | Mubarak 등 높이 분해능 0.5 µm, 10회 실험, 자동/수동 비교 | RF CPW 조건이며 DC force/OD 계수가 아님. https://zenodo.org/record/4276095/files/onwafer_contacting_cpem_v06_openaccess.pdf |
| RF reland scatter | NPL D01의 S2P 파일, 220 GHz까지 | 실제 값 재계산 미실행. DC 저항 및 제품 결과의 계수 범위 not found. https://zenodo.org/records/22658069 |
| 독립 반복성 성분 및 uncertainty 예산 | NIST D02, $u=0.0388$, $U=0.078$ Ω·cm | Si 100 Ω·cm level, probe #2362와 지정 배선 예산; production CRES 불확도 not found. https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm |
| 실제 chuck temperature와 CRES가 연결된 raw 시계열 | not found | 온도 조건별 공개 도표는 기존 보고서와 D05 참조. 온도 효과의 확률 계수 미식별 |
| 정상/불량 상태별 $R_0,A_F,B_F,\mu_c,\sigma_c$ | not found (신규 공개 파일에서 독립 계수 없음) | pad/fixture/force 경계를 실제 조건에 맞게 계측해야 함 |
| $p,q$ 및 OD/온도 회귀계수 | not found | marginal histogram이나 final bin으로 식별 불가 |
| clean 회복/악화확률 | not found | 공개 청소 간격을 효과 확률로 전환 금지 |
| $f_c,e_c,\theta=P(D=1)$ | not found | 독립 reference good/bad가 요구됨 |
| 실제 동일 landing 내 fast intermittent transition [s$^{-1}$] | not found | 고속 전압/연속 저항 파형과 대역폭 필요 |
| 실제 독립 최종 분류 및 모든 계측 불확도 결합 | not found | end-to-end 모델 승인 보류 |

위 표의 수치는 **같은 자료의 조건과 관측량 안에서만** 사용한다. 일반 적용 가능 구간은 not found. 본 연구의 운영 envelope gate는 보정에 사용한 pad stack, tip 구조, actual OD/force, wafer temperature, current, test program, 청소 이후 TD 범위를 모두 확인하는 것으로 정의한다. 미보정 영역은 extrapolation으로 표시하고 실제 정책 승인을 막는다. 특히 overtravel로 패드를 손상시킨 경우는 더 이상 고정 $D_i$ 모형의 가정 범위가 아니다. damage 자료: https://doi.org/10.3390/electronics13204075 ; 기존 물리 자료: https://doi.org/10.1016/j.mejo.2006.03.001 .

### 5.3 데이터가 많아도 식별되지 않는 이유

[확립/본 연구 대수적 유도] 최초 FAIL의 주변확률만으로는 true bad와 접촉 오판을 분리할 수 없다. 실제 불량의 false pass가 없다고 가정해도

$$
m=P(Y_1=F)=\theta+(1-\theta)f
$$

이고 $\theta=P(D=1)$, $f=P(Y_1=F\mid D=0)$, 모두 비율이다. 예를 들어 합성 관측 $m=0.1$은 $(\theta,f)=(0.1,0)$ 또는 $(0,0.1)$ 모두에서 발생한다. 또 정상상태 불량 접촉 점유율 $b_\infty=p/(p+q)$만 관측하면 $p,q$의 공통 배율은 식별되지 않는다. 합성 예로 $(p,q)=(0.01,0.09)$와 $(0.10,0.90)$은 동일한 $b_\infty=0.1$이지만 체류시간이 다르다. 이 숫자는 문헌값이 아니라 비식별성 설명용이다. 기존 HMM의 수학적 근거: https://doi.org/10.1109/5.18626 .

따라서 평균 및 SD만 있는 Steger 도표와 WM-811K처럼 공간 결과만 있는 대용량 자료를 합쳐도 $p,q,\theta,f_c,e_c$를 독립 측정했다는 결론은 나오지 않는다. D01은 실제 순서가 있는 재접촉 파일 후보이지만 RF 수동 구조라는 차이가 있다.

## 6. (d) 실제 동일 die의 반복 touchdown 및 독립 최종 판정에 대한 증거 행렬

| 데이터 | 실제 반복 | 동일 대상 식별 | 접촉/온도/OD | 제품 독립 최종 분류 | 계측 불확도 | 원본 수치 재사용 |
|---|---|---|---|---|---|---|
| D01 NPL RF | yes: port lift/reland | device 및 port ID | RF S2P; OD/T not found | not found | 전체 예산 not found | ZIP 공개, CC BY 4.0 |
| D02 NIST nested | yes: 반복 계측 집계 | wafer/probe/run/day | 비저항·온도, CRES/OD not found | not found | yes: 해당 비저항 추정량 | text table |
| D03 NIST check | yes: occasion 평균 | check wafer/probe | 비저항·환경 | not found | 반복 SD·자유도 | text table |
| D04 NIST Calnet | TD 반복 not found | standard 파일명 | RF | not found | not found | ZIP 공개 |
| D05 Steger 2016 | yes: 장기 TD 도표 | wafer/pin 그룹 그림 | CRES/recipe 일부 | not found | not found | PDF only |
| D06 Mubarak 등 | yes: RF contact 실험 | CPW short | 거리/Γ | not found | resolution 일부, 총 예산 not found | 그림만 확인 |
| D07 Chang 2024 | 생산 로그 | probe damage 사례 | OD/T/count | electrical die truth not found | not found | sample code ZIP 내용 미확인 |
| O01 tsmap | 합성 반복 | synthetic die | synthetic | 실측 참조 없음 | 실측 아님 | CSV/STDF |
| O05 IBM 특허 | first/second pass 예시 | lot/wafer/x/y | contact 진단 not found | not found | not found | 그림 예시 |

행별 출처: D01 https://zenodo.org/records/22658069 ; D02 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm ; D03 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6211.htm ; D04 https://data.nist.gov/od/id/mds2-3404 ; D05 https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf ; D06 https://zenodo.org/record/4276095/files/onwafer_contacting_cpem_v06_openaccess.pdf ; D07 https://doi.org/10.3390/electronics13204075 ; O01 https://wafertools.github.io/tsmap/web/ ; O05 https://patents.google.com/patent/EP1769257B1/en .

**완전한 요구 충족 자료: not found.** 신규 조사에서도 기존 S119의 부정적 결론을 뒤집을 수 있는 공개 원자료는 확인하지 못했다. 하지만 재접촉 파일을 원본으로 취득할 수 있는 D01과 불확도 정답이 있는 D02는 기존 보고서에 없었던 별도의 실질적 증거다.

## 7. (e) held-out 벤치마크 설계 — 재현 가능한 시험 세트와 사전 판정 계약

실제 제품 validation은 불가능하지만, 어떤 부분을 바로 시험하고 어디에 새 데이터를 확보할지 명확히 할 수 있다. 아래는 **사전 계약 후보**이며 실제로 blind 수행하지 않았다. 공개 자료의 요약 통계는 이미 확인했으므로 그 통계에 맞추어 tolerance를 정하지 않는다.

### 7.1 H0: 정확한 정답을 갖는 합성 이벤트 인스턴스

[제안] 기본 파라미터 및 순서는 검증용 임의 값으로 고정한다(생산 계수 아님).

| 입력 | 지정값 |
|---|---|
| initial bad probability | $b_1=0.20$ |
| 조건 | 고정 OD/온도, 청소 없음, 모든 재검은 실제 새 TD |
| 전이 | $p=0.10,\ q=0.50$ |
| 참조 집단 | synthetic good 1,000개 및 별도 synthetic bad 100개 |
| emission | good die는 B에서만 FAIL, bad die는 항상 FAIL |
| 정책 | 최초 실패 시 최대 2번 새 TD, 처음 PASS하면 중단 |
| 시간 이력 | t=0 first test, t=10 s retry-1, t=20 s retry-2 (합성 스케줄); idle 및 전기 재실행은 TD count 미변경 |
| 참조 출력 | 아래의 이론적 기댓값, 실제 난수 한 번의 결과와 구별 |

$$
P(F_1)=0.20,\quad
P(F_1,F_2)=0.20(1-q)=0.10,\quad
P(F_1,F_2,F_3)=0.20(1-q)^2=0.05 .
$$

따라서 합성 양품 1,000개당 최초 FAIL 기대 200개, 최대 2회 재검 후 최종 FAIL 기대 50개, 회복 기대 150개, 양품 재검 총 시도 기대 300회(200+100)이다. 합성 불량 100개는 모두 끝까지 FAIL, 재검 기대 200회, escape 0. $p$가 해당 FFF 계산에 직접 들어가지 않는 이유는 FAIL에 조건을 걸고 B에서 출발하여 재검 성공 시 멈추기 때문이다. $p$ 자체는 별도 강제 3TD all-pass 포함 시험을 추가해 확인한다. 예: 고정 기회에서 $b_2=0.10+(1-0.10-0.50)0.20=0.18$.

판정: exact probability 구현은 64-bit float에 대한 **설계 허용오차** $10^{-12}$ (확률 단위), integer event count와 state restore/replay는 동일 이벤트·난수 키에서 exact equality. stochastic simulator는 사전 결정한 반복 수 및 Monte Carlo CI로 기대값을 비교(한 run의 count를 위 기대값과 정확히 같게 강제하지 않음). 이 허용치는 실제 장비 허용오차와 무관한 수치 단위 시험이다. 참고 구현 방법: https://github.com/hmmlearn/hmmlearn ; 기존 수학적 근거: https://doi.org/10.1109/5.18626 .

### 7.2 H1: NIST 반복성 계산의 독립 공개 holdout 후보

[제안] D02의 raw summary table을 파일로 고정한다(정확한 다운로드 경로 https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ). run 1을 calibration, run 2를 held-out으로 구분한다. 원문에 이미 전체 오차 예산 정답이 실려 있으므로 전체 계산 재현(E0/E1)과 run-split 예측을 별개 task로 둔다.

| 항목 | 사전 등록안 |
|---|---|
| 입력 이력 | run 1: wafer/probe/date/temp/평균/SD; run 2: wafer/probe/date/temp만 모델에 공개 |
| 예측 | run 2의 조건별 비저항 평균 및 반복 SD [Ω·cm] |
| 단순 baseline | 해당 wafer/probe의 run 1 평균으로 run 2 평균을 예측; SD는 사전 정의한 pooling |
| 비교 모델 | run 1의 temperature correction, wafer/probe bias 및 day variability를 추정; run 2 결과를 보지 않고 고정 |
| primary error | run 2 group means RMSE [Ω·cm] |
| secondary | 반복 SD 오차 [Ω·cm], 90% 예측구간 coverage [%, 유효 group 수 분모] |
| tolerance | intended-use 허용 비저항 오차와 별도 교정/불확도 예산으로 사전 승인. 실제 프로젝트 필요 허용오차 not found |
| 분리 | run 2의 label column은 별도 validator가 보관, temperature 등 사전 입력만 허용 |
| 판정 제한 | 새 probe/wafer 일반화는 별도 leave-one-probe/wafer-out 필요; run 2는 시간 재현성 시험 |

$$
RMSE_\rho=\sqrt{\frac{1}{M}\sum_{g=1}^{M}(\hat\rho_g-\bar\rho_g)^2},\quad
MAE_s=\frac{1}{M_s}\sum_g|\hat s_g-s_g| .
$$

$\rho$ [Ω·cm], $M$ 및 $M_s$는 유효하고 동일 정의의 paired group 수. D02의 $U=0.078$ Ω·cm를 모델 tolerance로 자동 채택하지 않는다. 그 값은 특정 참조 측정 추정량의 불확도이다. 측정 불확도와 목적 허용오차는 별개이며 실물 tolerance 승인 없이 pass는 선언하지 않는다. 근거: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm ; 적합성 원칙 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

### 7.3 H2: NPL RF 반복 접촉 데이터의 실제 held-out 후보

[제안] 자료 D01은 ZIP 파일 및 license가 공개되어 있으므로 실측 접촉 재현성 adapter용 별도 시험을 만들 수 있다.

| 항목 | 사전 등록안 |
|---|---|
| 원본 | https://zenodo.org/records/22658069 ; data.zip MD5 3580300746156d05dbc5de8957f0b911 |
| 입력 이력 | Main Results 중 동일 device의 calibrated baseline, Repeatability Assessment의 port reland ID P1/P2, 동일 주파수 배열 및 장치 ID |
| 학습 | 반복 실험의 P1 전체를 학습 자료로 지정; 장치/포트 대칭 가정을 문서화하고 별도의 다른 모델과 비교 |
| held-out | P2 파일의 반복 S-parameter 측정값은 validator에만 공개; 실제 ZIP에서 동일 device baseline 및 P1/P2 pairing이 가능한지 먼저 확인 |
| 대조 모델 | no-change baseline: $\hat S^{(k)}(f)=S^{(0)}(f)$; 학습 port에서 추정한 repeat scatter model |
| primary | complex S 차이의 RMSE 또는 reland group 95% quantile 오차 [무차원] |
| secondary | magnitude [dB], phase [rad], 주파수별 coverage |
| tolerance | 수신기/회로 요구의 S-parameter 허용오차와 독립 VNA uncertainty에서 결정하고, 파일의 P2 값을 열기 전 고정. 실제 승인값 not found |
| 제약 | P1→P2 교차 검증은 포트 변경에 대한 견고성 시험이지 동등한 TD의 무조건적 동질성 시험이 아님 |
| 실행 상태 | ZIP 내부 구조 상세 미확인, held-out 미실행. 결과값 not found |

분류 모델에는 RF 측정 오차를 그대로 false reject로 연결하지 않는다. 향후 실제 RF 제품 검사 adapter가 있다면 별도 테스트 규격과 참조 label을 이용해 연결한다. 논문 Fig.6과 동일한 repeatability metric을 재현할 때에는 원문을 확보하여 계산 정의를 확인한 뒤 실행한다. 근거: https://zenodo.org/records/17425562 ; https://zenodo.org/records/22658069 ; https://scikit-rf.readthedocs.io/en/latest/ .

### 7.4 H3: 목표 공정의 신규 blind 검증 (공개 정답 not found)

[제안] 실제 제품 검증의 데이터 수집 설계는 아래와 같다. 무작위 die 또는 lot 선택 규칙과 안전 허용 OD/전류/온도/재접촉수는 담당 공정 엔지니어가 먼저 승인해야 한다. 숫자 레시피는 본 연구에서 임의 지정하지 않는다.

| 단계 | 입력 history 및 관측 |
|---|---|
| 독립 reference | upstream 시험과 분리한 reference setup/test program, known-good/known-bad/unknown, 실제 규격 및 uncertainty. 가능한 경우 독립 coupon, alternate verified probe fixture, failure analysis; 같은 장비의 retry PASS를 진실로 사용 금지 |
| instrument calibration | reference resistance, sense 경계, current/voltage uncertainty, actual contact zero, force sweep, wafer temperature calibration |
| baseline | 최초 approved OD/temperature, fresh or known history card; 동일 landing 반복 전기 계측과 실제 lift/recontact를 분리 |
| intervention | 안전 범위 안의 OD low/nominal/high와 온도 low/nominal/high, clean/no-clean matched 조건, 지정된 TD sequence. 구체 범위 not found |
| held-out | calibration lot/card와 분리한 신규 lot/card, label 및 측정 응답은 validator 보관, 입력 이력만 model에 공개 |
| stop | max TD/damage limit, compliance, abort, unknown; 모든 종료 원인 보존 |
| 비교 | 동일 reference die와 입력 이력으로 예측; 실제 시간/카드/사이트를 join; 실제 R·전기 판정·retry count·damage를 평가 |

필수 관측과 가능한 도구의 근거: https://doi.org/10.3390/electronics13204075 ; https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf ; https://patents.google.com/patent/EP1769257B1/en ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

### 7.5 평가 지표: 독립 라벨과 재검 분모 분리

모두 [제안/정의]이며 $N$은 최초 유효 검사 고유 die 수, $N_g,N_b$는 각각 독립 참조 good, bad의 고유 die 수, $N_F$ 최초 FAIL 고유 die 수, $N_R$ 최초 FAIL 중 유효 재검을 받은 고유 die 수, $N_{\rm rec}$ 그 중 사전 정의한 재검 정책으로 PASS가 된 수. 미완료/invalid/unknown과 각 분모의 0 여부를 별도로 보고한다.

| metric | 수식 | 단위 |
|---|---|---|
| 첫 검사 false reject | $100 N(D^*=0,Y_1=F)/N_g$ | %, reference good |
| 최종 false reject | $100 N(D^*=0,Y_{\rm final}=F)/N_g$ | %, reference good |
| true bad escape | $10^6 N(D^*=1,Y_{\rm final}=P)/N_b$ | ppm, reference bad 기준 (출하품 기준 DPPM 아님) |
| 재검 recovery | $100 N_{\rm rec}/N_R$ | %, retested-first-fail subset |
| 재검 coverage | $100N_R/N_F$ | %, first-fail subset |
| 회복의 수율 기여 | $100N_{\rm rec}/N$ | pp |
| 평균 추가 시도 | $\sum_i r_i/N$ | 회/die |
| 접촉저항 예측 오차 | $RMSE_R=\sqrt{\sum_{j=1}^{M}(\hat R_j-R_j)^2/M}$ | Ω, valid matched measurement path |
| 접촉 상태 전이 오차 | $\hat p-p,\hat q-q$ | 무차원/TD |
| Brier score | $M^{-1}\sum_j(\hat P_j-y_j)^2$ | 무차원, 미리 정의한 binary observation |
| 장비 점유 오차 | $\hat t-t$ | s/wafer 또는 s/die, 비중복 장비 점유 |

실제 retest 집계의 source: https://patents.google.com/patent/EP1769257B1/en ; https://www.ni.com/docs/my-MM/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html . 독립 label 구분 및 uncertainty 원리: https://www.bipm.org/en/doi/10.59161/JCGM106-2012 . 식은 본 연구 정의이며 소스가 동일한 분모를 모두 제시한다는 뜻은 아니다.

보조적으로 Bosch 대회가 사용하는 Matthews correlation coefficient를 참조한다. https://www.kaggle.com/competitions/bosch-production-line-performance/overview .

$$
MCC=\frac{TP\,TN-FP\,FN}{\sqrt{(TP+FP)(TP+FN)(TN+FP)(TN+FN)}}.
$$

positive를 참조 true-bad로 정의할 때 TP는 true-bad를 FAIL 처리한 수, TN은 true-good을 PASS 처리한 수, FP는 false reject, FN은 escape이다. 분모가 0인 경우 처리 방식을 사전 등록한다. MCC는 임계값이 고정된 분류의 보조 지표일 뿐 physical accuracy, 양품 손실 비용, escape 허용 한계 대신 사용할 수 없다.

### 7.6 사전 tolerance와 표본 계약

[제안] 공정 decision tolerance를 관측 결과가 아닌 의사결정 오차 예산으로부터 정한다. 단순 전원 직렬 경로의 허용 모델 전압 오차 $\Delta V_{\rm budget}$ [V]와 worst-case current $I_{\rm worst}$ [A]가 독립 승인되면

$$
\tau_R=\frac{\Delta V_{\rm budget}}{|I_{\rm worst}|}\quad [\Omega].
$$

회로 민감도가 복잡하면 위 식 대신 해당 test statistic의 국소/전역 sensitivity를 사용한다. product-specific $\Delta V_{\rm budget}$, $I_{\rm worst}$, $\tau_R$, false-reject 허용 pp, escape 허용 ppm: **not found**. 운영 설계값 승인 없이 통과시키지 않는다. 저항 계측 근거: https://download.tek.com/document/LowLevelHandbook_7Ed.pdf .

일례로 모델/측정 평균 차이 $\Delta$ [Ω], 표준불확도 $u_\Delta$ [Ω] 및 사전에 정한 coverage factor $k_{\rm cov}$에 대해 $|\Delta|+k_{\rm cov}u_\Delta\le\tau_R$를 보수적 적합 판정 규칙으로 제안한다. 독립 측정 및 Monte Carlo 오차와 wafer/card cluster 표본 오차는 분리하여 필요한 공분산을 포함한다. 계측 불확도가 큰 상황은 tolerance를 확대할 이유가 아니라 판정 불가의 이유다. 참고: https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; NIST 실증 예산 https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm .

희귀 escape는 0회 관측으로 위험이 0이라고 판단하지 않는다. 독립 참조 불량 $n$개에서 escape 0건일 때 이항분포의 단측 $1-\alpha$ 상한은

$$
p_{\rm upper}=1-\alpha^{1/n}.
$$

허용 확률 $p_{\max}$ 이하를 0건 관측에서 입증하려면 독립 Bernoulli 가정 하에 $n\ge\lceil \ln(\alpha)/\ln(1-p_{\max})\rceil$이다. 예를 들어 **합성 설계 예** $\alpha=0.05$, $p_{\max}=0.001$이면 $n\ge2995$개의 독립 참조 불량이 필요하다(대수적 계산, 생산 요구사항 아님). 같은 wafer/card의 상관이 있으면 독립 표본 공식을 그대로 적용할 수 없다. 위는 확률식의 직접 유도다. 실제 독립 참조 불량 표본 수와 상관계수 not found.

## 8. 재현 패키지를 공통 물리 엔진에 연결하는 방법

### 8.1 권장 매니페스트 및 버전 관리

[제안] 신규 디렉터리 명세 예시(실제 저장소 생성·수정은 하지 않음):

    evidence/S119/
      manifest.json
      raw_external/       # 별도 보관, 허가 확인 후 취득
      derived/
      fixtures/
      calibration/
      holdout/
      metrics/
      report/

manifest의 필수 필드:

    id, source_url, source_doi, creators, venue, year,
    acquired_at, release_or_commit, original_filename,
    sha256, upstream_checksum, licence_code, licence_data,
    access_status, raw_or_summary_or_synthetic,
    observed_quantity, units, instrument_boundary,
    grouping_key, sample_unit, time_or_TD_order,
    calibration_conditions, reference_label_method,
    known_defects, allowed_validation_scope,
    train_split_rule, frozen_acceptance_contract,
    verification_status

D01 같은 자료는 raw RF measurement, D02는 measured-summary, D05는 figure/aggregate, O01은 synthetic fixture, D07은 package-uninspected로 분류한다. 그 분류는 평가 지표를 저장하는 스키마에도 유지한다. 출처: https://zenodo.org/records/22658069 ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://wafertools.github.io/tsmap/web/ ; https://doi.org/10.3390/electronics13204075 .

### 8.2 재현 실행 순서 (제안, 실제 실행하지 않음)

1. 라이선스/접근 조건 확인 후 원본을 수집하고 hash를 잠근다. NPL의 제공 MD5도 비교하되 내부 식별은 SHA256.
2. 파서를 두 독립 구현으로 실행하여 records/attempts/unique die/summary/retest를 분리한다. 잘못된 파일을 정상으로 조용히 수정하지 않고 parse warning을 기록한다.
3. 데이터 adapter는 물리량과 단위, sense/reference plane을 일치시키고 RF·비저항·CRES를 서로 다른 type으로 보존한다.
4. H0 정확식과 synthetic retest fixture로 실제 TD 갱신, 난수 상태 저장/복구, 다중 site, clean, invalid 처리의 소프트웨어 검증을 수행한다.
5. D02 불확도 정답 재현 및 H1 split, D01 H2 split을 수행한다. 수치 모델은 train 데이터에서만 조정한다.
6. H3 독립 제품 실험이 없는 상태에서 S119를 production-calibrated라고 표시하지 않는다. 실험 생성 및 결과 판정을 별도 주체가 담당한다.
7. 실제 재검 의사결정에 적용할 경우 오판 비용, 손상 위험, 장비 시간을 물리적 상태와 분리하고 동일 조건의 seed pairing 및 event trace를 보존한다.

실행 가능 도구 근거: https://github.com/Semi-ATE/STDF ; https://github.com/cmars/pystdf ; https://github.com/wafertools/tsmap ; https://scikit-rf.readthedocs.io/en/latest/ ; https://github.com/hmmlearn/hmmlearn . 정답 및 source data: https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm ; https://zenodo.org/records/22658069 .

### 8.3 증거 등재시 금지할 오류

- 재검 PASS를 그 자체로 참조 양품/접촉 불량이라고 라벨링.
- 실제 TD 수, electrical attempt 수, STDF test record 수, 고유 die 수를 합침.
- 250k TD라는 발표의 노출량을 독립 관측 표본 수로 간주.
- 그래프 범위/산포를 제조사 공통 threshold나 계측 불확도로 변환.
- 비저항 Ω·cm와 저항 Ω, RF 복소 S를 하나의 수치 목표로 결합.
- 공개 PDF 및 공개 특허의 읽기 가능성을 오픈 데이터/코드 라이선스로 해석.
- 합성 결과를 외부 독립 실험으로 등재.
- 공개된 결과를 본 뒤 tolerance나 split을 바꾸고 blind 검증으로 주장.
- 기기/카드/온도/제품 영역 밖의 결과에 생산 정확도 판정 부여.

근거 및 사례: https://patents.google.com/patent/EP1769257B1/en ; https://www.ni.com/docs/my-MM/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html ; https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm ; https://zenodo.org/records/22658069 ; https://wafertools.github.io/tsmap/web/ ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

## 9. 조사 한계 및 후속 판정

검색 경로: wafer probe contact resistance repeated touchdowns dataset, wafer sort retest dataset STDF final test, overtravel contact raw data, NIST on-wafer repeatability/calibration, Zenodo measurement data, probe card workshop, public wafer testing code, IEEE/기관 저장소 및 UCI/Kaggle benchmark. 공식 등록 명세, 원문/저자본 및 공개 저장소를 우선했고 기존 S119의 출처 목록을 대조했다.

직접 열람 제한: NPL 데이터 ZIP은 등록 메타데이터만 확인하고 다운로드 및 계산하지 않았으며, Zenodo API 및 NPL 논문 PDF의 직접 접근은 실패했다. Steger 및 Mubarak 공개 PDF는 텍스트/도표 설명으로 확인했으나 web screenshot 호출은 cache miss였다. Chang 논문은 검색 색인의 본문은 확인했지만 직접 페이지 열기에서 429가 발생했고 Data Availability의 ZIP을 실행하지 않았다. 일부 STDF 프로젝트는 공개 README에 근거했으며 코드의 테스트 수행 및 license 파일 범위 재확인은 미실시다. 자료별 정확한 행수, 저자 미기재 연도, license 및 uncertainty의 미확인 값은 not found로 남겼다.

**최종 채택 판정(본 연구 제안):** 공통 엔진에서 별도로 관리하는 공개 검증 라이브러리에는 D01(실측 RF reland)과 D02/D03(실측 계측 통계), D04(교정 파일), O01/O02(합성 로그 및 파서)를 먼저 등록할 가치가 있다. D05는 정량 summary reference로, D06/D07/O05는 방법 및 스키마 참고로 등록한다. 기존 S119의 두 상태 접촉 모델은 synthetic fault injection 및 실측 보정 후보로 남긴다. **제품별 전이계수나 실제 가성 불량률은 공개 검증되지 않았으며, 독립 die label을 갖춘 H3 실험 전에는 수치 확정 또는 공정 정확도 통과 선언을 하지 않는다.**

## 10. 최종 권고–근거 URL 매핑: 이번 시각이 우리 사례에서 바꾸는 것

| ID | 이번 시각이 우리 사례에서 바꾸는 것 | 근거 URL |
|---|---|---|
| S119-D-R01 | RF 재접촉 실측 ZIP을 별도 evidence adapter의 첫 원자료로 채택, DC에 전용 금지 | https://zenodo.org/records/22658069 ; https://zenodo.org/records/17425562 |
| S119-D-R02 | NIST 실제 반복 계측 표와 불확도 산술을 공통 계측 엔진의 회귀시험 및 run-split 후보로 채택 | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6111.htm ; https://www.itl.nist.gov/div898/handbook/datasets/MPC61.DAT ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm |
| S119-D-R03 | 장기 check standard와 RF calibration 파일을 센서 안정성·파서 하위 검증으로 분리 | https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc6211.htm ; https://data.nist.gov/od/id/mds2-3404 |
| S119-D-R04 | 수명시험의 실제 CRES/OD/청소 조건은 카드별 summary-only reference로 기록, 확률 기본값 금지 | https://www.swtest.org/swtw_library/2016proc/PDF/S08_01_Steger_SWTW2016.pdf#page=12 |
| S119-D-R05 | 최초 접촉 감지와 패드 damage의 물리 상태는 재검 관측과 별도 처리, raw/code 미확인 표기 | https://zenodo.org/record/4276095/files/onwafer_contacting_cpem_v06_openaccess.pdf ; https://doi.org/10.3390/electronics13204075 |
| S119-D-R06 | tsmap 합성 retest 및 STDF로 first/last/any-pass, 좌표 결측, clamp, 다중 wafer/site의 E0 검사 | https://wafertools.github.io/tsmap/web/ ; https://github.com/wafertools/tsmap |
| S119-D-R07 | MIT STDF 파서 우선 평가, GPL 파서의 별도 비교, 미지원 기록은 경고, 로그와 실제 TD 별도 조인 | https://github.com/Semi-ATE/STDF ; https://github.com/cmars/pystdf ; https://github.com/Asachoo/pystdf4 ; https://www.ni.com/docs/my-MM/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html |
| S119-D-R08 | retest 정책 및 bin recovery는 관측량으로 유지, 참조 진실로 승격 금지 | https://patents.google.com/patent/EP1769257B1/en ; https://wafertools.github.io/tsmap/web/ |
| S119-D-R09 | 대규모 SECOM/ST-AWFD/WM-811K와 대회 MCC는 분류/입출력 보조로만 사용 | https://doi.org/10.24432/C54305 ; https://github.com/STMicroelectronics/ST-AWFD ; https://doi.org/10.1109/TSM.2014.2364237 ; https://www.kaggle.com/competitions/bosch-production-line-performance/overview |
| S119-D-R10 | H0/H1/H2/H3를 각각 산술/계측/RF/실제 제품 검증으로 분리하고 사전 tolerance 및 독립 라벨이 없는 E3/E4의 승인을 보류 | https://github.com/hmmlearn/hmmlearn ; https://www.itl.nist.gov/div898/handbook/mpc/section6/mpc632.htm ; https://zenodo.org/records/22658069 ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |

