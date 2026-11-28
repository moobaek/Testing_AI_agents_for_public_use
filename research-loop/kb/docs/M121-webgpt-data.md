---
id: M121-webgpt-data
question_id: M121
domain: manufacturing-processes
source: webgpt-data
title: 로봇 아크 용접의 입열과 비드 단면
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_WELDING 행의 공정 모델·실측 연결 한계
---
# M121 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M121 연구 보고서 — 용접 비드 형상 축약 모델의 공개 실험 자료와 재현 가능한 검증 계약

- 조사 기준일: 2026-11-29.
- 기존 일반 조사: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M121/webgpt.md (master에서 GitHub 플러그인으로 열람, blob 0fb7aea09faee81fba1b70c0ff98eefb06cb0591).
- 본 보고서의 차별점: 일반 지배식의 재조사가 아니라 **측정 데이터가 무엇을 실제로 검증할 수 있는지, 그 데이터의 획득·권리·결측·실험 단위·독립성·재현 가능성**을 판정한다. 기존 보고서의 열량계 계수와 2025년 동적 데이터는 필요한 비교에 한하여 사용한다.
- 방법: 일반 채팅에서 웹 검색, 원 논문·공개 저장소·데이터 설명·코드 안내 열람. Deep Research 미사용. 공개 기록 및 원문의 표를 확인한 경우와 파일 다운로드·실행에 성공한 경우를 엄격히 구별한다. 이번 조사에서 외부 원시 파일을 실제로 일괄 다운로드하여 계산하는 작업은 하지 않았다.
- 표시: **확립** = 보존 관계, 정의 또는 해당 실험에서 직접 보고한 결과; **관행** = 표준적 계산·산업 가이드·계측 관행; **조건부** = 특정 실험의 경험적 결과 또는 다른 조건으로의 일반화가 미확립; **제안** = 우리 엔진을 위한 새로운 검증 계약·수치 예시; **not found** = 요청한 근거를 이번 조사에서 발견하거나 직접 확인하지 못함(존재하지 않는다는 뜻이 아님).
- 범위 가정: 고체 원형 와이어를 이용한 GMAW/WAAM, 직선 단일 패스·평판·준정상부를 최소 범위로 삼는다. 홈 용접·탠덤·다층·위빙은 별도 경계 실험이다. 배터리 레이저 용접이나 저항 점용접, 코어드 와이어, 다른 재료에 열효율이나 형상비를 그대로 적용하지 않는다. 생산 제품 공차는 제공되지 않았으므로 예시 허용치는 승인 규격이 아니다.

## 0. 핵심 판정 — 같은 비드 데이터라고 해도 검증하는 물리량이 다르다

공개 자료를 다음 다섯 종류로 나누어 등록하는 것이 이번 조사의 결론이다.

| 자료 유형 | 우선 후보 | 확인 가능한 독립 관측량 | 검증할 수 없는 것 |
|---|---|---|---|
| 전력·횡단면 직접 비교 | Jorge et al. 2020; Stokes et al. 2026 | 횡단면 폭·높이·면적·용입, 명시된 전력/에너지 조건 | 원시 전기 이력·전체 계측 불확도가 공개되지 않은 경우의 파형 정확도 |
| 전기 고속 파형 | Hahn et al. Zenodo; Zhang et al. INPTDAT | 동시 I/V 적분, 입력 대역폭 및 전압 경계 | 비드 형상이나 용착효율 |
| 입력 이력과 형상 배열 | Thompson Martinez et al. 2021; de Souza et al. 2025 | 시간·위치별 외형 및 용입 변화 | 독립 횡단면 마스크·열량계·실측 질량이 없는 경우 그 물리량 |
| 층별 로봇·전원·스캔 또는 XCT | BAM Chaurasia et al.; ORNL Orlyanchik et al.; Richards et al. | 실제 경로·층별 부피·최종 형상·온도 이력 | 단일 자유 비드의 국소 열효율·침투 경계 |
| 재현 코드·표준화된 검증 운영 | Rashid et al. PINN; Strobl et al. PGD; NIST AM Bench | 경쟁 모델·열 상태 계산·검증 분리 설계 | 코드가 실행된 사실만으로 물리 정확도 승인 |

원문: https://link.springer.com/article/10.1007/s00170-020-06037-8 ; https://www.mdpi.com/2075-4701/16/6/676 ; https://zenodo.org/records/15497262 ; https://www.inptdat.de/dataset/simplified-voltage-model-gmaw ; https://doi.org/10.1016/j.dib.2021.106790 ; https://doi.org/10.1016/j.dib.2025.111883 ; https://zenodo.org/records/21824586 ; https://www.nature.com/articles/s41597-025-04638-0 ; https://data.mendeley.com/datasets/x6rbrwgzxk/2 ; https://doi.org/10.1016/j.addma.2025.104881 ; https://link.springer.com/article/10.1007/s40194-024-01700-0 ; https://www.nist.gov/ambench .

**채택 권고:** 에너지와 금속량의 이산 적분을 공통 코어에 두고, 단면 형상·용입은 별도의 검증된 폐쇄식을 사용하는 구조를 유지한다. 공정의 적격성은 자료의 크기가 아니라 필요한 물리량이 실제 독립 계측됐는지로 판정한다. 한 실험에 동시에 연결된 고속 I/V·실제 와이어 공급 및 보유 질량·열량계·횡단면 원본·반복성·추적 가능한 불확도 전부가 구비된 공개 패키지는 **not found**.

## 1. 공개 자료를 받아들이는 최소 물리·계측 계약

### 1.1 (a) 공정 경계와 입출력

[제안] 작업물 경계는 아크가 모재와 와이어를 가열하여 지정된 길이의 냉각 후 비드를 만드는 구간이다. 설비의 벽전원 소비전력과 용접 회로 전력을 분리하고, 위치 좌표와 원래 표면을 함께 보존한다. 표준은 다음을 참고하되 공개 서지와 유료 전문을 구분한다.

| 문서 | 적용할 항목 | 출처 |
|---|---|---|
| ISO 18491:2026, Welding — Measurement of welding energies | 용접 에너지 측정 경계와 방법; 전문 상세 조항 not found | https://www.iso.org/standard/88807.html |
| ISO 17662:2025 | 용접 설비 교정·검증·유효성 확인; 실험별 교정 성적서를 대신하지 않음 | https://www.iso.org/standard/83737.html |
| ISO 17639:2022 | 매크로·미크로 시험 시편 준비와 검사; 영상 전체 불확도를 자동으로 제공하지 않음 | https://www.iso.org/standard/81124.html |
| ISO 5817:2023 | 해당 범위의 용융 용접 이음 결함 품질 수준; 시뮬레이터의 모델 오차 공차와는 별개 | https://www.iso.org/standard/80209.html |

다음은 데이터 가져오기 스키마의 제안이다. 계측 사례는 Jorge et al. 2020의 §2, Orlyanchik et al. 2025의 Methods/Technical Validation, Thompson Martinez et al. 2021의 데이터 설명을 근거로 삼았다. 출처: https://link.springer.com/article/10.1007/s00170-020-06037-8 ; https://www.nature.com/articles/s41597-025-04638-0 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7881253/ .

| 필드 | 단위·분모 | 관측과 기록 방법 |
|---|---|---|
| t, Δt | s | 공통 시계, 샘플 간 실제 시간 간격, 시간축 지연 및 타임스탬프 출처 |
| x(t), v(t), L | mm, mm/s, mm | 토치 TCP의 모재 기준 위치·속도·진행 거리; 엔코더 또는 로봇 로그. 설정속도와 구분 |
| U(t), I(t) | V, A | 동시 전압·전류 취득. 전압 취득 지점, 센서·범위·대역폭·교정 기록. 설정값과 구분 |
| f(t), d | mm/s, mm | 송급기 실측 와이어 전진량 및 실제 직경; m/min은 1000/60을 곱한다. 후진하는 CMT 등은 공급량 정의 별도 검증 |
| λ, ρ | kg/mm, kg/mm³ | 실제 와이어 단위 길이 질량, 냉각 후 용착금속 밀도. 단면·밀도 계산을 실제 계량값과 구분 |
| gas, mode, CTWD | 조성, L/min, 범주, mm | 보호가스 조성과 유량, 이행 제어 방식·극성·접촉 팁 거리 및 기준점 |
| T0, geometry | K 또는 °C, mm | 초기/층간 온도, 모재 두께·재질·홈·클램프·경로 자세 |
| Aadd, Ar, Ab, w, h, p | mm², mm², mm², mm, mm, mm | 순첨가 면적, 원래 표면 위 덧살, 표면 아래 재용융 모재, 폭·높이·용입 깊이. 측정 위치와 분할 정의 함께 저장 |

[제안] 전력 데이터는 회로에서 동시에 얻은 표본인지, 표시창 평균인지, 설정값인지에 따라 provenance를 다르게 한다. 단면은 실제 진행 방향에 수직인 절단 시편인지, 표면 스캐너의 높이 윤곽인지, 길이 방향 절단인지, XCT인지 구분한다. 길이 방향 용입 추적은 횡단면 면적 측정의 대용이 아니다. 모재의 초기 표면과 용접 후 표면을 같은 좌표계에 등록하고, 언더컷·기공·과용입·열변형·표면에 가려진 영역을 별도로 표시한다. 근거 사례: https://www.mdpi.com/2075-4701/16/6/676 ; https://www.nature.com/articles/s41597-025-04638-0 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12301811/ .

### 1.2 (b) 공개 데이터를 비교할 최소 방정식

**확립(정의 및 보존).** 동시 전류·전압 표본의 회로 에너지와 유효 열:

$$
E_a=\int U(t)I(t)\,dt,\quad E_n=\int\eta_a(t)U(t)I(t)\,dt,\quad L=\int v(t)\,dt.
$$

$$
q_a=E_a/L,\qquad q_n=E_n/L,\qquad
\overline{UI}=\bar U\bar I+\operatorname{Cov}(U,I).
$$

E_a, E_n은 J; L은 mm; q_a, q_n은 J/mm; η_a=Q_work/E_a는 회로 에너지 중 작업물로 전달되는 열의 비율(J/J). 전류 A와 전압 V의 곱은 W. 위 식은 일정 직선 진행 방향의 좌표를 분모로 정의한다. 경로의 위빙 길이와 접합선 방향 진행 길이를 혼용하지 않는다. 펄스 파형 평균의 중요성은 Jorge et al.의 Table 1 및 Joseph et al. (2003), Science and Technology of Welding and Joining 8, 400–406에서 확인된다. 출처: https://link.springer.com/article/10.1007/s00170-020-06037-8 ; https://doi.org/10.1179/136217103225005642 .

고체 원형 와이어의 면적과 금속 장부:

$$
A_w=\pi d^2/4,\quad m_f=\int\lambda_w f\,dt,\quad \lambda_w=\rho_w A_w,
$$

$$
m_d=\int\eta_d\lambda_w f\,dt,\quad
\eta_d=m_{\rm retained,filler}/m_{\rm feed},\quad
A_{\rm add}=\frac{m_d}{\rho_sL}.
$$

준정상 구간에서 입력이 일정하면

$$
A_{\rm ideal}=A_w f/v,\quad A_{\rm add}=\eta_d(\rho_w/\rho_s)A_{\rm ideal}.
$$

d는 mm; f,v는 mm/s; m은 kg; λ는 kg/mm; ρ_w,ρ_s는 와이어와 냉각된 용착금속 밀도(kg/mm³); η_d는 와이어 공급 질량 중 실제 보유 질량의 비율(kg/kg). A는 mm². 밀도 동일, 손실 없음의 이상 기준은 η_d=1이다. 언더컷, 모재 유실, 산화, 기공 등이 있으면 표면 위 면적 Ar과 순첨가 Aadd를 동일시할 수 없다. 실험적 질량 계량 방법: Soeiro Junior, Luz & Brandi (2015), Soldagem & Inspeção 20, 2–15, https://doi.org/10.1590/0104-9224/SI2001.02 ; 용착 형상과 이론 면적 비교: Stokes et al. 2026, https://www.mdpi.com/2075-4701/16/6/676 .

**제안(폐쇄식).** 단면은 금속량을 만족시키되 형상비와 형상계수는 독립 측정 자료에서 학습한다.

$$
c_r=\frac{A_r}{wh},\quad r=h/w,\quad
\hat w=\sqrt{\frac{\hat A_r}{\hat c_r\hat r}},\quad
\hat h=\hat r\hat w .
$$

예를 들어 포물선은 c_r=2/3, 반타원은 π/4이다. 이 수치는 기하 적분값이지 측정 범위가 아니다. 모재 용융 면적 A_b는 추가 입력이나 폐쇄식이 없으면 not found로 둔다. 열량계 자료를 이용한 조건부 에너지 분할은 다음과 같이 표현할 수 있다.

$$
H_f A_{\rm add}+H_b A_b\ \simeq\ \eta_m q_n,\qquad
\eta_m=\frac{Q_{\rm melt}}{Q_{\rm work}}.
$$

H_f,H_b는 초기 상태에서 용융까지의 체적 엔탈피(J/mm³), η_m은 전달 열 중 용융에 해당하는 비율(J/J). 단위 길이당 식이며 각 항은 J/mm. η_a와 η_m, η_d는 서로 교환할 수 없다. 근거: DuPont & Marder (1995), Welding Journal 74, 406s–416s, https://canteach.candu.org/Content%20Library/20053408.pdf . 이 식으로 용입 깊이 p를 직접 정하지 않는다. 같은 선형 에너지·공급량에서 용입이 변하는 실험은 §3.1에 제시한다.

### 1.3 (c) 계수 자체의 독립 증거 및 재사용 한계

아래는 기존 보고서의 핵심 계수와 새로운 검증 자료를 연결한 최소 표다. 이 수치들은 서로 다른 실험의 관측값 또는 관행값이지 공동 확률분포의 상·하한이 아니다.

| 계수·관측량 | 측정 조건과 수치 | 사용 제한 / 출처 |
|---|---|---|
| η_a, 열량계 | DuPont & Marder 1995: GMAW/SAW 0.84 ± 0.04; GMAW 표의 230–375 A, 27–35 V, 15 mm/s, 308 와이어 1.14 mm, A36 모재, Ar, DCEP | 다른 재질·이행 모드로 직접 외삽 금지. ±의 일반적 신뢰수준 not found. https://canteach.candu.org/Content%20Library/20053408.pdf |
| η_a, 제어 단락 | Pépe et al. (2011), Science and Technology of Welding and Joining 16, 412–417: 약 0.85, 액체질소 열량계, WFS 3–9.4 m/min, 이동 0.2–0.8 m/min, CTWD 13.5 mm | 전원 모드·홈·측정 경계 의존. https://doi.org/10.1179/1362171810Y.0000000029 |
| η_a, 펄스 | Joseph et al. (2003): 0.68–0.72, 동시 전력과 액체질소 열량계 | 평균 I와 U만으로 동일 값 복원 불가. https://doi.org/10.1179/136217103225005642 |
| η_a, 계산 관행 | GMAW 0.8, TWI의 공정별 비교 계수 | 실측값·확장불확도 아님. https://www.twi-global.com/technical-knowledge/faqs/faq-what-is-the-difference-between-heat-input-and-arc-energy |
| η_d, 질량 측정 | Soeiro et al. 2015: ER70S-6 고체 평균 약 0.93, E71T-1C 코어드 평균 약 0.81; 명목 200/250 A, 거리 12/20 mm, CO₂ 또는 Ar75/CO₂25 | 코어드의 금속 분율과 고체 단면을 구분; 개별 원시 계량 및 전체 불확도 not found. https://doi.org/10.1590/0104-9224/SI2001.02 |
| 용적이 운반하는 에너지 | Zhang, Gött & Uhrlandt (2020), J. Phys. D: Appl. Phys. 53, 395202: 해당 펄스 실험에서 용적의 에너지는 대략 전기 에너지의 1/3; WFS 4 m/min, 피크 350–650 A | 열량계의 전체 η_a가 아님. 이 에너지를 q_n에 다시 더하지 않는다. 공개 데이터 https://doi.org/10.34711/inptdat.148 ; https://www.inptdat.de/dataset/study-anode-energy-gas-metal-arc-welding |
| c_r, r | Stokes et al. Table 5의 특정 점에서 계산한 서로 다른 단면/스캔 관측치: §3.2 | 새로운 재료·형상·측정 경계에 독립 범용 계수 not found. https://www.mdpi.com/2075-4701/16/6/676 |

각 행의 전체 원시 계측 파일·교정 성적서가 없으면 계수를 등록할 때 evidence=reported 또는 conventional로 저장한다. independently_measured_for_target_profile은 목표 조건에서 실제 확인된 경우에만 참으로 둔다.

## 2. 자료 카탈로그 — 다운로드, 권리, 크기, 재사용 범위

[제안] 자료 카탈로그에는 원본 DOI·버전·취득 URL·라이선스 적용 대상·바이트 수·논문/원시 파일 구분·관측량·실험 ID·결측·불확도·원본 해시를 등록한다. CC BY 4.0은 해당 자료의 명시된 라이선스를 확인한 경우만 사용한다(조건: https://creativecommons.org/licenses/by/4.0/ ). 논문의 오픈액세스와 첨부 데이터/코드의 재배포 권리는 동일하지 않다.

| ID | 공개 자료와 획득 방법 | 명시된 권리·규모 | 검증 적합성 / 확인하지 못한 항목 |
|---|---|---|---|
| D01 | Jorge, Scotti, Reis & Scotti, 2020, IJAMT 110, 2685–2701. HTML 및 PDF Table 1, Fig. 8–9. https://link.springer.com/article/10.1007/s00170-020-06037-8 ; https://link.springer.com/content/pdf/10.1007/s00170-020-06037-8.pdf | 6 조건, 횡단면 3개/비드의 실험 절차(일부 조건 평가 불가). 공개 논문; 데이터 재배포 라이선스·원시 파일 크기 not found | 독립 용입 민감도와 전기적 조건; 고속 파형 파일·개별 단면값·전체 불확도 not found |
| D02 | Stokes, Betts, Mujahid, Canaday & Priddy, 2026, Metals 16(6), 676. Table 3–6, Fig. 2 및 Appendix A. https://doi.org/10.3390/met16060676 ; https://www.mdpi.com/2075-4701/16/6/676 | 공개 논문(CC BY 4.0); 27 단일 비드, 3 모드×3 WFS×3 이동 속도. 독립 데이터 아카이브 크기 not found | 표의 외형·횡단면·희석 및 불안정 사례. 실제 표시창 I/V와 순시 파형 구분; 반복 실험 원시 파일과 전체 불확도 not found |
| D03 | Thompson Martinez, Alvarez Bestard & Absi Alfaro, 2021, Data in Brief 35, 106790. https://doi.org/10.1016/j.dib.2021.106790 ; 다운로드 https://data.mendeley.com/datasets/2nyjpb89bf/1 | CC BY 4.0, 2 실험, 2,170 정리 레코드. 압축 총 바이트 not found | I/V와 형상 변화 및 영상 전처리 재현; 수직 횡단면 면적·독립 효율 not found |
| D04 | de Souza, Bestard & Alfaro, 2025, Data in Brief 61, 111883. https://doi.org/10.1016/j.dib.2025.111883 ; https://doi.org/10.6084/m9.figshare.28062602.v3 | 4 실험. 데이터셋 명시 라이선스·바이트 수 not found; figshare API 접근 실패 | 위치·전기·스캔·용입 매핑; 본 조사 원시 배열 미다운로드. 기존 조사 자료이나 이번에 스키마 함정 재검토 |
| D05 | Chaurasia, Fabry, Pittner & Rethmeier, 2026, BAM Zenodo. v2 https://zenodo.org/records/21824586 ; v1 https://zenodo.org/records/17951725 | v2 약 4.5 GB, 5 용접×6 패스(루트 단일, 나머지 탠덤); 노트북 약 2.5 MB. 라이선스 직접 확인 not found | 로봇·전원·프로파일 스캔, 홈과 다층 부피; 열량계·단일 평판 형상·종합 불확도 not found |
| D06 | Orlyanchik, Kimmell, Snow, Ziabari & Paquit, 2025, Scientific Data 12, 343. https://www.nature.com/articles/s41597-025-04638-0 ; 다운로드 https://doi.org/10.13139/ORNLNCCS/2439935 (Constellation/Globus) | 논문 CC BY-NC-ND 4.0; 연강 적층 블록 1개. 데이터 자체 라이선스·바이트 수 not found; 원시 저장소 연결 시간 초과 | 최종 XCT·위치·층·전원·송급 기록. 단일 횡단면 열효율·용융 영역 구분 불가 |
| D07 | Richards, Saldaña & Saleeby, 2026, Mendeley Data v2. https://data.mendeley.com/datasets/x6rbrwgzxk/2 | CC BY 4.0; 단일 비드 전력 실험 49개, 다층 실험 9개; 다층 8층×6비드, 공간 120점 배열. 총 바이트·동료심사 venue not found | 출력전력/온도/누적 높이 비교; 단일 비드 전력 실험에 모두 단면 정답이 존재하는지 not found |
| D08 | Hahn et al., 2025, Zenodo v4 https://zenodo.org/records/15497262 ; 이전 v1 https://zenodo.org/records/7023254 | v4 약 2.7 GB CSV, v1 약 6.2 GB JSON, v1 32 절차. v4 직접 라이선스 확인 not found | 100 kHz 동시 I/V와 품질 분류용 전기 기록; geometry·WFS·TS 정답 not found |
| D09 | Zhang, Gött, Uhrlandt, Lozano & Sharma, 2020, Welding in the World 64, 1625쪽부터. INPTDAT CSV https://doi.org/10.34711/inptdat.146 ; https://www.inptdat.de/dataset/simplified-voltage-model-gmaw | CC BY 4.0, 논문 그림별 전기·아크길이 데이터; 총 바이트 not found | 전압 모델, 돌출 와이어 저항, 에너지 경계 검증. 비드 단면 not found |
| D10 | Zhang, Gött & Uhrlandt, 2020, J. Phys. D 53, 395202. https://doi.org/10.34711/inptdat.148 ; https://www.inptdat.de/dataset/study-anode-energy-gas-metal-arc-welding | CC BY 4.0; 그림별 전기·용적 온도·질량·에너지 데이터; 전체 바이트 not found | 전극 및 용적 에너지 분할; 전체 작업물 열량계나 단면 검증 불가 |
| D11 | Dutrievoz, 2026, Mendeley Data v1. https://data.mendeley.com/datasets/gz6swdh9hj/1 | CC BY 4.0으로 검색 기록에 표시. 매크로그래프, CAD, 수치 경로 관련 자료. 시편 수·바이트·논문 venue not found; 직접 레코드 접근 실패 | 다중 비드 형상 후보. 전기에너지·송급·교정과 연결되는지 not found |
| D12 | Ganesh, Lim & Soh, 2026, Zenodo. https://zenodo.org/records/19623529 | XLSX 약 12.4 kB, NAB 계열; 데이터 라이선스·실험 수·논문 venue not found | WFS/이동 속도와 폭·높이의 교차 재료 사례. 실측 I/V 및 면적 not found |

D05, D11, D12는 공개 기록의 검색 색인에서 확인한 메타데이터를 포함한다. 직접 파일 목록·압축파일·라이선스 확인이 막힌 경우에는 도입 준비 상태를 candidate로만 둔다. 파일 크기는 공개 레코드의 표시값이며 다운로드한 바이트 수가 아니다. 모든 행에서 알려진 결측과 실제 발견한 문제를 구분했으며, 이 표에 없는 개별 실험 오류나 정오표는 not found이다. 논문의 재사용 허가를 근거로 원본 사진이나 표 전체를 이 저장소에 복사하지 않는다.

## 3. (d) 전기에너지와 매크로그래프를 연결할 수 있는 추가 원문

### 3.1 Jorge et al. 2020 — 동일 송급·이동 조건에서도 용입이 달라지는 직접 반례

Vinicius Lemes Jorge, F. M. Scotti, R. P. Reis, A. Scotti (2020), The International Journal of Advanced Manufacturing Technology 110, 2685–2701. 원문 https://link.springer.com/article/10.1007/s00170-020-06037-8 ; PDF https://link.springer.com/content/pdf/10.1007/s00170-020-06037-8.pdf .

이 실험을 추가로 선택한 이유는 단위길이 금속 공급이 동일해도 와이어 송급 맥동(WFP)과 전원 제어 방식에 따라 용입·융합이 달라지는지 시험할 수 있기 때문이다. §2: ASTM 1020 모재 160×32×6.4 mm, ER70S-6 고체 와이어 1 mm, 송급 4.8 m/min, 이동 20 cm/min, CTWD 19 mm, Ar+25% CO₂ 16 L/min, WFP 진폭 4 mm. 전류·전압은 5 kHz, 14 bit 수집, 조건당 40 s 기록. 절단·연마 후 8% Nital로 에칭하고 비드당 3개 횡단면을 분석하는 절차를 설명한다. 40 s 전체를 유효한 아크·이동 이력이라고 단정할 수는 없다. 출처: 같은 논문 §2 및 Table 1.

다음은 공개 원문 Table 1(인쇄 p.2689, PDF 5번째 페이지)의 필요한 일부 셀을 추려 재구성한 것이다. q_a는 논문이 동시 순간전력으로부터 계산한 선형 에너지(단위 kJ/mm)이며 η_a를 곱한 순열로 해석하지 않는다.

| 조건 | 전원 / WFP | 실측 평균 U (V) | 실측 평균 I (A) | 실측 전기에너지 (kJ/mm) |
|---|---|---:|---:|---:|
| 1 | CV / 0 Hz | 33.7 | 153.4 | 1.55 |
| 2 | CV / 8 Hz | 33.9 | 148.9 | 1.51 |
| 3 | CV / 16 Hz | 33.7 | 149.0 | 1.50 |
| 4 | CV / 26 Hz | 33.9 | 149.0 | 1.53 |
| 5 | CC / 8 Hz | 35.2 | 154.2 | 1.62 |
| 6 | CC / 16 Hz | 35.3 | 154.2 | 1.63 |

출처: https://link.springer.com/content/pdf/10.1007/s00170-020-06037-8.pdf , Table 1. 평균 전압과 전류의 곱으로 q_a를 다시 쓰지 않고 논문의 실제 에너지 열을 유지한다. 원문 Fig. 8과 Fig. 9(인쇄 p.2692, PDF 8번째 페이지)는 횡단면 비교와 평균 형상 측정 위치이다. PDF 텍스트로 표의 값을 확인했으나 페이지 스크린샷을 각각 요청했을 때 캐시 오류가 발생하여 그림의 축척과 개별 단면 픽셀을 직접 읽지 못했다.

**실험적 결과(조건부):** CV 16 Hz 조건은 0 Hz 조건보다 약 75% 큰 용입을 보고했지만 전기에너지는 1.55에서 1.50 kJ/mm로 줄었다. 상대 감소는 본 보고서 계산 (1.50−1.55)/1.55≈−3.2%. CV 26 Hz 조건은 신뢰할 만한 용입 평가에 필요한 비드 길이가 부족하여 제외되는 사례로, 이 행을 정상 용입 관측으로 채우지 않는다. 저자들이 논의하는 유동/Marangoni 영향은 가능한 기전이며, 이 데이터만으로 유동 계수를 독립 식별한 것은 아니다. 출처: 같은 논문 §3, Fig. 8–9.

이론 금속 공급 면적은 모든 명목 조건에서

$$
A_{\rm ideal}=\frac{\pi(1\ {\rm mm})^2}{4}\frac{80\ {\rm mm/s}}{3.333\ldots\ {\rm mm/s}}=18.85\ {\rm mm^2}.
$$

0.93이라는 기존 고체 와이어 사전값을 가정하면 17.53 mm²이나, 이 실험에서 그 η_d를 독립 측정한 것은 아니다. 입력 출처: Jorge et al. Table 1 및 §2, 위 URL. 사전값 출처: https://doi.org/10.1590/0104-9224/SI2001.02 . 18.85 및 17.53은 본 보고서의 계산이다.

검증 관점:
- 에너지·송급 장부가 같거나 유사해도 용입 모델의 오차가 커질 수 있는 좋은 도전 사례이다. 단순 q에 대한 단조 증가식은 이 비교와 충돌한다.
- WFP, 모드, CTWD 등의 상태를 별도 입력으로 유지하거나 지원하지 않는 상태에 대해서는 용입 예측을 유보한다.
- 개별 단면 3개 각각의 mm 값, 원본 사진 파일, 파형 파일, 실제 와이어 순이동 계측값, 절대 전류·전압 센서 정확도·교정 및 결합 면적 불확도: **not found**. ADC 14 bit는 분해능 사양이지 전체 절대 불확도가 아니다.
- 독립 자료의 라이선스 및 크기: §2 D01. 재현 패키지 not found. 그림의 디지타이징을 실제 수행하지 않았으므로 mm 단위 오차를 만들지 않았다.

### 3.2 Stokes et al. 2026 — 외부 스캔 면적과 횡단면 면적이 다를 때

Ryan M. Stokes, Jeffery Logan Betts, Shiraz Mujahid, Jack H. Canaday, Matthew W. Priddy (2026), Metals 16(6), 676. DOI https://doi.org/10.3390/met16060676 ; 원문 https://www.mdpi.com/2075-4701/16/6/676 .

새로운 실험 세트는 M250 마레이징강 1.2 mm 와이어, 1018 모재 152.4×76.2×12.7 mm, 초기 실온 약 21 °C, WFS 4.45/6.35/8.26 m/min, 이동 속도 0.30/0.90/1.50 m/min의 27 단일 비드이다. 각 비드 100 mm, 중앙 25–75 mm 외형 분석 및 중앙 단면을 이용한다. 실측 전기 입력은 전원 표시의 실제 U/I/WFS/아크 시간으로, 동시 고속 원시 파형은 찾지 못했다. Table 3–5의 heat input 명칭은 논문 표기의 J/mm를 그대로 보존한다. 이것을 독립 열량계의 순입열로 재해석할 근거는 not found. 출처: 원문 Methods 및 Tables 3–5.

선정한 공개 관측점(원문 Table 5, GMAW-CMT-Mix, TS 0.90 m/min, WFS 6.35 m/min):

| 양 | 광학 프로파일 집계 | 중앙 매크로 단면 |
|---|---:|---:|
| 높이 (mm) | 1.65 | 1.69 |
| 폭 (mm) | 7.98 | 7.58 |
| 면적 (mm²) | 7.28 | 8.60 |

원문의 해당 표에서 에너지 지표 395 J/mm, 희석률 34.41%를 보고한다. 정상 높이 통계 1.62±0.12 mm도 표의 관측량과 동일하다고 단정하지 않는다. 희석률의 정확한 분모는 원문 정의에 맞추며 임의로 질량 분율로 바꾸지 않는다. 출처: https://www.mdpi.com/2075-4701/16/6/676 , Table 5.

본 보고서의 계산(밀도 동일, 손실 없음 가정):

$$
A_{\rm ideal}=\frac{\pi(1.2)^2}{4}\frac{6.35}{0.90}=7.98\ {\rm mm^2}.
$$

$$
e_{\rm scan}=7.98-7.28=+0.70\ {\rm mm^2},\quad
e_{\rm section}=7.98-8.60=-0.62\ {\rm mm^2}.
$$

$$
c_{\rm scan}=\frac{7.28}{7.98(1.65)}\approx0.553,\quad
c_{\rm section}=\frac{8.60}{7.58(1.69)}\approx0.671.
$$

광학 폭 7.98 mm와 계산된 이상 면적 7.98 mm²는 수치상 우연히 유사하지만 차원이 다르다. 면적비 A_obs/A_ideal은 약 0.912 및 1.078이다. 후자를 곧바로 용착효율 107.8%로 읽으면 안 된다. 국소 중앙 단면과 길이 평균, 원래 표면 재구성, 모재 재배치, 밀도 차이 및 계측 오차 등의 가능성을 분리해야 한다. 각각의 원인 기여율은 not found. 포물선 c=2/3과 중앙 단면의 유사성은 그 점의 결과일 뿐이며, 스캔 정의나 다른 모드에 대한 일반 검증은 아니다.

원문 Table 6의 이론 면적과 단면 비교에 보고된 차이의 예: 펄스 TS 0.30/WFS 4.45 조건 0.250 mm², 펄스 TS 1.50/WFS 8.26 조건 4.690 mm², CMT-Uni TS 0.30/WFS 4.45 조건 10.309 mm², CMT-Uni TS 1.50/WFS 8.26 조건 0.047 mm². 수치들은 표에 표시된 면적 차이이며 본 보고서의 별도 측정값이 아니다. 같은 논문 Table 6과 모드별 불안정 사례는 높은 속도에서 humping이 나타나는 조건과 모드 차이를 보여준다. 이를 보편적인 경계로 바꾸지 않는다. 출처: 위 원문 Table 6 및 Results.

계측 및 알려진 한계:
- Keyence VR-5000의 수직 분해능 사양은 최대 0.1 µm 수준으로 소개되지만, 실제 표면·등록·광택·기하 오차를 합친 불확도는 not found. VHX-7000 및 ImageJ를 이용한 단면 분석 사례의 전체 불확도 역시 not found. 출처: 위 원문 Methods, Fig. 2.
- 펄스 조건의 Ar 및 2 mm 위빙과 CMT 계열의 He90/Ar7.5/CO₂2.5가 다르므로 전원 모드 효과와 가스·경로 효과가 교락된다. 모드 이름/번호에서 본문 4984와 표/결론 4084의 표기를 대조할 필요가 있다. 이 불일치를 어느 쪽으로 수정할지 저자 확인 not found. 출처: 위 원문 Methods 및 Conclusions.
- 그림과 표의 공개성은 확인했다. 별도 원시 사진 ZIP, 전원 파형, 실제 개별 반복 측정값과 교정 성적서, 그 종합 불확도, 정오표: not found.
- 이 자료로 얻을 수 있는 가장 중요한 새 검증은 면적·폭·높이의 **계측 경계가 달라지면 같은 비드에서도 정답이 달라진다**는 것이다. 우리 엔진에서 결과별 observation_definition을 별도 저장한다.

### 3.3 보조 횡단면 원문 — 재료 및 작업 창 교차 확인

Iqbal, Ascari, Fortunato & Liverani, 온라인 2024/권호 2025, Progress in Additive Manufacturing 10, 3335–3360. https://link.springer.com/article/10.1007/s40964-024-00808-5 . 명목 100/200/300 A, 이동 11 mm/s, 실제 전류는 제어기 표시, 전압과 WFS는 시너지 표시를 이용한다. Table 2의 조건, Fig. 3의 매크로그래프, 9개 비드에 대한 3개 절단씩의 실험(27단면)을 참조할 수 있다. Eq. 1의 UI/TS는 전기에너지 지표이며 독립 η_a를 나타내지 않는다. 표 전체의 개별 데이터 파일·전기 파형·불확도·데이터 라이선스 not found. 출처: 위 원문 Methods, Table 2 및 Fig. 3. 이 사례를 신규 후보로 추가하되 표 전체의 수치 전사는 하지 않았다.

Dutrievoz의 매크로그래프/경로/CAD 자료(https://data.mendeley.com/datasets/gz6swdh9hj/1)는 원시 그림을 얻을 가능성이 있는 후보이나 직접 파일 접근이 실패했다. 입력 전기 이력과 단면 ID의 일대일 연결, 실제 라이선스 적용 대상 및 바이트 수를 재확인한 뒤에만 벤치마크로 채택한다. 공개 데이터라는 이름만으로 D01/D02와 동등한 자료라고 판단하지 않는다.

## 4. 입력 이력·표면·전기 장부를 따로 검증하는 원시 패키지

### 4.1 D03 — 2021년 동적 GMAW 데이터: 공개 스크립트와 정렬 검사

Thompson Martinez, Alvarez Bestard, Absi Alfaro (2021), Data in Brief 35, 106790, https://doi.org/10.1016/j.dib.2021.106790 ; 데이터 https://data.mendeley.com/datasets/2nyjpb89bf/1 ; 상세 설명 https://pmc.ncbi.nlm.nih.gov/articles/PMC7881253/ .

Table 1에서 공개된 범위: WFS 4.8–8.2 m/min, 속도 6.2–13.4 mm/s, 설정 전압 17–32 V; 용입 0–3.62 mm, 높이 0–3.33 mm, 폭 2.67–8.21 mm. 2개 실험과 2,170 레코드. 전압의 설정 범위와 실제 표본을 구분한다. 원문은 512×512 고속 영상과 전기 취득의 관계를 설명한다. 출처: 위 PMC Methods 및 Table 1.

| 획득 파일 (논문 설명) | 우리 검증에 연결할 내용 |
|---|---|
| Corr_001.lvm / Corr_002.lvm | 전류 원시 신호 |
| tensao_001.lvm / tensao_002.lvm | 전압 원시 신호 |
| img_exp1.tar.gz / img_exp2.tar.gz | 영상의 공간/시간 정렬 및 프로파일 검토 |
| get_geometry.py | 형상 전처리 재현 후보; 개별 코드 라이선스·실행환경의 완전한 동결 상태 not found |
| 정리 데이터 | 2,170 레코드의 특징·형상 값; 원본과 대응을 확인한 뒤에만 모델 교정 |

파일명 출처: 위 원문 Data Description 및 공개 저장소. 압축파일 자체 미실행. 이 자료의 용입 추적은 길이 방향 정보로, 횡단면에서 Ar/Ab를 독립 측정한 마스크가 아니다. 단면 위치 오차와 시간 지연이 있으면 높은 상관계수가 그 문제를 해결해 주지 않는다. 그룹 분할은 실험 1/2 전체 단위로 하고 개별 행 랜덤 분할을 사용하지 않는다(제안). 두 실험만으로 일반화 오차의 분포를 평가하기는 부족하다. 독립 η_a/η_d와 전체 측정 불확도 not found.

### 4.2 D04 — 기존 2025년 자료에서 이번에 추가한 스키마 감사

de Souza, Bestard & Alfaro (2025), Data in Brief 61, 111883, https://doi.org/10.1016/j.dib.2025.111883 ; 데이터 https://doi.org/10.6084/m9.figshare.28062602.v3 ; 논문 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC12301811/ .

일반 보고서는 이 자료를 이미 인용했다. 여기서는 실제 불변 재생을 가로막는 데이터 계약만 추가한다.

| 파일/필드 | 발견한 주의사항 및 도입 규칙 |
|---|---|
| data.csv | timestamp, arc 상태, 위치, 속도, U, I, WFS의 명시된 단위와 실제 자료형 검증. WFS 열의 표기 Wf [m/mm]와 본문 m/min 설명이 일치하지 않는 부분은 자동 변환 금지. 설정파일·실제 값으로 확인 |
| scan.csv | PixelWidth/PixelHeight 및 윤곽 픽셀과 보정값이 대응된다면 독립 외형 면적 적분 후보. 단순 cwh를 정답으로 만드는 것과 구분. 원래 표면·가림·스케일 정의 필요 |
| met-data.dat | 길이 방향 용입 값 및 NaN 처리. NaN을 0 mm 용입으로 자동 대체하지 않음 |
| processed_features.csv | 원시 기록과 행 개수가 달라질 수 있는 처리 특징. 필터·지연·결측 처리 및 대상 누출 여부를 확인 |
| data.cnf, data.stm | 설정/제어 명령과 실측을 구분. 동일 시계와 좌표를 복원하는 데 활용 |

근거: 위 PMC Data Description 및 파일 설명. figshare API https://api.figshare.com/v2/articles/28062602/versions/3 에도 접근을 시도했으나 원시 파일·라이선스·용량은 직접 확인하지 못했다. 따라서 WFS 단위 문제는 문서 스키마 불일치로 등록하고 실제 값 오류라고 확정하지 않는다. 4 실험 전체 단위의 교정/검증 분리, 실측 배열 재생 및 결과 계산은 미실행이다.

### 4.3 D05 — BAM 탠덤 다층 홈 용접: 층별 상태 저장·재개 시험

Chaurasia, Fabry, Pittner, Rethmeier (2026), BAM 공개 데이터 Zenodo, https://zenodo.org/records/21824586 (v2); https://zenodo.org/records/17951725 (v1). 논문 venue not found. v2 메타데이터는 약 4.5 GB, 5개 용접(WID615, WID617, WID630, WID631, WID632)에서 6패스, 루트 1패스 단일 및 나머지 탠덤, S355J2+N 모재 및 ER70S-6 계열 와이어, 두께 30 mm, 약 50° 홈, 최소 접합선 약 300 mm, Fronius Twin TPS 500i 구성을 설명한다. WID별 최대 합산 WFS는 순서대로 32, 35, 24, 24, 24 m/min으로 표시된다. 이 값은 각 시간의 실측 WFS가 아니다. 출처: 위 공개 기록 설명. v2 직접 내려받기 및 라이선스 확인이 되지 않았으므로 표기된 수치와 파일 구조는 도입 전 재검증 대상이다.

메타데이터에 제시된 파일 패턴:

| 파일/패턴 | 검증 목적 |
|---|---|
| experiment_list.csv | WID 및 레시피·모재·패스 매핑 |
| data_view_example.ipynb (약 2.5 MB) | 원자료 탐색 예제 |
| WID*_L*_robot.nc | 실제 로봇 위치·이동 이력 |
| WID*_L*_process.nc | 공정 관련 기록 |
| WID*_L*_power_source_*.nc | 각 전원의 I/V 및 송급 관련 채널, 동기 확인 필요 |
| WID*_L*_scan_pre.nc, 마지막 scan_post.nc | 각 층 이전 표면과 마지막 표면; 층간 변화 적분 |
| 영상 파일 | 해당 패스에 따라 제공 여부가 다를 수 있음 |

출처: v2 Zenodo URL. 데이터 라이선스, 실제 채널 이름 및 단위의 완전한 목록, 와이어 실측 직경/밀도, 전체 계측 불확도, 영상의 전체 제공 여부 not found. 파일 패턴을 실제 열람한 배열로 표시하지 않는다.

[제안] 탠덤의 금속 장부는 토치 j별 공급량을 합한다.

$$
V_{\rm pred}=\sum_j\int\frac{\eta_{d,j}\lambda_{w,j} f_j(t)}{\rho_s}\,dt .
$$

여기서 V_pred(mm³)는 추가 금속 부피; j는 와이어 인덱스이다. 모재 손실·기공 등은 별도 항. CMT 등의 후진 송급에서 엔코더의 순이동과 전진 절댓값 누적은 다르므로 실제 유입 질량을 검증해야 한다. 스캔 z_before(x,y), z_after(x,y)로부터 정합된 공통 관측영역 Ω의 외형 부피 변화를 산출한다.

$$
\Delta V_{\rm obs}=\int_\Omega(z_{\rm after}-z_{\rm before})\,dx\,dy,\quad
\bar A_{\rm obs}=\Delta V_{\rm obs}/L_{\rm seam}.
$$

표면 높이와 좌표는 mm, Ω의 면적은 mm², V는 mm³, L_seam은 접합선 방향 길이 mm, A는 mm². 적분은 실제 관측 가능한 표면과 동일 경계의 부호 있는 변화량이다. 홈 내부 기공·가려진 영역·열변형으로 인한 높이 변화가 있으면 금속 질량과 동일하지 않다. 전후 스캔 중 하나라도 결측이면 독립 면적 시험으로 채택하지 않는다. 이 자료는 자유 비드 외형보다 **공통 엔진의 층별 공간 상태·장부·재개**를 시험하기에 적합하다.

### 4.4 D06 — ORNL 센서와 XCT의 독립성

Orlyanchik, Kimmell, Snow, Ziabari & Paquit (2025), Scientific Data 12, 343, https://www.nature.com/articles/s41597-025-04638-0 ; 데이터 DOI https://doi.org/10.13139/ORNLNCCS/2439935 .

연강 직사각 적층 블록 한 개에 대한 센서 이력, 빌드 경로, XCT를 연결한 자료이다. HDF5의 position/welder/wirefeeder/audio 관련 데이터 그룹, Time 및 layer 속성/기록, build_file STL과 XCT 메타데이터·체적 관련 파일을 논문 Data Records에서 확인할 수 있다. 논문은 별도 사용자 정의 코드를 제공하지 않는다고 기술한다. 논문 자체의 CC BY-NC-ND 4.0(https://creativecommons.org/licenses/by-nc-nd/4.0/)과 데이터셋 재배포 권리를 혼동하지 않는다. Constellation/Globus 접근이 이번 조사에서 시간 초과되어 실제 데이터 용량 및 라이선스는 not found.

Technical Validation에서 보고한 구체적인 계측 확인:

| 관측 | 원문에 보고된 확인 결과 | 해석 |
|---|---|---|
| 전류 | 외부 계측과 약 7% 이내 | 해당 확인 조건의 편차; 전체 불확도·펄스 대역폭 보증 아님 |
| 로봇 이동 | 40 s 검증에서 ±0.5% 수준 | 전체 좌표계 정합 불확도로 대체하지 않음 |
| 와이어 송급 | 100 inch/min, 10 s 실측 길이에서 ±0.1% 수준 | 해당 공급 시험의 확인 결과; 용착 질량 효율과 다름 |
| 위치 취득 | 약 16.7 Hz, 약 60 ms; 5 mm/s 조건 시간 정합 불확도 150 µm 미만으로 설명 | 고속 전류 파형의 취득 간격으로 오해하지 않음 |
| XCT | 복셀 25.92 µm; 약 50–75 µm 결함 검출 관련 한계, beam hardening 보정; XY 정합 약 3 mm 미만 수준(헤드/CAD 정합 제외) | 복셀 크기가 실제 분할 및 정합 불확도와 동일하지 않음 |

출처: 위 Scientific Data Technical Validation. 각 수치를 실험 전체에 공통 적용하는 확대 해석은 하지 않는다. 이 자료는 센서 및 좌표가 실제로 교차 확인된 사례라는 가치가 있다. 반면 최종 XCT의 금속과 원래 모재의 융합 경계를 매 층별로 식별하거나 국소 η_a 및 η_d를 복원하는 근거는 not found. XCT 결과를 이용할 때는 적층 최종 기하 및 결함 존재와 실제 융합 단면을 분리한다.

### 4.5 D07 — 전력 출력과 다층 높이·온도 배열

Richards, Saldaña & Saleeby (2026), Mendeley Data v2, https://data.mendeley.com/datasets/x6rbrwgzxk/2 . CC BY 4.0, 동료심사 논문 venue not found. 설명에는 49개 단일 비드 전력 실험과 9개 다층 실험이 구분되어 있다. 다층 기록은 8층×6비드, 높이 배열의 공간 120점; 1.1 mm 연강 L-59, 152.4×76.2×12.7 mm 모재, Ar98/CO₂2 25 CFH, 설정 이동 3.4 mm/s, 첫 층 CTWD 10 mm, constant power mode 40, 스텝오버 2.7 mm, 층 대기 180 s 등이 소개된다. 단일/다층에 서로 다른 전원 플랫폼이 사용된다는 설명도 있으므로 설정값만 같다고 전기 입력이 같다고 보지 않는다. 출처: 위 저장소 Description.

| 파일 | 설명에 따른 규모와 활용 |
|---|---|
| P_output_analysis_data.csv | 전력 실험의 비교 및 실제 출력–설정 간 교정 후보 |
| Study_parameters.jpg | 레시피 조건 및 배열 의미 확인 |
| build_heights_dict.npy / bead_heights_dict.npy | 높이 배열, 6×120 공간 샘플 구조 |
| mean_temps_whole_experiment.npy | 8×6×140×720 형태의 온도 관련 배열 |
| mean_temps_substrate_locations.npy | 8×6×140×8 온도 위치 관련 배열 |

출처: 위 레코드의 파일 설명. IR 취득 4 Hz, 0–650 °C 범위에서 ±2 °C 사양, 방사율 0.95 가정, 스캔 분해능 0.025 mm가 기술된다. 뒷면 미스캔 등 공간 결측은 부피 완전 관측을 제한한다. 이는 기기 사양 또는 실험 설정이지 전체 온도/형상 불확도 성적서가 아니다. 출처: 위 레코드. 각 축의 단위와 행·열 의미를 실제 파일에서 확인하기 전 배열 인덱스를 물리 시간으로 해석하지 않는다.

이 자료는 온도와 외형 변화의 동적 결합을 비교하는 데 유용하지만, 49 전력 실험 각각에 대한 실제 단면 이미지 및 독립 용착 질량이 들어 있는지 not found. 다층의 누적 높이 변화는 개별 자유 비드의 단면 높이와 다르다. 파일 크기·실행 검증·정합 잔차 not found.

### 4.6 D08–D10 — 전기 장부를 형상 학습과 분리하여 검증

**Hahn et al. (2025), Zenodo v4**, https://zenodo.org/records/15497262 . 100 kHz 동시 전류/전압, 최대 허용 오차 0.5%의 계측 사양이 공개 설명에 나타난다. 이것을 k=2 확장불확도로 간주하지 않는다. v4의 welding_data.csv는 약 2.7 GB이고 각 행에 I,V 각 200 표본이 기록된다. 라벨은 0=bad, 1=good, −1=라벨 없음으로 설명된다. 실험/실행 ID가 함께 필요하다. v1의 규모는 약 6.2 GB, 32 절차: https://zenodo.org/records/7023254 . 버전 간 포맷·행 구조를 동일하다고 가정하지 않는다.

구체적인 문제: README의 labels/exp_ids 표기와 예제의 label/exp_id 표기가 다르므로 실제 헤더 검증이 필요하다. 100 kHz의 표본 간격 10 µs 및 200 표본이 대표하는 집계 시간 2 ms는 본 보고서의 계산이며, 첫 표본과 마지막 표본 사이 시차는 1.99 ms이다. 행 간 누락·중복·시각 정보 없이 파형을 연속으로 이어 붙이지 않는다. 파일 자체와 라이선스·실험 교정증명·형상·WFS·TS 정답은 직접 확인하지 못했다. 출처: 위 v4 설명. 형상 모델용 학습 데이터나 직접 비드 품질 승인 데이터로 채택하지 않고 전력 계산의 수렴 검증에만 우선 사용한다.

**Zhang, Gött, Uhrlandt, Lozano & Sharma (2020), Welding in the World 64, 1625쪽부터**, 공개 CSV DOI https://doi.org/10.34711/inptdat.146 ; https://www.inptdat.de/dataset/simplified-voltage-model-gmaw ; Fig. 1 직접 리소스 https://www.inptdat.de/dataset/simplified-voltage-model-gmaw/resource/f666adfd-4a39-4edb-9616-f95bd0bacb2d . CC BY 4.0. Fig. 1의 350 A 피크 파형, Fig. 3의 와이어 저항, Fig. 4의 전압 분할, Fig. 6/7의 모델·측정 비교, Fig. 8/9의 아크 길이 자료를 찾을 수 있다. 실험 조건: 1.2 mm G3Si1 와이어, S235 모재, WFS 3–6 m/min, 이동 30 cm/min, CTWD 9–21 mm, 피크 300–650 A, 베이스 25 A, 펄스 50–130 Hz, 펄스 시간 1–1.5 ms, Ar+2.5% CO₂ 15 L/min. 전압은 접촉 튜브와 작업물 사이 경계, TCP404XL/TDP0500 및 DPO4104 계측기, 6,000 fps 영상이 기술된다. 출처: 위 INPTDAT 자료 및 링크된 원문. 바이트 수·실험 전체 불확도 not found. 측정 전압 경계가 다르면 이 모델의 분할 계수를 그대로 적용하지 않는다.

**Zhang, Gött & Uhrlandt (2020), Journal of Physics D: Applied Physics 53, 395202**, https://doi.org/10.34711/inptdat.148 ; https://www.inptdat.de/dataset/study-anode-energy-gas-metal-arc-welding . CC BY 4.0. Fig. 1 I/V, Fig. 5 용적 질량 및 온도, Fig. 6 표준편차, Fig. 7 에너지/전력 관련 비교. WFS 4 m/min 및 피크 350–650 A에서 고속 이색 고온계 등에 의해 추정한 용적이 전달하는 에너지는 전체 전기 에너지의 약 1/3이라고 보고한다. 이 수치를 전체 작업물 열효율과 동일시하는 것은 잘못된 분모 비교다. 출처: 위 원문 데이터 설명. 전체 열량계, 비드 횡단면, 바이트 수, 전체 불확도 not found.

[제안] 전기 처리 검증의 독립 지표:

$$
E_{\rm ref}=\sum_i U_i I_i\Delta t_i,\quad
e_E^{(\ell)}=\frac{E_{\rm resampled}^{(\ell)}-E_{\rm ref}}{E_{\rm ref}}\times100\%.
$$

ℓ은 재표본화 시간간격(s), E는 J, 분모는 해당 동일 구간의 기준 동시 적분 에너지이며 E_ref=0이면 상대오차를 계산하지 않는다. 고속 데이터의 낮은 샘플링 변환은 먼저 동시 곱 또는 대역폭을 고려한 평균전력을 보존한다. 평균 U×평균 I 및 RMS 곱과의 차이도 비교한다. 판정 공차는 계측과 에너지 장부 사용 목적을 고려하여 사전 동결한다. 공개 파형으로 실제 계산한 수치 결과는 이번 조사에서 not found/미실행이다.

## 5. 오픈소스·재현 패키지·공개 경쟁 벤치마크

| ID | 출처 / 구하는 방법 | 권리·규모·실행 상태 | 무엇에 쓸 수 있나 / 결함과 제한 |
|---|---|---|---|
| C01 | Rashid, Vatandoust, Kota & Melkote (2025), Additive Manufacturing 109, 104881, https://doi.org/10.1016/j.addma.2025.104881 ; GitHub 안내 https://github.com/astroasif/ded_pinn_geometry/blob/main/README.md ; Georgia Tech 패키지 https://repository.gatech.edu/entities/publication/9cccc5de-9096-4f8d-8cc4-ae228c164c8e | 논문 CC BY 4.0; GitHub는 패키지 안내 역할. 실제 코드·모델 데이터 라이선스 및 바이트 수 not found. 저장소 접근 일부 403. 실행 미실시 | 물리 제약을 포함한 형상 PINN과 축약식 비교. 학습·GPU 계산 비용과 실험 조건 의존. 범용 정확도나 가벼운 실시간 처리 보증 아님 |
| C02 | Strobl, Unger, Ghnatios, Klawonn, Pittner, Rethmeier & Robens-Radermacher (2024), Welding in the World 68, 969–986. https://link.springer.com/article/10.1007/s40194-024-01700-0 ; 패키지 DOI https://doi.org/10.5281/zenodo.7456814 | 논문 CC BY 4.0; Python 3.8, FEniCS 2019.1 관련 실행환경. 실제 코드 라이선스·바이트·실행 not found, Zenodo 접근 실패 | PGD 저차 열 상태 계산, FEM 및 냉각 실험 비교. 비드 외형·용입을 직접 검증한 코드로 간주하지 않음 |
| C03 | FEniCS 프로젝트 https://fenicsproject.org/ (C02에서 사용한 솔버 생태계) | 각 구성요소별 배포 라이선스와 정확한 버전을 별도 확인. 이번 조사에서 설치 및 재현 not found | 열 상태 해석과 수렴 검증; CAD/비드 어댑터와 실험 데이터 연결은 별도 개발 |
| C04 | D03의 get_geometry.py 및 공개 원자료 https://data.mendeley.com/datasets/2nyjpb89bf/1 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7881253/ | 데이터 CC BY 4.0, 개별 코드 라이선스·환경 잠금 및 실행 not found | 정답 형상 생성의 재현성 감사. 동일 스크립트에서 만든 입력/정답의 누출 가능성 점검 |
| C05 | BAM 데이터 뷰 예제 data_view_example.ipynb https://zenodo.org/records/21824586 | 약 2.5 MB라는 기록. 라이선스·직접 실행 not found | NetCDF 좌표·센서 및 스캔 변환 어댑터의 참고 예제. 결과 재현 및 형상 모델 검증은 별개 |
| C06 | NIST AM Bench https://www.nist.gov/ambench | 2018/2022/2025 공개 검증 캠페인; 2025의 공개 항목에는 laser hot-wire DED 시험이 포함된다. 시험별 라이선스·바이트 not found | 사전 공개 입력과 뒤이은 검증 결과, 공정 단위 challenge 운영 참고. GMAW 비드의 동일 입력·횡단면 경쟁 벤치마크 not found |

C01의 논문·패키지 설명에는 geometry_physics, geometry_physics_and_data, temperature_high_fidelity, temperature_low_fidelity 관련 폴더가 나타난다. 논문의 자체 보고에 따르면 고정된 해당 조건에서 고충실도 시간간격 0.2 s의 높이/폭 오차 8.38%/1.09%, 4 H100에서 12.7 h; 저충실도 0.5 s의 높이/폭 오차 8.33%/1.56%, 1 H100에서 2.7 h로 비교된다. 이 수치는 저자 보고 지표이며 정확한 정규화 분모와 우리 목적에 맞는 별도 홀드아웃 성적은 not found. 해당 논문은 소수의 실험 데이터(6점)를 이용한 보정 가능성도 다룬다. 자료/코드가 논문의 데이터 요청 조건에서 별도 공개 패키지로 안내되는 점은 확인할 필요가 있다. 출처: https://doi.org/10.1016/j.addma.2025.104881 ; https://github.com/astroasif/ded_pinn_geometry/blob/main/README.md ; https://repository.gatech.edu/entities/publication/9cccc5de-9096-4f8d-8cc4-ae228c164c8e .

C02는 열 상태 저차 모델의 비교 사례로만 등록한다. 해당 논문의 열원·물성·경계조건을 특정 용접 레시피와 함께 고정한 후, 온도 이력에 대한 기존 FEM/실측 비교를 반복해야 한다. 형상 출력까지 검증되었다는 근거는 not found. 출처: https://link.springer.com/article/10.1007/s40194-024-01700-0 .

**판정:** 데이터 저장소에 라이선스나 코드 안내가 있다는 사실과 원시 파일을 실제로 읽고 같은 결과를 얻었다는 사실은 다르다. 현재 공개 코드를 당장 엔진에 통합하기보다, 먼저 공통 입출력 스키마의 독립 reference runner로 연결하고 동일 검증 데이터를 돌리는 것을 제안한다. 이번 조사에서 실제 재현 성공 사례는 not found/미실행이다.

## 6. (e) 홀드아웃 검증 — 관측량·입력 이력·오차 단위와 사전 공차

실물 모델 검증과 코드 검증의 차이는 ASME V&V 20의 검증 관행 및 NIST TN1297 불확도 전파 원칙을 참고했다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty . 아래 구체적인 판정 계약은 본 보고서의 제안이다.

### 6.1 H0: 이미 열람한 공개 관측점을 이용한 산술 재생 시험 — 홀드아웃 아님

Stokes et al. 2026 Table 5, CMT-Mix, TS=0.90 m/min, WFS=6.35 m/min, d=1.2 mm, 비드 길이 100 mm, q_tab=395 J/mm. 출처: https://www.mdpi.com/2075-4701/16/6/676 .

명목 이력은 x(t)=15t mm, 0≤t≤100/15 s, f=105.833… mm/s. 표의 단위길이 에너지에 대응하는 평균전력 대용량은 q_tab v=5,925 W(본 보고서 계산)이다. 실제 순시 U(t),I(t), 시작·종료 과도 이력은 not found. 따라서 이 수치 이력은 원시 재생이 아니라 보고된 조건을 이용한 준정상 대용 입력이다. 중앙 25–75 mm를 1.667–5 s에 대응시키는 것도 일정 속도 가정의 계산이다.

예측: η_d=1, ρ_w/ρ_s=1인 공급량 기준에서 A=7.98 mm². 관측값과 차이는 §3.2의 +0.70 mm²(스캔)와 −0.62 mm²(중앙 단면)이다. 관측값을 이미 열람했으므로 그 이후에 정한 허용오차로 합격을 선포할 수 없다. 이 사례는 단위 및 경계 오류를 잡는 회귀 시험으로만 사용한다. 같은 입력으로 두 관측량을 구분하지 못하는 모델은 미검증이다.

### 6.2 H1: 공개 데이터 전체 실험 단위 홀드아웃 — BAM WID632

[사전 지정 제안] D05 v2의 WID615, 617, 630, 631을 교정 후보로 하고 WID632 전체를 최종 외부 비교용으로 격리한다. 루트 단일과 탠덤 상태 전환을 포함하되 1차 주 판정은 마지막 L6 층의 순첨가에 대한 외형 부피/길이이다. 5개 용접·6패스 구조의 근거: https://zenodo.org/records/21824586 . 실제 원자료를 열지 않았으므로 WID632의 관측값을 이번 조사에서 보지 않았다. 다만 공개 실험이고 외부 독립 관리자가 실제 라벨을 봉인한 상태는 아니므로 prospective holdout 후보라고만 부른다.

| 계약 항목 | 사전 지정 내용 |
|---|---|
| 자료 버전 | Zenodo v2 record 21824586, 원본 다운로드 후 파일 SHA-256 및 manifest 고정 |
| 입력 이력 | WID632의 L1–L6 로봇 위치(t,x,y,z), 각 전원 동시 U/I, 와이어 실제 공급 기록, arc 상태, 시간축 및 WID 레시피를 사용. L6 이전 스캔은 실제 초기 상태로 제공 가능 |
| 초기 상태 | L6 직전 scan_pre, 재료·실제 직경·밀도·초기온도 등의 자료. 누락된 필수 값은 관측 전에 별도 계량/자료 확인; 임의 채움 금지 |
| 예측 변수 | 주: L6에서 관측영역의 평균 순첨가 외형 면적 ΔV/L_seam, 단위 mm². 보조: 순첨가 부피 mm³, 길이 구간별 외형 변화 및 표면 높이 mm |
| 정답 | L6 종료 scan_post와 동일 좌표 L6 scan_pre의 차. 표면 적분 영역·스캔 가림·결측 및 원래 홈을 명시. 파괴적 횡단면 용입 정답이 없으므로 p는 미검증 |
| 에너지 | 전원별 ∫UI dt 합, J, 이동길이로 나눈 J/mm; 순열은 독립 η_a가 있을 때만 제공 |
| 오차 | e_A=(V_pred−ΔV_obs)/L_seam mm², e_V mm³, e_h mm |
| 분리 | WID632의 결과·정답 배열을 별도 담당자가 보관. 입력만 제공한 뒤 코드·교정계수·전처리·공차를 동결하고 정답 공개 |
| 공개 원자료 접근 상태 | 직접 다운로드 실패, 정확한 배열 및 파일별 시간 범위 not found; 실제 실행 미실시 |
| 실제 결과 | predicted value, observed value, error, U_val 모두 not found. 판정 유보 |

WID632의 합산 최대 WFS가 24 m/min이라는 메타데이터(같은 DOI)는 실측 시간 이력이 아니다. H1에서 이를 상수로 넣어 가상의 결과를 내지 않는다. 실제 와이어 직경·밀도·불확도와 스캔 정합 검증이 없으면 이 실험은 실행 전 단계에서 중단한다. L6 하나가 성공해도 5개 용접 전체 혹은 다른 공정의 통과를 뜻하지 않는다.

### 6.3 H2: 단일 비드의 신규 독립 횡단면 검증 — 시험 담당자 봉인 방식

D01의 제어된 반례를 바탕으로 새로운 실험을 설계한다. 명목 ER70S-6 1 mm, ASTM 1020 평판 6.4 mm, WFS=80 mm/s, v=3.333… mm/s, CTWD=19 mm, Ar+25% CO₂ 16 L/min, CV 0 Hz 및 16 Hz 비교 조건은 Jorge et al. 2020 §2/Table 1의 공개 조건에 근거한다. https://link.springer.com/article/10.1007/s00170-020-06037-8 . 우리 공정에서 신규로 획득한다는 제안이며 실제 신규 측정값은 not found.

조건 1에서 고정한 r,c,η_d 등의 모델을 조건 3의 입력에 적용하되, 시험 담당자는 중앙부 단면 3개와 계량 결과를 봉인하고 시간/전력/송급/위치 이력만 전달한다. 측정 길이 100 mm를 선택할 경우 명목 일정속도 구간은 30 s이고 이상 공급량은 두 조건 모두 18.85 mm², 명목 공급 체적 1885 mm³(본 보고서 계산). 실제 길이와 파형으로 최종 예측을 작성한다. 중앙 단면의 면적은 평균 부피/길이와 같다고 가정하지 않고, 다수 단면과 실제 비드 전체 질량을 보조 관측으로 얻는다.

검증 목표는 다음처럼 분리한다.
1. 질량수지: 실측 공급 및 작업물 순질량과 예측 비교(kg).
2. 외형: 독립 단면 Ar(mm²), 폭·높이(mm)와 비교.
3. 용입: p(mm)와 Ab(mm²) 비교. M0만 구현한 경우 이 출력을 지원하지 않는다고 기록한다.
4. CV 16 Hz는 별도 경계 조건이므로 0 Hz에서 배운 q 기반 용입식을 검증하기에 적합하다. 이미 논문에 약 75%의 비교 효과가 알려져 있어 그 과거 관측 자체를 blind validation이라고 할 수 없다. 신규 시험에서는 정답을 보지 않고 예측과 불확도·공차를 기록한다.

실제 시험 수행, 독립 단면 및 절대 오차: not found/미실행. 이 절은 시험 설계이지 논문 결과를 복제한 합격 인증이 아니다.

### 6.4 공차를 보는 순서와 판정

[제안] 실제 제품이 요구하는 허용 영역에서 모델 오차 예산 T_y를 먼저 도출한다. 예시로 후속 공정이 단면 면적에 ±2 mm²의 오차 예산을 할당한다고 가정하고, 그중 모델 몫 T_A=1 mm², 관측 및 입력 계측의 목표 확장불확도 U_val≤0.5 mm²를 별도 동결할 수 있다. 숫자는 예시 데모 설계값이며 생산 공차나 문헌 권고값이 아니다. 실제 공차가 미제공이므로 사용자는 이 값을 생산 승인에 쓸 수 없다. 폭·높이·용입별 공차도 제품 도면 및 최소 접합 조건에서 독립적으로 정한다.

오차·불확도 정의:

$$
e_y=\hat y-y_{\rm obs},\quad
{\rm RMSE}_y=\sqrt{\frac{1}{N}\sum_{i=1}^{N}e_{y,i}^2},\quad
{\rm Bias}_y=\frac1N\sum_i e_{y,i}.
$$

N은 사전에 정한 유효 관측 위치 수 또는 독립 실험 수. 단위는 y의 단위와 같으며 길이 방향 위치가 빽빽하더라도 독립 실험 수를 늘린 것으로 처리하지 않는다. 상대오차는 y_obs≠0일 때에만 100e/y_obs로 정의한다. 빠진 데이터의 비율과 원인도 함께 보고한다.

$$
u^2_y\simeq J\Sigma_xJ^\top,\quad
u_{\rm val}^2=u_{\rm obs}^2+u_{\rm input}^2+u_{\rm param}^2+u_{\rm num}^2,\quad U_{\rm val}=k u_{\rm val}.
$$

첫 식의 J는 입력 x에 대한 관측량 민감도, Σ_x는 입력 공분산. 두 번째 식은 항들이 독립일 때만 적용하고 상관은 공분산으로 계산한다. 각 u는 표준불확도, k는 명시한 포함계수. 모델의 체계적 형식 오차를 무조건 불확도에 넣어 모델을 합격시키지 않는다. 근거: NIST TN1297 https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty .

보수적 판정 계약(제안):

- 합격: |e_y|+U_val≤T_y, 모든 필수 관측과 영역 조건 충족.
- 불합격: |e_y|−U_val>T_y 또는 필수 물리 제약 위반.
- 그 외: 판정 유보. 관측이나 불확도가 없으면 합격으로 만들지 않는다.
- 데이터가 부족한 경우 새 독립 검증 실험이 확보될 때까지 해당 출력의 status=unvalidated를 유지한다.

실제 실행한 H1/H2 성적 및 사용자 승인 공차: not found.

## 7. 검증 자산의 실제 운영·실패 영역

### 7.1 증거 계층과 잘못된 일반화 방지

| 구분 | 데이터로 확인한 경계 | 엔진 동작 제안 |
|---|---|---|
| 동일 입열/공급에서 형상 변화 | Jorge et al. 2020, CV 0→16 Hz의 용입 차이, CV26 Hz 조건 측정 제한. https://link.springer.com/article/10.1007/s00170-020-06037-8 | WFP 및 제어방식이 미지원이면 p를 unknown. 입열 단독 단조식 거부 |
| humping, 모드/재료 차이 | Stokes et al. 2026 Table 3–6의 면적 차이 및 불안정 외형. https://www.mdpi.com/2075-4701/16/6/676 | 해당 프로필 영역만 허용, 결함 여부와 외형 평균 분리 |
| 길이 정합/측정량 불일치 | D03/D04 길이 방향 및 정리 데이터, D02 스캔 vs 단면. https://pmc.ncbi.nlm.nih.gov/articles/PMC7881253/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12301811/ ; https://www.mdpi.com/2075-4701/16/6/676 | observation_definition, 위치, 단위, 결측·센서 지연을 필수로 기록 |
| 탠덤·다층·홈 | D05의 5용접×6패스, D06의 최종 XCT, D07의 높이·온도. https://zenodo.org/records/21824586 ; https://www.nature.com/articles/s41597-025-04638-0 ; https://data.mendeley.com/datasets/x6rbrwgzxk/2 | 자유 비드 폐쇄식과 구분. 층·경로·홈 상태, 모재 재배치/가림 처리 |
| 전기 파형과 센서 경계 | D08 고속 파형, D09 전압 분할, D10 용적 에너지. https://zenodo.org/records/15497262 ; https://doi.org/10.34711/inptdat.146 ; https://doi.org/10.34711/inptdat.148 | UI 적분과 η_a를 독립, 전극/아크/작업물 경계 분리 |
| 계측 정밀도와 모델 정확도 | ORNL Technical Validation 및 Jorge 14 bit, Stokes 장비 분해능. 위 원문 URL | 센서 사양만으로 전체 검증 U_val을 대신하지 않음 |
| 제품 강도·피로·결함 보증 | 현재 조사 자료로부터 범용 성능 및 허용 영역 not found | 구조·기공·균열·강도는 독립 실험 또는 별도 모델 없으면 승인 금지 |

### 7.2 다운로드 및 재현 실행의 최소 단계

[제안] 연구 라이브러리는 원본 재배포 권한이 확인되지 않은 자료를 저장소에 무단 복사하지 않고 DOI/URL과 해시·메타데이터·다운로드 절차를 보관한다.

1. DOI/version·파일명·실험 ID를 고정한다. 다운로드 시 바이트 및 SHA-256, 라이선스 원문과 취득일을 저장한다.
2. 단위와 데이터형을 검증한다. I/V 동시성과 전압 취득점, 실제 이동·송급, arc_on 및 누락 표본을 검증한다.
3. 입력과 관측을 별도의 원장으로 변환한다. 계수 교정에 사용한 원시 행과 독립 비교 그룹을 기록한다.
4. 원래 표면, 단면 좌표, 측정 스케일·마스크·정합 변환·관측 정의를 고정한다. 스캔 면적과 매크로 면적을 서로 바꾸지 않는다.
5. 연산자 자체 검증: 시간분할 불변성, J↔kJ, m/min↔mm/s, 0 이동에서 분모 미정의, 저장/복원 누계 동일성, 와이어 장부의 유출 포함 일치.
6. 실제 모델 검증: 독립 정답, 오류 단위, 도메인, U_val, 사전 T_y 및 불합격/유보를 기록한다.
7. 환경 잠금 및 코드/데이터 버전을 함께 저장한다. 실행하지 않은 재현 결과는 not_run으로 두고 공개 코드 존재를 success로 기록하지 않는다.

예시 manifest의 필드(실제 파일을 생성한 것이 아니라 스키마 제안):

| 계층 | 필드 |
|---|---|
| source | DOI, record_version, source_url, paper_url, authors, year, venue, license_scope, license_url, retrieved_at |
| artifact | file_name, size_bytes, sha256, download_status, raw_or_derived |
| experiment | workpiece_id, build_id, bead_id, pass_id, condition_id, train_or_holdout |
| instrumentation | sensor_id, quantity, unit, sample_interval_s, clock_id, voltage_boundary, calibration_id, uncertainty, missing_mask |
| geometry | part_frame, seam_frame, registration_transform, original_surface, section_location, definition_id, observed_mask |
| model | coefficient_profile, model_version, η_a, η_d, η_m, c_r, r, calibration_sources, validity_domain |
| validation | target, predicted, observed, error_unit, U_val, tolerance, decision, locked_plan_hash, code_hash |

우리 엔진의 물리 틱과 전기 파형 시간 간격을 동일하게 만들 필요는 없다. 센서 파형에서 적분된 E_a, 거리, 실제 와이어 공급 및 보유 질량의 집계값을 단계 이벤트에 넘기고, 공간 형상·열 상태를 필요한 경우 더 짧은 내부 시간으로 계산한다(제안). 근거가 되는 계측 사례: D08–D10 및 ORNL, 위 URL. 상태 저장/재개 시 다음 샘플 인덱스·누계·좌표·온도·현재 층·결측 플래그를 보존한다.

## 8. 조사 한계와 증거 판정

- 기존 보고서는 실제로 GitHub로 열람했으며 동일한 일반 문헌의 장황한 재서술을 피했다. 표준·효율 정의와 연결에 필요한 기존 자료만 다시 인용했다.
- 신규로 찾은 중요한 근거는 Jorge et al.의 실제 전기에너지/단면 비교, Stokes et al.의 관측 경계별 면적 차이, 그리고 D03/D05–D10의 공개 데이터 패키지이다.
- Jorge 원문 PDF 텍스트의 Table 1과 Fig. 8/9 위치는 확인했으나 PDF 스크린샷 두 페이지는 캐시 오류로 열리지 않았다. 실제 단면 픽셀·개별 면적·절대 불확도는 not found. 다른 공개 자료의 원시 배열·코드 실행·데이터 해시 생성도 수행하지 않았다.
- figshare, 일부 Zenodo/Mendeley 및 Georgia Tech/ORNL의 원시 다운로드는 접근 제한·오류가 있었다. 공개 검색 기록·논문이 설명한 데이터의 규모나 구성과 직접 열람을 구분했다. 확인되지 않은 데이터/코드 라이선스·바이트·교정자료는 not found로 남겼다.
- 수치 예시는 공개 표의 일부 관측과 본 보고서 계산을 분리했다. 관측 후 계산한 Stokes 사례는 사전 봉인 홀드아웃이 아니다. WID632 및 신규 CV 실험의 실행 결과는 not found.
- 사용자 지침 없이 결정한 사항: 고체 와이어 단일 평판으로 시작하는 범위, D01–D12/C01–C06 증거 분류, WID632 전체 그룹의 미래 홀드아웃 지정, 신규 시험의 조건·명목 100 mm 길이, 예시 ±2/1/0.5 mm² 오차 예산. 모두 변경 가능한 설계 제안이고 실제 생산 승인 공차가 아니다.
- 이 조사에서 실물 모델의 독립 합격을 확정할 수 없다. 특히 동일 조건에서 독립 열량계·용착 질량·고속 전기 파형·횡단면·추적 가능한 종합 불확도를 결합한 완전한 패키지, GMAW 비드 형상에 직접 해당하는 공개 경쟁 벤치마크, 범용 형상비 및 용입계수의 유효 범위는 not found.

## 9. 최종 표 — 이 시각이 우리 사례에서 바꾸는 것 → 출처

| 권고 | 우리 공장 시뮬레이터에서 달라지는 점 | 출처 URL |
|---|---|---|
| R01 | 측정 경계·입력 단위·실측과 설정값을 구분하고 공통 코어에서 동시 UI 적분 | https://www.iso.org/standard/88807.html ; https://doi.org/10.1179/136217103225005642 ; https://zenodo.org/records/15497262 |
| R02 | η_a·η_m·η_d를 서로 다른 독립 실험으로 교정; 관행값에 별도 표시 | https://canteach.candu.org/Content%20Library/20053408.pdf ; https://doi.org/10.1590/0104-9224/SI2001.02 ; https://doi.org/10.34711/inptdat.148 |
| R03 | 동일 금속 공급과 입열로 용입을 고정하는 모델은 거부하고 WFP/전원 모드 별도 상태화 | https://link.springer.com/article/10.1007/s00170-020-06037-8 |
| R04 | 평균 외형 스캔, 국소 횡단면, 순첨가 부피를 서로 다른 정답으로 저장 | https://www.mdpi.com/2075-4701/16/6/676 ; https://www.iso.org/standard/81124.html |
| R05 | 실제 고속 전력 및 시간/위치 정렬을 먼저 독립 검증 | https://doi.org/10.34711/inptdat.146 ; https://doi.org/10.1016/j.dib.2021.106790 ; https://doi.org/10.6084/m9.figshare.28062602.v3 |
| R06 | 계측기 분해능을 전체 불확도로 대체하지 않고 교정·공간 정합을 별도 관리 | https://www.nature.com/articles/s41597-025-04638-0 ; https://www.iso.org/standard/83737.html |
| R07 | 홈·다층·탠덤에서 전후 스캔을 이용한 부피 및 상태 재개 벤치마크를 추가, WID632 그룹을 미래 홀드아웃으로 지정 | https://zenodo.org/records/21824586 ; https://data.mendeley.com/datasets/x6rbrwgzxk/2 |
| R08 | PINN/PGD는 독립 경쟁 모델로 비교하고 코드 라이선스·실행 재현 확인 전 엔진 통합 승인 금지 | https://doi.org/10.1016/j.addma.2025.104881 ; https://github.com/astroasif/ded_pinn_geometry/blob/main/README.md ; https://link.springer.com/article/10.1007/s40194-024-01700-0 ; https://doi.org/10.5281/zenodo.7456814 |
| R09 | 원자료 라이선스와 논문 라이선스를 분리하고 파일 버전·해시·결측·도입 상태를 기록 | https://creativecommons.org/licenses/by/4.0/ ; https://creativecommons.org/licenses/by-nc-nd/4.0/ ; https://doi.org/10.13139/ORNLNCCS/2439935 |
| R10 | 홀드아웃 입력 공개·정답 격리·사전 공차·오차 불확도 계약을 적용하며 미실행은 유보 | https://www.nist.gov/ambench ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty |
