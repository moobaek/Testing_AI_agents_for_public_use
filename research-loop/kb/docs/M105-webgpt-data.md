---
id: M105-webgpt-data
question_id: M105
domain: manufacturing-processes
source: webgpt-data
title: 전지 권취 장력과 층 정렬 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CELL_WINDING 행의 공정 모델·실측 연결 한계
---
# M105 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M105 — 전극 권취의 장력·횡방향 정렬: 재사용 가능한 공개 증거와 재현 벤치마크

조사일: 2026-11-29. 대상: TAKT 제조 시뮬레이터 및 공통 물리 엔진의 단위 공정 라이브러리. Deep Research를 사용하지 않았다. 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M105/webgpt.md (확인한 blob dd4f14c248960f0a39a101f53de2d1b0f4059ae0)을 읽고, 기존 식의 재설명보다 새로 발견한 데이터·코드·벤치마크의 실제 재사용 가능성을 조사했다. 공개 데이터 저장소, 학술지 원문, 저자 공개 코드와 릴리스 메타데이터를 확인했다. 다운로드 페이지의 존재와 파일 내부의 확인, 실제 실행 및 독립 검증은 각각 별개의 상태다. 이 조사에서 전체 바이너리 데이터셋 다운로드 및 OpenModelica 실행은 수행하지 않았다. not found는 이번 조사 범위에서 확인하지 못했다는 의미이지 공개 자료가 절대 없다는 증명은 아니다.

## 0. 결론 — 공정식 구현과 물리적 정확도 검증을 분리

기존 보고서의 반경 성장·회전 관성·탄성 스팬·견인 한계·정상 진입 모델 구조를 폐기할 근거는 찾지 못했다. 그러나 새로 확인한 증거는 그 구현을 평가하는 방법을 구체화한다.

1. **바로 검토할 실행 가능한 코드: Roll2RollDynamics v1.1.0.** Modelica 기반으로 권취 반경, 장력, 웹 물질 보존, 슬립, 고정 yaw 횡방향 추적을 모델링하고 별도 시험 패키지와 문헌 CSV를 제공한다. BSD-3-Clause이며, 릴리스가 2026-11-25에 게시되었다. 저자가 공개한 검증표에는 주파수 응답과 고조파에 대한 재현 실패도 명시되어 있다. https://github.com/nouseng/Roll2RollDynamics/releases/tag/v1.1.0 ; https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Validation.mo
2. **공개 장력 시계열 데이터: KIMM 계열 Gafurov et al.의 Mendeley Data V2.** PET 웹 R2R 실험으로 원시 센서와 관련 특성 데이터를 제공한다고 명시한다. CC BY 4.0. 전체 권취 시작부터 정지까지의 로그가 아니라 안정화 이후 측정 구간이며 실제 전극이나 edge 데이터가 아니다. https://doi.org/10.17632/gz3rzw6xgf.2 ; https://doi.org/10.1007/s10845-024-02488-y
3. **장력과 횡변위의 쌍을 포함한 조건별 벤치마크: Yun et al. (2025).** PET 9조건을 비교한 공개 Table 4와 일부 실험 시계열 그림이 있다. Modelica 라이브러리에 해당 표를 CSV로 옮긴 파일도 있다. 단, 웹 양단 지지점의 힘 차이는 입출구 장력 차이와 다르다. https://doi.org/10.3390/polym17212907 ; https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Resources/Data/Polymers2025-Table4-yaw-cases.csv
4. **완성품 계측: Jones et al. (2026)의 배터리 XCT 워크플로.** 공개 코드와 예제 데이터/학습 가중치를 이용해 최종 권취체의 형상·overhang 계측 경로를 구현할 수 있다. Condon et al.의 1,015개 상용 셀 XCT도 별도 형상 자료다. 둘 다 장력·토크·속도 입력 로그가 없어 공정의 원인-결과를 단독으로 검증하지 못한다. https://doi.org/10.1016/j.mex.2026.103856 ; https://doi.org/10.1016/j.dib.2024.110614
5. **실제 전극 권취 한 사이클에서 동기화된 축 토크, 실제 속도, 반경, 전극별 장력, edge, 교정 불확도까지 포함하는 공개 원시 데이터와 공식 경쟁 벤치마크: not found.** 따라서 코드 채택·부분 실험 보정·실제 제품의 독립 실험 합격을 같은 상태로 기록하지 않는다.

본 보고서의 분류: A = 기계 판독 가능한 실험 원시 파일(공개 저장소 설명 기준이면 A*로 표시); B = 원 논문의 표 또는 그림; C = 원문을 전사한 기계 판독 파일; D = 해석해 또는 합성 입력의 코드 검증; E = 독립적으로 측정한 완성품 형상. 등급은 자료 형태이며 진실성 순위가 아니다. 공개 소프트웨어의 자체 검증 보고는 독립 재현을 뜻하지 않는다.

## 1. 신규 공개 자료 목록과 취득 경로

| ID | 자료·출처 | 취득·라이선스·규모 | 검증 가능 범위 | 불가능하거나 주의할 점 |
|---|---|---|---|---|
| R1 | Senol, V. (2026), Roll2RollDynamics v1.1.0 [software], https://github.com/nouseng/Roll2RollDynamics/releases/tag/v1.1.0 | 릴리스 ZIP 10,047,388 bytes, BSD-3-Clause, 직접 다운로드 https://github.com/nouseng/Roll2RollDynamics/releases/download/v1.1.0/Roll2RollDynamics-1.1.0.zip | D 및 B/C와 비교하는 실행 모델, 권취·슬립·장력·yaw 추적, 물질보존 | 전극 자체 검증 아님. 고정 롤러 방향, 직선 스팬, 고주파 한계. 이번 조사 실행 안 함 |
| R2 | Gafurov, Kim, Kim, Lee, Mendeley Data V2 (2024-03-25), https://data.mendeley.com/datasets/gz3rzw6xgf/2 ; https://doi.org/10.17632/gz3rzw6xgf.2 | Download All, CC BY 4.0. 원시 센서 및 특성 데이터 설명. 실제 파일명·개수·바이트·총 행수 not found (파일 목록 동적 표시 확인 실패) | A*, PET 이송 안정화 후 장력·속도 특성 | 실제 전극, 토크 이력, edge, 시작·정지 전체 사이클, 교정 불확도 not found |
| R3 | Yun et al. (2025), Polymers 17(21), 2907, https://doi.org/10.3390/polym17212907 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12610732/ | 공개 논문 CC BY. Table 4 전사 CSV 698 bytes, 9조건, https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Resources/Data/Polymers2025-Table4-yaw-cases.csv | B/C, PET의 tension difference·횡변위·yaw와 반복 표준편차, Fig. 5/7 | 원시 동기화 로그 not found, 지지점 차이와 MD 장력 차이 혼동 금지 |
| R4 | Branca, Pagilla, Reid의 Euclid Web Line 스펙트럼, 라이브러리가 2011 Figs.8–10으로 표시. 관련 저널 Branca et al. (2013), JDSMC 135(1) 011018, https://doi.org/10.1115/1.4007974 | R1 Resources/Data 내 측정·시뮬레이션 CSV 각각 3개(아래 상세), https://github.com/nouseng/Roll2RollDynamics/tree/v1.1.0/Roll2RollDynamics/Resources/Data | C, 장력 주기적 진동 주파수 및 고조파, 저차 모델 실패 검증 | 원래 시간파형·편심 실측값·절대 진폭 검증·원 데이터 라이선스 not found. 2011판 정확한 학술 발표 서지 추가 확인 필요 |
| R5 | Shelton (1968), 원 학위논문 Fig.4.7.4 전사본, https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Resources/Data/Shelton1968-Fig4.7.4-frequency-response.csv ; 관련 Shelton & Reid (1971), JDSMC 93(3), 180–186, https://doi.org/10.1115/1.3426494 | 712 bytes, 진폭 13점·위상 9점의 전사 CSV, 원 논문 그림 권리 별도 확인 | C, 1차 가이드 모델의 주파수 응답 한계 | 원시 실험 이력/교정/전극 물성 not found |
| R6 | Roll-2-Roll Technologies, Contrast Guiding Performance of Web Guides, 기술백서(정확한 발행연도 not found), https://r2r.tech/documentation/white-papers/contrast-guiding-performance-web-guides | 공개 HTML·PDF 약 1.3 MB(페이지 표시), 공개 데이터/코드 재사용 라이선스 not found | B, 상류·하류 contrast 위치 시계열과 FFT, 50 Hz 샘플링 | 공급업체 자체 시연, 실제 전극 edge와 다름. 속도 단위 불일치, 원시 파일 not found |
| R7 | Jones, Reid, Young, Kok, Iacoviello, Robinson, Shearing, Jervis (2026), MethodsX 16, 103856, https://doi.org/10.1016/j.mex.2026.103856 ; https://github.com/MPJ-Imaging/battery_xct_workflows | MIT 코드, Zenodo 논문 인용 아카이브 https://doi.org/10.5281/zenodo.17625584 (해당 판 용량 not found); 이전 v1.0.2 ZIP 25.2 MB https://zenodo.org/records/17280536 | E, 원통형 셀 overhang, 권취 형상 및 분할 | 정적 영상, 실제 제조 이력·제품별 정답/공차 not found. 예제 사용은 독립 검증 아님 |
| R8 | Jones (2025), Mini U-Net 데이터/가중치 2.0.1, https://zenodo.org/records/17624606 | MIT로 등록, 전체 403.7 MB; images.tif 6.8 MB, masks.tif 5.5 MB, 모델 약 391.3 MB | E, XCT 계층 분할 및 영상 처리 검증의 시작점 | 모델 훈련 영상·마스크와 독립 테스트를 분리해야 함; 동적 장력·정렬의 증거 아님 |
| R9 | Condon et al. (2024), Data in Brief 55, 110614, https://doi.org/10.1016/j.dib.2024.110614 ; https://doi.org/10.25452/figshare.plus.25330501 | 1,015개 상용 원통형 셀, 7종, CC BY-NC-SA 4.0. 처리 PNG 수백 GB 규모(논문 설명), 원시 획득 자료는 여러 십 TB 규모로 공개 저장소에 미포함. 실제 다운로드 총바이트 not found | E, 다양한 완성 셀의 형상·영상 강건성 | 생산 로그/인과·독립 층별 정답 없음. 비상업 제한 때문에 상용 게임 번들 재배포 금지 여부 법적 확인 필요 |
| R10 | Ma, Rejab, Idris (2022), Data in Brief 45, 108731, https://doi.org/10.1016/j.dib.2022.108731 ; https://data.mendeley.com/datasets/zyysdssxz2/2 | CC BY 4.0, G-code·현미경/영상·각도 산출 Python 등을 포함하는 3개 데이터 그룹. 정확한 바이트 not found | A*/D, CFRP 필라멘트 권취 장비의 운동/각도 계측 파이프라인 | 배터리의 web edge/장력·slip 검증 아님 |
| R11 | Modelica Association, Reference FMUs, https://github.com/modelica/Reference-FMUs ; CATIA-Systems/FMPy, https://github.com/CATIA-Systems/FMPy | BSD-2-Clause 코드, 릴리스/소스 또는 pip 설치; 버전 고정 전 크기 not found | D, FMI 연결·시간 적분·이벤트·입출력·상태 처리의 계약 검증 | 전극 물성/물리 모델 정확도 아님. 실제 상태 저장·복원 capability는 FMU별 확인 필요 |

R1–R5를 우선순위로 선정한 것은 본 보고서의 설계 판단이다. R7–R9는 공정 후 관측으로 별도 검증해야 한다. R10은 공통 엔진의 산업 간 어댑터 재사용에 한해서 가치가 있다. 공개 권취 제어 경쟁 대회, 공식 학습/검증/시험 split 및 leaderboard, 실제 전극 권취의 공통 benchmark instance 규격: not found. 일반 전지 충방전 데이터의 전압·전류·용량 이력을 권취 공정 자료로 대체하지 않는다.

## 2. (a) 입력·출력 경계와 데이터 계약

### 2.1 경계

본 조사에서 채택한 가정은 건식 원통형 전극 권취, 공급 롤에서 권취 맨드릴까지의 한 장 또는 여러 장 웹의 운동, 권취 종료 후 젤리롤 형상까지다. 재료별 스팬을 별도로 두고 롤/접촉 및 제품 경계에서 연결한다. 건식 전극을 기준으로 하므로 PET의 계수 및 필라멘트 각도 제어를 동일 자재의 물리적 상수로 취급하지 않는다. 기준 일반 보고서와 R1의 권취기/웹 경계 구현: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M105/webgpt.md ; https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/README.md

권장 구현의 신호 정의는 아래와 같다. 수식은 차원과 기하에서 유도한 본 보고서의 계약이며, 특정 센서의 실제 성능 수치를 주장하는 것이 아니다.

| 신호 | 정의와 단위 | 독립 측정·구분 | 확인할 공개 사례 |
|---|---|---|---|
| v_i, v_o | 실제 웹 입/출구 속도 m/s; v = Δs/Δt | 엔코더를 별도 길이계/비접촉 속도와 비교. 속도 명령과 롤 표면속도를 분리 | R2 https://doi.org/10.1007/s10845-024-02488-y ; Kim et al. (2022) https://doi.org/10.3390/s22082917 |
| ω | 권취축 rad/s; 2πΔn/(PΔt), P는 유효 pulses/rev | 축 엔코더와 기어비/부호 확인 | https://doi.org/10.3390/s22082917 |
| R | 실제 권취체 반경 m, D/2 | 초음파/레이저/실측 직경. R=v/ω는 무슬립 상태 추정이며 독립 정답으로 금지 | R2 https://doi.org/10.1007/s10845-024-02488-y |
| τ | 실제 축 토크 N·m | 축 토크 센서 또는 교정된 전류→토크 맵. 클러치 전압이나 모터 명령과 동일하지 않음 | Koç et al. (2002), IEEE TCST 10(2), 197–208, https://doi.org/10.1109/87.987065 ; R2 논문 |
| T | 웹 한 장 전체의 종방향 장력 N | 장력 롤 로드셀, 영점/각도/하중/대역폭 교정. OS/DS 지지점 힘과 상류/하류 장력 분리 | R3 https://doi.org/10.3390/polym17212907 ; R2 논문 |
| x^-, x^+, w | 좌우 edge 좌표 m, w=x^+−x^- | 양쪽을 같은 좌표로 교정한 카메라/edge 센서. 코팅과 박 경계 구분 | R3 https://pmc.ncbi.nlm.nih.gov/articles/PMC12610732/ ; R6 https://r2r.tech/documentation/white-papers/contrast-guiding-performance-web-guides |
| h, K_A | 실효 두께 m, 인장 강성 dT/dε [N] | 재료별 폭/두께, 인장 하중–변형률 독립 시험 | R3 https://doi.org/10.3390/polym17212907 ; ASTM E345 https://store.astm.org/e0345-24a.html |
| θ, z, L, β | yaw rad, 가이드 실제 변위 m, 스팬 길이 m, 감김각 rad | CAD 기하/실제 위치 및 각도. guide command와 actual을 구별 | R1 https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Examples/SheltonSteering.mo ; R3 논문 |
| t, s, φ | 단조 시간 s, 누적 이송 길이 m, 축 회전각 rad | 공통 시계, 위상 및 이송 지연. 파일별 원 시간축 보존 | R2/R3 실험 측정 설명(위 논문) |
| o_L,o_R | 제품 단면의 좌우 음극 overhang mm | 광학 또는 XCT의 해석 좌표/층 번호/절단면, 측정 정답은 별도 | R7 https://doi.org/10.1016/j.mex.2026.103856 |

전체 폭 정규화 장력 q=T/w [N/m], 전체 웹 평균 MD 응력 σ=T/(wh) [Pa], 변형률 ε=Δl/l_0 [무차원]를 구분한다. 코팅/집전체의 개별 응력을 σ로 대신하지 않는다. 지지점 힘을 실제 장력으로 바꾸는 경우, 대칭이고 입출구 장력이 동일하며 자중 제거 후 힘 벡터 합의 방향으로 계측했다면 F=2T sin(β/2) [N]. 다른 배치에서는 벡터 투영·하중 분배·자중을 적용한다. R3의 양쪽 지지점 신호는 폭 방향 차이를 추정하는 데 쓰이며 스팬 입출구의 T 차이를 나타내는 것이 아니다. 근거: R3 https://doi.org/10.3390/polym17212907 ; ASTM 힘 계측 범위 https://store.astm.org/standards/e4 .

제품 형상 계약(제안):

$$x_c=(x^++x^-)/2,\quad o_L=x_C^- -x_A^-,\quad o_R=x_A^+-x_C^+.$$

A=음극, C=양극. 양수 overhang은 이 부호 규칙에서 음극이 양극보다 바깥임을 뜻한다. 실제 물리 edge 좌표는 길이/각도별로 저장하고 층이 쌓인 이후 좌표가 변할 가능성을 별도 표시한다. R7의 영상 워크플로가 계산하는 electrode vertical extent와 이 제품별 signed overhang 정의가 같은지 코드/정답 측정으로 확인한다. https://github.com/MPJ-Imaging/battery_xct_workflows ; https://doi.org/10.1016/j.mex.2026.103856 .

축 기계에너지 $$E_{\rm shaft}=\int \tau(t)\omega(t)dt$$ [J], 설비 전기 사용량은 전력계 적분 $$E_{\rm elec}=\int P_{\rm elec}(t)dt$$ [J]로 별도 기록한다. R2의 클러치/구동계 제어를 참고하되 해당 축 토크 및 전력 동시 실측, 효율 맵 not found. 명령 전압으로 에너지 정답을 구성하지 않는다. https://doi.org/10.1007/s10845-024-02488-y ; https://doi.org/10.1109/87.987065 .

## 3. (b) 재사용 가능한 방정식과 기준 모델

### 3.1 최소 보존 모델 및 실행 참조

기존 조사식의 핵심만 적는다. 단일 균일 웹, 원형 코어, 일정 폭·실효 두께 h_eff, 실제 laydown 속도 v_lay, 반경 R [m]:

$$R_{k+1}^2=R_k^2+\frac{h_{\rm eff}}{\pi}v_{{\rm lay},k}\Delta t.$$

여러 재료면 유효 권취 폭 B에 대해 증가량을 Σ(w_j h_j Δs_j)/(π B)로 일반화한다(보존에 의한 제안). θ와 φ는 별도(가이드 yaw와 권취 회전각). 원형 링 밀도 ρ [kg/m³] 및 관성 J [kg·m²]:

$$J(R)=J_c+\frac{\pi\rho B}{2}(R^4-R_c^4).$$

준정적 무슬립 단일 웹에서 $$T=(\tau_{\rm shaft}-\tau_f)/R$$ [N]. 가속 중에는 토크와 각운동량 유출입의 보존식으로 전환한다. 무슬립 접선 유입의 경우 유입 각운동량과 감김에 따른 J 증가를 함께 고려해야 하며, 이를 생략/중복하는 식과 직접 비교하면 안 된다. 고정 토크와 고정 각속도 입력은 서로 다른 시험이다. 전자는 반경 증가시 준정적 장력 감소, 후자는 실제 공급 속도가 일정할 때 표면 속도 증가에 따른 장력 상승 후보가 된다. 출처: Kim et al. (2022), Sensors 22(8), 2917, §3, https://doi.org/10.3390/s22082917 ; Koç et al. (2002), https://doi.org/10.1109/87.987065 ; R1 https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/README.md .

고정 스팬의 소변형 탄성 장력 모델(한 장의 웹):

$$L\dot T=K_A(v_o-v_i)+v_iT_i-v_oT,\qquad K_A=EA.$$

L [m], K_A [N], E [Pa], A=wh [m²], v_i,v_o [m/s], T_i,T [N]. 고정 입력이면 a=v_o/L [s^-1], b=(K_A(v_o−v_i)+v_iT_i)/L [N/s],

$$T_{k+1}=\begin{cases}e^{-a\Delta t}T_k+\frac{b}{a}(1-e^{-a\Delta t}),&a\ne0\\T_k+b\Delta t,&a=0.\end{cases}$$

이는 기존 선형식의 정확한 구간 적분(유도)이며 결합된 전체 모델의 정확 적분이 아니다. 댄서의 이동으로 L이 바뀌면 이동 경계 질량보존으로 교체한다. 점탄성·슬랙·회전 접촉·길이 변화까지 갖는 R1의 소스와 비교할 때 각 모드와 초기 상태를 동일하게 설정한다. 근거: Kim §3 https://doi.org/10.3390/s22082917 ; R1 https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/README.md .

### 3.2 Slip: 공개 구현에서 확인한 물리 제약

건식 Coulomb 마찰, 원통 접촉, 양의 장력, 감김각 β [rad], 정마찰계수 μ_s [무차원]의 capstan 경계:

$$\frac{T_{\rm hi}}{T_{\rm lo}}\le \exp(\mu_s\beta),\quad T_{\rm lo}>0.$$

평균 장력 $$\bar T=(T_{\rm hi}+T_{\rm lo})/2$$ 을 사용하면 대수적으로 동등한 견인용량:

$$\Delta T_{\rm max}=2\bar T\tanh(\mu_s\beta/2).$$

R1 WebFriction.mo는 실제로 상대 속도, 평균 장력, 감김각, 원심 효과, regularized Triple-S 마찰과 닙 하중, 횡/종 마찰 성분을 취급한다. 그 중 원심 보정을 포함하는 구현의 요약:

$$u=v_{\rm web}-R\omega,\quad \lambda=\frac{2\lambda_0}{s_i+s_o},\quad T_c=\max(0,\bar T-\lambda v_{\rm web}^2),\quad F_{\rm cap}=2T_c\tanh(\mu_{\rm adhesion}\beta/2).$$

여기서 λ_0 [kg/m]는 기준 선밀도, s_i,s_o=1+ε_i,1+ε_o [무차원]는 stretch 비, T_c [N]는 접촉에 기여하는 유효 장력이다. 닙과 횡방향 마찰의 추가 처리는 실제 코드에 있다. noSlip 옵션은 속도 구속을 강제하는 모델 선택이지 실제 마찰 용량을 무한대로 만들 근거가 아니다. allowSlack의 0장력 절단도 느슨한 웹의 3D 형상을 해석한다는 뜻이 아니다. https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Utilities/Parts/WebFriction.mo ; https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Validation.mo .

공정 라이브러리에서는 capstan margin을 별도 관측량으로 제공하고 실제 상대속도와 함께 검사한다. 마찰 이용률의 제안 정의:

$$\chi=\frac{|\ln(T_o/T_i)|}{\mu_s\beta},\quad T_i,T_o>0,\quad \mu_s\beta>0.$$

χ>1이면 무슬립 가정으로 계산한 상태는 견인 한계를 넘는다. μ_s가 확인되지 않았거나 T_i=0이면 이용률 not applicable/unknown. χ 자체가 slip 속도의 크기를 주지 않는다. 정·동마찰, 속도 의존성, 공기 유입의 측정 맵이 없는 전극에는 R1의 마찰 모델 선택만 가져오고 실제 계수/임계속도를 기본값으로 확정하지 않는다. 표준 시험 범위 ASTM G143 https://store.astm.org/standards/g143 ; D1894 https://store.astm.org/standards/d1894 (평면 필름 마찰); 공기 유입 영향 Müftü & Jagodnik (2004), Journal of Tribology 126(1), 177–184, https://doi.org/10.1115/1.1631014 . 위 ASTM의 유료 전문을 읽었다고 주장하지 않는다.

### 3.3 Lateral: 합성 해석해와 외부 실험을 각각 사용

작은 고정 yaw θ [rad], v>0, 고정 스팬 L, 상류 위치 y_in, 하류 위치 y [m]의 1차 정상진입 모델(부호는 R1 기준):

$$\dot y=\frac{v}{L}(y_{\rm in}+L\theta-y),\quad \tau_y=L/v.$$

단위는 m/s, τ_y는 s. 상류가 고정되고 초기 y(0)=0, θ 일정이면

$$y(t)=L\theta\left[1-\exp\left(-\frac{1}{L}\int_0^t v(\xi)d\xi\right)\right].$$

주파수 응답의 무차원 기준(θ=0, 일정 v):

$$H(i\omega_f)=\frac{1}{1+i\omega_f\tau_y},\quad |H|=\frac{1}{\sqrt{1+(\omega_f\tau_y)^2}},\quad \angle H=-\arctan(\omega_f\tau_y).$$

ω_f [rad/s]는 외란 주파수이며 권취축 ω와 구별한다. 이론상 위상 지연은 −90°를 넘지 못한다. R5의 실험은 이 한계를 넘는 데이터가 있어 2차 모델/분포 모드가 필요한 명백한 반례다. Shelton & Reid (1971), https://doi.org/10.1115/1.3426494 ; R1 코드 https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Examples/SheltonSteering.mo ; R5 https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Resources/Data/Shelton1968-Fig4.7.4-frequency-response.csv .

고정 yaw와 실제 구동형 EPC(Edge Position Control)는 구별해야 한다. R1 README의 고정 마운트 방향 제한으로 인해 가이드 각도를 실시간 움직이는 장비의 직접 해법으로 승격할 수 없다. 움직이는 guide 입력 전달함수 및 포화·지연은 별도 측정/모델로 연결한다. https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/README.md .

## 4. (c) 계수와 운전 조건 — 측정치·시험 설정·소프트웨어 기본값의 차이

아래 수치들은 해당 실험의 조건과 국소 범위이지 전극 권취의 공통 안전 운영창이 아니다. 자료 출처마다 차원을 통일하되 원단위를 저장한다.

| 변수 | 발표값 및 조건 | 증거 분류·사용 제한 | 출처 |
|---|---|---|---|
| PET 탄성률 E | 3.19 ± 0.08 GPa; 22°C, gauge length 30 mm, CH34P PET | 측정 보고. 실제 전극·분리막 강성 아님. ±의 구체 통계 정의/불확도는 원문 시험방법 확인 | Yun et al. (2025), https://doi.org/10.3390/polym17212907 |
| PET 항복 응력, ν | 109.7 ± 5 MPa, ν=0.37 | R3 보고. 전극 항복·박리 한계로 전이 금지 | https://pmc.ncbi.nlm.nih.gov/articles/PMC12610732/ |
| R3 폭·두께 | 150 mm, 75 μm | 위 PET. K_A=Ewh≈35,887.5 N, E의 ±만 전파하면 ±900 N (계산, 치수/시험 불확도 제외) | https://doi.org/10.3390/polym17212907 |
| R3 장력·yaw·속도 | 13.2, 26.5, 36.7 N; 0.01, 0.02, 0.03°; 5 m/min | 9조건, 각 3회 반복이라고 보고. 27개 시험의 원시 기록은 not found. 5 m/min=0.08333 m/s (환산) | https://doi.org/10.3390/polym17212907 |
| R2 설비 폭·장력·속도 | 폭 50–300 mm, 장력 1–10 kgf, 최고 200 mm/s | 설비 사양(Table 1), 1–10 kgf≈9.81–98.07 N 환산. 모든 조합 실측을 의미하지 않음. Table 2 실제 조합을 받아야 함 | Gafurov et al., https://doi.org/10.1007/s10845-024-02488-y |
| R2 실제 시험 소재 | PET 폭 300 mm, 두께 100 μm | 고정 재료 조건. 실제 전극 아님. E 및 μ의 독립 원시 시험 not found | https://doi.org/10.1007/s10845-024-02488-y |
| R1 합성 Shelton 모델 | L=1 m, v=2 m/s, yaw=0.004 rad, 기동 ramp 0.2 s, T=20 N, EA=30,000 N, h=0.1 mm, w=100 mm, ρ=1,400 kg/m³ | 코드 작성자가 선택한 D급 입력. 물성 측정값 아님 | https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Examples/SheltonSteering.mo |
| R1 합성 7롤 라인 | 폭 0.6 m, 두께 125 μm, EA=270 kN, T=400 N, v=2 m/s, startup 2 s, 초기 공급/권취 반경 0.40/0.10 m, 코어 0.076 m, idler yaw 0.004 rad | 코드 작성자가 선택한 PET 라인 설정. 실측 전극과 연결하지 않음 | https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Examples/WebLines/MisalignedIdlerLine.mo |
| 실제 배터리 전극 모델의 참고점(기존 조사) | Chen (2025) 학위논문 §2.6.1 E=3.79 GPa, w=72 mm, h=0.20 mm; EA=54,576 N(유도) | 해당 장비의 보고 물성, 독립 원시 인장시험·불확도 not found; PET 데이터와 다른 재료 | https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1 (기존 보고서의 확인 내용) |
| 복합 전극/분리막의 μ_s, μ_k, 동적 마찰·공기 유입 계수 | not found | 실제 전극/롤러, 폭/온습도/감김각/속도·표면·노화별 독립 공개 원시 계수 맵이 필요 | 시험 기준 https://store.astm.org/standards/g143 ; https://doi.org/10.1115/1.1631014 |
| 축 손실·점탄성·가이드 동특성 | 실제 권취 전극의 τ_c, b, η_A, guide bandwidth/지연, 측정 분포 not found | 모델 기본값으로 물리 정확도 검증 불가 | R1 https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Validation.mo ; 기존 보고서 URL |

수치 해석상 E=3.19 GPa(PET)와 3.79 GPa(특정 전극 보고값)를 하나의 전극 E 범위로 선언하지 않는다. 재료별 로트에서 측정한 K_A, 마찰, 두께, 초기/최종 반경을 계측하는 것이 본 연구의 채택 조건이다. 실제 전극의 굽힘·박리·좌굴·공극의 임계 조건, 코팅 상태별 마찰 범위, 운전 속도/코어 반경과 결합한 공개 수치 운영창: not found.

### 4.1 실패 운영창을 실제 파일로 확인하는 방법

| 실험/자료 | 확인된 실패 또는 한계 | 구현 판정 |
|---|---|---|
| R5 Shelton 주파수 CSV | KL=2, ω_fτ_y=11.1에서 위상 −154°, KL=10, 11.4에서 −141°라는 전사값. 1차식은 −90°를 넘지 못함 | 해당 높은 정규화 주파수에서 1차 모델은 부적합. 저차 모델이 모든 guide 제어 동특성을 재현한다고 금지. 출처 https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Resources/Data/Shelton1968-Fig4.7.4-frequency-response.csv |
| R1 Validation.mo | R5 비교에서 ω_fτ_y≤0.56까지 진폭 10%, 위상 10° 이내라는 저자 평가. 그 이상 위상 한계 | 이 수치를 해당 자료 조건에서의 저자 보고로 저장. 전극의 보편 주파수 경계가 아님. https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Validation.mo |
| R4 runout spectrum | R1 저자 보고: 250 fpm 측정의 2·3차 고조파/기본파 각각 0.17, 0.21; 모델 기본파 4.20 Hz 대 측정 4.24 Hz, 모델 2차 0.003(피동)/0.0006(PI 구동) | 기본 주기 재현만 합격; 고조파 파형은 fail. 실제 편심값 not found라 절대 N 진폭은 미판정. https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Validation.mo |
| R3 hunting 비교 | 논문 Table 5의 변동 증가 사례: hunting ±2.7%→±6%, 평균 힘 차이 4.21→4.68 N, 변위 상대오차 1.8→4.6%, yaw 오차 5→8.5% | 정상 상태 계수를 고진동 구간에 그대로 적용하지 말고 별도 평가. 해당 PET 실험의 결과일 뿐. https://doi.org/10.3390/polym17212907 |
| R1 코드 구조 | 고정 마운트 방향, 직선 스팬, 굽힘·주름·좌굴·분포파 미모델링; 롤별 횡방향 1 DOF | 구동 guide의 이동, 주름, 다층 내부 정렬 이동은 범위 외/상위 모델. https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/README.md |

확립: 한정된 가정에서의 보존식/마찰 한계. 공통 실무: 장력/속도/edge 계측과 제어, 물성 측정, radius 보상. 미확립 또는 설비 의존: Triple-S의 실제 전극용 매개변수, 고주파 모델 정확도, 최적 테이퍼/guide 제어, 내부 층간 슬립 예측. 저차 모델이 실제 제품 손상과 전기적 불량을 정량 보증한다는 자료 not found.

## 5. (d) 공개 시계열과 파일 실사

### 5.1 R2 — Gafurov et al. 공개 원시 센서 데이터

저자: Gafurov, Kim, Kim, Lee, 데이터 V2 2024-03-25, 대응 논문 온라인 2024-09-19, Journal of Intelligent Manufacturing 36 (2025), 4977–4995. 논문 DOI https://doi.org/10.1007/s10845-024-02488-y , 본문 https://link.springer.com/article/10.1007/s10845-024-02488-y , 데이터 DOI https://doi.org/10.17632/gz3rzw6xgf.2 , 직접 저장소 https://data.mendeley.com/datasets/gz3rzw6xgf/2 .

취득: 저장소의 Download All에서 V2를 선택하고 라이선스 CC BY 4.0을 보존한다. V1을 독립 테스트로 간주하지 않는다. 공개 페이지가 원시 센서 데이터와 특성 데이터를 설명하지만 이번 접근에서 파일 목록 렌더링/공개 파일 API 확인이 되지 않았다. 압축 해제, 체크섬, 실제 파일 형식 및 행수 확인: not found. 따라서 파일을 다운로드했다는 주장을 하지 않는다.

| 논문 위치 | 신호/입력·관측 | 재사용 범위 |
|---|---|---|
| Fig. 2 | 언와인더 클러치 토크/장력 제어, 주 구동, rewind 제어, T1/T2/T3 측정, 속도 엔코더의 설비 경계 | 스팬/제어기 토폴로지 |
| Tables 1–2 | 설비 범위와 실제 선택한 장력/속도 조건 | 실험 조건별 split, 단 Table 1을 실제 전 조합으로 오인 금지. Table 2 정확한 행값은 이번 확인에서 not found |
| Fig. 5(a,b) | 원래 장력 신호 및 주파수 변환 | 원시 기록과 비교 가능한 시간/주파수 예 |
| Fig. 5(c–f), Supplement S1–S60 | 재구성/합성 신호의 예 | 원시 측정 정답이 아님; 60회 독립 시험 수를 이 번호로 추정 금지 |
| Supplement S61 등 | 필터 설계/보조 자료 | 전처리 재현용, 미가공 신호 보존 |

모든 위치 출처 https://link.springer.com/article/10.1007/s10845-024-02488-y .

논문 설명상 개별 시험 140 s 중 처음 20 s는 안정화, 이후 120 s를 0.1 s 간격으로 기록한다. 등간격이면 채널당 약 1,200샘플(끝점 포함 규칙 미확인) 및 f_s=10 Hz, Nyquist 5 Hz라는 계산이 가능하다. 이것은 기동·정지나 5 Hz 초과 장력 동특성 검증의 자료가 아니다. 실험에는 되감기 직경 추정에 쓰이는 초음파 센서 및 시간 등의 정보가 포함되지만 실제 직경/토크 로그의 매 시각 값과 파일 컬럼 매핑은 not found. 정확한 센서 교정, 동기화 오차, 힘 표준불확도, 속도와 직경의 교정 이력 not found. https://doi.org/10.1007/s10845-024-02488-y .

알려진/발견된 주의점:
- 논문의 예측 목적은 센서 특성 기반 모델링·재구성이다. 평균, 진폭, 스펙트럼이 맞아도 실제 시간의 phase-aligned T(t)를 예측했다는 의미가 아니다.
- 논문 Eq. (6)의 표시에서 RMSE의 제곱항이 빠진 형태가 보인다. Eq. (7)의 R² 정의도 일반적인 1−SSE/SST와 동일하다고 가정하지 않는다. 표기 오류인지 실제 코드 구현인지 이번 조사에서 not found. 논문 숫자를 직접 가져오기 전에 재산출한다.
- Butterworth 필터 관련 본문의 1.250 Hz와 Fig. 7 설명의 0.833 Hz는 다른 조건/선택의 가능성이 있으므로 동일 필터 설정으로 단정하지 않는다. 실행 전 실제 코드와 조건표를 확인해야 한다.
- 80:20 분할 및 5-fold 교차 검증은 동일 장비 데이터의 평가이며 서로 다른 전극/장비에 일반화됨을 보증하지 않는다. GUI 시연은 소스 코드/학습 가중치 공개와 동일하지 않다. 독립 검증 대상의 전체 파일과 학습/평가 분리 구현 not found.

위 주의점 출처는 논문 본문·식·그림 https://link.springer.com/article/10.1007/s10845-024-02488-y . 수식 오류를 재현 코드의 오류라고 확정하지 않았다.

### 5.2 R3 — 공개된 장력/edge 쌍: 실측 표와 그림

Yun et al. (2025), Polymers 17(21), 2907. https://doi.org/10.3390/polym17212907 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12610732/ .

Fig. 4의 실험 설정은 PET 이송에서 길이 약 1.5 m 구간, DACELL RTB15 계열 로드셀, NI9239 DAQ, 2,000 Hz 취득, 하류 초음파 위치 센서 및 EPC의 알려진 angle 입력을 설명한다. Fig. 5(b)는 양측 로드셀 신호, Fig. 5(c)는 edge 측정과 계산을 비교하는 그림이다. Fig. 7은 hunting 사례이다. 이들 그림은 권취기 전체 반경 변화 사이클이 아니라 해당 PET 횡변위 실험이다. 데이터 이용 가능한 원시 배열 또는 전체 동기화 CSV, 하류 초음파 센서 교정성적 및 실제 동적 mm 불확도: not found. 2,000 Hz는 샘플링 주파수이지 대역폭·절대 정확도가 아니다. 출처 https://pmc.ncbi.nlm.nih.gov/articles/PMC12610732/ .

R1의 698-byte CSV는 Table 4를 전사한 것으로, 이번 조사에서 내용을 직접 읽었다. 컬럼: case, tension_N, yaw_deg, delta_tension_N, delta_tension_sd_N, estimated_yL_mm, estimated_yL_sd_mm, measured_yL_mm, measured_yL_sd_mm, predicted_yaw_deg, predicted_yaw_sd_deg. 다음은 재현용으로 필요한 축소 표(원본과 전사본의 라이선스·표기 확인 후 사용). 숫자는 모두 같은 CSV와 원 논문 Table 4 출처: https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Resources/Data/Polymers2025-Table4-yaw-cases.csv ; https://doi.org/10.3390/polym17212907 .

| case | T [N] | yaw [°] | ΔT [N] | 예측 edge 이동 [mm] | 실측 이동 [mm] | 실측 이동 SD [mm] |
|---:|---:|---:|---:|---:|---:|---:|
|1|13.2|0.01|2.06|0.047|0.046|0.002|
|2|13.2|0.02|4.14|0.105|0.102|0.003|
|3|13.2|0.03|6.22|0.154|0.165|0.006|
|4|26.5|0.01|2.19|0.055|0.054|0.002|
|5|26.5|0.02|4.21|0.111|0.109|0.003|
|6|26.5|0.03|6.32|0.164|0.172|0.006|
|7|36.7|0.01|2.16|0.049|0.050|0.002|
|8|36.7|0.02|4.35|0.121|0.118|0.004|
|9|36.7|0.03|6.52|0.176|0.185|0.007|

주의: 이 표의 예측 열은 논문의 방법이 출력한 수치이지 TAKT의 계산 결과가 아니다. SD는 반복 분산을 기술하는 양이며 센서 calibration uncertainty가 아니다. 전사 CSV의 case 2 delta_tension_sd_N=0.6은 이웃 조건 0.04, 0.09 등과 차이가 크므로 원문과 확인해야 한다. 현재 파일 값을 임의로 0.06으로 수정하지 않는다. 논문 식의 |T_OS−T_DS|는 방향을 잃으므로 양측 edge 방향을 예측할 때 signed difference를 기록한다. OS/DS는 roller 양쪽 지지점의 하중 관련 값이며 동일 웹의 입/출구 두 장력을 뜻하지 않는다. 출처 위 CSV 및 https://doi.org/10.3390/polym17212907 .

보고 수치로부터 계산 예: case 5의 두 위치 차이는 +0.002 mm(2 μm), 실측값을 분모로 한 절대 상대 차이는 0.002/0.109≈1.83%이다. 이것은 해당 사례의 논문 방법에 대한 계산이며 센서 분해능/정확도 또는 TAKT 전체 수용오차가 아니다.

### 5.3 R4/R5 — 공개 기계 판독 벤치마크에서 시간파형을 잘못 만들지 않기

다음 파일들은 R1 v1.1.0 디렉터리에서 GitHub contents 메타데이터를 확인한 결과이다. 원 논문 그래프를 전사한 CSV이며 저자 제공 원시 DAQ 파일이 아니다. 전체 링크: https://github.com/nouseng/Roll2RollDynamics/tree/v1.1.0/Roll2RollDynamics/Resources/Data .

| 파일 | 크기(bytes) | 관측량·위치 |
|---|---:|---|
| Branca2011-Fig8a-200fpm-measured.csv | 5,650 | Fig.8a 실측 스펙트럼 |
| Branca2011-Fig8b-200fpm-simulated.csv | 2,529 | Fig.8b 논문 계산 스펙트럼 |
| Branca2011-Fig9a-250fpm-measured.csv | 5,552 | Fig.9a 실측 스펙트럼 |
| Branca2011-Fig9b-250fpm-simulated.csv | 2,724 | Fig.9b 논문 계산 |
| Branca2011-Fig10a-300fpm-measured.csv | 5,552 | Fig.10a 실측 스펙트럼 |
| Branca2011-Fig10b-300fpm-simulated.csv | 2,738 | Fig.10b 논문 계산 |
| Polymers2025-Table4-yaw-cases.csv | 698 | R3 Table 4 |
| Shelton1968-Fig4.7.4-frequency-response.csv | 712 | Shelton Fig.4.7.4 진폭·위상 |

예: Fig.9a CSV는 frequency_Hz,tension_variation_lbf이며 주파수 f [Hz], 장력 변동 진폭 [lbf]이다. SI 변환시 1 lbf≈4.44822 N. 스펙트럼은 위상과 원 시간 배열이 없다. 역 FFT로 임의 위상을 넣어 실제 시간파형을 얻었다고 주장하지 않는다. FFT 정규화, 창함수, 샘플 길이, 실제 편심, 교정값은 원 실험을 확인해야 하며 이번 조사에서 필요한 전체 원시 메타데이터 not found. 출처 https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Resources/Data/Branca2011-Fig9a-250fpm-measured.csv ; 관련 저널 https://doi.org/10.1115/1.4007974 . 라이브러리가 인용하는 2011판과 2013 저널판의 그림번호가 동일한지 독립적으로 확인하지 못했다.

주파수 테스트 정의(본 보고서 제안): 센서 단위와 스펙트럼 정규화가 동일할 때 기본파 f_1과 n차 고조파의 진폭 A_n을 기록하고 r_n=A_n/A_1 [무차원], A_1>0. R1 저자 검증표의 불일치는 §4.1 참조. 우선 f_1 오차 [Hz], r_n 오차 [무차원]를 비교한다. 원시 편심·로드셀 교정이 없으면 절대 진폭 오차 [N]를 검증 완료로 올리지 않는다.

R5 전사본에는 quantity, case_KL, omega_T1, value, marker 열이 있으며 진폭 13점과 위상 9점이다. KL의 두 조건 2·10은 원 Shelton 모델의 무차원 조건 표기이며 이를 현재 전극 재료값으로 바꾸려면 원 논문 정의를 확인해야 한다. 원문 표기·전사값의 한계로 KL을 임의로 강성 계수라고 정의하지 않는다. ω_T1은 주파수 정규화 좌표, 진폭비는 무차원, 위상은 도(°). 특정 원시 시험의 개별 시간 신호 not found. 출처 https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Resources/Data/Shelton1968-Fig4.7.4-frequency-response.csv ; https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Validation.mo .

주의: R1 코드의 BSD-3-Clause 라이선스와 제3자 그림을 전사한 자료의 원저작권은 별개다. 특히 Branca/Shelton의 CSV를 프로젝트에 재배포할 권리는 not found. 당분간 원 링크와 필요한 파생 평가값·자체 생성 해석해만 저장하고, 원출처 이용조건 확인 후 데이터를 저장한다.

### 5.4 R6 및 기존 보고서와의 교차검사

R6 기술백서에는 Fig. 3–5의 upstream/downstream contrast 위치 기록, 50 Hz 샘플링, 가이드의 두 구간 합계 1,200 mm, 외란 크기 8 mm, 0.25/0.5/1 Hz 등 비교, Fig. 6의 FFT, Fig. 7의 속도 변경이 공개되어 있다. 8 mm가 peak인지 peak-to-peak인지 확정하지 않는다. 또한 페이지의 속도 표현 1.94 m/s와 350 fpm, 0.97 m/s와 175 fpm은 직접 환산하면 후자 각각 약 1.778, 0.889 m/s이므로 일치하지 않는다. 실험 회차의 실제 속도 로그를 확인하기 전에는 계수 식별에 사용하지 않는다. 센서 측정창 16 mm는 절대 정밀도와 다르다. 원시 데이터, 공개 재사용 라이선스, 교정 불확도 not found. 공급업체의 시연이며 독립 학술실험이 아니다. https://r2r.tech/documentation/white-papers/contrast-guiding-performance-web-guides .

기존 M105에 있던 Kim et al. (2022) 실험은 R1의 검증표에서도 사용한다. 중요한 교차검사: 라이브러리 설명은 0.1–0.3 m/s에서 되감기 오차를 ±0.3 N로 요약하지만 원 논문의 38 N 기준 0.2 및 0.3 m/s 추종 오차 ±1.32%, ±1.58%는 각각 약 ±0.50, ±0.60 N이다. 서로 다른 결과 채널·시간구간인지 확인해야 하며 같은 주장으로 합치지 않는다. 최종 반경과 추종 오차도 구별한다. 출처 https://pmc.ncbi.nlm.nih.gov/articles/PMC9032348/ (Table 1, §6) ; https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Validation.mo . 이는 기존 조사와 새 코드의 단위·분모 교차감사이지 추가적인 독립 실험의 발견은 아니다.

### 5.5 장력·edge 데이터에 대한 정확한 충족 상태

| 요구 신호 | 재사용 가능한 자료 | 현재 충족 여부 |
|---|---|---|
| 시간 장력 T(t), 속도 일부 | R2 A*, 원문 Fig.5 및 Mendeley V2 | 공개 원시 데이터 설명 확인, 실제 파일 스키마/바이트 및 교정은 not found |
| 시간 장력+edge 쌍 | R3 Figs.5,7 | PET 특정 시험의 그림; full raw not found |
| 전극의 실제 장력 시간 이력 | 기존 D1 Chen thesis의 그림 https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1 | 기존 조사에서 그림 근거, 이번 조사에서 새로운 원시 파일 not found |
| 전체 실제 전극 권취 사이클의 모든 입력·출력 | not found | 독립 실험 필요 |
| 절대 교정 불확도·공통 시계 불확도 | not found | 제품 사양·교정 시험 필요 |
| 완성 셀의 edge/층 위치 | R7–R9 | 영상 정적 관측; 공정 시간 이력과 짝지어지지 않음 |

## 6. 오픈소스 소프트웨어의 취득·재현·검증 상태

### 6.1 R1 Roll2RollDynamics — 1차 도입 후보

Vedat Senol (2026), 소프트웨어 v1.1.0. 릴리스 2026-11-25. https://github.com/nouseng/Roll2RollDynamics/releases/tag/v1.1.0 . ZIP 직접 주소 https://github.com/nouseng/Roll2RollDynamics/releases/download/v1.1.0/Roll2RollDynamics-1.1.0.zip ; 릴리스 메타데이터의 SHA256 e86c905a1109f282756bcc0ee3f51278991eb4411c0d912a57c374f4b683429c, 크기 10,047,388 bytes. 이는 서버 메타데이터이지 이번 조사에서 다운로드 후 직접 계산한 hash가 아니다. 라이선스 BSD-3-Clause https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/LICENSE .

README 요구 환경: OpenModelica 1.27.0, Modelica Standard Library 4.1.0. Windows에서 저자가 리뷰했고 Linux/macOS 검증은 not found라고 명시한다. 코드에서 free span, wound roll, roller, nip, web boundary, material conservation, damping, longitudinal inertia, traction/noSlip, slack 옵션, geometry와 yaw/tram을 확인했다. 주요 문서 https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/README.md ; https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Validation.mo .

재현 절차(제안, 실제 미실행):

    git clone --branch v1.1.0 https://github.com/nouseng/Roll2RollDynamics.git
    cd Roll2RollDynamics
    omc Roll2RollDynamicsTest/Resources/Scripts/CheckLibrary.mos

OMEdit에서 Roll2RollDynamics/package.mo, Roll2RollDynamicsTest/package.mo 로드. 명령 사용법과 아래 시험명·개수는 README 출처 https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamicsTest/README.md .

| 시험 | 알려진 기대 동작/범위 | 공통 엔진에서의 이용 |
|---|---|---|
| CheckLibrary.mos | 구조 검사 24개 기대; executable을 빌드/검증하지 않음 | 인터페이스 컴파일 게이트 |
| TestShelton.ps1 | positive yaw, negative yaw, half-speed; 해석해 비교 | 독립 해석식 회귀 검증 |
| TestLateralSteering.ps1 | steering/reversal | sign, 이송 방향, 상태 전이 검증 |
| TestMassConservation.ps1 | 16 simulation, 지연 권취 기동 및 정지/역전 포함 | R², 길이/질량 잔차, 시작과 정지 |
| TestTripleS.ps1 | 마찰 구성식 | 접촉 속도/force 및 마찰 한계 |
| TestRunout.ps1 | 11 simulation, 편심 및 스펙트럼 | 기본파와 고조파 분리, 반례 저장 |
| TestDetachment.ps1 | 7 scenario, 6 성공과 의도된 NipConflict 실패 | 정상 오류와 실제 회귀 오류 구분 |
| TestSimulation.ps1 / TestInterfaces.ps1 | 라이브러리 저자가 일부 PowerShell wrapper 통과를 보고 | 실행 조건, 버전, assert 및 result 파일 검사 |

주의: 라이브러리 문서는 일부 wrapper 통과를 명시할 뿐 모든 suite가 실제 환경에서 통과했다고 주장하지 않는다. 특히 detachment 이벤트의 transient assertion와 실패 fixture가 있어서 omc 종료 코드만으로 합격 처리하면 잘못된다. 테스트별 expected failure와 로그를 확인해야 한다. https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamicsTest/README.md .

R1의 직접 사용 후보는 컴포넌트 단위 외부 solver로 감싸는 방식, 독립 축약식의 결과를 R1과 비교하는 방식 두 가지다. 공통 엔진은 FMI를 사용하므로 FMU export/load 경로를 별도 확인한다. 이 버전에서 필요한 FMI 버전/상태 복원 옵션으로 모든 모델의 export 성공을 이번 조사에서 확인하지 못했다. FMI 검증 자료 https://fmi-standard.org/validation/ . 따라서 먼저 비교 참조 솔버로 사용하고 실제 FMU 연동을 테스트한 뒤 채택한다.

### 6.2 R7–R9 — 최종 제품 측정을 오픈소스로 만들기

Jones et al. (2026), MethodsX 16, 103856, 원문 https://pmc.ncbi.nlm.nih.gov/articles/PMC12996669/ ; https://doi.org/10.1016/j.mex.2026.103856 . 저장소 https://github.com/MPJ-Imaging/battery_xct_workflows (MIT). 논문이 연결한 Zenodo 버전 https://doi.org/10.5281/zenodo.17625584 . 이전 공개 판 https://zenodo.org/records/17280536 (v1.0.2 ZIP 25.2 MB로 표시되며 최신 인용 판과 동일 크기로 간주 금지). 원 논문 공개 접근 및 코드는 확인했으나 Zenodo 바이너리의 전체 내용 검증 not found.

재사용 절차 제안: 저장소/Zenodo 버전과 hash 고정 → README 환경 구성(Python ≥3.9로 명시, 의존성 파일에 맞춤) → 공개 예제 영상으로 코드 회귀 확인 → 별도 수동 주석 셀로 계측 검증 → 공정 실험에서 생성한 실제 셀 XCT/절단면에 적용. 주요 노트북 위치:

- https://github.com/MPJ-Imaging/battery_xct_workflows/blob/main/notebooks/01_cylindrical_cell_overhangs.ipynb
- https://github.com/MPJ-Imaging/battery_xct_workflows/blob/main/notebooks/03_cylindrical_cell_electrode_winding.ipynb
- https://github.com/MPJ-Imaging/battery_xct_workflows/blob/main/notebooks/04_cylindrical_cell_segmentation.ipynb

위 위치는 저장소의 구성 참조이며 각 노트북을 실행하거나 전체 셀의 정답을 검증하지 않았다. 실제 논문에서는 18650/21700 계열 영상 품질과 공간 분해능, 기울기, 분할 등의 제약을 논의한다. 예로 약 30 μm voxel과 약 1° 미만의 tilt 가이드는 해당 분석을 위한 실무 지침이며 절대 위치 정확도 또는 교정 불확도가 아니다. beam hardening·streak·cone-beam 등 영상 아티팩트와 셀 기울기가 오차 원인이 될 수 있다. https://doi.org/10.1016/j.mex.2026.103856 . overhang의 vertical extent 정의, 음극/양극의 각 층 구분, 각도별 층 대응을 검증한다. radial spiral residual이 실제 층간 횡슬립을 입증하지는 않는다.

R8 모델: https://zenodo.org/records/17624606 (Jones, 2025, 2.0.1). 공개 메타데이터 403.7 MB; images.tif 6.8 MB, masks.tif 5.5 MB, 모델 가중치 약 391.3 MB, 학습 관련 Python. MIT 라이선스 등록. 예제 마스크가 훈련/설명용이면 그것을 독립 테스트로 사용하지 않는다. 데이터가 제한된 특정 셀 이미지에 집중되어 있으므로 실제 제조 로트/CT 설정이 다른 데이터의 성능은 not found.

정적 계측용 평가량(본 보고서 정의):

$$\mathrm{Dice}=\frac{2|P\cap G|}{|P|+|G|},\quad \mathrm{IoU}=\frac{|P\cap G|}{|P\cup G|}.$$

P는 예측 마스크, G는 독립 주석 마스크, |·|는 픽셀/복셀 수. 분모 0은 사전에 N/A 처리 규칙을 명시한다. 높은 Dice라도 경계 오차가 overhang 공차를 넘을 수 있으므로 실측 좌표와의 signed error [mm], 최댓값/최소 overhang 오차를 별도 사용한다. x = voxel index × calibrated voxel spacing의 좌표 변환과 축 기울기 보정에 대한 교정 불확도 필요. R7 측정 도구 근거 위 DOI.

R9는 Condon et al. (2024), Data in Brief 55, 110614, https://pmc.ncbi.nlm.nih.gov/articles/PMC11251086/ ; https://doi.org/10.1016/j.dib.2024.110614 ; 데이터 https://doi.org/10.25452/figshare.plus.25330501 . 1,015개 상용 원통형 셀, 7종의 큰 정적 영상 집합이다. 처리 PNG 데이터 수백 GB 규모의 공개 자료를 사용하되 실제 raw projection 데이터는 논문상 여러 십 TB에 이르러 공개 자료와 다르다. 저자의 독점적인 처리 파이프라인 및 결함 탐지 알고리즘 결과는 전체 재현 패키지로 제공된 것이 아니다. 실제 결함 정답/교정성적, 권취기 입력 이력과 짝지은 원시 데이터 not found. 셀 종류별 샘플 편중 및 취득 배치/아티팩트, 논문의 이해관계 공개도 감안한다. CC BY-NC-SA 4.0이므로 상용 TAKT 배포에 그대로 포함하는 것을 승인하지 않는다. 라이선스의 NC/SA 조건은 실제 재사용 목적에서 별도 검토한다.

### 6.3 R10/R11 — 공통 엔진과 산업 간 재사용

Ma, Rejab, Idris (2022), Data in Brief 45, 108731, https://doi.org/10.1016/j.dib.2022.108731 ; https://data.mendeley.com/datasets/zyysdssxz2/2 . CC BY 4.0 자료에는 필라멘트 권취 각도 ±30/45/60/75°의 G-code, 현미경/영상 측정 자료와 Python 각도 계산이 포함된다. 각도 목표/실측 및 선속도·회전속도의 관계를 공통 geometry/measurement 어댑터에 이용할 수 있으나, 이 공정의 tow winding angle은 배터리 전극의 CD edge 오차가 아니다. 파일별 바이트 및 동적 계측 교정 불확도 not found.

FMI: Reference-FMUs https://github.com/modelica/Reference-FMUs (BSD-2-Clause) 와 FMPy https://github.com/CATIA-Systems/FMPy (BSD-2-Clause), 관련 검증 도구 https://fmi-standard.org/validation/ . Dahlquist, BouncingBall, Feedthrough, Stair, StateSpace 같은 기준 모델을 먼저 이용하면 물리 솔버 연결과 이벤트/입출력 계약을 따로 검사할 수 있다. 다운로드는 릴리스 또는 source clone, FMPy는 README에 따른 pip 설치. 버전 및 archive 크기는 선택 후 기록, 이번에 특정 바이너리 크기 not found. 실제 FMU state get/set 및 serialization 지원 여부를 capability로 확인한다. 실패 시 재생성 가능한 상태 및 입력 log replay를 비교하고 이를 정확 상태 복원과 혼동하지 않는다. 이 도구는 전극 권취 정확도에 관한 검증 근거가 아니다.

## 7. (e) 홀드아웃 평가 — 새 자료를 사용한 실행 계획

이미 논문 수치와 공개 CSV를 본 본 조사자는 이 값에 대해 blind 상태가 아니다. 아래 H0–H3는 검증 계약의 제안이며 현재 실행 결과·합격 판정은 not found. 공개 그림을 임의 디지타이즈해서 통합 정답을 생성하지 않는다.

### 7.1 H0: 합성 해석해와 R1 비교 (코드 검증)

기준 R1의 SheltonSteering (https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Examples/SheltonSteering.mo): L=1 m, v(t)=0에서 0.2 s에 2 m/s까지 ramp 이후 2 m/s, y_in=0, y(0)=0, θ=0.004 rad. 이 조건에서 해석식의 정상 offset=4 mm, 정상 speed τ_y=0.5 s. R1 소스 자체의 referencePosition 및 실제 계산 output을 구별한다.

새 테스트 instance(프로젝트 제안): L=1 m, θ=−0.004 rad, ramp 0.2 s 동안 v=5t m/s, 이후 v=1 m/s. 동일 모델에서 v와 yaw 부호를 반전/축소한 경우. 0≤t≤0.2에서 s(t)=2.5t² [m], 이후 s(t)=t−0.1 [m]. 따라서 y(t)=−0.004(1−exp(−s(t)/1m)) [m]. t=2 s에 y≈−3.4017 mm(계산 예). 비교 출력은 하류 edge 이동 y [mm], 물질 잔차 [kg]. 시험용 허용값 예: 최대 위치 차이 0.01 mm 이하 및 Δt 절반으로 더 줄일 때의 수렴. 이 허용값은 해석해/구현 확인을 위한 선택이며 실제 전극 합격 공차는 아니다. 측정 입력이 없어 물리 정확도라는 등급을 부여하지 않는다.

추가 H0 세트: 동일 K_A,L,v,T_i에서 T(t)의 정확 적분 비교; 고정 토크 반경 sweep와 고정 ω 반경 sweep; slip boundary에 도달하는 분기; slack/정지/재기동; FMU 저장/복원과 event replay; 전극별 길이 및 질량 수지. 해석/코드 근거 R1 Validation.mo https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Validation.mo ; Reference-FMUs https://github.com/modelica/Reference-FMUs .

### 7.2 H1: 공개 PET 자료를 이용한 조건 단위 홀드아웃

H1a(R3): Table 4의 T=13.2와 26.5 N에 있는 6조건을 보정에 사용하고, 36.7 N의 3 yaw 조건을 전체 묶음으로 평가한다. 공개 데이터이므로 지금 작성한 split은 개발 회귀 검사용이지 이 조사자에 대한 독립 blind 시험은 아니다. 다른 사람이 같은 규칙으로 평가할 때까지 측정 열을 격리할 수 있다. 실제 입력은 w=150 mm,h=75 μm, PET E 보고값, v=5 m/min, 해당 θ 세 값, 장력 설정 및 실제 기하/초기 조건. steady measured_yL_mm의 예측 [mm]을 제출한다. 원시 입력의 시간 변화가 not found라 시간파형 RMSE로 과장하지 않는다. ΔT 열을 추가 입력으로 사용한 논문 모델을 선택한다면 ΔT를 동시에 예측했다고 주장하지 않는다. 비교는 모든 조건의 평균 절대오차와 최대오차 및 장력별 residual, 단순 y=Lθ 기준선과 한다. 원문 https://doi.org/10.3390/polym17212907 ; CSV https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Resources/Data/Polymers2025-Table4-yaw-cases.csv .

H1b(R2): V2를 실제 취득하면 최초 작업은 파일 목록·채널 사전·단위·시험 번호·시간 범위·결측률을 작성하는 것이다. 동일 실험을 겹치는 창으로 쪼개 training/test로 섞지 않는다. 예: 설비/재료 동일 범위 안에서, 서로 다른 실제 속도·장력 조건의 마지막 온전한 run을 평가 세트로 사전 지정하고, 나머지 run으로 K_A·손실/유효 모델 파라미터를 결정한다. 최고 실제 직경 조건 등 사용 목적상 위험이 큰 조건을 별도 extrapolation test로 둘 수 있다. raw input/timestamps, actual torque, true entry/exit speeds가 모두 확보되면 T(t) [N] 예측 및 검증을 시행한다. 실제 토크 등이 없다면 명령과 설비 조건 기반 평균·SD·주파수 특징 비교만 허용하고 동적 물리 모델 검증은 not found로 남긴다. 데이터 설명상 안정화 20 s 이후 120 s의 관측 구간; 전체 파일의 정확한 input history 및 채널 이름은 파일 다운로드 실패로 not found. 실제 사용 파일을 정하기 전 평가 결과를 생성하지 않는다. https://doi.org/10.17632/gz3rzw6xgf.2 ; https://doi.org/10.1007/s10845-024-02488-y .

H1c(R4/R5): 200/250 fpm 조건으로 선택한 모델에서 300 fpm 스펙트럼 기본파·고조파 비율을 별도 평가한다. R5의 무차원 주파수별 진폭/위상은 1차와 2차의 모델 선택에 쓰며 고주파 명백한 모델 부적합을 fail fixture로 유지한다. 실제 편심 입력 not found이므로 주파수의 제한된 비교이지 절대 장력 예측이 아니다. 공개 전사본이므로 blind 아님. https://github.com/nouseng/Roll2RollDynamics/tree/v1.1.0/Roll2RollDynamics/Resources/Data ; https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Validation.mo .

### 7.3 H2: 실제 전극의 신규 독립 사이클 (정식 held-out 검증)

실제 전극의 동기화된 공개 데이터가 없으므로 새 실험을 확보하는 것이 최우선이다. A=계수 측정/보정용 별도 롤, B=블라인드 평가용 별도 롤 및 제품. B 출력의 공개 전에 모델 hash, 시간축, acceptance contract와 데이터 hash를 확정한다. 다음 숫자는 본 보고서가 만든 시험용 입력 계획이며 실제 전극에 대한 문헌상 권장 레시피나 안전 한계가 아니다. 설비/재료 안전성 확인 후 운전하며 허용 범위를 벗어나면 사전 계획을 승인받아 변경하고 블라인드 해제 후에는 변경하지 않는다.

| 구간 [s] | 웹 목표 속도 [m/s] | 입력 또는 교란 | 숨길 관측량 |
|---|---|---|---|
|0–2|0→0.05 선형|각 웹별 A에서 확정한 T0,j, 실제 축 토크/속도 기록|T_j, R, 각 edge|
|2–6|0.05|정상, 별도 guide 입력이 필요하면 3–4 s의 실제 +0.05 mm 이동 후 복귀(안전 조건 내 계획)|하류 edge, guide 응답|
|6–8|0.05→0.10 선형|radius 증가·속도 변화, upstream actual 기록|T_j, R, slip marker|
|8–14|0.10|10–12 s 장력 목표 T0,j→1.05T0,j(안전 조건 내), 12–13 s의 작은 반대 방향 guide 입력 계획|동적 T_j, x_j^\pm, slip marker|
|14–16|0.10→0 선형|승인된 정지 절차|잔류 장력, edge|
|16–18|0|안전 정지, 제품 길이/반경 및 절단면|최종 R, layer edge, overhang|

목표 속도 적분은 0.05+0.20+0.15+0.60+0.10=1.10 m (계산 예)로, 실제 1제품 길이에 대응하지 않으면 감속 시점을 실제 목표 길이에 맞춰 사전 확정한다. 초기 코어 R0, 웹 두께·폭·밀도, 자재 lot, 스팬 geometry, 감김각, actual tension/torque 계측값과 독립 계수는 실제 A/B 자료에서 얻는다. T0,j 등 실제 제품별 안전 숫자와 도면 공차 not found. 위 계획을 제조 장비에 그대로 적용하라는 지시가 아니다. R1의 고정 방향 모델로 움직이는 guide 구간을 검증할 수 없으면 구동 guide 모델을 추가하거나 해당 구간을 별도 범위외로 표시한다(근거 https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/README.md).

입력/출력 파일 계약:
- input: 실제 upstream transport 속도/장력/edge, 축 토크 또는 속도 제어 방식에 맞춘 명령 및 실제 경계 상태, guide 실제 위치, dancer, 초기 R0·ω·T, 자재와 기하, 시계. 구동 제어를 모사할 때는 controller state/limits도 필요.
- output: 하류 T(t), 하류 edge(t), 독립 측정 R(t), 실제 상대속도, 종료 후 층별 o_L/o_R. 속도 구속 모드에서 실제 토크를 출력으로 평가할 수 있다. 예측하려는 같은 물리량을 동일 시각의 실제값으로 입력하지 않는다. R(t)를 외부 계측 입력으로 사용한 실험은 R(t)를 예측한 것으로 계산하지 않는다.
- A로 K_A, μ_s/μ_k(실제 roller/web contact), h_eff, 축 loss, guide bandwidth/지연, 각 센서 교정을 결정하고 B에서는 조정하지 않는다. H2는 일차적으로 승인된 무슬립 운전 창을 사용한다. slip 별도 검증은 생산품과 분리한 견인 시험에서 실제 상대속도와 개시 장력비를 계측한다. ASTM G143 https://store.astm.org/standards/g143 ; 원심/공기 유입 관련 https://doi.org/10.1115/1.1631014 .
- 완성 형상은 별도 blind 영상/절단 정답과 비교한다. XCT pipeline은 R7/R8 https://doi.org/10.1016/j.mex.2026.103856 ; https://zenodo.org/records/17624606 . 영상 처리 훈련이나 조정에 B의 정답 영상을 쓰지 않는다.
- 각 단계에서 timestamp, original unit, calibration certificate id, valid range, uncertainty, source file hash를 저장한다. 구간 중 실제 안전 중단/계측 누락은 별도 사전 규칙에 따라 처리하며 누락을 합격으로 치환하지 않는다.

### 7.4 H3: 완성품 형상 어댑터의 독립 검증

R7/R8 제공 예제는 코드 설치와 정상 작동에만 쓴다. R9에서 라이선스가 허용하는 연구 범위 내의 독립 셀 단위 그룹 또는 자체 B 셀을 평가한다. 여러 단면/패치를 동일 셀에서 추출한 후 훈련/평가로 무작위 분할하지 않는다. 원시 CT scale 교정과 층별 signed overhang의 수동 독립 주석을 확정한다. 비교량: edge error mm, min overhang error mm, 층별 각도 매칭 성공 비율(분모: 사전 정한 유효 층·각도 관측수), 결측률. 제품별 공차와 독립 정답은 not found. R7–R9가 서로 동일 셀의 데이터를 제공하는지 확인되지 않았으므로 동일 개체의 paired dataset으로 합치지 않는다. https://doi.org/10.1016/j.mex.2026.103856 ; https://doi.org/10.1016/j.dib.2024.110614 .

## 8. 오차 및 불확도 — 사전 수용 기준을 정하는 방법

본 절의 지표/판정식은 프로젝트 제안이다. 측정 불확도 전파의 일반 근거: JCGM 100:2008 (GUM), https://doi.org/10.59161/JCGM100-2008E ; 사전 사용 목적/모델 검증의 원칙 NASA-STD-7009B, https://standards.nasa.gov/node/263 . 특정 비율을 이 표준이 요구한다고 해석하지 않는다.

예측 z_hat(t_k), 관측 z_k의 차이 e_k=z_hat(t_k)−z_k. V는 사전 정의한 유효 시각 집합, 가중치 Δt_k [s]로 둔다.

$$\mathrm{RMSE}_z=\sqrt{\frac{\sum_{k\in V}\Delta t_k e_k^2}{\sum_{k\in V}\Delta t_k}},\quad \mathrm{Bias}_z=\frac{\sum_{k\in V}\Delta t_k e_k}{\sum_{k\in V}\Delta t_k},\quad \mathrm{MaxAE}_z=\max_{k\in V}|e_k|.$$

등간격이면 분모 n=|V|. 전혀 측정되지 않았으면 not applicable. R²를 별도로 계산한다면 $$R^2=1-\frac{\sum (z_k-\hat z_k)^2}{\sum (z_k-\bar z)^2}$$ 이고 상수 출력에서는 분모 0으로 N/A. 서로 다른 단위의 RMSE를 무차원 합산하지 않는다. RMSE에 숨은 기동·정지 spike를 MaxAE 및 단계별 평가로 따로 검사한다.

| 관측량 | 오차 단위 및 분모 | 합격 판정의 기준 |
|---|---|---|
| T_j(t) | N; 보조 상대오차 분모는 사전 양의 T0,j [N] | 장력 제어 허용범위, 기동 및 정지 overshoot |
| y, x^-,x^+,o_L,o_R | mm | 제품별 최소 margin 및 좌우 기준 |
| R(t), R_end | mm | 독립 반경 공차, 최종값 |
| slip u 및 사건 | m/s, s; precision TP/(TP+FP), recall TP/(TP+FN) | 독립 계측의 판정 임계 및 최소 지속시간, 사건 매칭 창 사전 확정 |
| f_1, r_n, phase | Hz, 무차원 A_n/A_1, ° | 스펙트럼 정의 일치, 주파수 구간·수용오차 고정 |
| energy | J; 전기/축 별도 | 전력계 교정 및 목표 사용 목적 |
| mass/replay residual | kg/각 원 단위 | 해석·적분·solver convergence 기준; 실제 물성 정확도와 별개 |

시간 동기화의 1차 오차 전파 u_sync,z≈|dz/dt|u_t, u_t[s], 장력 [N] 또는 edge [mm]. y가 두 위치 차이면 $$u_y^2=u_{x_1}^2+u_{x_2}^2-2\,\mathrm{cov}(x_1,x_2).$$ 일반 합성 표준 불확도는 입력 벡터 a의 공분산 Σ와 Jacobian J로 $$u_c^2=J\Sigma J^\mathsf{T}$$. 시간축과 좌표 교정, 반복, 기기 교정, drift, digitization 불확도, 모델 입력 및 수치 적분 오차를 별도 저장한다. 독립 항만 단순 제곱합한다. 그래프를 읽은 픽셀 오차만 계산하고 원 센서의 unknown을 0으로 놓지 않는다. GUM 근거 위 DOI. R3의 반복 SD와 R2의 샘플링 주파수는 이 불확도 전체가 아니다.

수용 계약을 결과 보기 전에 만드는 예(제안):
1. 사용 목적부터 고정: 제조 현장의 실제 제어·품질보증인지, TAKT의 설계 후보 비교인지. 각 출력의 허용 여유 B_z를 제품 도면/관리계획/안전 시험에서 원 단위로 얻는다. 실제 제품 B_T,B_y,B_R 수치 not found.
2. 보정에 사용하지 않은 표준·참조 측정으로 u_meas와 u_sync, 입력 민감도 및 Δt convergence를 추정. 표준불확도/확장불확도와 coverage factor 구분. 반복 횟수·통계 방식은 A에서 관측한 분산과 요구 검정력에 따라 사전 고정하고 B에 맞춰 변경하지 않는다. 실제 반복 자료 not found.
3. 예시 연구 위험 배분: δ_RMSE=B_z/3, δ_MaxAE=B_z/2, δ_Bias=B_z/5. 제안 값이지 문헌 승인 공차가 아니다. 센서/입력 불확도가 너무 크면 판정 불가를 출력한다. H0의 수치 오차 허용값과 실제 모델 물리 허용값은 별개로 관리한다.
4. 불확도를 고려한 예시 계약: M+U_M≤δ이면 pass, M−U_M>δ이면 fail, 중간은 inconclusive. M은 비음수 오차지표(예: RMSE, |Bias|), U_M은 해당 통계량의 불확도 상계. 원 센서의 확장불확도를 RMSE 불확도와 동일하게 사용하지 않는다.
5. 독립 시험의 한 사이클 전체가 평가 단위다. 시계열의 상관을 무시하고 수천 샘플을 독립 반복으로 세지 않는다. 전체 롤/제품별 반복 및 단계별 오차, 결측·범위외 비율을 별도로 보고한다. B를 보고 튜닝했다면 B는 개발 세트로 이동하고 C를 새로 봉인한다.

현재 실제 H2 전체 입력-출력 데이터, U_M, 실제 제품 허용 오차, 사전등록된 독립 결과: not found. 공개 그래프를 보고 얻은 숫자로 안전운전 기준을 승인하지 않는다.

## 9. 공통 엔진 연결 및 연구 라이브러리 등록 구조

프로젝트 설명에 있는 공통 엔진은 외부 solver 연결(FMI), 단위/좌표 관리 및 상태 저장·복원을 지향한다. 이를 근거로 다음은 본 보고서가 선택한 구현 순서이다(프로젝트 승인 전 제안).

- M105a: 단일 웹 반경·회전·장력·마찰 한계, H0 해석해와 수치/보존 시험.
- M105b: R1 참조 모델에서 일부 컴포넌트를 고정 버전으로 실행. 실제 OpenModelica/FMI 변환 및 저장/복원 검증.
- M105c: R2, R3, R4/R5의 부분 실험과 비교. 실측과 계산 곡선, 원시와 전사 자료, static과 transient를 메타데이터로 분리.
- M105d: R7/R8의 형상 측정 어댑터, 별도 셀의 overhang 계측 검증.
- M105e: 실제 전극 H2의 계수 측정 및 독립 정식 검증. 전극/분리막 각각의 레시피와 물성을 연결한 뒤 실제 운전 창을 승인.

각 자료의 manifest에는 source_url, version/date, author/year/venue, license 및 third_party_rights, archive_bytes/hash(직접 확인 여부), raw_or_transcribed_or_simulated, units, channel_role(input/output/control), material/geometry, sampling, calibration_id/uncertainty, provenance, run_id, split, transformations, known_failure, scope, allowed_use, verdict를 저장한다. unknown 값을 0이나 기본값으로 변환하지 않는다. 원문 그림을 디지타이즈할 경우 figure_number, pixel transform, trace_digitizer_version, 좌표축/단위, 읽기 오차와 원 센서 uncertainty unknown을 따로 저장한다.

권취와 상위 이산 공정 단계의 시간 단위를 분리한다. 실제 시간 간격이 긴 상위 틱을 장력 적분에 직접 사용하지 않는다. H0의 substep 수렴 및 R2/R3의 센서 샘플링·해당 물리 신호 대역폭에 따라 내부 스텝을 결정한다. 이산시간 샘플만 충분히 촘촘해도 실측 정확도가 보장되지는 않는다. R2 측정 https://doi.org/10.1007/s10845-024-02488-y ; R3 https://doi.org/10.3390/polym17212907 ; FMI https://fmi-standard.org/validation/ .

판정 표기 예: implemented, verified-analytic, cross-solver-agreement, calibrated, independently-validated, out-of-envelope, inconclusive, missing-data. 동일 방정식을 쓰는 두 솔버가 같게 계산한 것은 cross-solver-agreement이지 독립 실제 실험의 정확도 검증이 아니다. 새 라이브러리를 사용한다고 해서 프로젝트의 미검증 물성·제품 계측이 자동 해결되는 것은 아니다.

## 10. 조사 한계와 확보 우선순위

- 기존 M105 보고서의 일반 물리식과 PET/배터리 문헌을 재조사한 것이 아니라 새로운 공개 자료를 중심으로 확장했다. 핵심 식과 기존 출처 몇 개는 연결 및 교차 감사 목적으로 재사용했다.
- R2 다운로드 페이지의 라이선스·원시 데이터 제공 설명과 논문 본문을 확인했으나 동적 파일 목록/파일 API 접근에 실패했다. 실제 데이터 수, 정확한 파일 바이트, 실측 채널명과 로그 검증은 not found. 다운로드를 실행하고 성공했다고 주장하지 않는다.
- R1 GitHub의 v1.1.0 README, Validation.mo, 시험 README, 예제와 WebFriction 소스, CSV 목록과 일부 실제 CSV 본문을 확인했다. 바이너리 다운로드/직접 hash 계산 및 실제 컴파일/시험은 미실행이다. 저자 보고값과 이 조사의 검증 결과를 구분했다.
- R7–R9의 전체 이미지/가중치 다운로드·코드 실행은 미실행. 이전 Zenodo 판 용량과 논문이 인용한 판을 혼합하지 않았다. R9의 라이선스 제약을 확인했다.
- 원시 센서 교정, 전체 사이클 동기화 및 제품별 실제 허용치가 빠진 자료는 분석/회귀의 후보이며, 통합 실제 전극 정확도 인증에는 불충분하다. 공식 대회, 공통 독립 benchmark 및 전체 공개 전극 권취 입력-출력 파일 not found.
- 우선 확보할 것은 (1) R1 고정 버전 실행, (2) R2 원시 파일 취득 및 스키마 감사, (3) R3/R5 제한된 모델 검증, (4) 독립 전극 실험과 paired XCT이다. 순서 및 수용 허용비율·합성 시험 프로파일은 프로젝트 제안이며 확정된 제조 규격이 아니다.

## 11. 이 시각이 우리 공정에 바꾸는 점 → 출처 (최종 표)

| 바꿀 점 | 근거와 출처 URL |
|---|---|
| R1을 장력·권취·슬립의 코드/참조 solver 후보로 등록, BSD 라이선스·버전·실행 환경 고정 | https://github.com/nouseng/Roll2RollDynamics/releases/tag/v1.1.0 ; https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/LICENSE ; https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamicsTest/README.md |
| 실제 slip 계수 미확인 상태에서는 견인 경계만 검증하고 구속/범위외 플래그 제공 | https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Utilities/Parts/WebFriction.mo ; https://store.astm.org/standards/g143 |
| 공개 장력 센서 자료를 먼저 수집·파일 감사하고 전체 cycle 검증과 구별 | https://doi.org/10.17632/gz3rzw6xgf.2 ; https://doi.org/10.1007/s10845-024-02488-y |
| PET yaw 9조건으로 static 정렬의 제한된 회귀 시험 추가, OS/DS 차이와 MD 장력 분리 | https://doi.org/10.3390/polym17212907 ; https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Resources/Data/Polymers2025-Table4-yaw-cases.csv |
| 고주파 phase와 runout 고조파를 실패 시험으로 등록, 정확도 과장 금지 | https://github.com/nouseng/Roll2RollDynamics/blob/v1.1.0/Roll2RollDynamics/Validation.mo ; https://github.com/nouseng/Roll2RollDynamics/tree/v1.1.0/Roll2RollDynamics/Resources/Data ; https://doi.org/10.1115/1.4007974 |
| 완성품 overhang·층 geometry를 공개 XCT 코드로 별도 측정하고 실제 공정과 짝짓기 | https://doi.org/10.1016/j.mex.2026.103856 ; https://github.com/MPJ-Imaging/battery_xct_workflows ; https://zenodo.org/records/17624606 |
| 대규모 정적 XCT는 영상 강건성 연구만; NC/SA 및 데이터 편중 감사 | https://doi.org/10.1016/j.dib.2024.110614 ; https://doi.org/10.25452/figshare.plus.25330501 |
| 공통 엔진의 FMI 연결/시간/상태 복원을 물리 정확도 검증과 분리 | https://github.com/modelica/Reference-FMUs ; https://github.com/CATIA-Systems/FMPy ; https://fmi-standard.org/validation/ |
| 실제 전극 로트별 물성·센서·제품 공차와 blind 전체 사이클을 별도 확보. 허용오차·불확도 사전 고정 | https://store.astm.org/e0345-24a.html ; https://store.astm.org/standards/g143 ; https://doi.org/10.59161/JCGM100-2008E ; https://standards.nasa.gov/node/263 |
