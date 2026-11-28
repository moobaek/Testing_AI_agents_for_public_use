---
id: T104-webgpt-adjacent
question_id: T104
domain: quality-metrology-maintenance
source: webgpt-adjacent
title: 비접촉 외경 측정의 정렬·형상 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LENGTH_LASER_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T104 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T104 심화 조사 — 회전 계량학·동적 계측·진단통계·운영연구에서 가져오는 레이저 마이크로미터 축약 모델

조사 기준일: 2026-11-29. 시각: 이웃 분야 · 최근 동향(2021–2026). 딥리서치 미사용.

## 0. 요약 및 조사 범위

기존 일반 조사 원문 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T104/webgpt.md (열람한 blob SHA: 0db95e1f68552a0f64bda51c9dcf49567785adc5)의 전체 내용을 GitHub에서 가져와 검토했다. 원문에 이미 있는 ISO 2971, CORESTA, EURAMET Guide 6, JCGM, Mitutoyo/Keyence 사양, Chursin, Valiño, Li, METAS 등의 광학 기하·정적 교정 조사와 중복하지 않고 새 문헌을 우선한다. 여기서는 다른 장비/산업의 문제 해결 방식이 우리 관측 모델과 검사·정비 판정에 어떤 변경을 요구하는지를 다룬다. 기본 투영식은 연결을 위해서만 짧게 사용한다.

**최종 권고: 기존의 타원 투영 폭 모델을 유지하되, 좌우 에지·공통모드·차동모드, 상대 회전 위상에 의한 오차 분리, 동적 전달함수와 지연, 별도 참조검사에 의한 식별성 검증, 검사 정책과 설비 정비의 비용을 추가한다.** 장비가 실제 측정한 폭을 실제 제품의 지름으로 덮어쓰면 안 된다. 특히 정상 핀의 폭 하나만으로는 제품 직경 변화와 센서 편향을 구분할 수 없고, 한 회전에서 나타난 2차 조화성분만으로도 제품 타원도와 회전 동기 계측오차를 구분할 수 없다. 이는 아래 관측방정식의 직접적인 식별성 결과(R)다. 이 문제를 풀기 위한 유사 사례는 정밀 회전계의 다중 프로브 분리(https://doi.org/10.1007/s41871-021-00120-8), 다단계 각도 분리(https://doi.org/10.1177/09544062241270507), 동적 초음파 압력 계측(https://doi.org/10.1515/9783110713107-004), 의료 진단의 부분 검증 편향(https://doi.org/10.1016/j.jclinepi.2022.01.022), 검사/생산/정비의 부분관측 의사결정(https://doi.org/10.1287/mnsc.2022.4547)이다.

이번 조사에서 새로 발견한, 특히 가치 있는 자료:

- 2021년 색수차 공초점 3프로브 논문은 **센서 방향 배치가 근접하더라도 복원되는 원형도가 달라질 수 있음**을 보여 준다. 이 결과는 다축 광학계의 배치·동기화·관측행렬 검사에 전이할 수 있으나, 프로브 배치 각도나 수치 자체를 복사할 수 없다. https://link.springer.com/article/10.1007/s41871-021-00120-8
- 2024년 정밀 표면 계측 논문에서 중국 국가계량기관(NIM) 교정 타원 원통에 대한 반복 회전 프로파일 비교를 찾았다. 단, 교정된 원형도와 각 방향의 외경 폭은 다른 측정량이다. 실제 레이저 마이크로미터를 이동 중 검증한 데이터는 아니다. https://doi.org/10.1016/j.eng.2024.05.016
- 2026년 CNC 선삭 부품 영상 검사 연구는 기준 핀 스케일 전이, 재장착/회전/정지 반복의 분리, CMM 비교를 제공한다. 저자가 공개한 Table S1 위치는 https://www.mdpi.com/article/10.3390/app162010161/s1 이다. 본 조사에서 CSV 자체 다운로드는 실패했다. https://www.mdpi.com/2076-3417/16/20/10161
- 2022–2024년 OR 연구는 생산·검사·예방정비를 동일 의사결정 문제로 보는 근거를 준다. 검사 결과가 더 좋아져도 실제 제품은 개선되지 않을 수 있고, 정비가 정보만 개선하는지 생산설비 상태를 바꾸는지 별도로 모델링해야 한다(R). https://doi.org/10.1287/mnsc.2022.4547 ; https://doi.org/10.1016/j.ejor.2023.05.022 ; https://doi.org/10.1287/msom.2022.0473

### 0.1 근거 표기와 가정

E: 확립된 수학적 결과 또는 명시 범위의 권위 지침. P: 동료심사 논문의 특정 장비·조건 실험/수치 사례. A: 초록 또는 공개 서지/발췌만 확인한 자료. R: 우리 엔진용 유도·설계·시험 계획(실측으로 주장하지 않음). N: not found. 장비 교정의 관행을 설명한 것이 다른 분야의 강제 규격이나 범용 계수라는 의미는 아니다.

가정(R): 불투명한 원형/근타원형 봉재·선재를 대상으로 하며, 광학계는 유효 영역 안에서 거의 평행한 투영을 만든다. 실제 장비, 재료, 제품 공차, 속도 범위, 제조 시뮬레이터의 틱 길이, 표본화/검사 규칙, 정비 시간 및 비용은 아직 특정되지 않았다. 따라서 아래의 예시 수치와 방정식은 라이브러리 설계용으로 분리한다. 단일 방향 폭과 전체 원형도, 면적 등가 직경은 서로 바꿔 쓸 수 없다.

검색 방법: 정밀 스핀들 오차 분리, 광학 외경/플러그 게이지, 원형도 표준 비교, 동적 계측/전달함수, 화학·반도체 센서 고장 분리, 의료 진단의 검증 편향, 생산·정비 POMDP, NASA/FDA 모델 신뢰성 기준을 교차 검색했다. Springer, Engineering, FDA, INFORMS, PTB 공식 기록, PMLR 등의 공개 페이지를 열었다. 일부 출판사 직접 열기는 403/429/캐시 오류가 발생하여 검색에 색인된 원문 본문 또는 초록까지만 확인했다. 그림의 수치는 공개 본문/캡션에서 읽었으며 이미지 원본 픽셀을 수치화하지 않았다. 접근 실패는 아래 자료표에 표시한다. 체계적 문헌고찰 전체를 포괄하거나 모든 2026년 논문을 확인한 것은 아니다.

## 1. 2021–2026의 변화: 다른 분야에서 무엇을 해결했는가

| 시기·분야 | 연구와 새 관점 | 우리에게 유효한 부분 / 전이 불가 | 원문 URL |
|---|---|---|---|
| 2021, 정밀 회전계 | Jiao Bai, Yingzuo Wang, Xiaohao Wang, Qian Zhou, Kai Ni, Xinghui Li 등, Three-Probe Error Separation with Chromatic Confocal Sensors for Roundness Measurement, Nanomanufacturing and Metrology 4, 247–255 (P). Fourier 조화성분 소실을 센서 배치와 함께 분석하고 독립 원형도계와 비교 | 관측 방향/위상 설계, 각도 오차의 민감도 / 공초점 반경 측정의 계수를 광학 폭에 직접 대입 불가 | https://doi.org/10.1007/s41871-021-00120-8 |
| 2021 및 2023, 시계열 ML | Chen Xu, Yao Xie, ICML 2021, PMLR 139:11559–11569; IEEE TPAMI 45(10):11575–11587 (2023), EnbPI 및 시계열 예측구간 (E/P, 조건부) | 독립 샘플 가정을 피하고 잔차구간 평가 / 무조건적인 개별 품목·조건별 보장 불가 | https://proceedings.mlr.press/v139/xu21h.html ; https://doi.org/10.1109/TPAMI.2023.3272339 |
| 2022 온라인/2023 권호, 치수 영상계 | Laijian Feng, Diankui Tang, Manlong Chen, Measurement and Control 56(5–6):966–974 (P, 색인 본문). 조리개/조명과 에지 임계값 교정 | 동일 참조물에서 조리개와 광량 개입을 교차한 실험 / CCD 조명 임계값은 레이저 주사형의 보편 파라미터가 아님 | https://doi.org/10.1177/00202940221098070 |
| 2022, 의료 진단 | Michael A. Kohn, Journal of Clinical Epidemiology 145:179–182 (E/방법론). 검사 양성 위주 확증 검사에서 발생하는 편향을 표본추출 보정으로 다룸 | 자동검사 불합격만 CMM에 보내지 말고 합격에서도 독립 무작위 표본 확보 / 환자 진단의 실제 유병률·비용 전이 불가 | https://doi.org/10.1016/j.jclinepi.2022.01.022 |
| 2022, 토목 인프라 | Chunhui Guo, Zhenglin Liang, Reliability Engineering & System Safety 226:108683 (P/사례). 교량 바닥판의 다음 검사 시점과 정비 의사결정을 예측·최적화 | 검사 시점도 레버 / 교량 열화 상태·시간 규모·절감률 전이 불가 | https://doi.org/10.1016/j.ress.2022.108683 |
| 2023, 운영연구 | Hao Zhang, Weihua Zhang, Management Science 69(7):3993–4015 (온라인 2022) (A/E). 부분관측 기계에서 생산, 검사, 예방교체 선택 | 관측과 행동을 분리 / 완전한 검사, 교체 시 초기 상태 회복, 무한 할인 기간 가정은 검증 필요 | https://doi.org/10.1287/mnsc.2022.4547 |
| 2023, 배터리 열화 | Akash Deep, Shiyu Zhou, Dharmaraj Veeramani, Yong Chen, European Journal of Operational Research 311(2):533–544 (A). 시변 관측모형을 사용한 정비 POMDP | 센서/관측 관계 자체가 시간에 따라 달라지는 문제 / 논문 배터리 계수와 정책 임계값은 전이 금지 | https://doi.org/10.1016/j.ejor.2023.05.022 |
| 2023–2024, 의료기기·우주 모델 검증 | FDA 2023 최종 지침 및 NASA-STD-7009B (2024) (E: 해당 분야 지침) | 사용 목적·위험에 따른 사전 승인 기준, 검증과 검정 분리 / 우리 엔진에 법적 의무가 생기는 것은 아님 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |
| 2024, 반도체 조립 | Chia-Yen Lee, Kai Chang, Chien Ho, International Journal of Production Research 62(19):7130–7145 (A). 오토인코더 기반 공정 이상/센서 고장 분류를 모의 및 경험 자료로 평가 | AMS의 이상검출 다음에 센서 고장 후보를 별도로 둠 / 단일 센서 비식별 문제를 ML만으로 해결할 수 없음 | https://doi.org/10.1080/00207543.2024.2318794 |
| 2024, 생산·정비 통합 | Collin Drent, Melvin Drent, Joachim Arts, Manufacturing & Service Operations Management 26(3):1137–1156 (A/P 수치연구). 조건기반 생산률과 정비 결합 및 열화율 Bayesian 학습 | 생산 정지·감속·정비 자원 비용 반영 / 특정 논문의 수치 이익 보장 불가 | https://doi.org/10.1287/msom.2022.0473 |
| 2024, 정밀 표면 계측 | Weiqian Zhao, Zihao Liu, Lirong Qiu, Engineering 41, DOI 10.1016/j.eng.2024.05.016 (P). 독립 교정 타원 원통을 반복 프로파일로 측정 | 회전 참조물과 모드 교차 비교 / 원형도 결과는 각도별 폭이 아니며 이동 광학계 성능을 보증하지 않음 | https://www.engineering.org.cn/engi/EN/10.1016/j.eng.2024.05.016 |
| 2024 온라인, 회전 계량 | Tsung-Han Hsieh, Ming-Xian Lin, Proc. IMechE Part C, 238(22) (A). 소수 기반 다단계 각도 이동으로 Fourier 오차 분리 | 적은 시험 횟수로 위상 다양성 확보 검토 / 모든 조화성분을 완벽히 복원하는 일반 보장은 아님 | https://doi.org/10.1177/09544062241270507 |
| 2024–2025, 동적 계량 | Volker Wilkens, Martin Weber, Dynamic Measuring Systems, De Gruyter (2024), pp.99–115; Bayan Tallawi, Kevin Romieu, Jacques-Olivier Favreau, Measurement: Sensors 38, 101642 (2025), 각각 A/기술 기록 | 정적 감도와 시간응답의 분리 및 주파수별 교정 / 수중 음압의 전달함수를 외경에 대입 불가 | https://publica.ptb.de/resources/show/51022 ; https://doi.org/10.1016/j.measen.2024.101642 |
| 2025, 관찰 연구 통계 | Mitchell M. Conover, Patrick B. Ryan, JAMIA 32(3):518–525 (P/방법론). 결과 공개 전에 연구 타당성 진단을 평가하는 제안 | 검증 대상의 참값을 보기 전에 정합성·누락·사전 판정 기준을 확인 / 사전 진단 통과가 인과성 자체를 보장하지 않음 | https://doi.org/10.1093/jamia/ocae317 |
| 2026, 회전 영상계 | Ling Cao, Wenxin Zhang, Daquan Feng, Wei Pan, Optics and Lasers in Engineering 203:109793 (A). 회전 라인스캔의 원형 패턴 타원 왜곡으로 기하 보정 | 알려진 원의 겉보기 타원으로 센서 기하 점검 / 실제 제품 타원과 센서 왜곡을 같은 영상만으로 모두 식별하는 방법으로 확대하지 않음 | https://doi.org/10.1016/j.optlaseng.2026.109793 |
| 2026, 자동차·항공 부품 영상검사 | Angel Adrian Oviedo-Montaño, Octavio Icasio-Hernández, Margarita Valenzuela-Galván, Victor H. Benitez, Agustin Brau-Ávila, Applied Sciences 16(20):10161 (P, 색인 원문). 독립 CMM 비교와 공개 쌍 데이터 위치, 회전/재장착 오차 분석 | 정지/회전/재장착 개입 분리, 독립 참조, 데이터 세트 / 고속 연속 레이저 주사형의 정확도 보증 불가 | https://doi.org/10.3390/app162010161 |

이 표는 조사기간에 등장한 방법의 사례이지, 모든 연구의 우열 순위가 아니다. 특히 제조 현장 ML 논문과 최신 회전 라인스캔 논문은 확인된 초록 범위에서만 평가했다.

## 2. (a) 공정 경계 — 다른 계량학의 교훈: 측정 행위 자체를 하나의 관측 시스템으로

### 2.1 상태와 인터페이스

기존 원문의 기하 상태에 다음을 추가하는 것이 핵심이다(R). 각 상태의 시간과 좌표계, 파라미터를 식별한 독립 시험 ID를 명시한다.

| 인터페이스 | 상태·단위 | 어떻게 관측/교정하는가 | 신규 근거 URL |
|---|---|---|---|
| 제품 P | 축방향 물질좌표 s [mm], 장·단축 A,B [mm], 단면 위상 phi [rad], 실제 재료 온도 [°C] | 독립 CMM 또는 회전 프로파일 계측, 물질좌표 마킹; A,B와 원형도·면적을 별도 저장 | https://doi.org/10.1007/s41871-021-00120-8 ; https://doi.org/10.1016/j.eng.2024.05.016 |
| 운동 M | 이송 v [mm/s], 회전 omega [rad/s], 중심 x,y [mm], 기울기 alpha [rad] | 외부 엔코더·회전 기준 마크·지그 위치; 원형 기준물의 각도 변경 및 축 이동을 분리 실험 | https://doi.org/10.1177/09544062241270507 |
| 광학 O | 빔 중심 [mm], 폭 [mm], 측정창/시야 [mm], 광축 각도 [rad], 좌우 에지 응답, 조명/수광 신호 | 접근 가능한 광학계만 빔 프로파일/칼날 전이 시험; 완제품 센서는 기준 핀의 좌우 에지로 유효 위치와 에지 응답을 계측하고 장비 명세를 보존 | https://doi.org/10.1177/00202940221098070 ; https://doi.org/10.1016/j.optlaseng.2026.109793 |
| 기준 및 장비 G | scale g [무차원], offset b [mm], 위치 및 회전 동기 오차계수 [mm], 전달함수, delay [s], 온도, 오염 상태 | 정적 기준 핀, 동일 형상 회전 재장착, 독립 스텝/주파수 응답, 교정 전후 라벨 | https://doi.org/10.1007/s41871-021-00120-8 ; https://doi.org/10.1515/9783110713107-004 |
| 검사 계획 I | raw scan rate f_s [Hz], 보고 rate f_o [Hz], 평균창 N [표본 수], 허용한계 [mm], 감사표본 확률 pi [무차원] | 공통 클록으로 입력 트리거/원시 출력/집계 시각을 따로 확인; 검사의 선택 확률 및 누락을 기록 | https://doi.org/10.1016/j.measen.2024.101642 ; https://doi.org/10.1016/j.jclinepi.2022.01.022 |
| 정비·생산 L | 정비 대상·시작/종료 [s], 가동/우회/차단, 작업자/공구 자원, 생산률 [개/s 또는 m/s] | 개입 전후 기준물 측정; 동일 조건 독립 제품 감사; 사용불가와 실제 생산 중단 구분 | https://doi.org/10.1287/mnsc.2022.4547 ; https://doi.org/10.1287/msom.2022.0473 |

권고 시험(R)은 빔의 명목 파장을 제품 직경 오차 계수로 해석하지 않고, 기준물에 대한 위치–측정 응답을 확보하는 것이다. 공개 연구로부터 특정 레이저 마이크로미터의 빔 폭, 수광 threshold, 광학 깊이, 실제 scan timing 및 온도·오염 계수의 범용 수치를 확인하지 못했다(not found). 기존 일반 조사에 있는 장비별 스펙은 해당 장비 프로파일에서만 사용한다. 새 근거인 Feng 등의 CCD 영상계 연구(https://doi.org/10.1177/00202940221098070)는 조리개와 광량 변화에 따른 threshold 적합의 필요성을 보여주지만, 스캔레이저의 내부 빔 형상을 제공하지 않는다.

### 2.2 에지 두 개를 관측할 수 있는 경우: 공통모드와 차동모드

대상 단면을 이상적인 투영 방향으로 볼 때 중심 좌표 c [mm], 폭 w [mm]를 정의한다. 레이저 스캔 또는 영상 에지의 위치를 z_L,z_R [mm]라 두고, 국소 선형 모델을 다음과 같이 제안한다(R).

$$
z_{L,k}=g(c_k-w_k/2)+b_L+\epsilon_{L,k},\qquad
z_{R,k}=g(c_k+w_k/2)+b_R+\epsilon_{R,k}.
$$

$$
d_k=z_{R,k}-z_{L,k}=gw_k+(b_R-b_L)+\epsilon_R-\epsilon_L,
\qquad
m_k=(z_{R,k}+z_{L,k})/2=gc_k+(b_R+b_L)/2+(\epsilon_R+\epsilon_L)/2.
$$

g는 길이 스케일(무차원), b_L,b_R와 epsilon은 에지 편향·잡음 [mm]; d와 m은 차동 폭과 중심 [mm]. 시간 k는 센서 표본 번호다. 에지 간 공분산이 있을 때

$$
\operatorname{Var}(d)=\sigma_R^2+\sigma_L^2-2\operatorname{Cov}(\epsilon_R,\epsilon_L),\qquad
\operatorname{Var}(m)=(\sigma_R^2+\sigma_L^2+2\operatorname{Cov}(\epsilon_R,\epsilon_L))/4.
$$

분산·공분산 단위 mm². 예를 들어 양쪽 에지가 동일 거리만큼 움직이면 d는 불변하고 m은 변한다. 실제 중심 이동과 광축 평행 이동은 이 관측만으로는 구분되지 않을 수 있으므로 외부 위치 관측이 필요하다. 비대칭 비타원 단면에서 m은 두 지지선의 중점이고 실제 질량중심과 같다는 보장이 없다. 동일 시각에서 두 에지를 읽는다고 가정한 식이며, 스캔 시간 차가 있는 경우에는 각 에지의 별도 시각을 사용한다.

이러한 차동 구조의 근접 실례는 레이저 스캔 마이크로미터로 마이크로드릴의 run-out과 회전축 오차를 반전법으로 분리한 2018년 Journal of Manufacturing and Materials Processing 논문(기간 이전의 방법적 선행 사례, https://doi.org/10.3390/jmmp2010004)과 2021년 3프로브 공초점 논문(https://doi.org/10.1007/s41871-021-00120-8)이다. 전자의 공개 색인 본문에서 좌우 에지의 시간 안정성과 반전 전후 관측(Fig.10–12)을 확인했다. 제조사 직경 출력만 사용할 수 있다면 m은 직접 관측 불가(not found/장비 인터페이스 확인 필요); 가짜 중심 신호를 새로 생성해 검증 근거로 쓰지 말고 선택적 진단 채널로 구현한다.

## 3. (b) 지배 방정식 — 회전 계량학, 신호처리, 제어의 전이

### 3.1 제품 기하 모듈과 관측 불가능성 (E/R)

기존 조사에서 유도한 평행투영 타원 폭을 사용한다.

$$
w_j(s,t)=\sqrt{A(s,t)^2\cos^2\psi_j+B(s,t)^2\sin^2\psi_j},\quad
\psi_j=\theta_j-\phi(s,t),\quad
s(t)=s_0+\int_0^t v(u)\,du.
$$

A,B는 전체 축 길이 [mm], theta_j는 j번째 측정방향 [rad], phi는 제품 장축 각도 [rad], s는 물질좌표 [mm](부호는 엔코더 정의에 따름), t,u는 시간 [s], v는 이송 [mm/s]. 회전각 변화는 엔코더로 관측하고, phi의 초기값과 omega를 별도 입력으로 둔다. 원형이면 w=A=B, 면적 등가 지름은 sqrt(AB) [mm]. 기울기·비평행 광선의 상세 기하 방정식은 기존 일반 조사(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T104/webgpt.md)에 따른다. 여기서 새로 다루는 것은 제품 기하와 측정계가 각자 만들어내는 같은 주파수의 변동이다.

단일 헤드에서 y=gw+b 라면 임의의 상수 delta [mm]에 대해 w'=w+delta, b'=b-g*delta로 바꿔도 같은 y가 생성된다. g,b가 미지인 상황에서 y 한 개만으로 w,b를 나누는 역문제는 유일하지 않다(R, 대수적 증명). 시간 신호를 오래 모아도 공통 드리프트가 구분되지 않으면 해결되지 않는다. 참조물과 다른 측정 경로가 필요한 이유다. 정밀 스핀들의 제품 형상과 회전계 오차를 분리하는 직접 대응 사례: https://doi.org/10.1007/s41871-021-00120-8

### 3.2 정밀 회전 계량의 Fourier 오차 분리 (E/P/R)

Bai 등(2021)의 반경 프로브 모델은 다음 구조다(기호를 우리 설명에 맞게 통일).

$$
S_j(\vartheta)=r(\vartheta+\alpha_j)
+e_x(\vartheta)\cos\alpha_j+e_y(\vartheta)\sin\alpha_j.
$$

r은 표면 반경/변위 프로파일 [mm], e_x,e_y는 회전계 오차 [mm], alpha_j는 프로브 설치각 [rad], vartheta는 회전각 [rad]. 두 회전계 오차 성분을 없애려면 가중치 c_j(무차원)를 골라 sum_j c_j cos(alpha_j)=sum_j c_j sin(alpha_j)=0을 만족시킨다. 합성 신호의 n차 Fourier 성분은 다음과 같다.

$$
S_n=H_n R_n,\qquad H_n=\sum_j c_j e^{i n\alpha_j}.
$$

S_n,R_n [mm], H_n은 무차원 복소수, n은 정수 조화 차수, i는 허수 단위. H_n=0이면 해당 성분은 복원 불가, |H_n|가 작으면 역산에서 잡음이 커질 수 있다. Bai 논문 §2 식(1)–(6) 및 이후 주파수 논의의 핵심이다. 출처: https://link.springer.com/article/10.1007/s41871-021-00120-8

**우리 폭 센서로의 전이(R):** 반경 프로브의 선형 조합을 그대로 복제하기보다, 동일 기준물을 센서에 대해 서로 다른 각도로 다시 장착하여 제품 고정 좌표계와 장비 고정 좌표계에 묶인 성분을 분리한다. 근타원/작은 오차로 선형화 가능한 조건에서 다음 모델을 쓴다.

$$
y_l(\vartheta)=D_m+b_0+
\Re\{P_2 e^{2i(\vartheta+\delta_l)}+G_2 e^{2i\vartheta}\}+\epsilon_l(\vartheta).
$$

D_m=(A+B)/2 [mm], b_0 [mm]는 DC 편향, P_2 [mm]는 제품 2차 조화성분의 복소 계수, G_2 [mm]는 회전계에 동기된 측정계 오차, delta_l [rad]는 장비 좌표 대비 기준물의 알려진 재장착각, l은 시험 인덱스, Re는 실수부다. y_l의 복소 2차 성분을 Y_l로 정의(실수 신호의 양의 주파수 DFT 계수에 2를 곱한 관례)하면

$$
Y_l=e^{2i\delta_l}P_2+G_2.
$$

두 시험 l=1,2에 대해

$$
P_2=\frac{Y_2-Y_1}{e^{2i\delta_2}-e^{2i\delta_1}},\qquad
G_2=Y_1-e^{2i\delta_1}P_2.
$$

분모가 0이면 식별 불가다. 예시로 delta_1=0, delta_2=pi/2는 분모 절댓값 2이므로 2차 성분에 대해 유리하다. 반대로 180° 재장착은 타원의 2차 성분에 아무 위상 다양성을 주지 않는다. 이는 임의 반경 성분의 180° 반전법과 우리 폭 문제를 혼동하지 말아야 할 이유다. 실제 기구에서 장비의 오차위상이 재장착 때 변하면 위 식의 가정이 깨지므로 반복 시험과 외부 기준이 필요하다. DC에서는 D_m과 b_0가 계속 비식별이므로 기준 핀을 추가한다. 2차 이외의 조화성분까지 모두 복원한다는 보장도 없다. 특히 투영 폭은 홀수차 지지함수 성분을 소거하므로 삼각형에 가까운 일정 폭 단면 등은 원형도계나 CMM 없이는 구분되지 않는다(지지함수 합에서 직접 유도).

Hsieh·Lin(2024)은 소수 조합을 이용한 다단계 원형도 오차분리의 세 사례를 발표했다. 우리도 여러 조화 차수를 목표로 할 때는 시험각 후보로 구성한 설계행렬의 최소 특이값과 비용을 비교한다. 단, 해당 논문의 특정 각도/원형도 성능은 우리 센서의 최적값이 아니다. https://doi.org/10.1177/09544062241270507

### 3.3 이동하는 제품: 동적 계량학의 전달함수와 표본화 (E/R)

의료 초음파의 hydrophone에서는 시간에 따라 변하는 압력을 전압으로 바꾸는 전달함수와 불확도를 교정하고 역산한다. Wilkens & Weber (2024), Traceable measurements with dynamically calibrated hydrophones, De Gruyter, pp.99–115, https://publica.ptb.de/resources/show/51022 ; https://doi.org/10.1515/9783110713107-004 . 기계량 분야에서도 Bruns, Klaus, Kobusch (2024), Traceable calibration for the dynamic measurement of mechanical quantities, pp.73–98, https://publica.ptb.de/resources/show/51258 ; https://doi.org/10.1515/9783110713107-003 가 동적 교정을 별도로 다룬다. Tallawi 등(2025)은 정적 교정만으로 동적 측정의 불확도를 해결하기 어렵다는 문제를 제기한다(공개 초록 확인). https://doi.org/10.1016/j.measen.2024.101642

우리의 전방 모델(R)은 독립 측정된 이동 기하를 장비 출력으로 바꾼다. 첫 구현은 정상 상태 부근의 선형 시불변(LTI) 가정으로 하고, 복잡한 장비에서는 측정 모드별 식별 FIR을 선택한다.

$$
u_{j,k}=g_j w_{j,k}+b_{j,k}+p_j(x_k,y_k,\alpha_k)+r_j(\vartheta_k),
$$

$$
q_{j,k}=\sum_{m=0}^{M-1}h_{j,m}u_{j,k-m-d_j}+\eta_{j,k},\quad
\sum_m h_{j,m}=1.
$$

u,q,w,b,p,r,eta [mm], g와 h [무차원], p는 위치·기울기 영향, r은 계측계 회전 동기 오차, M은 FIR 길이 [표본], d_j는 정수 지연 [표본], Delta_s=1/f_s [s]이다. sum h=1은 DC gain을 g로 이미 분리한 모델 계약이다. 비정수 지연은 별도 보간/분수지연 필터로 모델링한다. 실제 아날로그 및 디지털 신호 처리 구조가 불명일 때 측정으로 얻은 등가 전달함수로 취급한다.

더 단순한 1차 모델:

$$
q_{k+1}=a q_k+(1-a)u_k,\quad a=\exp(-\Delta_s/\tau),\quad
H(i2\pi f)=\frac{\exp(-i2\pi f L)}{1+i2\pi f\tau}.
$$

tau [s]는 시간상수, L [s]는 순수 지연, f [Hz]는 시험 주파수, a,H는 무차원. 위 갱신식은 구간 내 일정한 u를 가정한 1차 응답의 정확 이산화이고, H는 순수 지연을 포함한 연속시간의 이상적 모델이다. 두 표현을 같은 구현으로 비교할 때 이산 표본시각과 지연을 맞춘다. tau=0인 무지연/정적 한계는 직접 통과로 처리한다. 과도진동·비선형 threshold·가변 표본 주기는 1차 모델의 적용 범위 밖이며, 별도 FIR/모델 전환 또는 invalid가 필요하다.

제품이 일정 속도 v로 이동하고 축 방향 폭이 파장 Lambda [mm]의 정현파로 변하면 관측 변화 주파수 f_z=|v|/Lambda [Hz]이다. 회전 2차 조화성분은 f_rot=2|omega|/(2*pi)=|omega|/pi [Hz]이다. 둘이 동시에 나타나면 주파수 성분이 혼합될 수 있다. 단순 이동 평균 N 표본에 대한 전달함수 크기:

$$
|H_N(f)|=\left|\frac{\sin(\pi N f/f_s)}{N\sin(\pi f/f_s)}\right|.
$$

N [표본 수], f_s [Hz]. 분모 0인 지점은 극한으로 정의. 사인 입력과 등간격 표본에서 직접 유도한 R/E 식으로, 임의 장비 필터의 측정 결과가 아니다. N=1일 때 |H_N|=1. 평균의 영점 또는 aliasing 때문에 이미 소실된 조화성분을 복원할 수 없다. 예: fs=1000 Hz, N=20, f=50 Hz이면 H_N=0, 실제 제품 타원 신호가 표시 평균에 완전히 사라질 수 있다(가정 입력에 대한 계산, 실측 아님). 주파수 및 축 공간 해상도를 사전에 보고 목적에 맞춰 선택하고, 센서 내부 원시표본과 출력률을 분리한다. 동적 교정과 역산의 분야 근거는 위 PTB 자료이고 구체 필터식은 본 보고서의 유도다.

공개 소프트웨어 PTB PyDynamic는 FIR/IIR와 주파수 변환의 불확도 전파 예제를 제공한다. https://pydynamic.readthedocs.io/en/latest/README.html ; https://github.com/PTBresearch/PyDynamic . 2024년 5월 이후 보관 상태라고 공식 문서에 명시되어 있어 현재 유지되는 의존성으로 무조건 채택하지 않고 오프라인 검증 계산 참조로만 사용한다.

### 3.4 센서 드리프트와 공정 드리프트의 상태공간 구분 (R)

$$
x_{k+1}=F(x_k,u^{proc}_k,\xi_k),\qquad
b_{k+1}=\rho b_k+\beta^\top e_k+\nu_k,\qquad
y_k=\mathcal{H}_{m_k}[w(x_k)]+b_k+\epsilon_k.
$$

x는 실제 제품/공정 상태(직경 [mm], 타원도 [mm], 공구 마모 등 각 차원의 물리 단위 명시); u^proc는 가공 입력, xi는 제품측 교란. b [mm]는 계측기 편향, rho는 이산 자기회귀계수(무차원), e는 환경/장비 입력 벡터(예: 온도차 [K], 청소 이후 시간 [s]), beta는 각 입력당 mm 단위 계수, nu [mm]는 상태 교란; H_m은 모드 m의 동적 관측 연산자, epsilon [mm]는 관측 잡음. 여기서는 b를 H의 출력측 편향으로 정의했다. 입력측과 출력측 편향을 동시에 적합하면 비식별·중복 계산이 생길 수 있어 하나를 택하거나 각각의 발생 위치를 실험으로 구분한다.

간단한 선형 경우 x=[D,b]^T, 상태전이 F=I, 관측 H=[1,1]이면 관측행렬 [H;HF]의 rank=1로 상태 2개를 다 식별할 수 없다. 독립 기준물의 잔차 y_ref-D_ref=b+noise라는 관측 [0,1]을 추가하면 이상적 행렬 rank=2가 된다. scale도 미지면 서로 다른 크기의 핀이 필요하다. 이는 모형의 직접적인 선형대수 유도(R)이며 실제 공장 정확도 결과는 아니다. 참조 오차가 존재하고 참조/주센서가 같은 교정 체계를 공유하면 불확도를 별도 계산한다.

반도체 조립의 Lee 등(2024)은 센서 자체 고장과 공정 이상을 구분하는 오토인코더 기반 동적 관리한계 방법을 발표했다(초록 범위). https://doi.org/10.1080/00207543.2024.2318794 . 우리 AMS의 PCA·원인 순위에 별도의 sensor-only/process-only/combined/unknown 후보를 추가하는 근거로는 유효하지만, 독립 참값이 없는 단일 폭 신호를 ML로 분해할 수 있다는 주장으로 전이할 수 없다. 여러 센서가 공통 환경오차를 공유하는 경우도 주의한다.

### 3.5 계수 식별과 운영 한계 (R)

장비가 바뀌면 동일 상태 스키마를 쓰되 계수는 새로 식별한다. 관측벡터 y와 예측함수 f(p)의 잔차에 대해 가중 최소제곱을 사용한다.

$$
\hat{\mathbf p}=\arg\min_{\mathbf p\in\mathcal P}
(\mathbf y-\mathbf f(\mathbf p))^\top\Sigma^{-1}(\mathbf y-\mathbf f(\mathbf p)).
$$

p는 장비별 물리 단위가 정의된 파라미터, y와 f [mm], Sigma [mm²]는 잔차 공분산 행렬. 정규화된 Jacobian J의 rank와 최소 특이값을 확인해 식별 불가능한 계수는 고정하거나 독립 시험을 추가한다. rank가 충분해도 모델 편향과 외삽 신뢰성이 보장되지 않는다. uncertainty budget에서 동일 반복잡음을 두 번 더하지 않는다. 오차 분리의 실험 각도 민감도와 동적 교정의 분야 근거: https://doi.org/10.1007/s41871-021-00120-8 ; https://doi.org/10.1515/9783110713107-004 . 스케일 전이와 불확도 중복 방지 사례: https://doi.org/10.3390/app162010161

| 파라미터 | 별도 식별 시험 | 수치 채택 규칙 |
|---|---|---|
| g, b [무차원, mm] | 정지한 서로 다른 직경의 기준 핀; 독립 크기의 홀드아웃 | 교정일·온도·방향별 값. 범용값 not found |
| p [mm] | 같은 핀의 X/Y/기울기 교차 실험 | 실제 측정창 내 보간만. 새 위치 외삽 금지 |
| G_2 및 기타 장비 조화계수 [mm] | 동일 기준물의 알려진 재장착각 및 독립 참조 프로파일, 동기화 | 일정 위상 가정과 조건수 검증 필요; 범용 수치 not found |
| tau,L [s], h [무차원] | 독립 입력 스텝·회전 주파수 sweep·속도 조합, 원시/표시 출력 | 검증된 주파수 및 모드 내 사용; 공개 LSM 전용 범위 not found |
| rho, beta, noise covariance | 장시간 정지 기준물, 온도/청소 개입, 반복 정렬 | 단기 반복성과 장기 안정성 분리; 현장 드리프트 not found |
| inspection missing/false decision | 독립 감사의 확률·선택 로그 | invalid를 양품으로 채우지 않음; 현장값 not found |

운영 envelope는 직경·타원도·축 방향 변화율·속도·회전·정렬·온도·장비 모드에 대한 검증 입력 범위의 집합으로 저장한다. 비투명성, 광로 가림, 오염에 의한 임계값 전이, 큰 기울기, 광학 영역 밖의 운동, 주파수 응답 영점, 동기 실패, 재장착 때 기준 위상이 변하는 경우, 공통 원인으로 두 센서가 함께 이동하는 경우에는 단순 모델의 신뢰성을 다시 확인한다. 범위를 벗어나면 extrapolated 또는 invalid로 반환하며 임의 수치로 외삽하지 않는다(R).

## 4. (c) 최근 공개 계수·수치 범위와 전이 한계

아래 숫자는 각각의 실험/교정 조건에서만 유효하다. 장비 사양, 표준불확도, 확장불확도, 반복 측정 표준편차, 참조 차이, 오차 최대값은 서로 교환할 수 없다. R로 표기한 차이는 공개 수치에서 계산한 것이다.

| 연구 및 조건 | 공개 수치와 위치 | T104 전이 판정 및 URL |
|---|---|---|
| Bai 등(2021), 회전대와 3개 색수차 공초점 프로브 | 방향각 (0°,90.1°,178.6°)에서 평균 원형도 4.59 µm, 독립 EC2500H 4.62 µm. (0°,90.4°,177.4°)에서는 4.15 µm. §4, Figs.7–10. 편심 약 12,24,63 µm에서 각각 원형도 4.66,5.07,5.18 µm (Fig.11) | 기하 오차의 민감도 실례(P). 프로브 각도·편심 범위를 레이저 그림자계의 허용 설치 범위로 복사 금지. https://link.springer.com/article/10.1007/s41871-021-00120-8 |
| Feng 등(2022 온라인/2023), CCD 외경 측정기, 30 mm 플러그, 23°C, 상대습도 52%, 조리개 7 mm | 독립 나사 측정기 XPL-C200 참조 30.00465 mm. Table 2에서 광량 설정 120–190에 대응한 threshold 설정(49–125, 장비 설정 단위의 절대 물리 단위 not found). 저자 결론은 설계 범위 0–50 mm, 오차 및 반복성 1 µm 이하 수준 | 에지 threshold를 조명 조건의 함수로 교정하는 실례(P, 검색 색인 본문 확인; 직접 페이지 403). 일반 LSM의 보증 스펙 아님. https://journals.sagepub.com/doi/full/10.1177/00202940221098070 |
| Zhao 등(2024), NIM 교정 타원 원통, AFP/LDC | NIM 원형도 1.7 µm; AFP 10회 평균 1.7084 µm, SD 7.9 nm; LDC 1.7133 µm, SD 7.2 nm. §3.3.1 Fig.6. §4.5의 외/내면 복합 불확도 약 1.1/2.2 nm는 논문의 다른 표면 측정 불확도 평가 | 참조 표준+두 측정모드의 사례(P). 반복 SD를 타원 성적서의 불확도나 LSM 정확도로 대체 금지. https://www.engineering.org.cn/engi/EN/10.1016/j.eng.2024.05.016 |
| Hsieh·Lin(2024 온라인), 소수 기반 다단계 회전 계측 | 공개 초록상 세 사례의 RONt 12.7,7.8,9.9 nm, 최대 En 0.8,0.8,0.7. 첫 사례 2-step 및 5-step 조합 | 기구/원형도 고정 시험(A). 해당 En 분모·원시 프로파일은 직접 확인 not found; 일반 LSM 성능으로 전이하지 않음. https://doi.org/10.1177/09544062241270507 |
| Chen, Wang, Wang, Tian, Li (2025), SSRN 사전공개 논문, 시각 외경·곡률 보정 | 초록의 평균절대오차 2.8 µm(약 0.09 pixel), 반복 확장불확도 약 1 µm. 직경별 곡률의 영향을 보정. 전체 표·k·조건 not found | 미심사/출판 상태 확인 못 함(A). 후보 자료로만 등록; 실측 계수 채택 금지. https://ssrn.com/abstract=5366357 ; https://doi.org/10.2139/ssrn.5366357 |
| Oviedo-Montaño 등(2026), 선삭품의 후면조명 정지영상 | §2.2, Fig.4–5: 12.5984 mm 명목 핀에서 스케일 0.03231 mm/pixel, 다른 12.5476,12.5730 mm 핀 스케일 전이 잔차 +1.9,−0.7 µm. Table 3 CV 0.0119%,0.0073%,0.0093%(논문 표 순서: 작은 핀부터) | 이 정도 크기의 핀과 해당 광학계의 사례(P, 색인 본문). 스케일은 센서 해상도/렌즈에 종속. 핀별 교정 실제값·확장불확도는 not found. https://www.mdpi.com/2076-3417/16/20/10161 |
| 동일 2026 연구, 실제 부품 CMM 비교 및 Table 12 | D1–D4의 확장불확도 U(k=2)=0.0162,0.0141,0.0333,0.0126 mm. CMM MPE: ±(1.7+3L/1000) µm, L [mm]. 정지 반복에 비해 회전 및 재장착 표준편차의 비율 12–26 및 17–51 (본문) | 고정 핀 교정 잔차와 양산품 실제 사용 불확도가 전혀 다른 규모일 수 있음을 보여주는 사례(P). MPE는 CMM의 표준불확도가 아니다. https://doi.org/10.3390/app162010161 |

Bai 사례의 4.59와 4.62 µm의 차이는 −0.03 µm, 4.15와 4.62의 차이는 −0.47 µm이다(R 계산). 두 경우의 측정 대상 형상은 같지만 배치에 따라 복원 오차가 달라진 사례이며, 이 수치로 우리 레이저의 위치 보정계수를 정할 수 없다.

위 공개 자료는 특정 장비에 대해 측정된 결과의 범위를 보여주나, 산업 전반에 공통인 laser diameter gain, position coefficient, dynamic lag, bias random walk, drift per operating hour, misalignment coefficient, sensor cleaning recovery fraction의 검증된 계수 범위는 **not found**. 따라서 미지 값을 임의 범위에서 표집하여 현실성 확보로 표시하는 방식은 보류한다. 모델 개발용 합성 스트레스 테스트에는 명시적인 가상 입력으로만 사용한다.

## 5. (d) 공개 핀·회전 타원 기준·원자료: 일반 조사에 없는 신규 후보

### 5.1 데이터 인벤토리

| 자료 ID, 저자/연도 | 기준과 관측, 파일/표/그림 위치 | 독립성·불확도·이동 조건 및 판정 | URL |
|---|---|---|---|
| A-PIN-01 Feng, Tang, Chen (2023), Measurement and Control 56(5–6) | Table 1: 30 mm 기준물, 조리개/threshold; Table 2: 동일 기준물 조명/threshold 및 반복 외경. Figs.11,13: 3,10,20,30,40,50 mm 조건 곡선 | 참조 XPL-C200 30.00465 mm; 독립 장비 참조 불확도 및 교정 성적서 원문 not found. 같은 핀을 threshold 조정에도 사용했으므로 블라인드 검증 아님. 그림자형 정적 시험 | https://doi.org/10.1177/00202940221098070 ; https://journals.sagepub.com/doi/full/10.1177/00202940221098070 |
| A-PIN-02 Oviedo-Montaño 등(2026), Applied Sciences | §2.2 Fig.4 스케일 설정 및 Fig.5 두 핀 스케일 전이, Table 3 CV. 명목 직경 12.5984 mm 기준 핀의 성적서 ID CMSA-9020 기재 | 다른 두 핀의 정적 전이 평가. 각 핀의 성적서 실제 지름·불확도·원시 반복 관측 시각 not found. 색인 본문만 확인 | https://www.mdpi.com/2076-3417/16/20/10161 |
| A-PART-03 같은 연구, 독립 CMM과 영상계의 실제 선삭부품 쌍 | Supplementary Table S1: ID_part, D1–D4, L1의 CMM 및 LOO offset 교정 VMS 값 [mm], GSD [mm/px]; 논문 Tables 5–12 비교·불확도 | 저자 공개 선언: 108개 부품의 익명 CSV. 실제 다운로드 실패(캐시/접근 오류), 개별 숫자와 파일 해시 not found. LOO 보정값은 완전히 분리된 미래 배치 검증과 다름. 연구 코드 비공개. 정적 부품 검사 | https://www.mdpi.com/article/10.3390/app162010161/s1 ; https://doi.org/10.3390/app162010161 |
| A-OVAL-04 Zhao 등(2024), Engineering | NIM 교정 타원 원통 §3.3.1 Fig.6(a),(c) 반복 프로파일; (b),(d) 반복 원형도 통계. Fig.7 계단 기준물 응답 | 참조 원형도 1.7 µm. A/B와 방향별 교정 폭, NIM 성적서 확장불확도, raw angle CSV, 이송 이력 not found. 회전 프로파일이지 레이저 투영 폭은 아님 | https://www.engineering.org.cn/engi/EN/10.1016/j.eng.2024.05.016 ; https://doi.org/10.1016/j.eng.2024.05.016 |
| A-ROT-05 Bai 등(2021), Nanomanufacturing and Metrology | Figs.7–11: 세 프로브 관측, 분리 후 프로파일, EC2500H 참조, 편심·각도 변화 | 독립 원형도 비교의 부분 근거. 독립 교정 타원 표준이 아니며 개별 원시 CSV/표준불확도 not found | https://link.springer.com/article/10.1007/s41871-021-00120-8 |
| A-REV-06 레이저 스캔/마이크로드릴 연구(2018), JMMP 2(1):4 | Fig.9: 3 mm × 50 mm 핀 기준물, Figs.10–12 에지 안정성·반전·스핀들 오차 | 기간 이전의 직접 대응 참고, 핀의 교정성적서 및 raw timestamp not found. 본문 색인 확인, 출판사 직접 열기 429 | https://doi.org/10.3390/jmmp2010004 |
| A-KC-07 BIPM KCDB EURAMET.L-K4.n01 | 2024–2026 비교, 5/40 mm 플러그·5/50 mm 링·25 mm 구. 원형도·직진도도 비교 항목 | 검색 시 KCDB 상태 'Measurements in progress'; 후속 성적표·raw not found. 진행중인 국제비교를 완료된 기준으로 쓰지 않음. 직접 열기 시간초과 | https://www.bipm.org/kcdb/comparison?id=1943 |

A-PIN-01의 공개 Table 2 일부는 독립 기준이 명확하고 광량에 따른 반복관측이 존재한다. 예를 들어 광량 설정 150, threshold 69에서 본문에 제시된 3회 수치 30.00448, 30.00471, 30.00473 mm이다. 참조 30.00465 mm에 대한 잔차는 각각 −0.17,+0.06,+0.08 µm(R 계산). 3회 결과의 평균 편향은 약 −0.01 µm이다. 이것은 특정 정적 교정 조건에서의 소규모 sanity check이지, 임계값이 이미 참조에 적합된 데이터이므로 held-out 성능이 아니다. 조명 숫자는 장비 설정값이며 광학 에너지 SI 단위로 해석하지 않는다. 원문: https://journals.sagepub.com/doi/full/10.1177/00202940221098070

A-OVAL-04는 이번 조사의 중요한 발견이다. 일반 조사에서 요구했던 교정된 타원 기준물을 이용한 연구가 인접 계측 분야에는 있다. 그러나 Fig.6의 원형도 값과 반복 프로파일만으로 투영 폭 함수 W(theta)를 재현할 수는 없다. 타원 축 A,B, 참조 각도별 투영폭 및 불확도, 공통 시간·속도·회전 입력, LSM 원시 출력이 들어간 완전한 공개 쌍은 여전히 **not found**. 따라서 "교정 타원 연구가 있다"와 "우리의 모델을 독립 검증할 수 있는 데이터가 있다"를 구분한다.

### 5.2 채택 등급 및 데이터의 허용 사용

- A-PIN-01: reference-associated static table. 교정 원리/측정 단위 확인, 에지 조명 민감도에 대한 연구 사례.
- A-PIN-02: limited static scale transfer. 기준물 크기를 바꾼 검사 방법 참고.
- A-PART-03: public paired-data candidate, download pending. 파일 확인 후 행 수, 단위, 교정/검증 독립성 및 해시를 등록하고, 센서 보정 모델의 통계 검증에 부분 활용. CMM 정보 자체를 별도의 독립 기하 참조로 유지.
- A-OVAL-04, A-ROT-05: independent roundness/profile comparison, not shadow width validation. 관측 위상과 원형도 분리 연구의 부분 근거.
- A-KC-07: future comparison watch, not found for final results.
- 새로 검증 가능한 이동식 LSM의 독립 기준 핀·타원 데이터 전체: not found.

인증된 실물 자체가 누구나 내려받을 수 있는 공개 데이터라는 뜻은 아니다. 기준물 구입/교정 의뢰는 데이터 등록과 별도의 과제다. 원문 접근 제한과 성적서·raw의 차이는 라이브러리에 명시한다.

## 6. (e) 홀드아웃 검증 — 타 산업의 검증 계약을 실험으로 바꾸기

### 6.1 위험 기반 기준 선정

FDA(2023)의 의료기기 계산모델 신뢰성 지침은 물리 기반 모델의 사용 맥락과 의사결정 위험을 중심으로 근거를 평가한다. NASA-STD-7009B(2024)는 모델/시뮬레이션의 생애주기 신뢰성과 프로그램/프로젝트 수준의 승인 기준을 다룬다. Conover·Ryan(2025)은 관찰 연구에서 결과 확인 전 타당성 진단을 제안한다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11833483/

우리에게 적용하는 구분(R):

1. 기하 코드 검증: analytic width와 시계열 필터의 정답 비교.
2. 정적 교정/전이 검증: 새 핀과 각도에서 g,b,p 및 불확도 점검.
3. 동적 실험 검증: 이동 기준물의 입력 이력으로 실제 장비 보고값을 예측.
4. 사용 목적 검증: 검사에서 false accept/reject, 누락, 오경보, 정비 및 처리량 차이가 실제 독립 결과와 부합하는지 확인.

코드가 식을 구현했다는 것과 실물의 관측값을 맞혔다는 것은 다른 상태다. 기하 검증으로 정책의 경제성을 승인하지 않는다. 위 FDA/NASA 지침은 우리 제조 시뮬레이터의 법적 규격이 아니라 검증 방법론의 전이 근거다.

### 6.2 실행 전 동결할 동적 V-adj 시험 (제안 R, 미실행)

다음은 기존 V2를 개선하는 별도의 홀드아웃이며 수치는 예시 시험 목표값이다. 장비가 안전하게 지원하는 실제 범위, 기준물 길이, 공장 공차에 맞춰 예측을 보기 전에 수정한다. t는 각 구간의 시험 시작으로부터 초 단위. 표본 주파수 목표 f_s=1000 Hz는 가상 장비 테스트 조건이며 해당 장비에서 실제 지원 여부 not found. 시험 물체의 장축·단축과 축방향 프로파일은 모델 적합에 쓰지 않은 독립 교정물로 제공하고, 실제 LSM 출력은 봉인한다.

| 구간 ID | 입력 이력과 시험 목적 | 예측 관측량 및 독립 기준 |
|---|---|---|
| H0, 0–2 s | 홀드아웃 원형 핀; v=0, omega=0, 중심 정지, 기존 장비 상태 | raw 좌/우 에지 및 d,m(지원하는 경우), 보고 폭의 평균; 성적서 방향·온도 보정 기준폭 |
| H1, 0–4 s | 같은 핀, x 목표 0→+0.5→−0.5→0 mm, 각 변화 실제 시간/정착을 엔코더 기록 | 센서 위치 영향 p, 공통/차동 응답, 전환 구간 invalid; 독립 중심좌표와 참조폭 |
| H2a/H2b, 각각 0–4 s | 홀드아웃 타원 기준물 정지 축방향, 회전 5 rev/s, 장착각 delta=0 및 pi/2, 외부 엔코더·온도 기록 | 동일 기준물의 2차 조화 P_2와 G_2 분리 결과, 각도별 폭. 독립 CMM/원형도계 프로파일로 W_ref 유도 |
| H3, 0–5 s | 독립 인증된 축 구간(예: 100 mm 이상)에서 v=0→20 mm/s→0 목표, 회전 5 rev/s; 실제 가감속 기록 | y_raw, y_report, 지연 및 축 물질좌표 정합. 실제 위치에서의 독립 단면 프로파일 |
| H4, 별도 시험 | H3와 동일 외생 입력에 평균 N=1/20을 별도 비교, 측정 모드와 출력시각 동결 | 원시-보고 관측의 감쇠·지연, 검출 지연과 유효율. 측정창 동기화 |
| H5, 전후 | 동일 기준물로 조정 전→실제 장비 점검/청소/정렬→새 기준물 재측정, 시작/종료·조치 대상 기록; 제조사 허용 조치만 수행 | 센서 잔차 변화, 별도 제품 실제 직경과 합격 여부, 라인 차단/우회/정비 자원. 검사 계획만 바꾸는 팔을 별도 둠 |

H2의 5 rev/s는 2차 조화 10 Hz에 해당하며 H4의 fs=1000 Hz, N=20인 가상 비중첩 평균에서 보고율은 50 Hz이고 10 Hz의 이동평균 감쇠는 식으로 계산한다. 실제 출력 모드가 rolling average라면 출력률은 50 Hz라고 가정하지 않는다. 물체 길이와 지그 교환·안전 정착 시간이 충족되지 않는 경우 시행하지 않는다. 이러한 숫자는 시험 가정이지 문헌의 장비 성능 주장이 아니다. 주파수 응답 교정의 분야 근거 https://doi.org/10.1515/9783110713107-004 ; 회전 재배치 근거 https://doi.org/10.1177/09544062241270507 ; 참조 프로파일 근거 https://doi.org/10.1016/j.eng.2024.05.016 .

계수 학습용 데이터는 위 홀드아웃과 기준물 serial, 날짜, 이동구간, 개입 이력 단위로 격리한다. 사전에 모델/계수/관측모드/공통 클록 정합 및 평가 코드 해시, 참조성적서 ID, 허용차, 반복수 및 제외 규칙을 고정한다. 평가할 실제 표시값은 예측 제출까지 봉인한다. 공개 Table S1이 있다면 기존 데이터로 보정한 모든 offset을 고정한 이후에 추가 배치가 필요하다. 이미 계산된 LOO 결과만으로 새 현장 검증으로 승인하지 않는다.

### 6.3 오차 지표와 허용차 (R)

관측과 모델의 비교를 다음 세 부분으로 분리한다.

$$
e^{instrument}_k=1000(y^{obs}_k-w^{ref}_{window,k}),\qquad
e^{model}_k=1000(\hat y_k-y^{obs}_k).
$$

단위 µm. w_ref, y_obs, y_hat [mm]이며, w_ref_window는 비교하는 측정량과 시간창을 명시한 독립 기하 폭이다. 필터 지연 평가에서는 임의로 최적 시간 이동을 적용하지 않는다. 참조 입력 불확도와 장비 관측 불확도는 모델 오차 판정에 함께 고려한다. 보고값 예측의 bias/RMSE와 별도로 다음을 계산한다.

$$
\mathrm{RMSE}=\sqrt{\frac1n\sum_{k=1}^n(e^{model}_k)^2},\quad
\Delta A_2=1000(|\hat P_2|-|P_{2,ref}|),\quad
\Delta L=\hat L-L_{ref}.
$$

RMSE와 Delta A_2 [µm], Delta L [s]이며 n은 시간정합 및 유효성 규칙을 통과한 관측쌍 수. P_2는 위 정의의 조화 진폭으로 단위 mm. 회전 위상 오차는 wrap(arg P_hat−arg P_ref) [rad]로 별도 평가하되 참조 진폭이 0에 가까우면 위상은 식별 불가. 유효율은 n_valid/n_scheduled(예정된 전체 표본 또는 검사 기회 수를 분모로 사용)이다. 여러 회전에서 표본간 상관을 고려하고 독립 반복 단위는 회전 묶음/기준물/날짜로 사전에 정의한다.

허용차 예시(R): 가상의 제품 명목 10 mm, 반공차 T=20 µm인 경우, 모델 결정오차 예산 5 µm를 설계자가 사전에 배정했다고 가정한다. 스텝/회전 응답 및 생산 사용목적을 고려해 RMSE≤3 µm, 평균 편향 절댓값≤2 µm, 조화 진폭오차 절댓값≤2 µm, 개별 유효 잔차에 대한 |e_model|+U_delta≤5 µm 등을 예시 계약으로 설정할 수 있다. 여기서 U_delta [µm]는 참조와 예측·관측 차이에 적용하는 확장불확도이고 선택한 coverage 및 공분산에 의존한다. 이러한 수치와 25% 할당은 T104의 실제 공차도 타 산업의 의무 기준도 아니다. 기준 불확도 예산보다 작게 검증하려고 하면 먼저 기준을 개선해야 한다.

허용 지연은 모델의 동작 목적에서 역산한다. 최대 폭 변화율 R_w [µm/s]가 독립 실험으로 주어지고, 지연이 만들 수 있는 오차 예산 tau_L [µm]를 사전 할당했다면 |Delta L|≤tau_L/R_w [s]를 보수적인 지연 제한으로 선택할 수 있다(미분 가능한 신호의 변화율 상한에서 유도). R_w=0인 정적 구간은 지연 평가에 쓸 수 없다. 제조 라인의 실제 T, R_w, 허용 검출시간 및 오분류 비용은 not found.

예측구간을 ML로 추가할 때는 ICML 2021/TPAMI 2023의 Xu·Xie EnbPI를 참고할 수 있다. https://proceedings.mlr.press/v139/xu21h.html ; https://doi.org/10.1109/TPAMI.2023.3272339 . 강한 혼합 등 정리의 조건 아래 근사적 주변 coverage를 다루므로, 새로운 정비 후 상태나 unseen speed에서 개별 조건부 coverage가 보장된다고 주장하지 않는다. 구간 coverage는

$$
\widehat{\mathrm{Cov}}=\frac1n\sum_{k=1}^{n}\mathbf 1\{y^{obs}_k\in[\ell_k,u_k]\},\qquad
\overline W_{PI}=\frac1n\sum_k (u_k-\ell_k).
$$

coverage는 무차원(×100%), 평균구간폭 [mm]. 넓은 구간으로 coverage만 높이는 것을 막기 위해 폭과 편향, 조건별 coverage를 함께 평가한다. 이것은 예측 불확도 보완책이지 계량 추적성과 독립 참값의 대체가 아니다.

V-adj의 실제 입력/관측 raw, 오차 수치, 허용차 실물 적합 결과: **not found / 미실행**. 연구 라이브러리 상태는 proposed-dynamic-validation으로 두며 합격을 선언하지 않는다.

## 7. 검사 결과와 실제 제품 불량의 구분 — 의료 진단·경제통계에서의 전이

### 7.1 부분 검증 편향 (E/R)

의료 진단에서 초기검사 양성일 때만 최종 참조검사를 받기 쉬우면 검증편향이 발생한다. Kohn (2022)은 양성 전원과 음성 중 무작위 표본에 참조검사를 적용하고 추출 비율로 보정하는 방법을 설명한다. https://doi.org/10.1016/j.jclinepi.2022.01.022 ; https://pubmed.ncbi.nlm.nih.gov/35124189/

우리의 불량 검사에 그대로 대응시키면 다음과 같다. i는 생산한 품목 또는 사전에 규정한 선재 구간이며, Z_i=1은 독립 기준으로 실제 불량, D_i=1은 광학검사에서 불량 판정, V_i=1은 독립 감사 여부이다. 광학검사에서 합격·불합격·미검사·invalid 상태를 별도 코드로 둔다. 우선 이진 판정을 얻은 모집단에서, 감사 포함 확률 pi_i=P(V_i=1|감사 설계 정보)>0를 기록하고 역확률 가중치를 정의한다.

$$
\hat N_{ab}=\sum_{i:V_i=1}\frac{\mathbf1\{Z_i=a,D_i=b\}}{\pi_i},
\quad a,b\in\{0,1\}.
$$

분모 pi_i는 확률, N_ab는 가중 추정 품목 수 [개 또는 정해진 구간 수]. 이 Horvitz–Thompson형 합계의 유도는 고정 모집단에서 E[V_i/pi_i]=1임을 이용한다. 이 합계로 만든 비율 추정량은 일반적으로 정확히 불편하다는 보장은 없다. 따라서 분산과 표본설계를 함께 보고한다.

$$
\widehat{\mathrm{FA}}=\frac{\hat N_{10}}{\hat N_{10}+\hat N_{11}},\qquad
\widehat{\mathrm{FR}}=\frac{\hat N_{01}}{\hat N_{00}+\hat N_{01}},\qquad
\widehat{\mathrm{Sensitivity}}=\frac{\hat N_{11}}{\hat N_{10}+\hat N_{11}}.
$$

FA(불량을 합격) 분모는 실제 불량, FR(양품을 불합격) 분모는 실제 양품; 모두 독립 기준이 확보된 이진 판정 모집단을 대표하는 추정 분모다. 실제 전체 생산수율을 평가할 때는 미검사/invalid도 별도의 감사 층으로 포함하고 Z로 분류한다. 감사 확률이 0인 층의 실제 불량률은 자료로 식별할 수 없다(not found). 실제 공장 참조검사의 오차가 무시할 수 없으면 완전한 Z 대신 불확도를 포함한 라벨 및 민감도 분석을 사용한다.

합성 예시(R): 총 1000개 중 광학 불량 100개 전원을 참조 검사하여 80개 실제 불량, 20개 실제 양품을 확인했다고 가정한다. 광학 합격 900개 중 90개를 무작위 감사하여 실제 불량 9, 양품 81을 발견했다면 pi=0.1이므로 가중 실제 불량-합격 90, 실제 양품-합격 810을 추정한다. 이때 추정 FA=90/(80+90)=52.9%, FR=20/(810+20)=2.41%. 불합격만 참조 검사했다면 FA는 측정 불가능하다. 예시 수율·오분류율은 실제 현장 데이터가 아니다.

위 방법의 적용 조건은 감사 표본추출이 설계대로 수행되고, 불응/분실이 기록되며, 각 층의 포함확률이 알려져 있고, 참조가 독립적이어야 한다는 점이다. 생산라인 위험으로 알려진 불량을 출하하도록 권고하는 방법이 아니라 검사 후 보류/격리 상태에서 독립 참조검사를 수행하는 설계다.

### 7.2 개입의 인과효과: 관측 모형 변경과 제품 변화 분리 (R)

다음 잠재 결과를 별도로 정의한다.

- Y_i(a): 개입 a 아래 생산된 실제 품질(독립 참조값 또는 합격 0/1).
- R_i(a): 개입 a 아래 광학계의 보고값 [mm] 또는 판정.
- C(a): 정비·검사·생산 차단·유출·재작업 비용 [화폐 단위].
- G(a): 예정 시간당 독립 양품 처리량 [개/s 또는 m/s].

센서 청소, 교정, 위치 보정은 직접적으로 관측계 상태를 변경하는 사건으로 정의한다. 단, 그 이후 측정값을 사용하는 폐루프 제어가 가공 설정을 바꾸면 간접적으로 실제 제품 Y가 달라질 수 있다. 따라서 평가를 두 단계로 한다: 동일 제품 이력의 open-loop 재생으로 관측 개선 효과를 먼저 확인하고, closed-loop 비교에서 품질과 생산성까지 측정한다. 개입 전후 단순 평균 비교는 제품 혼합, 공구 열화, 시간에 따라 달라지는 상태를 구분하지 못할 수 있으므로 물질좌표·배치·정비 조건에 맞춘 짝 비교 또는 안전한 무작위 블록 실험을 채택한다. 관찰연구의 사전 타당성 진단 접근 근거: https://doi.org/10.1093/jamia/ocae317

| 개입 라벨 | 관측·물리·운영 효과를 구분하는 실험 |
|---|---|
| inspection_plan_change | 동일 raw를 재생해 표본화/평균/판정만 비교; 실제 라인 정책은 동일 독립 감사 모집단으로 평가 |
| gauge_check | 장비 편향의 정보만 추가; 조정 여부 없음; 실물 교정표 대비 확인 |
| gauge_adjust/align/clean | 같은 기준물의 전후 차이, 조정에 쓰지 않은 다른 핀 재검증, 센서 사용불가·우회·실제 라인 정지 기록 |
| process_maintenance | 독립 제품 기하와 실제 양품 처리량의 변경 확인, 계측기 교정 상태는 별도 기록 |
| combined_action | 두 상태 전이와 각각의 비용을 구분, 동시에 실행했을 때의 효과는 합으로 가정하지 않음 |

독립 감사 표본이 있고 안전·운영상 허용되는 경우에만 실제 개입 효과를 추정한다. T104 생산라인의 실제 개입 무작위 데이터 및 평균 인과효과: not found.

## 8. 생산·검사·정비의 통합 — 운영연구에서 가져오는 부분관측 모델

### 8.1 관측과 상태의 분리

기계 열화가 완전히 보이지 않는 조건에서 생산, 검사, 예방정비를 선택하는 Zhang·Zhang(2023)의 문제(https://doi.org/10.1287/mnsc.2022.4547)는 T104와 구조적으로 비슷하다. Deep 등(2023)은 조건감시 신호와 실제 열화 관계가 시간에 따라 변하는 문제를 다뤘다(https://doi.org/10.1016/j.ejor.2023.05.022). Guo·Liang(2022)은 교량 사례에서 검사 시점까지 최적화했으며, 해당 사례 수치에서 평균 비용 26.3% 감소를 보고했다(https://doi.org/10.1016/j.ress.2022.108683). 이 절감률은 사례 모형과 비용에 종속되며 우리 공장 예상 절감률로 사용할 수 없다. Drent, Drent, Arts(2024)는 조건기반 생산률 선택과 정비를 결합하고 열화율을 학습하는 방식을 제안했다(https://doi.org/10.1287/msom.2022.0473).

위 연구에서 채택할 것은 POMDP(부분관측 마르코프 의사결정 과정)의 구조이지 완전검사·무한기간·정비 즉시 완전 복원 등의 개별 가정이 아니다. 다음은 T104용 R 모델이다.

잠재 상태 h_t=(p_t,g_t)로 p_t는 공정 건강 상태, g_t는 계측 건강 상태(정상/편향/불안정/사용불가 등)를 분리한다. 관측 o_t는 y, 독립 핀 결과, invalid 코드, 다른 센서 등을 포함한다. A_t는 검사·보정·가공정비·계속운전·감속 등의 행동. belief B_t(h)=P(h_t=h|이력), 모든 h의 합은 1이다. 상태 전이 및 관측 확률을 각각 T_a(h'|h), O_a(o|h')로 정의한다.

$$
\tilde B_{t+1}(h')=\sum_h T_a(h'|h)B_t(h),\quad
B_{t+1}(h')=\frac{O_a(o|h')\tilde B_{t+1}(h')}{\sum_\ell O_a(o|\ell)\tilde B_{t+1}(\ell)}.
$$

각 항은 무차원 확률 또는 관측밀도(연속 관측인 경우 단위 일관성 필요). 정규화 분모가 0인 경우는 관측모형 밖의 사건으로 처리한다. 검사 행위는 주로 O와 정보 상태를, 실제 센서 정비는 g 전이 T를, 공정 정비는 p 전이 T를 변경한다. 폐루프 및 공통 환경 때문에 p와 g가 독립이라는 가정은 필수가 아니며 필요시 결합 확률을 사용한다. 전이·관측 확률, 정비 후 상태 회복률은 현장 실험이 필요하며 not found.

### 8.2 유한기간 비용 및 정보의 가치

의사결정 단위 t는 생산 틱 또는 개입 의사결정 시각으로 두되 센서 raw k와 구분한다. 계획기간 T_end [s] 안에서 총비용을 최소화하는 사례(R):

$$
J^\pi=E_\pi\left[\sum_{t=0}^{K-1}\left(
c_{run,t}+c_{inspect,t}+c_{maint,t}+c_{escape,t}+c_{reject,t}+c_{block,t}
\right)+c_{terminal}\right].
$$

각 c [화폐/의사결정 구간]이며 K는 기간 내 의사결정 구간 수. 시간당 비용률에 해당 구간 실제 지속시간을 곱하고, 검사·부품·작업비는 이벤트에 한 번만 계상한다. c_escape는 실제 불량 유출, c_reject는 실제 양품의 불필요 폐기, c_block은 실제 생산 차단으로 인한 비용이다. 동일 손실을 기회비용과 이미 계산된 납기/생산손실로 중복 부과하지 않는다. c_terminal은 종료 시 남은 정비·품질·미확인 상태의 평가 규칙으로 사전에 정의한다. 사용불가 시간 그 자체를 생산 손실로 해석하지 않고 우회와 버퍼를 고려한다.

belief B에서 최소 기대 손실을 L*(B)=min_a E_B[L(a,h)]로 두면, 1회 독립 참조검사의 순 정보 가치는 다음과 같이 근사한다(R, 검사에 따른 실제 상태 변화가 없을 때).

$$
\mathrm{NVOI}(B)=L^*(B)-E_{o\mid B}[L^*(B^{o})]-c_I-c_{opp}.
$$

모든 항 [화폐]; B^o는 검사 결과 후 posterior, c_I는 참조검사 직접 비용, c_opp는 실제 검사 때문에 발생하는 순 기회비용. 중복 포함 금지. NVOI>0이라는 1단계 근사 기준은 재고·정비자원·미래 학습·안전 제약이 없는 전역 최적해를 보장하지 않는다. 안전상 의무검사는 정보 가치가 음수라도 실행한다. OR 연구의 정보/검사 행동과 생산·정비 결합 구조: https://doi.org/10.1287/mnsc.2022.4547 ; https://doi.org/10.1016/j.ress.2022.108683 ; https://doi.org/10.1287/msom.2022.0473

우리의 처음 구현은 작은 belief 상태, 기준핀 점검·계속운전·정렬·센서정비·공정정비 후보로 시작한다. 모든 장비와 제품을 대상으로 곧바로 거대 POMDP나 딥 RL 정책을 최적화할 필요는 없다. 시뮬레이터의 실제 비용과 독립 감사 데이터가 있어야 정책 최적성 주장을 할 수 있다.

### 8.3 운영 성능의 판정 계약 (R)

예정 생산시간 T_sched [s]를 모든 정책 팔에서 동일하게 맞추고 아래 지표를 구분한다.

$$
G_{true}=\frac{N_{true\,good}}{T_{sched}},\quad
A_{line}=1-\frac{T_{blocked}}{T_{sched}},\quad
A_{gauge}=1-\frac{T_{gauge\,unavailable}}{T_{sched}}.
$$

G_true [개/s 또는 길이/s], A는 무차원. T_blocked는 실제 생산 차단 구간 합집합(동시 사건 중복 제거), T_gauge_unavailable은 정해진 예정 생산시간 내 계측기 사용불가 시간 [s]. 검사 누락률, FA, FR, 발견시간, 참조 검사 직접 시간도 분리한다. 실제 정비로 gauge availability가 떨어지더라도 라인이 계속 생산하거나 후속 검사로 보충할 수 있으므로 A_line의 변화를 별도로 측정한다.

시뮬레이션 정책 비교는 시드 및 외생 사건을 맞춘 기준판/개입판의 짝으로 수행한다. 제품과 장비에 각각 독립 외생 난수 스트림을 사용하여 검사 표본율을 바꾼 것만으로 제품 잡음의 난수 소비 순서가 달라지지 않게 한다. 폐루프에서는 정책이 실제 생산경로를 변경하므로 결과를 동일하게 강제하지 않는다. 평균 차이와 짝 단위 불확도, 최악 조건, 실제 품질 제약을 사전에 선택한 방식으로 함께 판정한다. 공장별 정비 소요시간·생산 잠재률·감사 비용·실제 유출비용·정비 효과 분포는 not found; 위 연구의 수치를 이식하지 않는다.

## 9. 확립/관행/논쟁적 주장/미발견과 라이브러리 설계

| 판정 | 무엇을 인정하는가 | 무엇을 인정하지 않는가 | 근거 URL |
|---|---|---|---|
| 확립(E) | 알려진 재장착 위상에서 서로 다른 회전계/제품 성분의 관측 가능성을 선형대수로 검사; 주파수별 관측 응답과 역산 한계를 명시 | 센서를 늘리면 모든 모드가 자동 식별되는 주장 | https://doi.org/10.1007/s41871-021-00120-8 ; https://doi.org/10.1515/9783110713107-004 |
| 관행/특정 연구(P) | 별도 핀, CMM/프로파일 비교, 정지·재장착·회전 반복, 기준물 교차 검증 | 특정 연구의 픽셀 스케일/나노미터 원형도를 우리 장비 정확도로 복사 | https://doi.org/10.1177/00202940221098070 ; https://doi.org/10.1016/j.eng.2024.05.016 ; https://doi.org/10.3390/app162010161 |
| 확립(통계, 조건부) | 확률적 독립 감사로 검증편향 완화, 양쪽 판정층에서 참값 확보 | 불합격만 재검사한 정확도를 전체 생산 품질로 해석 | https://doi.org/10.1016/j.jclinepi.2022.01.022 |
| 조건부·논쟁적/과잉 일반화 금지 | 시계열 ML 예측구간 및 다변량 이상 분류의 가능성 | 시계열의 모든 상태에서 조건부 정확도·참값 식별·계량 추적성을 ML이 자동 보장 | https://doi.org/10.1109/TPAMI.2023.3272339 ; https://doi.org/10.1080/00207543.2024.2318794 |
| 조건부·논쟁적/과잉 일반화 금지 | 검사 타이밍과 생산·정비 행동 최적화의 사례 | 타 산업 POMDP의 비용 개선률을 T104의 실측 결과로 주장 | https://doi.org/10.1016/j.ress.2022.108683 ; https://doi.org/10.1287/msom.2022.0473 |
| N | 완전한 동적 LSM–독립 타원·핀 참값 raw, 범용 동특성·편향·정비 전이 계수, 사용자 라인 공차·경제 비용 | 데이터가 존재하지 않는다고 단정하지 않음 | not found; 신규 공개 데이터 후보 https://www.mdpi.com/article/10.3390/app162010161/s1 ; 진행 국제비교 https://www.bipm.org/kcdb/comparison?id=1943 |

### 9.1 엔진에 추가할 최소 계약(R)

기존의 공정 기하/계측 프로파일에 다음 레코드를 추가한다. 필드명은 제안이며 실제 저장소 코드를 수정하지 않는다.

- ReferenceArtifact: artifact_id, serial, certificate_id, calibration_date, measurand, reference_temperature, direction_and_section, values, covariance_or_U_and_k, reference_method, source_url, data_hash.
- ObservationChannel: device_id, modality, head_id, edge_left/right_available, axes, timestamps, raw_scan_rate, report_rate, filter_id, latency, range, validity.
- CalibrationTrial: trial_id, artifact_id, fixture_angle, material_coordinate, center, tilt, optical_condition, temperature, repetitions, reference_id, mode, fitted_parameters, covariance, valid_envelope.
- Intervention: intervention_id, type, target_state, start/end, resource, downtime, independent_check_before_after, decision_reason, policy_version.
- AuditSample: product_id/segment_id, sampling_frame, stratum, inclusion_probability, reported_decision, independent_truth_or_interval, missing_reason, evidence_hash.
- ValidationContract: COU, required_observables, sealed_inputs, frozen_model_hash, frozen_predictions_hash, outcome_reveal, reference_uncertainty, metrics, thresholds, grouping, pass_rules, result_status.

근거의 전이: 회전 프로파일의 식별성 https://doi.org/10.1007/s41871-021-00120-8 ; 동적 교정 https://doi.org/10.1515/9783110713107-004 ; 독립 감사 https://doi.org/10.1016/j.jclinepi.2022.01.022 ; 사전 타당성 점검 https://doi.org/10.1093/jamia/ocae317 ; 사용맥락·위험 https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; 검사/정비 선택 https://doi.org/10.1287/mnsc.2022.4547 .

검증 상태는 code-verified, static-calibrated, static-heldout-validated, dynamic-heldout-validated, policy-validated로 분리한다. 이번 조사에서 얻은 것은 근거 후보, 수식, 시험 설계이며 어느 실물 검증도 직접 실행하지 않았다. 기존 모델의 물리적 정확도 승인은 pending. 실제 데이터셋을 열지 못한 경우 downloaded 또는 verified로 등록하지 않는다.

## 10. 최종 표 — 이웃 분야 시각이 T104에 바꾸는 것

| T104 변경 권고 | 전이할 내용 / 보류할 내용 | 근거 원문 URL |
|---|---|---|
| 좌우 에지·중심·폭을 구별(가능한 장비만) | 공통·차동모드 잔차와 외부 위치를 별도 보존; 직경만 제공하는 장비에 가상 에지 검증 금지 | https://doi.org/10.3390/jmmp2010004 ; https://doi.org/10.1007/s41871-021-00120-8 |
| 회전 위상별 오차 분리 추가 | 장비 고정과 제품 고정 조화성분을 재장착 시험으로 분리; rank 부족하면 unknown | https://doi.org/10.1007/s41871-021-00120-8 ; https://doi.org/10.1177/09544062241270507 |
| 광학 threshold·위치·정렬 개입을 별도 교정 | 같은 물체에 광학 조건을 바꾸어 실험; 타 CCD 수치 복사 금지 | https://doi.org/10.1177/00202940221098070 ; https://doi.org/10.1016/j.optlaseng.2026.109793 |
| 동적 전방 응답 및 지연 모델 | 실제 scan/output의 주파수 응답을 교정; 정적 정확도와 분리 | https://doi.org/10.1515/9783110713107-003 ; https://doi.org/10.1515/9783110713107-004 ; https://doi.org/10.1016/j.measen.2024.101642 |
| 새 정적 핀·CMM 쌍 근거 등록 | 새 핀 스케일 전이, 회전/재장착 변동과 실제 부품 오차; 보충 CSV 다운로드 미확인 상태 | https://doi.org/10.1177/00202940221098070 ; https://doi.org/10.3390/app162010161 ; https://www.mdpi.com/article/10.3390/app162010161/s1 |
| 교정된 타원 기준물의 회전 프로파일 확보 | 독립 원형도와 레이저 폭이 다른 측정량임을 기록; 완전한 raw not found | https://doi.org/10.1016/j.eng.2024.05.016 ; https://doi.org/10.1007/s41871-021-00120-8 |
| 별도 sensor fault 가설 추가 | AMS의 공정 이상 후보와 센서 고장 후보를 분리; 독립 기준 없는 ML 단독 판정 보류 | https://doi.org/10.1080/00207543.2024.2318794 |
| 검사 합격·불합격·invalid 모두 확률 감사 | 포함 확률 기록과 편향 보정; 검사 정책 변화의 실제 수율 효과를 별도 관측 | https://doi.org/10.1016/j.jclinepi.2022.01.022 |
| 시계열 예측구간은 보조 | coverage와 구간폭 및 조건별 실패 평가; 추적성 대체 금지 | https://proceedings.mlr.press/v139/xu21h.html ; https://doi.org/10.1109/TPAMI.2023.3272339 |
| 검사 시점·가공정비·계측정비·생산능력을 함께 평가 | 소규모 belief 모델, 자원·비용·실제 정지 및 종료 조건; 타 연구 개선율 전용 금지 | https://doi.org/10.1287/mnsc.2022.4547 ; https://doi.org/10.1016/j.ejor.2023.05.022 ; https://doi.org/10.1016/j.ress.2022.108683 ; https://doi.org/10.1287/msom.2022.0473 |
| 사용 목적별 사전 판정 계약 및 봉인된 동적 홀드아웃 | 코드 검증과 실물 검증 분리, 독립 기준·허용차 사전 동결; 실제 동적 검증 미실행 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://doi.org/10.1093/jamia/ocae317 |
