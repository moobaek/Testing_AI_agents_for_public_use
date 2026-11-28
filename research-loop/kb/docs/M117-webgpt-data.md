---
id: M117-webgpt-data
question_id: M117
domain: manufacturing-processes
source: webgpt-data
title: 정량 충전의 차단 지연과 충전량 분산
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LIQUID_FILLING 행의 공정 모델·실측 연결 한계
---
# M117 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M117 보완 연구 보고서 — 밸브 폐쇄 후 충전 질량 편차: 재사용 가능한 실험 데이터와 검증 자산

조사일: 2026-11-29. Deep Research 미사용. 일반 웹 검색, 논문 및 공식 저장소 열람, GitHub 플러그인을 통한 CSV 파일과 라이선스 확인 및 제한된 수치 재계산을 수행했다.

## 0. 요약 및 기존 총론과의 차이

기존 총론 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M117/webgpt.md (열람한 blob SHA: 946abe45cfafe730ec8b0d313a785408b969b3c6)을 읽었다. 총론은 OIML, IEC, NIST 유량 교정, Kartmann, Bammesberger, Tiboni, Oh, Sahay의 사례와 M0/M1/M2 모형을 이미 상세히 다룬다. 이번 조사는 그 내용을 반복하는 대신 **실제로 가져올 수 있는 데이터, 검증 계약, 재현 코드, 권리와 알려진 제한**에 초점을 맞춘다. 기존 자료는 직접 밸브 증거와의 연결에 한하여 재인용한다.

핵심 결론:

- 직접적인 밸브 폐쇄 물리(명령→시트 유량→노즐 잔류→제품 질량)와 최종 충전 질량의 분포 검증은 다른 문제다. 두 문제를 별도 시험으로 채택해야 한다.
- 신규 공개 자료 가운데 가장 대규모인 제약 충전 데이터 DosePI는 논문상 149,847건의 충전 기록을 제공한다. 그러나 연동펌프 방식이고, 공개 CSV의 다운로드 및 데이터 라이선스는 이번 도구 접근 제한으로 직접 확인하지 못했다. 따라서 원자료 확보 전에는 '등록 후보'이며 밸브 폐쇄 물리의 정답 데이터로 사용하지 않는다. https://doi.org/10.1038/s41597-025-05902-z ; https://doi.org/10.6084/m9.figshare.28391645
- **실제로 읽은 공개 원시 CSV**는 Quijano Velasco 외(2024)의 LiqTransferOptimizer이다. 저장소 Data 아래 CSV 46개, 합계 340,789 byte를 GitHub 트리에서 계산했고, 세 반복 시험 파일에서 300/500/1000 µL 각 10회, 실제 질량과 밀도 및 유량 설정을 확인했다. 점성액의 최종 전달량 모형 검증에 사용 가능하지만 공압밸브 폐쇄를 직접 검증하지는 못한다. https://doi.org/10.1039/D3DD00255A ; https://github.com/Quijanove/LiqTransferOptimizer/tree/main/Data
- 해당 공개 CSV 중 505 cP 조건의 500 µL 그룹을 보류하고 300/1000 µL로 학습한 작은 재현 실험을 실제 수행했다. 고정 질량 보정의 RMSE 2.557 mg, 선형 전달량 모델의 RMSE 1.865 mg이었다. 둘 다 사전 설정한 수치 한계를 만족하지만, 독립 계량 불확도 및 실제 밸브 유량 이력이 없어서 물리 검증 합격으로 승격하지 않는다. §6에서 경로·계수·분모·재현 코드 공개.
- 계측용 하드웨어는 Sidekick과 JAMS, 동특성 반례는 NIST 피에조 분주와 수격 실험, 과도 해석 구현은 TSNet이 유용하다. 이들은 서로 다른 시험 목적을 가진다.
- 산업용 솔레노이드/공압 밸브 하나에서 다중 목표 질량·다중 유량·반복별 동기화된 폐쇄 신호·독립 시트 통과량·노즐 배액·최종 순질량·불확도를 모두 갖춘 공개 원시 파일: **not found**. 공용 경쟁대회와 공식 리더보드도 not found.

권고 판정: M0(고정 질량 보정)를 기준으로 유지하고, M1(폐쇄 직전 질량유량×유효 폐쇄시간 + 순하류 배액)을 우선 구현한다. M2(유량 및 재고의 과도 상태)는 독립 시계열이 확보될 때만 물리적으로 교정한다. 공개 원자료를 얻었다는 사실과 실제 공장 장비에 대한 독립 정확도 승인은 구별한다.

## 1. 무엇을 재사용 가능한 증거로 인정할 것인가

### 1.1 증거 계약

본 보고서의 분류는 프로젝트 설계 제안이다.

| 등급 | 필요한 관측 | 승인할 수 있는 것 | 승인할 수 없는 것 |
|---|---|---|---|
| A: 직접 밸브 반복 원자료 | 개별 충전의 입력 시계열, 명령/착좌, 시트 유량, 배액, 독립 최종 질량, 불확도 | 특정 장치에서 M0/M1/M2의 잔류량·최종량·반복도 | 다른 노즐·유체의 무교정 전이 |
| B: 부분 직접 실험 | 밸브 실험의 조건별 평균·산포 또는 유량/압력 그림 | 집계 응답·동특성의 일부 | 개별 반복 오차, 독립 계수 분리 |
| C: 유사 기구의 원자료 | 반복별 순질량과 명령 설정, 펌프/피펫 등 | 최종량·설정점 보간·분포·드리프트 평가기 | 밸브 지연/하류 배액 계수 |
| D: 부분 물리 실험 | 관로 압력, 개도별 유량, 액적 이력 | 압력 모형·개도 관계·실패 가드 | 제품 충전 총질량 |
| E: 코드·해석적 문제 | 독립 수식, 공개 코드·예제 | 구현·단위·수치 수렴 | 실험적 정확도 |
| F: 계측·제작 절차 | 저울·교정·자료 기록·불확도 절차 | 시험대 제작 및 계측 계약 | 제품별 상수나 검증 합격 |

A 등급 완비: not found. B 등급의 가장 가까운 문헌은 기존 총론의 Kartmann Fig. 5.4와 Bammesberger Fig. 7–8이며 각각 공개 집계이지 개별 원시 행은 아니다. https://freidok.uni-freiburg.de/data/219318 ; https://doi.org/10.3390/mi4010009 . C 등급의 실제 재사용 자산은 아래 D02, D03이다.

### 1.2 (a) 경계·필드 및 측정의 최소 조건

한 제품이 노즐 아래 있는 구간에 실제 도착해 남은 순질량을 출력으로 정의한다. 단상 액체부터 시작하며, 펌프 정지와 밸브 착좌를 동일 사건으로 취급하지 않는다. 제품 반출 후 방울은 다음 제품 또는 폐액으로 귀속한다. 아래는 실험 설계 계약이다. 유량 교정 근거 https://doi.org/10.6028/NIST.SP.250-98 ; 자동 중량 충전 시험 https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf ; 피스톤식 계량 기준 https://www.iso.org/standard/75211.html .

| 변수/필드 | 단위 | 독립 계측 방법 / 어떤 공개 자산이 이를 제공하는가 |
|---|---|---|
| fill_id, run_id, valve_id, nozzle_id, fluid_id | 식별자 | 개별 충전, 교정 블록, 기구·유체 구분. D01의 교정 블록, D02의 기기·액체 열 참고 |
| t, t_c, t_s, t_n, t_r, t_f | s | 공통 하드웨어 시간축: 명령, 시트 폐쇄, 마지막 노즐 토출, 제품 반출, 안정 질량. 전기 신호·변위·유량·영상 동기화. 기존 Kartmann Fig. 2.22/2.24 참고 https://freidok.uni-freiburg.de/data/219318 |
| Q_v(t), q_v(t) | m³/s, kg/s | 시트 통과의 체적·질량유량. 유량계의 위치/지연/교정 ID 기록. 시트에서 직접 못 재면 상류 및 하류 저장량을 보정. D07의 압력·유량 저항 실험은 보조 근거 |
| rho(T, composition) | kg/m³ | 교정 밀도계 또는 교정 체적과 질량, 실제 온도·조성 기록. D02 CSV의 density는 설정별 값; 불확도 별도 필요 |
| p_up, p_down, T, mu | Pa, Pa, K 또는 °C, Pa·s | 양단 압력, 온도, 점도 측정. D02는 뉴턴 점도 표준의 실험이지만 완전한 시간 이력은 없음 |
| x(t), cmd(t) | 무차원, 논리값 | 밸브 개도와 드라이버 전기 명령을 별도 기록. 제어기 명령→실제 폐쇄의 지연 d와 폐쇄 지속시간 t_v를 분리 |
| h(t), f(t), m_waste(t) | kg | 시트 하류 보유량, 비행 중 액체, 폐액. 시트 닫힘 전후 분리 수집, 다음 제품의 잔류량 기록. 공개 직접 배액 원자료 not found |
| m_c, m_f, m_star | kg | 명령 시점 실제 제품 질량, 안정화 후 독립 저울 순질량, 목표 질량. D01/D02/D03은 최종량 중심으로 m_c 직접 측정 없음 |
| calibration_id, U_m, k, time_offset | ID, kg, 무차원, s | 기준 저울 교정, 확장 불확도 및 포함인자, 시계 동기 오차 기록. D01은 저울 사양과 교정 확인 절차, D03은 추정 불확도, D05는 독립 계측 불확도 사례 |

저울의 용기 총질량과 tare를 사용하여 순질량을 구하되 필요한 보정은 독립 계측법에 따른다.

$$
m_p=m_{\mathrm{gross}}-m_{\mathrm{tare}}+C,\qquad
Q_v=q_v/\rho,\qquad
\overline q=(m_b-m_a)/(t_b-t_a).
$$

$m_p,m_{\rm gross},m_{\rm tare},C,m_b,m_a$ [kg], $t_b-t_a$ [s], $\overline q$ [kg/s], $\rho$ [kg/m³]. $C$는 교정·부력·증발 등 부호 있는 보정의 합. 질량 변화의 측정면이 다르면 같은 유량으로 대체하지 않는다. 마지막 식은 평균 유량이며 폐쇄 순간의 유량이 아니다. 근거: https://doi.org/10.6028/NIST.SP.250-98 ; https://www.iso.org/standard/75211.html ; https://doi.org/10.1021/ac901563j .

노즐 배액만을 검증하려면 밸브가 닫힌 이후 별도 수집부를 작동시키고, 제품 반출 전·후 수집부와 시트 통과량을 나누어야 한다. 이 구체 수집 실험은 프로젝트 제안이며 표준화된 장치별 시험 데이터는 not found. 상류 유량을 적분한 뒤 같은 액체의 노즐 출구 유량을 또 적분하지 않는다.

### 1.3 (b) 검증 대상 식: 최소한의 연결

총론의 물리식을 데이터가 검증하는 파라미터 중심으로 다시 표현한다. 보존식은 직접 유도한 것이며 OIML이 특정 경험식을 보증한다는 의미가 아니다. 표준 근거 https://www.oiml.org/en/files/pdf_r/r061-1-e17.pdf ; https://webstore.iec.ch/en/publication/2461 ; https://doi.org/10.6028/NIST.SP.250-98 .

$$
\dot H=q_v-q_p-q_\ell,\qquad \dot m_p=q_p-q_{\ell,p}
$$

$$
\Delta m=m_f-m_c=\int_{t_c}^{t_f}q_v(t)\,dt+H_c-H_f-\int_{t_c}^{t_f}(q_\ell+q_{\ell,p})\,dt .
$$

$H=h+f$ [kg]는 시트 하류 보유·비행 재고, $q_v,q_p,q_\ell,q_{\ell,p}$ [kg/s]는 시트 유량, 제품에 도착하는 유량, 하류에서 벗어나는 손실, 제품 자체 손실이다. 모든 $t$는 초. 제품이 더 이상 수집하지 않는 시점에는 손실 또는 다른 제품 분기를 적용한다.

| 모델 | 예측식 및 단위 | 필요한 증거 |
|---|---|---|
| M0 | $\widehat m_f=m_c+b_0$, $b_0$ [kg] | 동일 조건의 최종량과 실제 명령 순간량 |
| M1 | $\widehat m_f=m_c+q_c t_{\rm eff}+m_d$, $q_c$ [kg/s], $t_{\rm eff}$ [s], $m_d$ [kg] | 독립 말기 유량, 폐쇄 응답, 배액 |
| M2 | $\widehat m_f=m_c+\int q_v dt+\Delta H-\int q_{\rm loss}dt$ | 과도 유량, 압력·개도, 재고·손실 |

여기서 $t_{\rm eff}=\int_{t_c}^{t_s}q_v(t)dt/q_c$ ($q_c>0$), $m_d=H_c-H_f-\int q_{\rm loss}dt$는 유효 관측구간의 순배액 보정이다. 시트가 닫힌 뒤 누설이 있으면 누설 적분을 별도 포함하거나 $t_s$ 이후의 실제 유량을 적분한다. 실제 흐름이 지연 d 후 선형으로 t_v 동안 0으로 줄어드는 경우 $t_{\rm eff}=d+t_v/2$이고, 지수 꼬리의 무한 적분은 $d+\tau$다. 이는 가정한 곡선의 정확한 적분이며 보편 폐쇄 곡선이 아니다. 단위와 사건 정의를 통일하지 않은 계수를 합치지 않는다.

관성 지배, 순방향, 단상 조건의 간소화 유량 지도 후보:

$$
q_{\rm ss}=C_d A(x)\sqrt{2\rho\max(p_{\rm up}-p_{\rm down},0)}.
$$

$C_d$ [무차원], $A$ [m²], $\rho$ [kg/m³], $p$ [Pa], $q_{\rm ss}$ [kg/s]. IEC의 정식 밸브 용량식에는 적용 조건 및 추가 보정이 있으며 이 식이 표준 전문을 대체하지 않는다. https://webstore.iec.ch/en/publication/2461 . 압력-유량-개도 실험 D07과 물 관망 코드 D08이 이 부분을 독립적으로 시험할 수 있다.

이산 엔진에서는 제어구간 내 $q_{\rm ss}$ 일정, $\dot q=(q_{\rm ss}-q)/\tau$로 가정하면

$$
q_{k+1}=q_{\rm ss}+(q_k-q_{\rm ss})e^{-\Delta t/\tau},\qquad
\Delta m_k=q_{\rm ss}\Delta t+(q_k-q_{\rm ss})\tau(1-e^{-\Delta t/\tau}).
$$

$q_k$ [kg/s], $\Delta t,\tau$ [s], $\Delta m_k$ [kg]. 이는 수치 구현용 해석식이며 모델 적합성은 D07/D08 또는 직접 실측으로 별도 확인한다. 명령/제품 반출 사건에서 구간을 분할한다. 시간 간격을 바꾸어 동일 이력의 적분값이 바뀌지 않는지 확인한다.

**식별가능성 검사:** 최종량만 관측하면 $q_c t_{\rm eff}+m_d$만 식별되는 경우가 많다. 예를 들어 $\Delta m_i=q_{c,i}t_{\rm eff}+m_d+\epsilon_i$에서 회귀 행렬의 각 행은 $[q_{c,i},1]$이다. 모든 $q_c$가 같은 값이면 행렬 계수(rank)는 1로, 두 계수는 분리 불가능하다. $q_c$가 변해도 배액이 그와 함께 변한다면 회귀의 절편을 물리적 배액이라고 단정할 수 없다. 이는 식 자체로부터의 도출이다. 공개 피펫/연동펌프 데이터에 밸브 $t_{\rm eff}$를 역으로 끼워 맞추는 것은 금지한다.

## 2. 신규 공개 데이터·벤치마크 상세 목록

### D01. DosePI — 제약 연동펌프 충전 반복 자료(대규모 C, 원파일 직접 확보 대기)

Davide Privitera, Alessandro Mecocci, Sandro Bartolini (2025), *Extensive Dataset for Peristaltic Pump Accuracy Enhancement in Pharmaceutical Environments*, Scientific Data 12, 1618. 논문 https://doi.org/10.1038/s41597-025-05902-z ; 전문 https://www.nature.com/articles/s41597-025-05902-z ; 공개 데이터의 논문 내 인용 DOI https://doi.org/10.6084/m9.figshare.28391645 .

| 항목 | 확인한 사실 / 제한 |
|---|---|
| 취득 | figshare DOI, 논문 Data Records 및 Fig. 5의 구조, info-datasets.md와 UTF-8 CSV. DOI/figshare/API 직접 열람은 403 또는 접근 불가였으므로 다운로드 검증·해시·정확한 byte 크기 not found |
| 크기 | 논문은 총 149,847건, 목표 0.1–2.0 mL 보고. 무보상 core는 42,756건: 0.2 mL 2,599; 0.3 mL 16,166; 1.2 mL 16,194; 2.0 mL 7,797 |
| 장치 | Flexicon PD12, MC100, 정제수, 관로 총길이 2 m, 600 rpm, 가속도 200 rpm/s, suck-back 설정 1(무단위 제어기 값으로 취급). 목표량에 따라 관·노즐 구성 변경 |
| 저울 | Wipotec SL-M 250/300; 표시 0.002 g, 선형성 ≤0.001 g, 반복성 ≤0.0005 g, 안정화 <120 ms. 세 교정점 0/50/100 g에서 ±0.010 g 판정. 이것은 저울 사양·교정 통과한계이며 충전별 확장불확도와 동일하지 않음 |
| 프로토콜 | 초기 퍼지 30 s, 초기 교정 5회, 이후 300회 단위로 재교정. 보상군의 경우 각 블록 100회 OFF, 200회 ON |
| 위치 | Methods: Hardware Setup, System Calibration and Measurement Accuracy; Data Records: Fig. 5, Tables 2–3; Technical Validation: Tables 4–8, Fig. 6–7 |
| 라이선스 | 논문은 CC BY-NC-ND 4.0 (https://creativecommons.org/licenses/by-nc-nd/4.0/). 별도 figshare 파일 라이선스는 이번 열람에서 not found. 논문 라이선스를 데이터나 코드에 자동 적용하지 않음 |
| 재현 코드 | 논문 Python 환경과 분석 방법 공개, 계측기/펌프 제어 프로그램 비공개. 동일 하드웨어의 실행 가능한 전체 패키지 not found |

모든 수치·구조 출처: https://www.nature.com/articles/s41597-025-05902-z . 데이터 위치의 근거: 위 논문 reference 15 및 https://doi.org/10.6084/m9.figshare.28391645 .

**검증 가능한 것:** 정제수의 반복 최종 충전량, 펌프 보정 전후 오차 분포와 교정 블록별 드리프트, 목표량별 산포, 시간 순서 예측 평가기의 회귀시험. 보상 ON 데이터를 보정되지 않은 물리 모델의 원시 충전으로 섞지 않는다.

**검증 불가:** 밸브 착좌 지연, 폐쇄 시트의 유량적분, 노즐의 독립 배액, 압력·점도 변화에 따른 폐쇄 곡선. 목표량 간 배관 치수도 바뀌므로 동일 밸브에서 목표량 하나만 변경한 효과로 해석할 수 없다.

**품질·알려진 제한과 수집 시 확인할 사항:**

- 논문 Data Records의 core 교정 구분자 -99, compensated 구분자 예측값 -1.0 전환은 충전 질량 관측이 아니다. 파서를 분리한다.
- 원문 1.2 mL core의 54개 하위집합 모두 Shapiro–Wilk 5% 기준에서 정규성 기각, ADF 기준 42/54개가 정상성 결과를 보였다. 저자들은 하위집합 산포가 다름을 보고했다. 평균의 안정성이 개별 품질의 안정성과 같지 않음을 시험할 수 있다. ADF 기각을 모든 정상성의 증명으로 해석하지 않는다.
- 온도를 명시적으로 연속 모니터링하지 않았고 주기 교정이 영향을 완화한다고 저자들은 설명한다. 온도와 점도의 인과 효과는 따로 식별할 수 없다. 블록 사이 교정은 상태 초기화/변화이지 연속 운전 중 무시할 사건이 아니다.
- 원문은 mL에 1000을 곱해 mg로 변환해 분석했다. 물의 밀도를 1 g/mL로 놓은 명목 환산과 독립 질량 계측의 정확한 환산을 구분한다.
- 논문 서술의 하위 자료 수 합산 점검: core 42,756 + AR 38,826 + GRU 12,801 + 사전 학습 GRU 25,248 + LSTM 16,790 + training 11,775 = 148,196. 명시된 전체 149,847과 1,651 차이가 난다. training은 다른 실험에서 추출했다고 설명되어 중복 여부도 점검해야 한다. 또 AR 기술의 'five'와 열거된 네 설정점도 확인 필요. 이것은 논문 서술을 바탕으로 한 자체 산술 점검이지 원자료의 오류가 확인된 것은 아니다. 다운로드 후 파일 목록, 유효 행·구분자·중복 블록과 맞춰 정정해야 한다.
- 저울의 선형성/반복성 사양은 입력 불확도에 기여하지만 결합 불확도 전체가 아니다. 각 행의 교정 공분산, 물 실제 온도 및 밀도 이력, 명령 시간 이력, 배액량, 개별 레코드 불확도: not found.

출처: https://www.nature.com/articles/s41597-025-05902-z . 위 사용 제한·파서 및 분할 규칙은 해당 설명에 기반한 본 보고서의 제안이다.

### D02. LiqTransferOptimizer — 점성액 반복 순질량 CSV 및 코드(실제 읽고 재계산한 C)

Pablo Quijano Velasco, Kai Yuan Andre Low, Chang Jie Leong, Wan Ting Ng, Selina Qiu, Shivam Jhunjhunwala, Bryant Li, Anne Qian, Kedar Hippalgaonkar, Jayce Jian Wei Cheng (2024), *Optimization of liquid handling parameters for viscous liquid transfers with pipetting robots, a “sticky situation”*, Digital Discovery 3, 1011–1020. https://doi.org/10.1039/D3DD00255A ; https://pubs.rsc.org/en/content/articlehtml/2024/dd/d3dd00255a ; 저장소 https://github.com/Quijanove/LiqTransferOptimizer .

- 취득: GitHub main 브랜치의 Data 디렉터리 또는 저장소 clone. Data/Opentrons, Data/Sartorius, Data/Plots의 원자료/요약/시각화 스크립트. https://github.com/Quijanove/LiqTransferOptimizer/tree/main/Data
- 코드: BO_liquid_transfer.py, MOBO_liquid_handling_paramters.ipynb, Opentrons_calibration_commands.ipynb, requirements.txt 등이 저장소에 있다. README에는 최적화·교정 프로토콜이 설명되어 있다. https://github.com/Quijanove/LiqTransferOptimizer
- 라이선스: GitHub 플러그인으로 LICENSE를 직접 읽음(2023 Quijanove, MIT, blob 6239f13c9e5411a7ea44b473bbc22d515d028e6f). https://github.com/Quijanove/LiqTransferOptimizer/blob/main/LICENSE . 저장소의 MIT는 소프트웨어 및 관련 문서를 대상으로 하므로 별도 명시되지 않은 실험 데이터의 산업 재배포 조건은 권리자에게 확인한다. 논문은 별도의 출판물 라이선스이다. 데이터 전용 명시 라이선스 not found.
- 데이터 크기: GitHub API tree main을 재귀 조회하여 Data/ 하위 .csv blob 46개, 합계 340,789 byte(코드·그림 및 다른 형식 제외) 확인. https://api.github.com/repos/Quijanove/LiqTransferOptimizer/git/trees/main?recursive=1 . 행 수 전체는 계산하지 않았다. 세 개의 반복 시험 파일에서는 각 30행을 실제 확인했다.
- 실험 조건: 저자들은 25 °C의 뉴턴 점도 표준 약 204, 505, 817, 1275 cP와 Opentrons P1000 gen2, Sartorius rLine1000 피펫을 사용했다. 1 cP = 0.001 Pa·s이므로 0.204–1.275 Pa·s. 이는 시험 유체의 점도 범위이지 모든 코팅액의 적용범위나 밸브 시간상수 범위가 아니다. 목표는 1000 µL 전달의 시간과 오차 최적화이다. https://doi.org/10.1039/D3DD00255A ; https://github.com/Quijanove/LiqTransferOptimizer
- Fig. 5의 저울 질량-시간 곡선은 흡입 단계의 동특성을 보여준다. 고점도 조건에서 미분한 질량신호가 저울 잡음을 증폭하므로 적합 곡선을 이용한 유량 추정을 제안한다. 논문의 5% 전달 정확도는 최적화 연구의 목적이며 밸브 폐쇄 모델의 허용한계가 아니다. 해당 CSV의 질량 열은 최종 전달량이다. https://doi.org/10.1039/D3DD00255A

#### 직접 확인한 원시 파일과 열

표의 행 수 및 설정값은 GitHub 플러그인으로 아래 파일을 직접 읽어 산출했다. $V$는 µL, rate는 명령 체적유량(µL/s), delay는 s, density는 g/mL, m은 g로 사용한다. CSV 열 이름 자체에는 단위가 없으므로 논문의 µL 단위 및 다음 차원 검산과 함께 사용한다.

| 파일 / SHA | 설정과 반복수 | 공개 경로 |
|---|---|---|
| Viscosity_std_204_Opentrons_HO_test.csv / 5c3b1e6c6d438c9387fc10e2fc267366766458bf | 300/500/1000 µL 각 10회; aspiration_rate 100, dispense_rate 30, density 0.8639 | https://github.com/Quijanove/LiqTransferOptimizer/blob/main/Data/Opentrons/Human/Best_parameter_gravimetric_test/Viscosity_std_204_Opentrons_HO_test.csv |
| Viscosity_std_505_Opentrons_MOBO_test.csv / 2113cc990af61675612595e5a2fc8af2e67be9f7 | 300/500/1000 µL 각 10회; aspiration_rate 41.421378, dispense_rate 6.981681, delay_aspirate 5, delay_dispense 5, density 0.8683 | https://github.com/Quijanove/LiqTransferOptimizer/blob/main/Data/Opentrons/MOBO/Best_parameter_gravimetric_test/Viscosity_std_505_Opentrons_MOBO_test.csv |
| Viscosity_std_1275_Sartorius_FA_MOBO_test.csv / 114bf845eb4655e44f55fd7dea19b81986a126c1 | 300/500/1000 µL 각 10회; aspiration_rate 3.749944322, dispense_rate 4.611134083, delay_aspirate/dispense 10/10, density 0.8736; liquid_level 열도 존재 | https://github.com/Quijanove/LiqTransferOptimizer/blob/main/Data/Sartorius/Fully_autoamted_optimization/Best_parameter_gravimetric_test/Viscosity_std_1275_Sartorius_FA_MOBO_test.csv |
| Viscosity_std_204_Opentrons_MOBO.csv / e589048942ec36fd05475d1effe2a393e27d3424 | 최적화 기록 40행, volume, aspiration_rate, dispense_rate, %error, time_asp_1000, acq_value 등. 해당 파일에 m 직접 열 없음 | https://github.com/Quijanove/LiqTransferOptimizer/blob/main/Data/Opentrons/MOBO/Optimization/Viscosity_std_204_Opentrons_MOBO.csv |

204 cP human 파일의 첫 행($V=1000$, $\rho=0.8639$, $m=0.8813$)을 이용한 단위 검산:

$$
m^\star[\mathrm g]=\rho[\mathrm{g/mL}] V[\mathrm{\mu L}]/1000,\qquad
E_{\%}=100(m-m^\star)/m^\star.
$$

직접 계산하면 명목 질량 0.8639 g, 상대 전달 오차 약 +2.0141%; CSV의 %error 2.014122005와 일치한다. 따라서 이 m 열은 적어도 해당 행에서 g 단위 전달 질량으로 해석 가능하다. 전체 파일의 스키마·단위 검증을 자동화한다. 원행 URL: https://github.com/Quijanove/LiqTransferOptimizer/blob/main/Data/Opentrons/Human/Best_parameter_gravimetric_test/Viscosity_std_204_Opentrons_HO_test.csv .

**검증 가능:** 다중 설정점의 반복 순질량과 전달 손실/오차, 설정 유량·점도·대기시간 조건에서 최종량의 축약 응답, 데이터 처리 및 보류 평가 구현. 양압 밸브가 아닌 기구에서도 질량 출력 인터페이스를 재사용할 수 있다.

**검증 불가 및 알려진 제한:** 피펫의 흡입과 배출 모두 최종량에 영향을 준다. 설정 유량과 실제 순간 유량의 동등성, 특히 압축성 공기층·점성에 의한 지연은 성립하지 않을 수 있다. Fig. 5는 흡입 단계이지 밸브 폐쇄 후 배액 실측이 아니다. 행별 밸브 명령/착좌/시트 유량/노즐 배액 이력, 기준 저울의 독립 확장불확도와 밀도 불확도의 완전한 예산, 장비 간 독립 검증용 블라인드 파일은 not found. 최적화용 행과 별도 반복 검증용 행, 목표량이 다른 행을 구분한다. 이 자료의 최종량 오차를 전부 '폐쇄 후 초과질량'이라고 부르지 않는다.

### D03. Sidekick — 솔레노이드 구동 정량펌프의 공개 하드웨어 및 반복 계량 그림(B/C와 F의 보조 자산)

Rodolfo Keesey, Robert LeSuer, Joshua Schrier (2022), *Sidekick: A Low-Cost Open-Source 3D-printed liquid dispensing robot*, HardwareX 12, e00319. https://doi.org/10.1016/j.ohx.2022.e00319 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9168727/ ; 저장소 https://github.com/rodolfokeesey/Liquid-Handler .

| 항목 | 내용 |
|---|---|
| 취득 및 규모 | 4개의 솔레노이드 구동 양변위 펌프, 명목 10 µL 단위, Raspberry Pi Pico/MicroPython. 두 장치 시험. 첫 장치 각 펌프 10 µL 20회와 100 µL 11회 반복; 두 번째 장치 80–350 µL의 다섯 목표량 각 3회 |
| 원자료 위치 | 논문 Validation and characterization, Fig. 61–62, Table 1 및 두 번째 장치의 범위 시험 서술. CSV/모든 개별 계량 및 시간 파일 not found. Fig. 번호는 공개 전문 색인 기준 |
| 불확도 | 두 번째 장치 물 시험 21.4 °C, 저울 추정 ±0.2 mg; 포함인자·추가 불확도 예산 not found |
| 알려진 성능 제한 | 두 번째 장치의 저자 보고 반복 상대오차 범위 0.6–2.1%, 전체적으로 명목보다 약 11% 과다 전달. 첫 장치 펌프별 100 µL 시험 기반 1회 평균 9.5–12.0 µL |
| 라이선스 | 저장소 README에서 CERN-OHL-S v2 명시. https://github.com/rodolfokeesey/Liquid-Handler/blob/main/license.txt ; https://ohwr.org/cern_ohl_s_v2.txt . 소스 재배포·변경 및 제품 제작 시 해당 의무 확인. 논문 및 데이터의 별도 권리는 구분; 원시 데이터 전용 라이선스 not found |
| 파일 위치 | 3D_Assets, PCB, Pico_Snapshot, Supporting_Documentation. 다운로드 아카이브의 byte 크기 not found |

실험 수치·장치 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC9168727/ ; 제작·권리: https://github.com/rodolfokeesey/Liquid-Handler .

이 장치는 솔레노이드가 있어도 압력 구동 연속 유량을 차단하는 일반 충전 밸브와 같은 기구가 아니다. 양변위 1회 토출량 및 반복 누적 오차 모형의 검증, 저비용 하드웨어 제작에 사용한다. 100 µL에 10회 동작이 필요하다면 독립 오차 가정 아래 분산이 합산되지만 공통 바이어스는 회수에 비례한다. 정확한 유도: $\operatorname{Var}(\sum X_i)=\sum\operatorname{Var}(X_i)+2\sum_{i<j}\operatorname{Cov}(X_i,X_j)$. 독립성을 입증하지 않은 채 제곱근 법칙을 강제하지 않는다. 물리적 폐쇄 지연과 드립량: not found.

### D04. JAMS — 상류 저장부의 연속 중량 모니터링 실험 및 장치(B/F)

Justin Shumate, Pierre Baillargeon, Timothy P. Spicer, Louis Scampavia (2018), *IoT for Real-Time Measurement of High-Throughput Liquid Dispensing in Laboratory Environments*, SLAS Technology 23(5), 440–447. https://doi.org/10.1177/2472630318769454 ; https://www.sciencedirect.com/science/article/pii/S2472630322012602 .

취득 경로는 논문의 Materials and Methods, Table 1(부품), Fig. 1–3(저울·IR 센서·연동 및 시간 기록), Fig. 4(정상 분주 예시)이다. 저자는 Arduino와 네트워크 DB 등을 이용한 계측 시스템을 설명한다. Fig. 4의 정상 12개 plate 사례에서 plate간 CV <5% 보고. 출처 https://journals.sagepub.com/doi/10.1177/2472630318769454 .

검증 가능한 것: 상류 저장부 감량과 센서 사건을 동기화하는 계측 구조, 분주 주기별 소비량 편차, 이상 검출의 입출력 계약. 이 측정은 제품 수용부 질량이 아니므로 누출·노즐 잔류·비행 중 손실이 있으면 차이가 난다. 여러 well에 분주된 총량으로 개별 well이나 개별 밸브 폐쇄 질량을 식별할 수 없다.

자료 범위: 공개 논문 그림, 부품표, DB 구조 서술. 전체 원시 DB 덤프, 코드의 독립 다운로드 저장소, 구체적인 소프트웨어 라이선스, 전체 데이터 크기·불확도 및 펄스별 질량 이력: not found. 논문의 공개 열람과 Arduino 등 구성 요소의 공개 소프트웨어 성격만으로 JAMS 전체를 MIT 또는 다른 허가 라이선스로 선언하지 않는다. 재현 장치 설계 참고에 한정한다.

### D05. NIST Inkjet Metrology I/II — 잔류 토출과 동특성 실패의 독립적인 액적 계량 벤치마크(D/B)

R. Michael Verkouteren, Jennifer R. Verkouteren (2009), *Inkjet Metrology: High-Accuracy Mass Measurements of Microdroplets Produced by a Drop-on-Demand Dispenser*, Analytical Chemistry 81(20), 8577–8584. https://doi.org/10.1021/ac901563j ; https://www.nist.gov/publications/inkjet-metrology-high-accuracy-mass-measurements-microdrops-produced-drop-demand .

동일 저자 (2011), *Inkjet Metrology II: Resolved Effects of Ejection Frequency, Fluidic Pressure, and Droplet Number on Reproducible Drop-on-Demand Dispensing*, Langmuir 27(15), 9644–9653. https://doi.org/10.1021/la201728f ; https://www.nist.gov/publications/inkjet-metrology-ii-resolved-effects-ejection-frequency-fluidic-pressure-and-droplet .

| 실험 / 위치 | 관측 및 규모 | 유효성·제한 |
|---|---|---|
| 2009, Abstract 및 본문 방법 | 이소부탄올 피에조 DOD의 중량 계량. >100 Hz에서 반복도 0.2%, 상대 결합표준불확도 0.9%. 4 Hz에서 증발로 제한되며 표준불확도 1.4%; burst 계량한계 72 µg (1490방울), 표준불확도 1.0% | 다량의 액적에 대한 중량법 정량한계; 개별 밸브 폐쇄의 시간상수 아님 |
| 2011, Fig. 4 및 Experimental Section | 압력 7수준×주파수 4수준×3반복 = 168 측정; 20,000방울 burst. 해당 노즐의 압력 창 -15.1~+0.7 hPa | 범위 밖 공기 흡입/액체 배어 나옴. 절대 공장 압력 범위가 아님 |
| 2011, Table 1 및 Fig. 5, 7 | burst 길이 19수준(1–20,000방울), 500/5556/20000 Hz, 조건당 5반복, 합계 285 측정 | 500 Hz의 비교적 일정한 질량과 공진/반공진의 과도 질량 차이를 비교. 종료 후 추가 액적 관찰 |
| 2011, Uncertainty Evaluation | 계량 imprecision 0.2–0.5%, 차분 저울 교정 불확도 0.1%, 압력 불확도 0.10 hPa | 해당 저자 계측 조건의 값. 일반 산업 밸브의 허용한계 아님 |

출처: 위 NIST 공식 페이지 및 https://doi.org/10.1021/la201728f . 논문은 미국 정부 저작물 표시가 되어 있으며, 별도 원자료/코드 라이선스 및 공개 반복별 전자 테이블은 not found. 논문과 supporting information(압력 제어, 반복성, 식 검증, 공기저항)의 위치는 출판사 페이지에서 확인했다. 해당 문헌의 반복별 원시 질량 CSV, 각 액적의 실시간 질량 및 별도 드립 시계열: not found. 표와 그림은 조건별 집계 벤치마크로만 사용한다.

지배량 예: $m_{\rm drop}=(M_2-M_1)/N$ [kg/drop], $M_1,M_2$는 같은 기준 시간으로 외삽한 전후 질량 [kg], $N$은 실제 측정에 대응하는 토출 수(또는 burst 수라면 결과는 kg/burst). 두 burst 평균량 차분의 $[M(n)-M(n-x)]/x$는 마지막 x개 액적의 평균 추정값이지 각 방울을 직접 저울로 측정한 값이 아니다. 2011 논문 Eq. 3 및 관련 방법. 종료 후 추가 액적은 정의한 토출 수와 실제 수용 질량이 달라질 수 있는 반례다.

이 사례로 M1을 검증할 수 있다고 주장하지 않는다. 대신 미세 토출에서 고정 보정량의 불변성이 깨질 수 있는 공진/압력/펄스 수의 실패 가드를 시험한다.

### D06. 독립 광학-중량 계량의 일치 벤치마크(F/D)

Lindsay C. C. Elliott, Adam L. Pintar, Craig R. Copeland, Thomas B. Renegar, Ronald G. Dixson, Robert Ilic, R. Michael Verkouteren, Samuel M. Stavis (2022, 온라인 2021), *Sub-picoliter Traceability of Microdroplet Gravimetry and Microscopy*, Analytical Chemistry 94(2), 678–686. https://doi.org/10.1021/acs.analchem.1c02640 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9888669/ ; https://www.nist.gov/publications/sub-picoliter-traceability-microdroplet-gravimetry-and-microscopy .

취득: 공개 본문 Fig. 2(중량 시간 추세), Supporting Information(공개 PMC에 1.6 MB PDF로 표시; Table S6 기준 질량 교정, S7 주파수, Fig. S4 영상 타이밍). 약 70 pL 액적에 두 계측법의 95% 포함구간 ±0.6 pL(약 ±0.9%), 두 평균 측정법 간 RMS 편차 0.2 pL. burst 모드 입력은 999방울 4회, 연속 모드 명목 100 Hz, 독립 오실로스코프 측정 100.009 Hz. 출처 위 세 공식 원문. 파일 단위의 측정 CSV, 코드·데이터 전용 라이선스, 전체 원시 표의 정확한 행 수: not found. PDF의 시각 판독/숫자 추출은 이번에 실시하지 않았다.

검증 가능: 실험 설계의 독립 관측 일치 및 몬테카를로 불확도 구조, 고속 영상의 광학 한계, 증발 보정. 검증 불가: 공장용 밸브의 닫힘 계수. 저자가 제시한 두 측정방법의 일치를 우리 제품의 허용오차로 가져오지 않는다.

### D07. 실제 밸브·관로 동특성 데이터(D) — 압력 및 개도 계수 검증

**D07a** Silvia Meniconi, Bruno Brunone, Filomena Maietta (2021), *Pressure signals acquired in a pipe network at the Water Engineering Laboratory of the University of Perugia, Italy*, Zenodo v1. https://doi.org/10.5281/zenodo.5535442 ; https://zenodo.org/records/5535442 .

- 공개 원파일: 5u_q015.mat, 1.6 MB, MD5 548b09dfda89bb355e987647f5885790. 저장소 페이지에서 파일명·크기·해시 확인. License CC BY 4.0. https://creativecommons.org/licenses/by/4.0/ .
- 두 100 m×100 m 관망 루프에서 분기관 끝 밸브의 빠른 완전 폐쇄에 의한 압력 수두 시간 이력. t=0이 조작 시작. 저장소 설명 근거. 데이터 행 수, 센서별 불확도, 동기화된 시트 유량 및 최종 수집 질량: not found. 이번 조사에서는 MAT 바이트를 다운로드하거나 배열을 분석하지 않았다.
- 사용: 실제 압력 과도 해석에 대해 축약 1차 모델의 실패 여부, 반사 및 감쇠 시간의 평가. 사용 불가: 노즐의 액적과 최종 제품 질량.

**D07b** Li Zhao, Yusi Yang, Tong Wang, Wensheng Han, Rongchu Wu, Pengli Wang, Qiaoning Wang, Liang Zhou (2020), *An Experimental Study on the Water Hammer with Cavity Collapse under Multiple Interruptions*, Water 12(9), 2566. https://doi.org/10.3390/w12092566 ; https://www.mdpi.com/2073-4441/12/9/2566/s1 .

| 공개 보조자료 위치 | 물리량 및 시험의 의미 |
|---|---|
| Tables S2, S3 | 관 재질별 파속: 보고값 plexiglass 500.7 m/s, steel 1221.7 m/s |
| Tables S4–S6, Fig. S7 | 개폐 과정 개도별 저항계수 자료 및 적합 곡선, 정상유량과 양단 압력으로 추정 |
| Table S7, Fig. 10–11 | 초기 유량/폐쇄 시간에 대한 수격 압력 및 공동 길이 |
| §2.1–2.3 | 물, 200 m 관로, 0.2–5 s 조절 가능한 급폐쇄 장치. 실험 초기유량 58–77.7 m³/h, 별도 폐쇄시간 변화 0.6–1 s |

출처: https://doi.org/10.3390/w12092566 . 논문 서술 및 보조자료 목록을 확인했다. 실제 보조파일의 수치표 열람은 직접 출판사 429 오류로 완료하지 못했다. 따라서 저항계수의 구체 최소/최대 및 반복 측정 원자료·완전 불확도, 보조자료 파일 바이트 크기와 별도 라이선스는 not found. 소스가 확인되는 즉시 파일·권리·측정 단위부터 확인한다.

해당 문헌에서 사용할 지표의 차원은 $\Delta p=\zeta\rho v^2/2$, 따라서 $\zeta=2\Delta p/(\rho v^2)$ [무차원]; $v=Q/A$ [m/s]. 양단 압력의 국부손실 성분만 써야 하고 탭 사이의 관로 손실·고도 차를 분리한다. 이 식은 정상 국부손실 모델을 적합하기 위한 것으로 수격 도중의 압력차를 그대로 저항계수로 변환하지 않는다.

공개 측정 사례: 1 s 폐쇄에서 초기 유량 58 m³/h의 지점 1/2 최대 압력 6.1/4.2 bar, 70.75 m³/h의 7.3/5.1 bar. 이 비교는 해당 실험의 압력 결과이며 충전 질량이 아니다. 공동이 생기면 단상 비압축 유량식의 전제도 깨진다. 측정 유량-저항의 교정과 과도 응답의 보류 시험을 나누는 좋은 후보이다.

**D07c — 공개된 것처럼 보이지만 제한된 자료.** *A reproducible preprocessing and feature-engineering workflow for hydraulic transient data under controlled experimental conditions*, Measurement (2026), https://doi.org/10.1016/j.measurement.2026.122245 . SANDBOX의 268개 시나리오, 0.2 s 통합 간격 등은 논문에 나와 있으나 Data availability는 제도상 기밀로 원시/가공 자료의 공개를 제한한다고 명시한다. Appendix의 7 MB 보조 ZIP 표기와 공개 제한 문구가 함께 있어 실제 내용을 확인하지 않고 공개 원시 데이터라고 분류하지 않는다. 저자 전체 서지/실제 ZIP 라이선스·원자료 not found(직접 다운로드 검증 미실시). 이 문헌은 비동기 센서·결측·이상치 처리 체크리스트의 후보이지 M117 공개 데이터 입수 완료가 아니다.

## 3. (c) 수치 계수와 적용영역을 데이터 자산별로 제한할 것

다음 값은 새로운 자료에 나타난 조건 또는 계측 특성이다. 단위를 통일했더라도 서로 다른 기구에서 측정된 숫자를 밸브의 공통 사전분포로 혼합하지 않는다.

| 값/범위 | 무엇의 계수인가 | 측정 조건과 출처 | M117 사용 판정 |
|---|---|---|---|
| 204–1275 cP(0.204–1.275 Pa·s) | 뉴턴 점도 표준 | 25 °C, 공기치환 피펫. https://doi.org/10.1039/D3DD00255A | 점도별 최종량의 보조 시험. 비뉴턴 슬러리·접착제로 이전 금지 |
| 0.8639, 0.8683, 0.8736 g/mL | 각 공개 CSV density 필드 | D02 세 파일, https://github.com/Quijanove/LiqTransferOptimizer/tree/main/Data | 해당 파일의 목표 질량 환산. 독립 밀도계 불확도 not found |
| 41.421378/6.981681 µL/s, 대기 5/5 s | 505 cP 피펫 명령 설정 | D02 MOBO 반복 파일 | 명령 입력. 실제 시트 유량, 전기 지연과 무관 |
| 0.2–5 s, 실험 0.6–1 s | 관로 시험 밸브의 폐쇄 장치 및 시험 설정 | Zhao 외(2020) §2.1/§2.3, https://doi.org/10.3390/w12092566 | 거대 관로의 과도 응답 가드. 소형 충전기 지연값으로 이전 금지 |
| 500.7, 1221.7 m/s | 압력파 전파 속도 | Zhao 외(2020) 관 재질별, Tables S2–S3, https://doi.org/10.3390/w12092566 | M2 외부 해석 코드에 실험 형상과 함께 입력 |
| -15.1~+0.7 hPa | 피에조 노즐의 작동 압력 창 | Verkouteren 외(2011) 이소부탄올, https://doi.org/10.1021/la201728f | 기포/배어 나옴 가드의 구체 사례; 일반 밸브 범위 아님 |
| 0.9% 상대 결합표준불확도 | 중량법 측정의 불확도 | Verkouteren 외(2009), >100 Hz, https://doi.org/10.1021/ac901563j | 계측 방법 한계, 물리 산포와 구분 |
| $t_{\rm eff}$, $m_d$, $\tau$의 산업별 독립 측정 범위 및 상관행렬 | 우리 M1/M2 직접 계수 | not found | 장비별 측정 전 임의 숫자 등록 금지 |

기존 총론에서 조사한 4.8 ms 미세 밸브 폐쇄 사례와 30 ms 산업 설계 예시는 이 표에 합쳐 새로운 '실측 범위'를 만들지 않았다. 기존 출처 https://freidok.uni-freiburg.de/data/219318 ; https://doi.org/10.3390/app9122491 .

실패 가드 제안:

1. 압력파 왕복시간 $t_a=2L/a$ [s]와 폐쇄시간 $t_v$ [s]의 비 $t_v/t_a$를 기록한다. $L$ [m], $a$ [m/s]. 비가 작아지는 조건은 관로 과도 모델을 평가할 우선 후보이지 모든 실제 장비에 적용되는 합격 경계는 아니다. 과도 해석 근거 https://doi.org/10.1016/j.advengsoft.2020.102884 ; https://doi.org/10.3390/w12092566 .
2. Reynolds 수 $Re=\rho vD/\mu$ 및 모세관수 $Ca=\mu v/\gamma$를 함께 기록한다. $D$ [m], $\mu$ [Pa·s], $\gamma$ [N/m]. 이는 기하·물성·속도 의존 조건을 기록할 무차원 정의이다. 장비별 $Re$, $Ca$ 한계의 독립 실측값 not found. 노즐·기구 변경 시 검증 영역 재등록. 범위 근거 https://webstore.iec.ch/en/publication/2461 ; 압력 및 액적 과도 사례 https://doi.org/10.1021/la201728f .
3. $t_r$ 또는 휴지시간을 바꾸어도 최종량이 같다는 가정을 따로 검증한다. 제품 반출 이후 배액, 흡입 복귀, 첫 분주 누락, 공동 및 기포는 상태와 이벤트를 유지한다. 해당 장치별 정량 경계 not found.
4. 훈련 데이터가 목표량별 노즐까지 함께 바뀐 경우, 목표량 단독의 교정 효과가 식별되었다고 기록하지 않는다. D01은 이 제한에 해당한다. https://doi.org/10.1038/s41597-025-05902-z .

## 4. 오픈소스 실행 코드·시험대와 검증용도

### D08. TSNet — 과도 유동 코드의 독립 비교

Lu Xing, Lina Sela (2020), *Transient simulations in water distribution networks: TSNet python package*, Advances in Engineering Software 149, 102884. https://doi.org/10.1016/j.advengsoft.2020.102884 .

| 항목 | 내용 |
|---|---|
| 취득 | https://github.com/glorialulu/TSNet ; https://pypi.org/project/tsnet/ ; pip install tsnet (버전 및 의존성은 실행 전 고정) |
| 라이선스 | MIT, 공식 문서 및 저장소 명시. https://tsnet.readthedocs.io/en/latest/readme.html |
| 규모 | 문서에는 end-valve closure, pump operations, burst/leak 예제와 Tnet 비교가 있음. 저장소 전체 byte/예제별 시계열 행 수 not found. README의 0.2.2 안내와 PyPI 변경이력의 0.3.0 등 표기가 달라 실제 설치 버전 고정 필요 |
| 입력 | EPANET INP 관망, 파속, 초기 정상 상태, 밸브 폐쇄 시작·지속시간·최종 개도·곡선 상수. https://tsnet.readthedocs.io/en/latest/transient.html ; https://github.com/glorialulu/TSNet/blob/master/docs/transient.rst |
| 출력 | 압력 수두, 유속 등 네트워크 시간 이력; 직접 최종 제품 질량 아님 |
| 알려진 제한 | 밸브/펌프 양단 노드 수요 및 다분기 junction 지원 제한, 가능한 정상상태 해 필요, 물 밀도 1000 kg/m³ 가정의 수두 단위, 초기조건 기반 마찰계수 변환. https://tsnet.readthedocs.io/en/latest/limitations.html |

TSNet은 물 관망 특성선법(MOC)을 이용한다. M117의 고정 보정량과 관로 과도 모델을 비교하는 독립 계산 경로다. 1차 근사에서 물의 압력 변화를 예측한 뒤 공개 압력 시험과 비교하거나, 동일 밸브 개도 스케줄의 두 코드 응답을 비교할 수 있다. 그러나 소프트웨어끼리 일치하는 것은 수치적 교차 확인이며 실제 실험과 일치하는지를 대신하지 않는다. 노즐의 자유 표면·비행·착좌/배액 상태는 별도 필요하다. 직접 노즐 질량 benchmark not found.

TypeScript 도입 후보: https://tsnet-ts.github.io/TSNet-ts/about.html 에서 TSNet-TS가 엔진 @tsnet-ts/ts-net의 MIT와 웹 앱의 PolyForm Noncommercial을 구분한다. 코드 https://github.com/tsnet-ts/TSNet-ts . 원 Python과 독립 구현의 차이, 테스트 재현성, 패키지 크기 및 실제 정확도는 이번 조사에서 미검증/not found. 기존 공통 물리 엔진에 FMI/Modelica 연결과 자체 TS 모델의 수치 비교를 추가할 경우 후보로만 등록한다.

### D09. 모델 구현의 검증 자료와 계측 지침

| 자산 | 취득·라이선스·규모 | 무엇을 검증하는가 / 한계 |
|---|---|---|
| 기존 총론의 Modelica Standard Library ValveIncompressible | https://doc.modelica.org/Modelica%204.0.0/Resources/helpWSM/Modelica/Modelica.Fluid.Valves.ValveIncompressible.html ; https://github.com/modelica/ModelicaStandardLibrary . 공식 모델 설명, 이번 별도 라이선스 파일 재열람 및 크기 not found | 개도-유량 모델 및 필터 비교. 수치 안정화 개도와 실제 누설은 분리. 제품 노즐 잔류 정답은 아님 |
| DKD-R 8-2 Revision 1 (PTB/DKD, 2024 영어 번역) | https://doi.org/10.7795/550.20240528 ; https://oar.ptb.de/resources/show/10.7795/550.20240528 . 22쪽, CC BY-NC-ND 3.0 DE | 피스톤형 반복 디스펜서의 독립 계량과 불확도 예산 방법. 밸브 차단량 데이터 아님 |
| ISO 8655-6:2022 | https://www.iso.org/standard/75211.html . 공식 범위 공개, 16쪽, 유료 전문 및 재배포 라이선스는 확인하지 않음 | 피스톤식 용량기구의 중량 기준 계량 절차. 공압밸브 전체에 강제 적용할 수 없음 |
| OIML R 61-2:2017 | https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf . 공식 공개 표준문서, 크기/재배포 허가 not found | 자동 중량 충전기 시험을 정의하는 기존 총론의 기준. 이번 새 공개 반복 데이터가 아님 |
| JCGM 100/106 | https://www.bipm.org/en/committees/jc/jcgm/publications . 공식 지침 접근, 자료별 재사용 권리·크기는 미확인 | 불확도 전파와 적합성 판정. 모델 허용한계 자체를 정해 주지 않음 |

오픈소스 하드웨어 D03, 계측구조 D04, 최적화·반복 CSV D02, 과도 해석 D08을 독립 층으로 조합하면 시뮬레이터의 입력→상태→출력에 필요한 시험 환경을 구축할 수 있다. 그러나 이 조합을 실제 제작하거나 운영한 것은 아니다.

### D10. 경쟁대회와 부적합한 자료

공개 검색으로 다음 주제의 자료를 탐색했다: industrial fill mass dataset, liquid dispensing gravimetric calibration CSV, solenoid valve transient flow, open source drop-on-demand dispenser, peristaltic dosing data, viscous liquid handling, water hammer benchmark, figshare/Zenodo/GitHub. 직접적인 '밸브 차단 후 질량 예측' 경쟁대회, 평가 서버, 공식 train/test split와 정답, 표준 원시 공장 벤치마크: not found.

공개 자료라도 다음은 데이터 카탈로그에서 제외 또는 별도 분류한다.

| 자료 | 제외 사유 |
|---|---|
| 자동 액체 디스펜서 힘 데이터(Sitorus, Cebro, Devianti, Bulan, 2021, Mendeley Data v2, CC BY 4.0) https://doi.org/10.17632/vxfg6b58fb.2 | 물·비누 등의 누름/당김 힘 자료이지 질량·유량 또는 시트 차단 자료가 아님. 힘 단위/제어기 검증 별도 가능. 파일 크기는 not found |
| SANDBOX 2026 위 D07c | 원시 파일 공개 제한과 보조파일 표시가 병존하여 미확인. 공개 benchmark로 세지 않음 |
| DosePI의 보상 데이터 중 training 추출 자료 | 출처 블록과 중복 가능성 검토 전 학습·검증에 동시에 쓰지 않음 |
| 합성 시뮬레이터 출력, 코드간 일치 | 구현 검증 등급 E. 독립 실측 A 또는 B로 세지 않음 |

## 5. (d) 공개 반복 충전·계측 불확도 확보 판정

| 자료 | 복수 설정점 및 반복 | 개별 최종 질량 | 독립 불확도 | 명령·유량·배액 동기화 | 결론 |
|---|---|---|---|---|---|
| D02 점성 피펫 | 3 목표량×10회(직접 본 파일별) | CSV 직접 확인 | 완전한 확장불확도 not found | not found | 지금 바로 보조 질량 테스트 실행 가능 |
| D01 제약 연동펌프 | 논문상 다중 목표, 300회 블록 | CSV 존재 논문 명시, 다운로드 미확인 | 저울 사양·교정 절차, 행별 불확도 not found | not found | 확보 및 라이선스 확인 우선 |
| D03 Sidekick | 두 장치, 복수 반복량 | 그림 및 표, CSV not found | 추정 ±0.2 mg 사례 | not found | 하드웨어 재현 후보 |
| D04 JAMS | 정상 plate 12건 예시 | 상류 저장부 질량 그림 | 완전한 예산 not found | IR 사건·저울, 시트 폐쇄와 직접 동기화 not found | 기록계 설계 |
| D05/06 NIST 액적 | 다중 압력/주파수/burst 반복 | 조건별 집계·그림, CSV not found | 정량 불확도 있음 | 피에조 구동·광학, 밸브 시트 없음 | 계측 및 과도 반례 |
| 기존 직접 밸브 Kartmann/Bammesberger | 목표·압력·명령별 집계 | 개별 행 not found | 계측법 불확도 일부 | 일부 별도 그림 | A 전체가 아닌 B |

출처: D02 https://github.com/Quijanove/LiqTransferOptimizer/tree/main/Data ; D01 https://doi.org/10.1038/s41597-025-05902-z ; D03 https://doi.org/10.1016/j.ohx.2022.e00319 ; D04 https://doi.org/10.1177/2472630318769454 ; D05 https://doi.org/10.1021/la201728f ; D06 https://doi.org/10.1021/acs.analchem.1c02640 ; 기존 직접 자료 https://freidok.uni-freiburg.de/data/219318 ; https://doi.org/10.3390/mi4010009 .

여기서 **공개 반복 충전 원자료 있음**과 **공개 반복 밸브 폐쇄 후 잔류량 원자료 있음**을 반드시 별도로 기록해야 한다. 이번 조사의 새 발견은 전자이며 후자는 완비되지 않았다.

## 6. (e) 실제 공개 CSV 보류 시험 — 수행 결과와 재현 계약

### 6.1 먼저 정한 시험의 범위와 합격 기준

대상은 D02의 505 cP Opentrons MOBO 반복 시험 파일, 정확한 blob SHA 2113cc990af61675612595e5a2fc8af2e67be9f7. https://github.com/Quijanove/LiqTransferOptimizer/blob/main/Data/Opentrons/MOBO/Best_parameter_gravimetric_test/Viscosity_std_505_Opentrons_MOBO_test.csv .

이 시험은 **최종 전달 질량 보간 및 평가 코드의 재현 시험**이다. 피펫 장치이므로 시트 폐쇄 잔류량을 예측하는 검증이 아니다. 시험 수행 순서를 다음과 같이 지켰다. 먼저 저장소에서 입력 설정과 그룹별 행 수만 추출했다. 그 다음 사용자에게 평균 예측오차 허용한계 1%, RMSE 한계 2%를 사전 공지하고 300/1000 µL 출력만 계산했다. 동결 예측값을 만든 뒤 별도 도구 호출에서 500 µL 질량 열을 계산했다. 공개 원자료 전체는 기술적으로 읽을 수 있으므로 독립 제3자에 의해 봉인된 진정한 맹검은 아니다. 그러나 보류 출력 수치를 학습·한계 설정·모델 선택에 사용하지 않았다.

| 입력 / 계약 | 값 |
|---|---|
| 장치, 유체 | P1000, viscosity_std_505; 논문상 뉴턴 점도 표준 약 505 cP, 25 °C |
| 설정 이력 | 흡입 명령 41.421378 µL/s → delay_aspirate 5 s → 배출 명령 6.981681 µL/s → delay_dispense 5 s → 최종 중량 측정. 이것은 CSV의 명령과 실험 프로토콜에 근거한 사건 순서이고 실제 연속 유량·제어시각 이력은 not found |
| nominal density | 0.8683 g/mL = 0.8683 mg/µL |
| 교정 그룹 | V=300, 1000 µL, 각각 n=10 |
| 보류 그룹 | V=500 µL, n=10, 목표 질량 434.15 mg |
| 예측 관측량 | 한 번의 순 전달 질량 기대값 [mg]. 보류 그룹 모든 10회에 동일 기대값을 예측 |
| 평가 오차 | $e_i=\widehat m_i-m_i$ [mg]; 분모는 보류 그룹 n=10 |
| 사전 수치 허용한계 | $|Bias|\le 0.01m^\star=4.3415$ mg, RMSE $\le0.02m^\star=8.683$ mg. 연구자의 시험용 허용값이며 실제 제품 규격이나 법적 기준 아님 |
| 독립 불확도 | 이 파일의 결합확장불확도 not found. 수치 비교 이외의 계량학적 검증 승인 유보 |

입력 근거: 위 파일 및 https://doi.org/10.1039/D3DD00255A . 표의 분할·모델·허용값은 사전 설정한 자체 시험 계약이다. 모델은 관측 평균이 아니라 각 건의 예측 오차를 평가한다.

### 6.2 보정 및 동결 예측

$V$ [µL], $\rho=0.8683$ [mg/µL], $m_i$ [mg]는 CSV m[g]×1000. 목표량 $m^\star=\rho V$.

최종 전달량 기준 M0' (M0와 유사한 정적 보정, 폐쇄 후 물리적 잔류량은 아님):

$$
\widehat m_0(V)=\rho V+b,\qquad b=\frac{1}{20}\sum_{i\in \mathrm{train}}(m_i-\rho V_i).
$$

비교 모형 Mlin' (전체 전달량의 선형 지도, M1과 동일한 물리 모형은 아님):

$$
\widehat m_1(V)=kV+c,\qquad
k=\frac{\bar m_{1000}-\bar m_{300}}{1000-300},\quad
c=\bar m_{300}-300k.
$$

$b,c$ [mg], $k$ [mg/µL]. 학습 그룹별 반복수가 같으므로 두 그룹 평균으로도 동일 계산이다.

| 교정 입력 | n | 명목 질량 [mg] | 실제 평균 [mg] | 차이 [mg] |
|---:|---:|---:|---:|---:|
| 300 µL | 10 | 260.490 | 266.650 | +6.160 |
| 1000 µL | 10 | 868.300 | 870.870 | +2.570 |

GitHub 파일에서 자체 계산한 결과: $b=4.365$ mg, $k=0.8631714285714285$ mg/µL, $c=7.698571428571654$ mg. 보류 목표 500 µL에 대해 **동결 예측값** M0' 438.515 mg, Mlin' 439.2842857142859 mg. 이 값들을 보류 그룹 출력 통계 계산 이전에 산출했다.

### 6.3 보류 측정 및 결과

$$
Bias=\frac1n\sum_i e_i,\quad MAE=\frac1n\sum_i|e_i|,\quad
RMSE=\sqrt{\frac1n\sum_i e_i^2},\quad s_m=\sqrt{\frac{\sum_i(m_i-\bar m)^2}{n-1}} .
$$

모두 mg. RMSE·MAE·Bias는 모델 예측오차, $s_m$은 실제 충전 산포. CV = $100s_m/\bar m$ [%], 분모는 평균 실측 질량이고 목표 질량이 아니다.

보류 데이터 10건 실측 평균 440.890 mg, 표본 표준편차 0.99939 mg. 목표 대비 평균 편차 +6.740 mg. 동일 10건에 대한 계산 결과:

| 모델 | 사전 예측 mg | Bias mg | MAE mg | RMSE mg | 사전 수치판정 |
|---|---:|---:|---:|---:|---:|
| M0' 고정 보정 | 438.515 | -2.375 | 2.375 | 2.55725 | 수치 한계 만족 |
| Mlin' 선형 전달량 | 439.28429 | -1.60571 | 1.62257 | 1.86473 | 수치 한계 만족 |

출처는 위 CSV이며 모든 표 값은 본 조사에서 계산했다. 선형의 RMSE가 이 보류 그룹에서 낮지만 두 모델 모두 사전 수치한계를 만족하고 하나의 보류 설정점만 평가하였다. 우월성이 모든 설정점에 일반화된다는 판정, 밸브 M1의 검증, 측정 불확도를 고려한 계량 승인: **not found**. 이 사례에서 모델 평균 오차가 낮다는 것은 실제 공정 목표를 잘 맞춘다는 뜻도 아니다. 실제 공정 평균은 434.15 mg 목표보다 6.74 mg 높다.

### 6.4 동일 결과를 다시 계산할 최소 스크립트

아래는 새로 작성한 Python 표준 라이브러리 예시이다. 이번에는 GitHub 플러그인으로 읽은 CSV에 대해 JavaScript 수치 계산을 직접 실행했다. Python 코드는 동일 산식을 재현하도록 작성했지만 이 코드 자체는 여기서 실행하지 않았다. 다운로드 전 라이선스를 확인하며 파일 내용의 Git blob SHA도 확인한다. 바이트 동일성을 위한 Git SHA1은 'blob ' + 바이트 길이 + NUL + 원바이트를 해시한다. 기대 SHA는 위에서 읽은 GitHub blob이다. 일반 파일 sha1/sha256과 다르다.

~~~python
import csv
import hashlib
import math
from pathlib import Path

p = Path("Viscosity_std_505_Opentrons_MOBO_test.csv")
raw = p.read_bytes()
expected = "2113cc990af61675612595e5a2fc8af2e67be9f7"
git_hash = hashlib.sha1(
    ("blob " + str(len(raw)) + "\0").encode("ascii") + raw
).hexdigest()
assert git_hash == expected, (git_hash, expected)

# In a truly blind experiment the test rows are released by a second person
# only after predictions and tolerances have been saved.
with p.open(encoding="utf-8-sig", newline="") as f:
    rows = list(csv.DictReader(f))
rho = 0.8683  # mg/uL, same numeric value as g/mL
for r in rows:
    assert abs(float(r["density"]) - rho) < 1e-9
    assert r["liquid"] == "Viscosity_std_505"
    assert r["pipette"] == "p1000"

def mean(x):
    return sum(x) / len(x)

def masses(V):
    return [1000 * float(r["m"]) for r in rows
            if float(r["volume"]) == V]

lo, hi = masses(300), masses(1000)
assert len(lo) == len(hi) == 10
b = (sum(x-rho*300 for x in lo)
     + sum(x-rho*1000 for x in hi)) / 20
k = (mean(hi)-mean(lo))/700
c = mean(lo)-k*300
preds = [rho*500+b, k*500+c]
Tbias, Trmse = .01*rho*500, .02*rho*500
print("FROZEN", preds, Tbias, Trmse)

# In a real blinded pipeline, this stage reads a separately released file.
test = masses(500)
n = len(test)
assert n == 10
print("mean and SD", mean(test),
      math.sqrt(sum((y-mean(test))**2 for y in test)/(n-1)))
for pred in preds:
    e = [pred-y for y in test]
    bias = mean(e)
    mae = mean([abs(x) for x in e])
    rmse = math.sqrt(mean([x*x for x in e]))
    print(pred, bias, mae, rmse,
          abs(bias) <= Tbias and rmse <= Trmse)
~~~

실제로 독립 검증을 승인하려면 같은 장치의 다른 날짜/다른 노즐/미공개 설정점 블록을 제3자가 분리하고, 불확도 및 평가 기준을 동결한 뒤 재실행한다. 여기서 보류 시험이 가능했다는 사실은 공통 물리 엔진에 공개 데이터 회귀 테스트를 붙일 수 있다는 증거이지 실측 밸브 모델의 검증이 아니다.

## 7. (e) 직접 밸브 실측을 위한 보류 검증 계약 — 미실행

다음은 A 등급을 새로 확보할 때의 실제 시험 사양 제안이다. 직접 공개 원자료에 없는 입력 이력을 임의로 복원하지 않는다.

| 구분 | 사전 계약 |
|---|---|
| 대상 | 물 또는 독립 물성이 있는 안전한 단상 뉴턴 교정액, 동일 밸브·노즐 ID |
| 독립 계수 A | 여러 개도/압력에서 정상 질량유량 지도. 밀도·온도·점도 기록; 유량 측정면 지정 |
| 독립 계수 B | 명령 하강, 변위 및 시트 유량을 동기화하고 $d,t_v,\tau,t_{\rm eff}$ 계산. $t_{\rm eff}$는 적분값/직전 유량 |
| 독립 계수 C | 하류 시트 이후 액체의 제품·폐액 분리 계량, $m_d$ 및 배액 지속시간. 누설 별도 |
| 보류 | 동일 장비에서 교정하지 않은 말기 유량×목표량×제품 반출시간 조합을 사전 지정. 교정과 검증은 충전 행 단위가 아닌 조건/날짜 단위로 분리 |
| 입력 이력 | 시간에 따른 valve_cmd, pressure_up/down, 유량 명령, 제품 위치 및 반출 상태, 온도와 조성, 초기 하류 재고. 실제 시트 유량을 예측 입력으로 쓸지 독립 비교값으로 숨길지 두 시험 분리 |
| 관측 | $\Delta m_{\rm tail}=m_f-m_c$ [mg 또는 g], $m_f$ [mg 또는 g], 별도 폐액 및 $q_v(t)$ [kg/s] |
| 오류 | $e_{\rm tail}=\widehat{\Delta m}_{\rm tail}-(m_f-m_c)$, $e_f=\widehat m_f-m_f$ [g], 유량 적분 오차 [g], 압력 RMSE [Pa] |
| 표본수 | OIML 적용범위에서 반복 절차를 참고하되 허용오차와 산포에 따라 사전 산정. 실제 필요 반복수 not found |

근거: https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf ; https://doi.org/10.6028/NIST.SP.250-98 ; https://doi.org/10.7795/550.20240528 ; https://www.bipm.org/en/committees/jc/jcgm/publications . 나머지는 프로젝트의 검증 설계 제안.

입력 이력이 완전히 정의된 **추가 합성 회귀 시험**(측정된 물리 계수 아님): $t_c=1.0$ s, $m_c=100.0$ g, 이전 $0\le t<1$ s에 제품 유입 100 g/s, 명령 뒤 d=0.010 s 동안 시트 유량 100 g/s, 이후 t_v=0.020 s 선형 감쇠, 하류 저장에서 0.20 g의 순추가 배액이 제품 반출 1.20 s 이전에 완료. 따라서 $t_{\rm eff}=0.020$ s, $\widehat{\Delta m}=2.20$ g, $\widehat m_f=102.20$ g. 다음 조건에서는 동일 폐쇄/배액에 $q_c=50$ g/s, $m_c$를 동일하게 유지하도록 선행 충전시간을 바꾸면 $\widehat{\Delta m}=1.20$ g. 고정 보정량 2.20 g을 두 번째 조건에도 쓰면 해석적 정답과 1.00 g 차이. 이 숫자들은 본 보고서가 만든 테스트이며 공개 측정값이 아니다. 이 시험은 이산 이벤트 적분과 보존을 확인하며, 실측 데이터의 빈칸을 채운 것으로 세지 않는다.

실제 모델 허용오차는 제어 레버의 용도와 공정 규격을 먼저 받아서 정한다. 예를 들어 실제 제품이 허용하는 질량편차의 일부 $T_{\rm model}$ [g]를 모델 오류에 배정하고, 기준계량 및 입력/수치 계산의 오차 예산을 별도로 정한다. 구체 제품 한계는 not found. 합성 예제의 1 g 차이 또는 D02의 1%/2% 기준을 실공장 허용치로 가져오지 않는다.

### 7.1 독립 불확도와 판정

$$
u^2(y)=J\Sigma J^\top,\qquad
u^2(q_c t_{\rm eff}+m_d)=t_{\rm eff}^2 u_q^2+q_c^2u_t^2+u_d^2
$$

두 번째 식은 입력/계수 독립 가정의 경우이며 상관이면 교차항을 포함한다. $J$는 질량 출력에 대한 감도, $\Sigma$는 입력 공분산, $u_q$ [kg/s], $u_t$ [s], $u_d$ [kg], 출력 분산 [kg²]. 표준불확도와 확장불확도 $U=k u$를 구분한다. 반복 산포와 기준 계측기의 불확도도 구별한다. $e$의 불확도에는 모델 입력 불확도와 관측 계량 불확도 모두를 적절한 공분산과 함께 포함한다. 출처 https://doi.org/10.59161/JCGM100-2008E ; https://www.bipm.org/en/committees/jc/jcgm/publications .

사전 선택 가능한 보수 규칙: $|e|+U_e\le T_{\rm model}$이면 적합, $|e|-U_e>T_{\rm model}$이면 부적합, 중간은 유보. 이는 JCGM 106을 참고한 자체 가드밴드 규칙이다. 반복별 독립성 미확인 시 평균 신뢰한계를 단순 $1/\sqrt n$로 줄이지 않는다. 비정규·드리프트·교정 블록은 블록 단위 평가를 사용한다. D01의 산포와 정상성 결과가 설계 동기이다. 실제 물리 보류 시험 결과: not found.

## 8. 데이터 레지스트리와 프로젝트 적용

공통 물리 엔진의 물성·기하·실행 모형과 검증 자산을 분리해 관리한다. 아래는 구현 제안이다.

| 자산 레코드 | 필수 필드 |
|---|---|
| evidence_asset | evidence_id, DOI, 원 URL, 저자/연도/저널, license_code/data/article, 원본 버전·commit, blob SHA 또는 checksum, 다운로드 상태 |
| measurement | 장비/유체/노즐 ID, 센서 위치, 시간 단위·샘플 간격·시계 오프셋, 양/음 부호, 실제 단위, 교정 ID, 불확도·포함인자, 결측 표시 |
| experiment_group | 목표량, 말기 유량, 압력, 온도·점도, 휴지·반출시간, 기구 구성, 독립 반복과 블록 ID, 보상/비보상 |
| model_validation | 측정 가능 출력과 식별 불가 파라미터, evidence_grade A–F, 학습/보류 ID, 사전 한계 및 freeze hash, 계산된 지표, 관측 불확도, 적용범위 |
| run_state | 밸브 명령 시간·동적 개도/유량·시트 하류 재고·비행 중 재고·제품 질량·폐액·센서 상태. 물리 틱과 스테이지 사건을 분리하고 정확한 복구를 시험 |
| source_quality | source_opened / raw_downloaded / parsed / calibrated / heldout_evaluated / rights_verified / physically_validated 각각 독립 불리언. 일부 참이라고 전체 참으로 바꾸지 않음 |

우선순위: (1) D02의 작은 공개 CSV 평가를 회귀 테스트 후보로 등록, (2) D01의 원자료와 권리 확인 후 블록 분할기·산포 검증에 추가, (3) D07/D08로 과도 압력 테스트 구축, (4) D03/D04/D06의 독립 저울·광학·타임스탬프 아이디어를 이용해 대상 장치의 A 등급 실험 제작. 이 보고서는 연구 자료와 재현 절차만 제시한다. 대상 시뮬레이터 코드나 다른 저장소 파일은 수정하지 않았다.

### 8.1 확립·실무·미확립 분리

| 판정 | 내용 |
|---|---|
| 확립된 물리·계량 | 보존과 적분, 질량 및 체적 환산, 독립 계량과 불확도 구분. https://doi.org/10.6028/NIST.SP.250-98 ; https://www.iso.org/standard/75211.html |
| 실험으로 확립된 제한적 사실 | D02의 특정 피펫/액체 조합에 반복 최종 질량 존재. D01의 특정 연동펌프 충전 기록 및 저자 보고 분포. D07의 특정 관로 압력 응답. 각 자료의 명시 조건 안에 한정. https://github.com/Quijanove/LiqTransferOptimizer/tree/main/Data ; https://doi.org/10.1038/s41597-025-05902-z ; https://doi.org/10.5281/zenodo.5535442 |
| 일반적인 실무/표준 범위 | 차단 보정과 자동 충전의 독립 계량, 피스톤식 디스펜서의 교정. https://www.oiml.org/en/files/pdf_r/r061-1-e17.pdf ; https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf ; https://doi.org/10.7795/550.20240528 |
| 조건부 모델/미확립 | 고정 보정의 이식 가능성, 1차 감쇠 보편성, 피펫 또는 연동펌프에서 추정한 계수를 공압밸브에 이전, 점성액에 정상 오리피스 적용. 근거 한계 https://doi.org/10.1039/D3DD00255A ; https://doi.org/10.1021/la201728f ; https://webstore.iec.ch/en/publication/2461 |
| not found | 직접 밸브 다중 설정점 반복의 완전한 동기화 원자료와 불확도, 독립 배액계수의 범산업 데이터, 공식 경쟁대회, 실제 TAKT 장비의 허용오차 및 검증 완료 증거 |

### 8.2 조사 및 작업의 한계

기존 총론은 GitHub 플러그인으로 읽었으며 그대로 반복하지 않았다. 신규 D01 원자료 DOI/figshare/API 열기는 차단되어 논문 내 데이터 설명을 확인하는 데 그쳤다. D01 파일별 라이선스·정확한 크기·해시는 미확인이다. D07b 보조자료 직접 요청은 출판사 접근 제한으로 숫자 파일을 분석하지 않았다. PMC와 RSC 일부 직접 본문 열기가 차단되어 검색 서비스의 공개 원문 색인과 공식 DOI·공개 저장소의 데이터를 사용했다. PDF 페이지에서 직접 그림을 판독하거나 디지타이즈하지 않았다. 각 자료의 완전한 계측 불확도, 데이터 권리 및 독립 반복 조건이 명시되지 않은 곳은 not found로 표시했다. D02 원시 파일과 저장소 라이선스는 직접 열었고 보류 수치 계산은 실제 수행했으나 Python 재현 예시는 미실행이다. 사전 허용치는 연구자의 예시적 선택이며 사용자 또는 실제 공장의 요구 규격이 아니다. 동일 CSV의 설정점 보간 시험을 제3자 봉인 실험 또는 공장 실측 검증으로 과장하지 않는다. 자료 검색으로 찾아내지 못했다는 것은 전 세계에 존재하지 않음을 증명하는 것이 아니다.

## 9. 이 시각이 우리 사례에 바꾸는 것 — 권고와 출처 대응표

| 변경 | 적용과 판정 | 출처 URL |
|---|---|---|
| 공개 반복 질량 회귀시험을 즉시 추가 | D02 300/1000→500 µL 보류 재현, M0' 및 Mlin' 수치 합격; 밸브 물리 합격 아님 | https://github.com/Quijanove/LiqTransferOptimizer/blob/main/Data/Opentrons/MOBO/Best_parameter_gravimetric_test/Viscosity_std_505_Opentrons_MOBO_test.csv ; https://doi.org/10.1039/D3DD00255A |
| 보상·드리프트·비정규 산포를 검증 층에 추가 | D01의 교정 단위 분리, 원자료와 라이선스 확인 후 적용 | https://doi.org/10.1038/s41597-025-05902-z ; https://doi.org/10.6084/m9.figshare.28391645 |
| 기구별 프로파일 분리 | 피펫·양변위 펌프·연동펌프를 압력 구동 차단 밸브로 오인하지 않음 | https://doi.org/10.1016/j.ohx.2022.e00319 ; https://doi.org/10.1039/D3DD00255A ; https://doi.org/10.1038/s41597-025-05902-z |
| 실제 과도 압력 반례 및 코드 비교 등록 | CC BY 실험 압력, 개도/저항 자료, MIT TSNet으로 M2 일부를 검증; 질량 정확도는 별도 | https://zenodo.org/records/5535442 ; https://doi.org/10.3390/w12092566 ; https://tsnet.readthedocs.io/en/latest/limitations.html |
| 급변·짧은 펄스 및 종료 후 액적 가드 | 압력·주파수·잔류 토출의 실험적 반례를 모델 유효영역에 연결 | https://doi.org/10.1021/la201728f ; https://doi.org/10.3390/mi4010009 |
| 독립 제품 저울과 입력 시계열 추가 | 상류 감량·제품 순량·드립 분리, 계측 교정·불확도 | https://doi.org/10.1177/2472630318769454 ; https://doi.org/10.1021/acs.analchem.1c02640 ; https://doi.org/10.6028/NIST.SP.250-98 |
| M0/M1 계수 독립 측정 및 보류 한계 사전 결정 | 고정 보정 기준과 유량 적분을 분리, 미확보 A등급 실험 수행 전 물리 승인 유보 | https://www.oiml.org/en/files/pdf_r/r061-2-e17.pdf ; https://doi.org/10.7795/550.20240528 ; https://www.bipm.org/en/committees/jc/jcgm/publications |
| 원문/데이터/코드의 라이선스 및 해시 별도 기록 | D02 MIT 소프트웨어, D03 CERN-OHL-S v2, D07a CC BY 4.0; D01 데이터 라이선스 not found | https://github.com/Quijanove/LiqTransferOptimizer/blob/main/LICENSE ; https://github.com/rodolfokeesey/Liquid-Handler/blob/main/license.txt ; https://zenodo.org/records/5535442 ; https://doi.org/10.6084/m9.figshare.28391645 |
