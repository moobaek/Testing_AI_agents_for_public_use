---
id: M126-webgpt-data
question_id: M126
domain: manufacturing-processes
source: webgpt-data
title: 부품 표면 세정 후 잔류 오염과 부착력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_CLEAN 행의 공정 모델·실측 연결 한계
---
# M126 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M126 보완 연구 — 코팅 전 표면 잔류 오염: 재사용 가능한 실험·벤치마크·코드

조사 기준일: 2026-11-29. 관점: 공개 데이터, 재현 패키지, 실험 인스턴스, 계측 소프트웨어. 대상은 TAKT의 배터리·금속 가공·코팅·조립·취급 라인에서 공작물별 물리 상태를 갱신하는 공통 물리 엔진이다.

## 0. 결론 및 일반 보고서와의 차이

기존 master의 research-loop/results/M126/webgpt.md를 GitHub 플러그인으로 읽었다(확인한 blob SHA 9c57be8784e04c6fc455285286c244f3182c06fd). 기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M126/webgpt.md 는 Yan 1997, Beaudoin 1995, Becker 2016, Li 2025, Moshkriz 2026 및 Radilla/Rudawska/Rusen 등의 모델과 논문 실험을 이미 다루었다. 이 보완판은 그 내용을 되풀이하지 않고 **실제로 확보할 수 있는 별도의 시험 인스턴스와 계측 재현 패키지**를 조사한다. 기존 모델의 입출력 계약 및 표준 링크는 재현에 필요한 최소한만 유지한다.

**핵심 발견:** UMass Lowell Toxics Use Reduction Institute(TURI)의 CleanerSolutions 실험 목록에는 실제 금속 쿠폰의 세정 전후 중량, 반복시험, 세정시간 변화 및 공시편 질량 손실에 관한 데이터가 있다. 기존 논문 그래프만 디지타이즈하는 것보다 먼저 시험해 볼 가치가 있다. 그러나 신수량과 표면적, 장비 교정 및 세정·헹굼 단계별 독립 오염량이 빠진 시험이 있어 해당 시험은 레시피 전체의 잔류 분율에 대한 검증에 한정된다. https://www.turi.org/lab/ ; https://cleanersolutions.org/Browse-Client-Types/%28client%29/116/%28project%29/1/%28trial%29/1 ; https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/3

접촉각 계측 알고리즘 검증에는 2026년 DaRUS의 합성 윤곽 1,600개(5–173°) 및 3D 인쇄 기준 형상과 OpenDrop 3.2.2의 버전 고정 공개 패키지를 사용할 수 있다. 접착은 별도의 동일 처리군 실험(고분자 코팅, 초경합금 접합, CFRP 오염)을 사용한다. 두 종류의 자료를 임의로 합쳐 오염 질량→접촉각→접착력 전체가 검증된 것으로 표시해서는 안 된다. https://doi.org/10.18419/DARUS-5668 ; https://doi.org/10.5281/zenodo.4555201 ; https://doi.org/10.3390/coatings8120457 ; https://doi.org/10.3390/ma17235999 ; https://doi.org/10.1007/978-3-319-92810-4_2

| 증거 분류 | 뜻 | 이번 조사 |
|---|---|---|
| E1 | 공개 개별 측정 또는 기계 판독 자료 | TURI 개별 쿠폰 표, DaRUS 패키지, Lee 이미지/표 저장소 |
| E2 | 공개된 집계 표 또는 그림 | TURI 일부 처리군 평균, 코팅 및 접합 논문의 그림/표 |
| E3 | 코드·합성 기준·수치해 | OpenDrop, SmartDroplet, VOF benchmark |
| E4 | 서지/초록만 또는 접근권·라이선스 미확인 | APPT 논문 전문, 일부 Dropen 자료 등 |
| P | 이 보고서의 계산·제안 | 추정 유효 제거율, 신규 실험 설계, 허용오차 계약 |
| not found | 이번 검색에서 검증 가능한 공개 근거를 확보하지 못함 | 질량·유량·접촉각·기계접착·교정 불확도가 모두 연결된 개별 쿠폰 데이터와 통합 대회 |

방법: 일반 웹 검색(Deep Research 미사용). TURI 시험 원문, 출판사/대학 데이터 저장소, 공공 프로젝트 기록, 소프트웨어 저장소·버전 아카이브를 검색했다. 일부 출판사와 데이터 저장소의 직접 열기에서 HTTP 429, 캐시 오류 또는 사람 확인 화면이 발생했다. 그 경우 검색 색인에 노출된 원문 표/메타데이터 수준까지만 사용했으며, ZIP/TAR를 실제 내려받아 실행하지 않았다. PDF에서 직접 판독한 그림 값은 이번 보고서에 넣지 않았다. 파일의 크기는 저장소 표시값이며 실제 파일 내용 검사는 미수행이다. not found는 존재하지 않는다는 증명이 아니다.

가정: (1) 첫 구현은 면적이 정의되는 금속/고분자 평판과 특정 오염물, 특정 세정 레시피; (2) 실제 물리시간은 s, 공장 틱과 분리; (3) 질량 측정과 접착 파괴는 다른 관측이며 동일 처리군의 자매 쿠폰으로 연결할 수 있다. 이 가정은 제안이지 모든 부품에 성립한다는 주장 아니다.

## 1. 공개 자산 A — 세정량 자체를 검증할 수 있는 TURI 실험

### 1.1 취득·라이선스·규모

기관: Toxics Use Reduction Institute, CleanerSolutions Database, UMass Lowell. 연구 보고서가 아니라 실험실 시험 기록을 검색하는 공개 웹 데이터베이스이다. 공식 Lab 페이지는 약 1,500 product trials를 안내한다. 별도 Tools 페이지는 수천 개 시험 기록을 설명하므로 이 숫자를 고유 쿠폰 행 수나 정확한 최신 전체 행 수로 해석하지 않는다. 업체 공급 정보와 TURI Lab 시험 기록을 구분한다. 전체 bulk CSV/API 및 데이터 전체의 개방 라이선스: not found. 공개 열람 가능하다고 자유 재배포 가능으로 해석하지 않는다. 시험 URL과 파생 계산을 보존하고 대량 반입·재배포 전에 기관의 이용 조건 또는 허가를 확인할 것. https://www.turi.org/lab/ ; https://www.turi.org/tools/ ; https://cleanersolutions.org/

취득: 홈페이지에서 substrate/contaminant/cleaner 또는 client/project/trial을 탐색하고 해당 페이지의 절차와 표를 원본 위치와 함께 기록한다. 동일 client의 후속 실험은 공정 변경·배치 노화·기재 자체 변화의 증거가 되므로 한 묶음으로 보존한다. 아래 시험들은 기존 M126 일반 보고서에 등장하지 않은 자산이다.

| 자산 ID | 날짜·표본 크기·형식 | 재현할 수 있는 내용 | 접근 URL |
|---|---|---|---|
| T1 | 1999-11-22, 9개 강 쿠폰, 시간군 3개×3개, HTML Table 1/2 | 물 초음파 세정 시간과 잔류 분율, OSEE 대 질량 지표 비교 | https://cleanersolutions.org/Browse-Client-Types/%28client%29/116/%28project%29/1/%28trial%29/1 |
| T2 | 1995-09-06, 30개 쿠폰, 세 기재×열 세정제, 중량표 | 초기/오염 후/세정 후 실제 g와 기재별 차이 | https://cleanersolutions.org/Browse-Client-Types/%28client%29/13/%28project%29/1/%28trial%29/0 |
| T3 | 1996-10-22, 9개 수계 세정제×3개 절삭유×3개 쿠폰(절차에 따른 81개 설계), 표/그림 | 농도/시간 동일 시 chemistry·soil별 처리 결과 | https://cleanersolutions.org/Browse-Client-Types/%28client%29/49/%28project%29/1/%28trial%29/1 |
| T4 | 1998-04-05, 스테인리스 6개(신액/일주일 사용액 각 3개), Table 1 및 평균 제거율 | 욕조 노화, OSEE 및 중량 지표 | https://www.cleanersolutions.org/layout/set/print/Browse-Client-Types/%28client%29/49/%28project%29/2/%28trial%29/6 |
| T5 | 2020-01-06, 세정제당 3개, HTML Gravimetric 표; 전체 행 수 not found | vanishing oil 침지 전후 질량 및 세정제별 차이 | https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/1 |
| T6 | 2020-02-09, 3종×3개(9개), 두 건조 시점 서술 | 초음파 세정 후 건조에 따른 잔류 관측 변화 | https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/2 |
| T7 | 2020-02-18, 3종×3개(9개), 무오염 쿠폰의 질량 손실 시험 | 기재/기존 잔류물 손실 공시편 보정의 필요성 | https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/3 |
| T8 | 2020-02-23 및 03-01, 각각 5종×3개(15개), 업체 강판/실험실 스테인리스 | 기재/쿠폰 이력 변화, 동일 상표 세정제의 순위 변화 | https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/4 ; https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/5 |

표본 수는 각 원문 절차상 계획 또는 표의 행 기준이며 실제 원시 파일의 독립 관측 개수와 다를 수 있다. 이 자산 모두의 추적 가능한 저울 교정 불확도, 실효 헹굼 신수량, 쿠폰별 노출 면적, 동일 쿠폰 접착 시험, 명시적 데이터 라이선스는 이번 확인 범위에서 not found. T2의 g 단위는 원표 머리글에서 확인되었다. 다른 표의 숫자 단위가 머리글에 없으면 임의로 g를 부여하지 않는다.

### 1.2 T2: 실제 중량을 읽어 초기 오염량과 잔류량을 복원

TURI 시험 13/1/0의 방법: Magnacool CC 절삭유를 도포한 6061 Al, SS302, SS316을 약 20 h 방치한 뒤 5 min 침지, 120°F(약 48.9°C), 무교반, 탭워터 110°F(약 43.3°C) 30 s 헹굼, air knife 1 min, 140°F(60°C) 오븐 15 min 및 1 h 냉각. 세정제별 지정 최소 농도 0.5–5%이며 모든 세정제에 같은 농도를 대입하면 안 된다(개별 농도/농도 분모는 원문을 다시 확인할 것). MacDermid ND-17 부분의 첫 기재 3개를 다음과 같이 재구성한다. 출처: https://cleanersolutions.org/Browse-Client-Types/%28client%29/13/%28project%29/1/%28trial%29/0

| 기재 | 초기 청정 중량 g | 오염 후 중량 g | 세정 후 중량 g | 초기 오염 mg(계산) | 잔류 mg(계산) | 제거 % (원표) |
|---|---:|---:|---:|---:|---:|---:|
| Al6061 | 21.1570 | 21.1905 | 21.1572 | 33.5 | 0.2 | 99.40 |
| SS316 | 59.4618 | 59.5016 | 59.4664 | 39.8 | 4.6 | 88.44 |
| SS302 | 62.5858 | 62.6188 | 62.5869 | 33.0 | 1.1 | 96.67 |

이 세 점은 동일 오염, 비슷한 공정 이력에서 기재 변화의 잔류 차이를 검사하는 공개 예이다. 표의 중량 차이는 순수 오일을 분리해서 재는 분석법이 아니라 **순 중량 변화**이다. 0.0001 g까지 표에 인쇄되어 있지만 이를 저울 정확도나 표준불확도 0.1 mg이라고 선언할 수 없다. 각 조합의 독립 반복은 1개 계획이므로 기재별 분산 추정에 부적합하다. T2는 초기량과 잔류량의 총 mg 검증에는 활용 가능하나 면밀도 mg/m² 검증은 A를 별도로 알 때만 가능하다.

### 1.3 T1: 시간 의존성을 가진 공개 벤치마크

기관 시험 116/1/1에서는 hot rolled steel(원문 표기 ASTM A-56), Oil-Chem Ecol Insoluble Cutting Oil, Crest 40 kHz 초음파 탱크, 실온 수돗물, 세정 60/180/300 s, 동일한 30 s 수돗물 헹굼 및 120 s 열풍기 건조 절차가 사용되었다. 실제 수온 숫자, 출력/유량, 물 소비량, 초기 중량 표는 not found. 시간별 세 개의 쿠폰은 별개 시편이며 각 시간의 Coupon 1을 동일 시편의 시계열로 연결해서는 안 된다.

원문 Table 1의 평균 제거율을 잔류율로 변환했다. 아래 수치는 원문과의 비교가 목적이며 단위는 초기 오염 대비 percent이다. https://cleanersolutions.org/Browse-Client-Types/%28client%29/116/%28project%29/1/%28trial%29/1

| 세정시간 s | 제거율 평균 % | 잔류율 평균 %(계산) | 개별 쿠폰 잔류율 범위 %(계산) |
|---:|---:|---:|---:|
| 60 | 73.54 | 26.46 | 21.96–34.38 |
| 180 | 88.04 | 11.96 | 4.86–20.44 |
| 300 | 96.56 | 3.44 | 1.68–6.64 |

정규화 잔류량 r=M_end/M_0를 사용하면 세정제와 오염 조합별 처리군 평균을 비교할 수 있다. 세 군 모두 후속 헹굼·건조를 포함하므로 세정시간만 늘릴 때의 전체 공정 반응이다. 원문 Table 2의 OSEE 평균은 초기 청정 344.3, 오염 283.4, 1/3/5 min 후 274.7/260.2/252.3으로, 중량 제거율이 좋아지는 방향과 동일하게 움직이지 않았다. 원문 자체가 이 시험의 OSEE 판독은 청정도 판단에 결론적이지 않았다고 적는다. 해당 지표의 절대 단위·교정값: not found. 따라서 계측 신호를 질량 상태에 직접 동일시하지 않는 실패 벤치마크로도 활용할 수 있다. 같은 URL.

### 1.4 T4, T5–T8: 데이터 자체의 결함과 운영 범위

T4의 40 kHz, 130°F(약 54.4°C), 5 min 초음파, 120°F(약 48.9°C) 탭워터 30 s 헹굼 조건에서 새 욕조와 일주일 사용 욕조의 중량 제거율은 각각 98%, 87%였다. 이 차이는 욕조 상태 입력이 없으면 동일 레시피 ID만으로 설명할 수 없다는 증거다. 두 처리군의 초기 부하, 실제 벌크 농도, 여과율 및 교체율은 not found. 따라서 두 수치만으로 재부착 계수 또는 욕조 노화 시정수를 추정할 수 없다. https://www.cleanersolutions.org/layout/set/print/Browse-Client-Types/%28client%29/49/%28project%29/2/%28trial%29/6

T5는 15 min 무교반 침지와 일부 수계 세정제의 5 min DI 헹굼을 사용하고 개별 초기·최종 오염량과 제거율 표를 제공한다. T6에서는 120–122°F(약 48.9–50°C) 초음파 15 min, DI 헹굼 5 min, 공기총 건조 10 min 뒤 SC-1000에 남아 보인 잔류물이 48 h 자연 건조 뒤 사라졌다고 기록한다. 이 현상만으로 오일이 사라졌다고 해석할 수 없다. 잔류 수분/휘발성 성분과 NVR을 분리하고 관측 시각을 기록해야 한다. https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/1 ; https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/2

T7은 같은 client가 깨끗한 쿠폰 자체에 대해 별도로 실시한 시험이다. 122–125°F(약 50–51.7°C), 15 min 가열 초음파, 5 min DI 헹굼, 10 min 공기총 건조 조건에서 Aquavantage 1400 GD와 Liquinox의 평균 손실은 약 0.001 g, SC-1000은 약 0.01 g이라고 기록했다. 그 질량이 모두 기재인지 기존 오염/수분인지 독립 분석은 not found. 따라서 실제로는 이 값을 기재 손실 확정값이 아닌 공시편 순 변화로 분류한다. T8의 후속 시험에서도 세정 후 중량이 초기 청정 중량보다 낮았으며, 실험실 제공 쿠폰은 이전 시험 잔류물 가능성이 언급된다. 소재와 이력이 다른 두 시험은 동일 조건의 반복으로 병합하지 않는다. https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/3 ; https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/4 ; https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/5

중요한 실용적 판정: 제거율 100% 초과 또는 음의 잔류량을 단순 0–100으로 잘라내면 측정 이상을 은폐한다. 물리 상태는 비음수 제약을 갖되 원시 관측은 보존하고, 공시편과 회수율 보정 및 측정불확도 상태를 별도로 기록하자. 이는 TURI 관찰로부터 도출한 엔진 설계 제안이다.

## 2. (a)–(c) 공개 시험을 수용하는 축약 모델과 입력 계약

### 2.1 질량, 세정 시간, 유량 및 화학 조건

공정 경계는 가공/취급으로 오염된 부품 → 세정 → 헹굼 → 배액/건조 → 대기 → 코팅 직전이다. 코팅 후 접착 시험은 후속 단계이다. 실제 계측과 데이터의 근거는 TURI T1/T2/T7 및 ASTM F331(용매 추출 NVR), ISO 8502-6/-9(수용성 오염/전도도) 공식 범위이다. https://store.astm.org/standards/f331 ; https://www.iso.org/standard/73862.html ; https://www.iso.org/standard/73863.html ; https://cleanersolutions.org/Browse-Client-Types/%28client%29/13/%28project%29/1/%28trial%29/0

제안하는 관측식(계량 질량이 모두 같은 단위, 아래 kg):

$$M_0=W_{\rm dirty}-W_{\rm clean},\quad M_{\rm obs}=W_{\rm after}-W_{\rm clean}.$$

$$\delta_b=W_{b,\rm after}-W_{b,\rm before},\qquad
m_{\rm end}=(M_{\rm obs}-\delta_b)/A.$$

W는 쿠폰의 중량을 질량으로 기록한 값 kg, b는 같은 기재/레시피의 공시편, A는 실제 노출 면적 m², m은 kg/m²이다. 별개 공시편의 면적이 다르면 면적별 보정을 한다. 공시편 변화가 실제 오염 시편에도 적용된다는 가정의 검증은 별도 필요하다. 추출법에서는 회수율 R과 blank mass를 적용하여 m=(M_extract−M_blank)/(AR)로 계산한다. 초기값 M0가 0 이하일 때 제거율은 정의하지 않는다.

$$r=M_{\rm end}/M_0,\quad \eta=100(1-r),\quad
V_f=\int Q_f\,dt,\quad V_c=\int Q_c\,dt.$$

r은 무차원, η는 초기량 대비 %, Q_f 및 Q_c는 신수와 순환수 유량 m³/s, V는 부품당 m³(또는 배치 m³, 배분 규칙 명시)이다. T1의 헹굼시간 30 s만으로는 Q_f나 V_f를 추정할 수 없다. 탱크 공칭 부피와 헹굼 신수량도 동일하지 않다. 전력 E=∫Pdt(J), P(W), 화학물 소비량 kg은 보조 장부로 보존하되 질량 제거 모델의 실측 근거와 분리한다.

| 데이터 컬럼 | 필수 단위와 검증 | TURI 인스턴스에서 부족한 항목 |
|---|---|---|
| material/lot/coupon_id/area | 기재와 로트, m², 마스킹 기준 | 실제 노출 면적 및 로트 식별 |
| initial/dirty/final/bath_blank | kg, 질량 종류와 관측시각 | 일부 표는 %만; blank 개별 연결 없음 |
| chemistry/active_fraction/pH | 제품 버전, 활성성분 질량분율 또는 별도 농도 단위, pH | 성분, 실제 농도, pH |
| temperature/agitation/time | K, s, 초음파 주파수 Hz와 전달 전력 W 또는 유속 m/s | 실온의 수치, 실제 전달 에너지 |
| water_fresh/recirculation | m³/part, m³/s, 적산 기준 | 수량·유량 not found |
| residual/angle/adhesion | kg/m², °, MPa(시험법별) | 개별 시편 SFE/접착 not found |
| metrology | 장비 ID, 분해능, 교정 U, 환경, 반복 | 추적 가능한 교정 U not found |

모든 부족 항목은 이 조사에서 확인한 TURI 시험 자료 기준이다. TURI가 다른 시험에서도 이를 측정하지 않는다는 뜻은 아니다. 출처 T1/T2/T7의 URL은 1장에 명시했다.

### 2.2 최소 모델과 공개 자료가 식별할 수 있는 계수

기존 M126에서 정한 단계별 1차 잔류 완화식을 유지한다(후기 유기막 제거에 대한 Beaudoin, Grant, Carbonell 1995, Ind. Eng. Chem. Res. 34, 3318–3325, https://doi.org/10.1021/ie00037a018 ; Yan, Sáez, Grant 1997, AIChE Journal 43, 251–259, https://doi.org/10.1002/aic.690430127). 신규 자산은 그 근사를 시험하는 데 사용한다.

$$dm/dt=-k(m-m_{\rm eq}),\qquad
m_{n+1}=m_{\rm eq}+(m_n-m_{\rm eq})\exp(-k\Delta t).$$

m, m_eq: kg/m², k: s⁻¹, Δt: s. m_eq는 특정 레시피에서의 유효 평형으로 영구적 오염량을 뜻하지 않는다. 오염 종별 계수를 별도 관리한다. 동일 계수 구간에서의 정확한 지수 갱신과 이벤트 분할은 수학적 결과이며 외부 실측 승인과 별개이다.

헹굼 시 용해성 잔류를 대표하는 액상 농도 C(kg/m³)에 한해서 일정 혼합 부피 V_h(m³), 신수 농도 C_in(kg/m³), 공급량 ΔV(m³)를 가정하면

$$C_{n+1}=C_{\rm in}+(C_n-C_{\rm in})e^{-\Delta V/V_h}.$$

이는 이상 혼합 질량수지의 유도이며 TURI에서 V_h 독립 측정값을 제공한다는 뜻이 아니다. 유막은 이 희석식의 적용 대상이 아니다. 별도 수용성 표준의 계측 범위: https://www.iso.org/standard/73863.html . 실제 부품에 대한 V_h와 유막 제거·헹굼 분리 계수의 공개 자료: not found.

T1의 세정시간별 평균 잔류 r1=0.2646, r3=0.1196, r5=0.0344를 이용해 유효 계수의 식별 정도를 조사했다. **아래 수치는 출판된 독립 계수가 아니라 공개 관측으로부터 이 보고서가 계산한 값이다.**

m_eq=0 및 초기 r(0)=1, 헹굼/건조 영향 없음이라고 임시 가정하면 끝점별 k_eff=−ln(r)/t 이다. 60/180/300 s의 k_eff는 각각 약 0.0222/0.0118/0.0112 s⁻¹이다. 따라서 이 시험에서 얻는 겉보기 범위는 약 0.0112–0.0222 s⁻¹이나 같은 단일 상수 가정을 지지하지 않는다. 초기 60 s의 높은 겉보기 제거는 세정 외 단계의 효과가 섞였을 수 있다. 실제 사용 권고 범위가 아니다. 표본 반복 n=3의 집계 평균이고 불확도 전파는 미수행이다. 원문: https://cleanersolutions.org/Browse-Client-Types/%28client%29/116/%28project%29/1/%28trial%29/1

헹굼/건조가 일정한 곱셈 효과 b를 가진다는 별도 가정 아래 r_end(t)=b exp(−kt)라 두면 두 시각의 비로 k=ln(r1/r3)/(180−60)≈0.00662 s⁻¹, b≈0.394를 얻는다. b는 무차원이며 세정 없이 동일 후속 단계를 실행한 관측값이 아니므로 그 물리적 의미는 미확인이다. 이 모델의 범위는 실온 물·40 kHz·해당 강판과 해당 오염물·고정 후처리의 60–300 s 공개 실험뿐이다. 기재 자체의 용출, 플라스마 활성화, 수세량 변경, 오염층 두께 변경, 욕조 노화나 다른 오일로의 외삽은 보류한다(T2, T4, T7 근거). k와 m_eq와 b를 동시에 자유롭게 적합하면 적은 시간점으로 식별할 수 없으므로 별도 독립 관측을 추가한다. TURI에서 공통 범산업 계수·신수량별 유효 계수·독립 활성화에너지 범위: not found.

## 3. 공개 자산 B — 접촉각·SFE 계측 벤치마크와 코드

### 3.1 바로 취득할 수 있는 패키지

| ID·출처 | 취득 경로·규모 | 라이선스 | 무엇을 검증 / 무엇을 검증 못 하는가 |
|---|---|---|---|
| W1 Tapias Hernández, F. A.; Boon, M. (2026), DaRUS v1, DOI 10.18419/DARUS-5668 | 파일 탭에서 5개 중 필요한 TAR/ZIP 선택; 전체 일괄 다운로드는 크기 때문에 제한. 1,600 합성 윤곽 5–173°, 기준 형상 사진, 실제 영상, MATLAB 예제. https://doi.org/10.18419/DARUS-5668 | 메타데이터 MIT | 영상 알고리즘의 각도 오차·광학 조건·기준선; 세정/접착 계수 아님 |
| W2 Huang et al. (2021), JOSS 6(58), 2604, OpenDrop v3.2.2 | Zenodo opendrop-3.2.2.tar.gz, 17.1 MB, example_images 및 코드; https://doi.org/10.5281/zenodo.4555201 ; https://doi.org/10.21105/joss.02604 | 코드 GPL-3.0(저장소), 논문 CC BY 4.0 | 접촉각·pendant drop 장력 분석 교차검증; 표준 교정/잔류 질량/접착은 별도 |
| W3 Lee, J.-W. (2026), Mendeley Data v1, DOI 10.17632/t25zyc857h.1 | 물방울 사진 80건, 3개 이미지/건 총 240장, 3 ZIP; https://data.mendeley.com/datasets/t25zyc857h/1 | 데이터셋 라이선스 not found(직접 재열기 실패) | 두 프로그램 판독 일치도와 기준선 민감도; 절대 참값이나 세정 성능 아님 |
| W4 Saini, G.; Droplet Lab Research Team (2026), 공급사 데이터 | CSV, 요약 PDF, 이미지; 4기재×4액체 조합, glass n=20(4시편×5측정이라고 페이지에 표시); 정확한 총행수 not found. https://dropletlab.com/validation/dataset/ | 공급사 페이지 CC BY-NC 4.0. DOI 등록 실물 독립 확인 not found | 시험액별 전진/후퇴/정적 각도; 상업 이용 재배포 제한, 강판 오염/접착 자료 아님 |
| W5 Launay, G. (2018–), PyDSA_core | pip install pydsa_core, 저장소 https://framagit.org/gabylaunay/pyDSA_core ; 패키지 https://pypi.org/project/pyDSA-core/ ; 최신 확인 표시 2024-04-02, 파일 크기 not found | GPLv3 | 영상 기반 접촉각, hysteresis·방울 크기; 독립 정답 데이터 규모/교정 불확도 not found |
| W6 Akbari, R.; Antonini, C. (2021), Adv. Colloid Interface Sci. 294, 102470, Dropen | MATLAB, 저자 BOA 공개 코드 안내; https://doi.org/10.1016/j.cis.2021.102470 ; https://pubmed.ncbi.nlm.nih.gov/34186300/ ; 정확한 BOA 아카이브와 용량 not found | 논문은 공개 소스라고 설명, 구체 코드 라이선스 조항 not found | Young–Laplace, 원/다항식/mask의 가상·실제 방울 비교; 실제 파일과 독립 불확도 미검증 |
| W7 Orella, M. 등, droppy | Python 저장소 https://github.com/michaelorella/droppy , test_images와 tests 폴더, 환경 파일; 샘플 수/바이트 not found | GPL-3.0(저장소) | 이미지/비디오 자동 판독, 다른 코드와 비교; 실제 정확도 검증과 장비 교정 not found |

위 자료 모두를 내부 패키지에 무조건 포함하자는 뜻은 아니다. 라이선스 확인/보관은 별도 게이트로 두고 GPL 코드의 제품 통합 및 배포 의무를 검토한다. 특히 W4는 공급사 자체 라이선스 표시를 확인했을 뿐 별도 Zenodo DOI와 원자료 파일을 검증하지 못했으므로 연구 검토 후보로만 둔다. CC BY-NC 데이터는 상업용 제품 데이터 배포에 바로 포함하지 않는다. https://creativecommons.org/licenses/by-nc/4.0/ ; https://www.gnu.org/licenses/gpl-3.0.html

### 3.2 W1을 첫 번째 자동 계측 회귀 시험으로 추천

DaRUS 레코드의 파일표에 나타난 크기와 MD5(파일 검사 미수행):
- SmartDroplet_Toolkit_BaseAlgorithms: 129.0 KB, 7f753aeae534256cf85c751e14e30ecc.
- TapiasBoon_SystemValidation: 49.0 MB, bea5b9388f8dffb3222f6aff4fb3a603.
- Sessile_Drop_(Base_Algoritms).tar: 95.4 MB, dc9842c73c84174e2bd0130f65f134a5.
- Captive_Bubble_(Base_Algoritms).tar: 822.0 KB.
- Tilted_Plate_(Base_Algoritms).zip: 2.0 GB.
출처: https://darus.uni-stuttgart.de/dataset.xhtml?persistentId=doi%3A10.18419%2FDARUS-5668 .

원자료 설명은 HPHT 측정 시스템에 대한 합성 윤곽/3D 기준 형상/실제 영상 검증과 각도별 MAE, RMSE 및 Bland–Altman 분석을 제공한다. 관련 논문은 레코드상 IEEE Open Journal of Instrumentation and Measurement 제출 상태로 표시되므로 이 보고서에서는 심사 완료 논문으로 분류하지 않는다. 처음에는 129 KB + 49 MB 패키지만 고정해 사용하고 실제 sessile drop 자료를 다음 단계에 가져오는 방안을 제안한다. 정량 교정 불확도 수치는 아카이브 내부 파일을 열어 검증하지 못했으므로 not found. 합성 윤곽의 지정 각도가 실물 기기의 정확도를 보장하지 않는다.

W2는 2021년 논문에 연결된 버전 아카이브 https://zenodo.org/records/4555201 의 MD5 c0183d7ef68b54985122b5f5e34e98e4 를 보관한다. 최신 GitHub HEAD를 버전 3.2.2와 동일하다고 간주하지 않는다. 설치·문서 https://opendrop.readthedocs.io/en/latest/ ; 저장소 https://github.com/jdber1/opendrop . 알려진 특정 코드 오류 목록은 확인되지 않았으며(not found), baseline 선택, pixel scale, 조명, 광학 왜곡, 실제 방울의 비축대칭은 별도 실험으로 점검한다. W3는 이 중 baseline 민감도를 실제 자료로 보여 줄 수 있다.

W3의 파일 위치: CSA_Supplementary_Data_S1.zip(80건의 대응 수치, 7개 고각 사례에 대한 35개 기준선 이동 재분석, 진단 윤곽, SHA-256 manifest, data dictionary), CSA_Image_Data_S2_Cases_001_040.zip 및 CSA_Image_Data_S3_Cases_041_080.zip(각 120개 이미지). SmartDrop 원사진과 Cellamount scope PC v1.2.1 분석의 비교이며 참각도가 독립 교정된 것은 아니다. 원자료 파일 크기, 개별 수치, 데이터 라이선스, 절대 기기 불확도: not found. 저자가 Cellamount에도 소속된 점과 선택된 이용 가능 사진만 포함된 점을 고려하여 비교사례로 분류한다. https://data.mendeley.com/datasets/t25zyc857h/1

W4의 22°C, RH 30–60% 실험실 조건과 제외 규칙(완전 젖음·후퇴 불가 포함)을 기록할 것. 전진각/후퇴각이 없는 조건을 단순 결측으로 제거하면 특히 극단 영역의 관측 분포를 왜곡할 수 있다. 데이터 제공처가 제시하는 DOI https://doi.org/10.5281/zenodo.24028669 는 별도의 원 레코드 확인을 하지 못했다. 출처: https://dropletlab.com/validation/dataset/ . 데이터 행 및 기기 교정 불확도는 not found.

### 3.3 관측 계산식과 알고리즘 평가 계약

표면에너지 모델을 계측기에서 얻는 각도에 연결하기 위해 기존 보고서가 사용한 OWRK를 관측 모듈에서만 사용한다. Owens, D. K.; Wendt, R. C. (1969), J. Appl. Polym. Sci. 13, 1741–1747, https://doi.org/10.1002/app.1969.070130815 ; ISO 19403-2 공식 범위 https://www.iso.org/standard/87262.html .

$$\gamma_L(1+\cos\theta)=2(\sqrt{\gamma_S^d\gamma_L^d}+\sqrt{\gamma_S^p\gamma_L^p}),\qquad \gamma_S=\gamma_S^d+\gamma_S^p.$$

γ_L, γ_S 및 각 성분은 mN/m 또는 mJ/m²(수치상 동일), d는 분산, p는 극성, θ는 지정 액체의 각도(저장 °, 계산시 rad). 다음은 식을 직선화한 대수적 유도:

$$x_j=\sqrt{\gamma_{Lj}^p/\gamma_{Lj}^d},\quad
y_j=\gamma_{Lj}(1+\cos\theta_j)/(2\sqrt{\gamma_{Lj}^d}),\quad
y_j=a+bx_j,\quad \gamma_S^d=a^2,\quad \gamma_S^p=b^2.$$

x는 무차원, y·a·b는 표면에너지 단위의 제곱근이다. γ_L^d>0인 액체를 사용하고 x가 서로 충분히 다른 액체가 필요하다. 물/디아이오도메탄에 대해 문헌마다 채택한 성분 상수가 다를 수 있으므로 시험 원문 상수와 계산 방식을 버전으로 저장한다. 예를 들어 Wojdat/Piwowarczyk 2024 Table 1은 물(72.8, 21.8, 51.0)과 DIM(50.8, 50.8, 0)을 사용한다. https://doi.org/10.3390/ma17235999 . 음수 기울기를 제곱해 유효한 극성분처럼 처리하지 말고 적합 제약 위반을 기록한다.

Young–Dupré의 가역 열역학적 젖음 일 W_A=γ_L(1+cosθ), mJ/m²은 기계 파괴 강도 MPa와 다른 양이다. 기존 근거 ISO 19403-2 및 실제 코팅 시험과 비교: https://www.iso.org/standard/87262.html ; https://doi.org/10.3390/coatings8120457 . 모델에서 오염 m을 θ로 연결하는 θ=f(m,soil,substrate,roughness,age,liquid) 자체는 별도 보정이 필요하다. W1–W7은 이러한 f를 학습할 수 있는 m 측정값을 제공한다고 확인되지 않았다.

각도 판독 평가: 동일 이미지의 좌우각 θ_L, θ_R의 평균은 하나의 이미지 수준 통계로 관리한다. 데이터 분할은 동일 방울의 원본/필터/좌우 각/시간 프레임이 다른 fold에 들어가지 않도록 한다. N개의 독립 이미지 또는 쿠폰에 대하여 e_i=hatθ_i−θ_i (°), bias=Σe_i/N, MAE=Σ|e_i|/N, RMSE=sqrt(Σe_i²/N). 합성 참값 비교와 상용 소프트웨어 일치도를 각각 별도 결과로 둔다. Bland–Altman 차이의 표본 평균 d_bar와 표준편차 s_d, 통상적 근사 agreement limits d_bar±1.96 s_d(차이가 대략 정규이고 관측 독립일 때 적용)는 기기 참값 불확도와 동일하지 않다. DaRUS의 분석 모듈과 Lee의 대응 비교를 참고한 평가 제안이다. https://doi.org/10.18419/DARUS-5668 ; https://data.mendeley.com/datasets/t25zyc857h/1 .

## 4. 공개 자산 C — 동일 처리군 표면에너지와 실제 접착의 별도 검증

여기서 matched는 동일 기재·공정 조건으로 제조한 처리군 수준이다. 개별 쿠폰을 관측 ID로 직접 연결했다는 뜻은 아니다. 표·그림을 통해 대조할 수 있으나 원자료 CSV와 개별 대응이 없으면 처리군 평균 모델만 검증한다. 아래 자료는 기존 M126의 Radilla/Rudawska/Rusen 외에 새로 확인했다.

### 4.1 직접 코팅: Sauerbier, Anderson, Gardner (2018)

Philipp Sauerbier, James Anderson, Douglas J. Gardner, “Surface Preparation and Treatment for Large-Scale 3D-Printed Composite Tooling Coating Adhesion”, Coatings 8(12), 457. https://doi.org/10.3390/coatings8120457 ; https://www.mdpi.com/2079-6412/8/12/457 .

취득: 공개 HTML 원문 Fig. 1–2(SFE), Fig. 3–5(pull-off boxplots), Table 1(시편 밀도), 방법 절. 논문 CC BY 4.0. 독립 원시 CSV, 시편 ID별 대응, 교정 인증서, 실제 개별 파일 크기: not found. 3종 기본 고분자(PP, PLA, SMA)와 각각 순수/30% wood flour/20% cellulose nanofiber 조합, 4개 전처리 조건(2-propanol 세정 기준, 연마, 연마+promoter, 공기 플라스마)의 처리군이 제시되어 있다. 설계상 9×4 조합이지만 개별 유효 샘플 개수는 원문 그림의 결측/파괴모드에 따라 달라진다.

- 코팅: Duratec 707-002 폴리에스터, PosiTest AT-M pull-off, 20 mm 돌리, ASTM D4541-02/ISO 4624 기반, 20°C/65% RH 환경.
- Fig. 1–2 SFE, Fig. 3–5 pull-off. 원문 서술에서 순수 PP 세정 기준 평균 0.23 MPa, 연마 PLA 평균 1.16 MPa가 제시된다. 같은 소재·같은 처리군끼리만 표면에너지와 접착을 대응시킨다.
- 알려진 중요한 결함: 일부 SMA의 기재 응집파괴가 일어나 Fig. 3–4의 점선 상자 데이터는 유효한 계면 접착 관측으로 볼 수 없다. 또한 primer 도포 후 topcoat 적용은 3–5 min flash 조건이지만 접촉각은 기술상의 한계 때문에 건조된 primer에서 측정되었다. 두 관측의 표면 상태가 완전히 matched인 것이 아니다. 원문 통계 방법에 α=0.5라고 표기되어 있는 부분도 확인된다. 이를 흔히 사용하는 0.05로 조용히 수정하지 말고 저자에게 확인하기 전 유의성 주장에 의존하지 않는다.
- 계측기 불확도: 논문은 SFE 오차를 장비 소프트웨어로 산정하고 pull-off 산포를 boxplot으로 제시하지만 추적 가능한 각도 교정 U 및 하중 교정 U 수치는 not found. 논문 그림의 사분위 범위는 교정 불확도가 아니다.
- 이 자료는 젖음/후속 코팅 접착의 처리군 반응을 검사할 수 있으나 가공유 면밀도, 세정 수량, 제거 속도 계수를 검증할 수 없다. 플라스마와 기계 연마가 동시에 표면 자체를 바꿀 수 있기 때문이다.

모든 항목의 원문: https://www.mdpi.com/2079-6412/8/12/457 . 이번 직접 원문 재열기는 429였고 검색 색인으로 제공된 원문 섹션/그림 캡션을 확인했다. 그림에서 값을 직접 추출하지 않았다.

### 4.2 초경합금/강 접착 조립: Wojdat, Piwowarczyk (2024)

Tomasz Karol Wojdat, Tomasz Piwowarczyk, Materials 17(23), 5999. https://doi.org/10.3390/ma17235999 ; 공개 원문 https://www.mdpi.com/1996-1944/17/23/5999 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11643448/ .

WC-Co B2(91 wt% WC, 9 wt% Co)와 C45 강, Agomet F330 접착제, 간격 0.2 mm. 플라스마 장치 300 W, 동작 18 kV, 가스 20 L/min, 60 s. Table 1은 액체 상수, Table 2는 SFE와 성분, Fig. 4는 접촉각 영상, Fig. 10은 pull-off 결과. 전단과 pull-off의 접합 면적은 각각 240, 210 mm²로 별도이다. 원표의 일부와 초록에 보고된 전단 평균을 연결한다.

| 표면처리 | γ_S mJ/m² | γ_S^d | γ_S^p | 전단 평균 MPa |
|---|---:|---:|---:|---:|
| 무처리 | 41.7 | 36.8 | 4.9 | 이번 조사에서 해당 수치 not found |
| Ar plasma | 58.8 | 42.5 | 16.3 | 30 |
| He plasma | 66.9 | 43.1 | 23.8 | 32 |
| N₂ plasma | 45.4 | 42.2 | 5.1 | not found |
| Ar+CO₂ plasma | 48.4 | 42.7 | 5.6 | not found |

출처: Table 2 및 초록 https://www.mdpi.com/1996-1944/17/23/5999 . N₂의 성분 합 47.3과 기재 총량 45.4가 불일치한다. Ar+CO₂ 합은 48.3, 기재 총량 48.4로 반올림 영향 가능. 둘 다 원래 값을 보존하고 N₂ 행은 저자 확인 전 절대 SFE 회귀에서 제외한다. 이 문제는 본 보고서가 원표 숫자에 대해 수행한 산술 검토이다. 유효 관측 수, 개별 쿠폰 표, 추적 가능한 교정 U: not found. 출판사는 자료가 논문에 포함되며 추가 질문은 저자에게 할 수 있다고 표시한다. 공개 논문으로 접근 가능하고 개별 원자료 재배포 라이선스는 not found; 논문 자체의 구체 라이선스 표시는 재열기 429로 이번 확인 범위에서 확정하지 않았다.

이 자료는 조립용 접착에서 활성화와 거칠기 및 실제 파괴의 관계를 확인하는 데 적절하지만 유기 오염 제거 질량, 세정수 소비량이나 도료 접착과 동일한 모델로 통합할 수 없다. 시험 강도도 전단과 pull-off를 별도로 기록해야 한다. https://doi.org/10.3390/ma17235999

### 4.3 복합재의 오염 종류별 대형 공개 연구 — ComBoNDT

Tserpes, K.; Moutsompegka, E.; Schlag, M.; Brune, K.; Tornow, C.; Reguero Simón, A.; Ecault, R. (2021), “Characterization of Pre-bond Contamination and Aging Effects for CFRP Bonded Joints Using Reference Laboratory Methods, Mechanical Tests, and Numerical Simulation”, Adhesive Bonding of Aircraft Composite Structures, Springer, pp. 51–117. https://doi.org/10.1007/978-3-319-92810-4_2 ; 공개 본문 https://link.springer.com/chapter/10.1007/978-3-319-92810-4_2 . 컨소시엄 프로젝트 공개 보고: https://cordis.europa.eu/project/id/636494/reporting .

취득: Chapter 2 HTML, 각 번호의 표와 그림, PDF/EPUB 다운로드. CC BY 4.0(제3자 별도 표시 자료 예외). 총 67쪽 범위(pp. 51–117), 생산·수리의 각 오염 시나리오에서 저/중/고 3단계, 쿠폰 및 pilot 구조. 정확한 원시 데이터 전체 크기, 개별 ID 매칭 CSV 및 독립 XPS/하중 불확도: not found.

재사용 위치 및 범위:
- Table 2.1 시나리오 코드(이형제, 수분, 지문 등).
- Table 2.3 IPA 및 연마/닦음의 단계별 Si XPS; Tables 2.4–2.5 이형제 도포 후 Si 위치별/집계 at.%.
- Tables 2.6–2.7 생산 지문의 Na, Cl 조성; Tables 2.8–2.9 de-icer의 K 조성.
- Figs. 2.33–2.34 mode-I fracture toughness, Figs. 2.43/2.45 원심접착 강도, Figs. 2.44/2.46 파괴모드 비율. 이 값들은 면밀도 kg/m²나 코팅 pull-off 강도로 변환할 수 없다.
- XPS는 시편 위치별 표면 조성을 관측한 것이며 Si at.%를 실제 실리콘 오일의 질량분율이나 mg/m²로 직접 환산하면 안 된다. 생산·수리, 재료, 접착제, 노화조건을 분리한다.
- 알려진 한계: 수리 지문의 Skydrol은 퍼지고 진공 중 오일이 증발하는 문제 때문에 체계적인 XPS 측정을 하지 않았다고 §2.6에 명시한다. 일부 결함은 초음파로 거의 드러나지 않아 파괴시험이 필요했고, 복잡 형상에는 별도의 비파괴 기법이 필요했다. CORDIS 및 chapter 2 참조.

이 자산은 공통 엔진에 유기막 이외의 오염 클래스, 복합오염, 관측의 결측/측정 중 손실, 이후 취약 접합을 다루는 검증 사례로 적절하다. SFE–pull-off 데이터와는 별도 계열이며 잔류 질량/헹굼량 모델의 직접 검증에는 부적절하다.

### 4.4 접근은 가능하나 원시 데이터 확보가 우선인 후보

| 후보 | 서지 및 접근 경로 | 재사용 가능성·제한 |
|---|---|---|
| NASA/Boeing Kutscha, Vahey, Belcher, VanVoast, Grace, Blohowiak, Palmieri, Connell (2017), SAMPE 2017, NF1676L-26032 | https://ntrs.nasa.gov/citations/20170006189 | CFRP의 절삭유·실리콘 등 오염, 물각·SFE·FTIR 및 fracture toughness. 공개 배포 표기, 별도 데이터 라이선스, 원자료 크기/정량 그림 위치/장비 U not found(이번에는 메타데이터만 확인) |
| Rodríguez-Villanueva, Encinas, Abenojar, Martínez (2013), Surface & Coatings Technology 236, 450–456 | https://doi.org/10.1016/j.surfcoat.2013.10.036 ; https://researchportal.uc3m.es/display/act418415 | 강 표면 가공유의 APPT 세정, 중량+각도+XPS+pull-off를 같은 연구에서 다루므로 가장 유망한 직접 연결 자료 후보. 공개 초록과 부분 본문만 확인. 1 m/min 플랫폼 속도에서 90% 초과 질량 손실이라는 결론 서술이 있으나 전체 표, 장비 U, 라이선스, 개별 원자료 not found. 물세정 k로 이식 금지. |
| Al1050 에폭시 코팅, Prog. Org. Coat. 87 (2015), 52–60 | https://doi.org/10.1016/j.porgcoat.2015.05.005 | 아세톤/알칼리/알칼리+산 처리, 산화층과 SFE 및 pull-off. 저자 상세 서지, 개별 수치 및 무료 원자료 파일, 라이선스, 기기 U not found; 공개 초록 수준의 후보. |

실제 모델 데이터로 채택하기 전 출판사 또는 저자에게 정확한 자료를 요청해야 한다. 이미 발표된 일반 M126의 Li/Moshkriz는 기존 보고서의 자료 중복을 피하기 위해 재수록하지 않는다.

### 4.5 접착 관측의 단위 및 불확도

pull-off σ=F_max/A_d (MPa if F in N and A_d in mm²). 원형 돌리라면 A_d=πd²/4. 겹침 전단 시험에서는 겹침 면적 A_overlap을 대신 사용하고 시험 기하·파괴모드가 다르므로 pull-off와 직접 통합하지 않는다. 근거: ASTM D4541 https://store.astm.org/standards/d4541 ; ISO 4624 https://www.iso.org/standard/83350.html ; 위 Sauerbier와 Wojdat 실험.

G_IC/G_IIC는 각각 특정 파괴모드의 임계 에너지 방출률(J/m²)이며, 명목 응력과 다른 관측이다. ComBoNDT 시험의 모드별 결과를 따로 저장한다. https://doi.org/10.1007/978-3-319-92810-4_2 .

GUM(JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E )에 따라 y=f(x)의 합성 표준불확도는

$$u_c^2(y)=\sum_{i,j}(\partial_i f)(\partial_j f)\operatorname{cov}(x_i,x_j),\qquad U=k_{\rm cov}u_c.$$

u_c 및 U는 y와 동일 단위, k_cov는 포함인자, cov는 입력 공분산. 독립 작은 오차의 예로 원형 돌리의 u(σ)/σ≈sqrt((u_F/F)^2+(2u_d/d)^2)이다. 산포 SD, 기기 분해능, 기기 정확도 및 교정 불확도를 혼동하지 않는다. 이번 새 공개 자료에서 추적 가능한 기기 U와 동일 쿠폰 전체 이력이 함께 제공되는 사례: not found.

## 5. 공개 자산 D — 젖음 유체 벤치마크(상세 해석이 필요한 때만)

Asghar, M. H.; Fricke, M.; Bothe, D.; Marić, T. (2023 preprint), “Numerical wetting benchmarks — advancing the plicRDF-isoAdvector unstructured Volume-of-Fluid (VOF) method”, https://arxiv.org/abs/2302.02629 ; 최종 논문 Computers & Mathematics with Applications (2025), https://doi.org/10.1016/j.camwa.2024.12.015 . 공개 GitHub https://github.com/CRC-1194/b01-wetting-benchmark .

취득: 저장소 clone 및 README의 case별 reproduce 스크립트. 문서에는 OpenFOAM-v2312, TwoPhaseFlow of2312, g++ 9.2.0, CMake 3.19.3, gmsh 4.4.1 등 환경이 기술되어 있다. 출력 postProcessing의 wettedArea.csv, contactAngleMax.csv, contactAngleMin.csv, rfMax.csv, height.csv와 VTK/VTP 형상 및 Jupyter 후처리. README의 다섯 시험 목록은 interface advection, 평면 방울 퍼짐, partial wetting dynamics, 구면 퍼짐, 2D capillary rise이다. 루트에는 추가 case 폴더도 있다. 정확한 전체 실행 조합 수/바이트, 저장소의 명시적 독립 재배포 라이선스: not found. 의존 라이브러리의 라이선스를 이 저장소 전체의 라이선스로 대체하지 않는다. 실행시간 및 특정 코드 결함: not found(실행하지 않음).

평면 방울의 Bond 수는 Bo=ρ_l g R_0²/σ로 정의한다(원문 설정의 기상 밀도 무시, ρ_l kg/m³, g m/s², R_0 m, σ N/m). Bo가 작으면 구면 cap 형상, 크면 중력의 영향을 검토하는 시험이다. interface advection에서는 초기/최종 셀 액상분율 α_c를 비교하는

$$E_1=\sum_c|\alpha_c(t_f)-\alpha_c(0)|V_c$$

가 제시된다. E1은 m³, V_c는 셀 부피 m³, α는 무차원, 동일 위치/되돌아오는 기준해를 비교하는 시험에 사용한다. 구면, 평면, 모세관 높이 등 각각의 관측량을 기준해/실험과 비교할 수 있다. 출처: https://github.com/CRC-1194/b01-wetting-benchmark .

공통 물리 엔진이 세정 이후 도료의 형상 기반 젖음을 별도 유체 해석으로 확장할 때 보조 검증으로 적절하다. 하지만 오염층 종류/면밀도/접착력 및 헹굼 신수량의 계수 자료가 아니다. CFD 수치 검증 통과를 제조품 품질 실측 검증으로 승격하지 않는다. 모델의 목적이 공장 공정별 잔류량을 빠르게 갱신하는 것이라면 TURI 기반 축약식의 확인이 먼저이고, 해당 고충실도 코드를 모든 틱에 호출할 필요는 없다(제안).

이 주제에 특화된 공식 공개 경쟁대회, 리더보드, 세정 시간·수량→잔류량→젖음→접착의 end-to-end benchmark competition: not found. 검색된 수치 젖음 벤치마크는 비교 가능한 테스트 세트이지 공장 오염 제거 대회가 아니다.

## 6. (e) 홀드아웃 계약: 공개 회귀 시험과 실물 독립 검증을 구분

### 6.1 H1 — 공개 TURI 시간군의 소급 분할

아래는 이미 공개된 시험의 재현 설계 및 산술 예시이다. 연구자가 결과를 이미 보았기 때문에 진정한 블라인드 실험이라고 주장하지 않는다.

| 항목 | 고정할 계약 |
|---|---|
| 출처 | TURI 116/1/1, Table 1 https://cleanersolutions.org/Browse-Client-Types/%28client%29/116/%28project%29/1/%28trial%29/1 |
| 입력 이력 | 동일 hot rolled steel, Oil-Chem Ecol 절삭유, 실온 탭워터 40 kHz 초음파; 300 s 세정, 30 s 헹굼, 120 s 건조; 총 450 s. 정확한 수온·유량·초기량 not found |
| 보정 | 독립 60 s 및 180 s의 그룹 평균만 사용, r_end=b exp(−kt), k와 b를 고정. 다른 공정의 데이터 혼합 금지 |
| 예측 | 300 s 그룹의 세정·헹굼·건조 완료 직후 잔류 분율; r_hat5=r3²/r1≈0.0541 |
| 오차 | 공개 300 s 처리군 평균 0.0344와 차이는 약 +0.0197, 즉 +1.97 percentage point(pp); N=1 그룹 평균이므로 이 값으로 전체 일반화 RMSE를 주장하지 않음 |
| 관측 한계 | 초기 mg/m², 실제 물 소비, 중량 교정 U not found; 추정한 b는 고정 후처리 효과와 초기 빠른 제거를 구분하지 못함 |
| 상태 | retrospective check. 합격 기준을 먼저 동결하지 않았으므로 합격/불합격 판정 not found |

이 계산으로 모델 B를 공개 데이터에 재현할 수는 있으나 모델이 실제 절대 잔류량 또는 후속 접착력을 검증했다는 뜻은 아니다. 결과를 보고 b나 k를 바꾼 뒤 동일 300 s를 홀드아웃으로 부르지 않는다.

### 6.2 H2 — 공개 참각도 패키지의 외부 평가 분할

DaRUS W1의 1,600 합성 윤곽(5–173°) 중 원본 윤곽 ID 단위로 그룹을 만들고 모델 작성자에게 숨긴 검증 fold를 외부 평가자가 보관한다. 제안: 각도 구간 및 해상도/왜곡 조건별로 층화하고 같은 생성 윤곽의 변형 영상은 한 그룹에 두며, 실물 기준 형상 이미지는 별도의 검증 집합으로 유지한다. 입력은 이미지, 참조 각도의 정의, 픽셀/스케일/기준선 메타데이터, 출력은 좌우 각도 °와 처리 실패 여부. 계산된 MAE/RMSE/최대 오차와 실패율(분모는 제출된 전체 이미지 수)을 함께 보고한다. 실제 패키지 실행 및 분할 결과 not found. 근거 패키지: https://doi.org/10.18419/DARUS-5668 . 실물 교정과 실험 재현은 추가 과제이다.

### 6.3 H3 — 실물 신규 블라인드, TURI 시간 변경 + 코팅 연결

사전 등록 제안이며 레시피 숫자는 시험 설계 예시이지 검증된 생산 레시피나 안전·품질 한계가 아니다. 외부 실험 담당자가 결과를 가리고 모델 담당자에게 입력 이력만 전달한다.

| 항목 | 사전 등록할 내용 |
|---|---|
| 기재·오염 | 특정 로트 평판 강, 노출 면적 예시 0.010 m², 단일 오일, 초기 오염 목표 100 mg/m²; 실제 초기량은 별도 계측 |
| 보정군 | 동일 오일·기재, 새 욕조, 세정 60·180·300 s 및 세정 없는 고정 후처리 대조, 온도·출력·욕조 농도 측정. 기재 공시편과 별도 회수율 실험 |
| 완전 홀드아웃 | 새로운 쿠폰 로트 또는 별도 실험일; 240 s 세정, 기록된 40 kHz 수계 초음파와 지정 온도/출력, 30 s 신수 헹굼 예시 Q_f=2 L/min(=1 L/part), 120 s 건조 및 60 s 대기; 각 물리 단계의 실제 이력을 기록 |
| 화학 | 우선 물 기반 한정, 필요 시 활성성분 농도와 pH를 고정한 별도 레시피; 원 TURI 실온 탭워터와 신수 설정 차이를 명시. 기재·오일 호환성을 실험 전 확인 |
| 예측 | 보정군에서 동결한 k/m_eq, rinse V_h 및 별도 보정된 각도/SFE 관측식으로 단계별 m_o, m_s, θ_water/θ_DIM, γ_S를 예측. 접착 모델은 지정 도료·경화 이력·시험법을 별도 보정한 경우에만 출력 |
| 실험 관측 | 각 시점 독립 자매 쿠폰으로 추출 NVR/blank, 용해성 잔류, 직접 중량, 사진; 다른 자매 쿠폰은 지정 도료 도포/경화 후 pull-off MPa 및 파괴모드 |
| 출력 단위 | 잔류 mg/m², 신수 L/part, 각도 °, SFE mJ/m², pull-off MPa. 동일 ID가 없으면 처리군/로트 연결만 허용 |
| 중단 조건 | k·V_h·관측 회귀 미확인, 초기량/부피/면적/교정정보 누락, 영역 밖, 교정 실패, 공시편 질량 이상은 해당 검증 보류 |
| 결과 | 실험 미수행; 독립 계수·실측 관측·오차·합격 여부 not found |

원문 근거: TURI 116/1/1(시간 변화) https://cleanersolutions.org/Browse-Client-Types/%28client%29/116/%28project%29/1/%28trial%29/1 ; TURI 458/1/3(공시편 필요) https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/3 ; Sauerbier 등(별도 코팅 시험) https://doi.org/10.3390/coatings8120457 ; ISO 및 ASTM 범위 https://www.iso.org/standard/87262.html ; https://store.astm.org/standards/f331 ; https://store.astm.org/standards/d4541 . H3는 재현의 출발점이지 이 출처가 정확히 H3 레시피를 시험한 것은 아니다.

### 6.4 오차 허용치의 사전 선택

의사결정자가 허용 가능한 품질 판정 오차 예산 T_m(mg/m²), T_θ(°), T_γ(mJ/m²), T_σ(MPa)를 실험 결과 공개 전에 정한다. 예를 들어 잔류량 100 mg/m² 초기 부하에서 품질 모델의 오차 허용 예산을 5 mg/m²로 정하는 경우에만 T_m=5, 초기량 대비 분율 오차 예산 0.05로 해석 가능하다. 이는 예시로 실제 공장 합격값은 not found. 계측 분해능·재현성, 독립 교정 U, 입력·모델 계수 불확도를 합산해 e의 U_e를 얻고, 사전 판정 규칙(제안):

$$|e_i|+U_{e,i}\le T_i \Rightarrow \mathrm{pass},\quad
|e_i|-U_{e,i}>T_i \Rightarrow \mathrm{fail}.$$

나머지는 불확정. N개 유효 독립 관측에 대해 MAE=Σ|e_i|/N, RMSE=sqrt(Σe_i²/N), bias=Σe_i/N도 기록한다. 누락과 실패의 개수를 전체 대상 N_total과 별도 보고하며 단위가 다른 오차를 합산하지 않는다. H1의 과거 값을 본 후 허용치를 고른 것은 사전 등록이 아니며 H3에서는 이를 하지 않는다. 계측 오차가 품질 예산보다 크면 예산을 사후 확대하지 말고 계측법이나 의사결정 목적을 재정의한다. 불확도 참고: https://doi.org/10.59161/JCGM100-2008E ; 검증 일반 방법: NIST IR 8298(2020), https://doi.org/10.6028/NIST.IR.8298 . 판정식 자체는 이 보고서의 보수적 제안이다.

## 7. 라이브러리 반입과 시험 자동화 설계

제안하는 증거 등록 단위는 하나의 논문이 아니라 하나의 데이터/관측/검증 계약이다. 원본과 파생 자료를 구분하고 다음 필드를 기록한다.

- source_id, source_url, citation, version/retrieval_date, exact_location(표/그림/파일/행), license, redistribution_allowed(확인/제한/not found), checksum, retrieval_status.
- case_id, specimen_id 또는 group_id, soil_id, substrate, area, recipe_id, physical_time_s, stage_id, fresh_volume, bath_age, initial_mass, final_mass, blank_change, method, unit, denominator, independent_group, uncertainty_type.
- observable_id: residual_oil_mass, soluble_residue, angle_by_liquid_and_mode, surface_energy_model_components, pull_off_stress, lap_shear_stress, fracture_energy, failure_mode.
- fit_case_ids, holdout_case_ids, input_history_hash, model_revision, parameter_source(measured/fitted/assumed/not found), valid_domain, frozen_tolerance, prediction_hash, measured_status, verdict.
- 별도 플래그: publisher_aggregate, digitized_figure, synthetic_truth, instrument_agreement, censored_or_excluded, negative_mass_observation, unresolved_unit, composition_sum_mismatch.

반입 검사 순서(제안): ① 출처와 권리 확인 ② 정량 단위/분모 일치 확인 ③ 공시편 및 관측 시각 확인 ④ 중복·동일 시편의 교차 fold 방지 ⑤ 보정용/검증용 분리 ⑥ 입력과 계수를 동결하여 예측 ⑦ 오류 및 계측 U를 포함한 판정. TURI의 순중량 이상, Wojdat Table 2의 SFE 합산, Sauerbier의 primer 시각 불일치는 이런 검사로 발견할 수 있는 구체 사례이다. https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/3 ; https://doi.org/10.3390/ma17235999 ; https://doi.org/10.3390/coatings8120457 .

시뮬레이터 수준에서는 먼저 1차 갱신의 정확해 테스트, Δt=0/ΔV=0, 공시편 순변화가 음수인 입력, 저장·복원, 동일 후처리 곱셈 모델을 테스트한다. 물리 검증은 TURI T1/T2의 수치 재현과 신규 H3가 따로 필요하다. 접촉각 모듈은 W1 합성 참값, W2의 독립 구현 비교, W3 프로그램 간 판독 일치도 및 W4의 극단 제외 사례를 분리한다. 후속 접착은 C1–C3의 처리군별 독립 관측을 사용하는 것이 적절하다. 데이터 라이선스가 미확인인 경우 자동 다운로드/재배포 기능을 먼저 켜지 않는다.

## 8. 최종 판정표 — 이 관점이 우리 사례에서 바꾸는 것

이번 조사에서 자료의 실제 다운로드·실행·원시 데이터 전체 정합성 검사와 블라인드 실험은 수행하지 않았다. 개별 쿠폰을 연결하는 완전 공개 질량–수량–SFE–접착 자료는 not found. 공개 경로가 확인된 자료부터 단계별로 검증하되 전체 물리 정확도 승인으로 승격하지 않는다. 우선 채택할 것은 TURI 시간군 및 공시편, DaRUS/ OpenDrop 계측 재현 패키지이며, 직접 코팅과 접착 자료는 별도 downstream 모델로 둔다.

| ID | 우리 사례의 변경 | 근거 URL |
|---|---|---|
| M126-D01 | 논문 그림만이 아니라 TURI 116/1/1의 9개 쿠폰 3시간군을 잔류 분율 벤치마크로 등록 | https://cleanersolutions.org/Browse-Client-Types/%28client%29/116/%28project%29/1/%28trial%29/1 |
| M126-D02 | 13/1/0의 실제 g 표를 사용하여 초기량/잔류량 계산 및 기재별 검증; 면적이 없으면 mg/쿠폰만 | https://cleanersolutions.org/Browse-Client-Types/%28client%29/13/%28project%29/1/%28trial%29/0 |
| M126-D03 | 무오염 공시편 질량변화와 건조 시각을 별도 입력, 음의 원시 잔류관측 보존 | https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/2 ; https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/3 |
| M126-D04 | 욕조 새것/노화/이력별 계수 키; 단일 상표·세정시간의 외삽 금지 | https://www.cleanersolutions.org/layout/set/print/Browse-Client-Types/%28client%29/49/%28project%29/2/%28trial%29/6 ; https://cleanersolutions.org/Browse-Client-Types/%28client%29/458/%28project%29/1/%28trial%29/5 |
| M126-D05 | 실제 물량을 모르면 물량 효과 검증으로 표기하지 않음. 신수/순환량·보유액을 신규 계측 | https://cleanersolutions.org/Browse-Client-Types/%28client%29/116/%28project%29/1/%28trial%29/1 ; https://www.iso.org/standard/73863.html |
| M126-D06 | DaRUS 합성 1,600개와 기준 형상으로 접촉각 모듈의 별도 테스트 세트 구성 | https://doi.org/10.18419/DARUS-5668 |
| M126-D07 | OpenDrop 3.2.2 고정 아카이브로 교차 분석, GPL 검토 | https://doi.org/10.5281/zenodo.4555201 ; https://github.com/jdber1/opendrop |
| M126-D08 | 80 사진에 대한 두 판독기의 일치도와 기준선 민감도; 절대 참값 아님 | https://data.mendeley.com/datasets/t25zyc857h/1 |
| M126-D09 | 전진/후퇴각과 완전젖음 제외 기록을 보존; 비상업 조건 자료의 배포 제한 | https://dropletlab.com/validation/dataset/ ; https://creativecommons.org/licenses/by-nc/4.0/ |
| M126-D10 | 동일 처리군 SFE와 실제 코팅 pull-off를 분리·연결, primer 상태 시각과 파괴모드 검토 | https://doi.org/10.3390/coatings8120457 |
| M126-D11 | 조립용 접착 데이터의 전단/pull-off 분모 및 SFE 성분 합산 검사 | https://doi.org/10.3390/ma17235999 |
| M126-D12 | 복합오염·XPS at.%·파괴모드·노화용 별도 테스트, mg/m²로 임의 변환 금지 | https://doi.org/10.1007/978-3-319-92810-4_2 ; https://cordis.europa.eu/project/id/636494/reporting |
| M126-D13 | CAD 기반 젖음 해석이 필요한 경우에만 VOF 공개 벤치마크 사용, 잔류량 물리 검증과 구분 | https://github.com/CRC-1194/b01-wetting-benchmark ; https://doi.org/10.1016/j.camwa.2024.12.015 |
| M126-D14 | 공개 300 s 소급 테스트를 블라인드 합격으로 인정하지 않고 H3 신규 실험을 사전등록 | https://cleanersolutions.org/Browse-Client-Types/%28client%29/116/%28project%29/1/%28trial%29/1 ; https://doi.org/10.6028/NIST.IR.8298 ; https://doi.org/10.59161/JCGM100-2008E |
| M126-D15 | 데이터 접근성·라이선스·실행 여부를 별도 증거 필드로 관리하고 전체 공정 통합 검증 보류 | https://www.turi.org/tools/ ; https://doi.org/10.18419/DARUS-5668 ; https://doi.org/10.5281/zenodo.4555201 ; https://doi.org/10.3390/coatings8120457 |
