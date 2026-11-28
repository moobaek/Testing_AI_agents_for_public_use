---
id: S112-webgpt-adjacent
question_id: S112
domain: semiconductor-processes
source: webgpt-adjacent
title: 뒷면 연삭의 두께 편차와 냉각수 부하
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_BACKGRIND 행의 공정 모델·실측 연결 한계
---
# S112 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S112 연구 보고서 — 광학 표면가공, 기계 연삭, 제어·통계 및 타 산업의 검증 방법으로 본 웨이퍼 백그라인딩 최종 두께 편차

조사일: 2026-11-29. 연구 시각: 이웃 분야 · 최근 동향(2021–2026). 대상: TAKT의 단위 공정 축약 물리 모델 및 독립 실험 검증 라이브러리.

## 0. 결론과 기존 보고서 대비 변경점

기존 일반 조사 S112를 GitHub master에서 읽었다(조회 당시 blob SHA e854710f32407a0af876a7f1fd322fbd4fe9d7a2): https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S112/webgpt.md . 이미 기하학적 포락면, 반경별 물질 보존, 힘/강성에 따른 1차 지연, 스파크아웃, 반경별 TTV, SSD, SEMI MF1530/MF533, 사전 판정 계약을 다뤘으므로 여기서는 그 내용을 재조사하지 않는다. 그 모델을 기준 M0로 놓고 다른 분야가 같은 유형의 문제를 어떻게 해결하는지와 기존 모델을 무엇으로 시험·확장해야 하는지를 조사한다.

**채택 권고: 기존 포락면+탄성 지연을 버리지 말고, 반경별 접촉 영향함수(TIF), 공통 탄성 컴플라이언스, 독립적인 휠/열 상태, 관측 연산자, 적용 범위 및 판정 계약을 붙이는 계층형 축약 모델 M1을 먼저 구현하라.** 다만 M1의 추가 계수가 식별되지 않는다면 M0보다 성능이 낫다고 승인하지 않는다. 광학 분야의 계측 기반 제거 영향함수와 제약 역문제, 2025년 웨이퍼 제조사 실험의 반경별 접촉 시간에 따른 두께 형상, 2024년 약동학 모델의 최소 충분 실험 설계가 이 선택의 핵심 근거다. https://doi.org/10.1038/s41598-020-64923-3 ; https://doi.org/10.37188/lam.2024.021 ; https://www.disco.com.sg/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf ; https://doi.org/10.1038/s41540-023-00325-1 .

| 이웃 분야 | 새로 가져올 것 | 가져오지 않을 것 |
|---|---|---|
| 광학 거울의 이온빔·정밀 연마 | 측정된 제거 영향함수, 비음수 제약, 공간 주파수/형상 관측, 계측 마스크 | 이온빔 제거율, 독립적인 위치별 dwell 자유도, nm급 합격치: https://doi.org/10.1107/S160057752201058X |
| 공작기계·기어·강재 연삭 | 힘 센서 교정과 모드별 신호, 드레싱 이후 상태, 열변형 분리 | 강재 휠 수명, 전류→힘 회귀계수, 다른 설비의 열 오차: https://doi.org/10.1007/s11740-024-01295-x ; https://doi.org/10.1016/j.ymssp.2023.110915 |
| 광학 유리·SiC 가공 | 파괴 깊이의 정의, 검출 한계, 공간적으로 불균일한 손상의 표본 설계 | 유리의 Ra→SSD 계수 및 SiC 휠 결합재 최적 탄성률: https://doi.org/10.3390/app14135379 ; https://doi.org/10.3390/ma18214890 |
| 제어·OR | 제한된 제어입력의 도달 가능한 형상, 과삭 방지, 입력 순서가 달라지는 검증 | 위치마다 자유롭게 깎거나 이미 제거한 두께를 되돌리는 가상 제어: https://doi.org/10.1364/OE.457505 ; https://doi.org/10.1016/j.precisioneng.2025.08.001 |
| 생물학·통계·ML | 식별가능성, 모델 구분 실험, 그룹 단위 검증, 적용 범위에서의 예측 불확도 | 동일 웨이퍼의 점을 독립 샘플로 간주, 회귀 성능을 물리 법칙의 정확도로 대체: https://doi.org/10.1038/s41540-023-00325-1 ; https://doi.org/10.1016/j.mbs.2026.109710 ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
| 의료기기·항공우주·적층제조 | 사용 목적별 신뢰성 근거, 블라인드 기준 데이터·답안 분리 | 타 산업의 규제 적합 인증 및 시험 수치의 직접 전용: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://standards.nasa.gov/node/263 ; https://ambench2022.nist.gov/ |

### 0.1 근거 등급, 범위 및 가정

- [확립] 수학적 정의/유도 또는 특정 조건에서 직접 관찰한 문헌 결과. 해당 조건을 넘어 보편화하지 않는다.
- [관행] 타 산업의 공개 계측·가공·검증 절차. 반도체 산업 전체의 표준 관행이라는 뜻은 아니다.
- [논쟁/제한] 설명 경쟁, 계수 전이 불가, 비식별성, 관측 차이 또는 데이터 접근 제약.
- [제안] 문헌에서 차용한 방법을 바탕으로 이 보고서가 설계한 TAKT 구현 및 시험 계약. 문헌과 동일한 완성 모델이라는 뜻이 아니다.
- not found: 조사 범위에서 해당 근거를 확보하지 못했다는 뜻이며 존재하지 않음, 영(0), 효과 없음과 다르다.

가정: 원형 단결정 Si 웨이퍼의 전면 지지체와 회전 인피드 다이아몬드 휠을 이용하는 평면 백그라인딩. 기하 경계와 재료 보존은 기존 S112의 정의를 따른다. 후속 CMP/응력 제거는 다음 단위공정. 목표는 초정밀 기계 가공과정의 전체 그릿 수준 시뮬레이션이 아니라 실제 장비의 입력 변화에 따라 최종 두께 프로파일과 TTV가 반응하는 빠른 모델이다. 테이프, 척, 공정 온도, 휠 종류와 공차가 주어지지 않았으므로 제시하는 시험 수치는 가상 설계 또는 명시된 문헌 시험 조건이며 생산 레시피가 아니다.

검색 범위: 영어 중심으로 optical figuring dwell-time/tool influence function, CNC grinding wheel monitoring, grinding cooling PIV, grinding thermal error, silicon wafer radial thickness profile, subsurface damage fused silica/sapphire/SiC, practical identifiability, model discrimination, conformal risk control, NASA/FDA/NIST validation을 검색했다. 기존 S112의 출처 목록과 대조하여 새로운 문헌을 우선했다. 일반 검색이며 Deep Research는 사용하지 않았다. 공개 HTML 전문, 출판사 색인 본문/초록, 공식 기관 자료 및 기술보고서 PDF 텍스트를 이용했다. 일부 Elsevier/MDPI 원문 직접 열람은 403/429 또는 캐시 오류로 실패했으므로 그 경우 확인 가능한 초록·색인 본문까지만 썼다. DISCO PDF의 Fig. 3 이미지 스크린샷도 요청했으나 캐시 오류가 발생했다. 수치 좌표를 픽셀 판독한 원시값으로 제시하지 않는다. 최신 연구를 포함하되 체계적 검색의 전수성과 2026년의 모든 논문을 확인했다고 주장하지 않는다.

## 1. 2021–2026년 동향 — 제거량에서 공간 형상 및 신뢰성으로

| 연도 | 분야와 대표 연구 | 논문에서 확인한 진전 및 제한 | 출처 |
|---|---|---|---|
| 2021 | Jiong Zhang, Hao Wang, International Journal of Mechanical Sciences 211, 106795 | 시간 불변 TIF를 가정할 수 없는 연마에서 시간 변화 제거 함수와 dwell 계산을 제안. 자기 구동 내부 연마와 연마 제트에 적용. Si 백그라인딩 계수는 미제공 | https://doi.org/10.1016/j.ijmecsci.2021.106795 ; https://scholars.cityu.edu.hk/en/publications/generic-model-of-time-variant-tool-influence-function-and-dwell-t/ |
| 2022 | Weihua Yao, Renke Kang, Xiaoguang Guo, Xianglong Zhu, Journal of Materials Processing Technology 299, 117390 | 웨이퍼 형상에 그릿 자국의 잔류 높이를 더하는 모델, 특히 외곽에서 기하 단독 예측 오차를 지적. 전문 접근 제한 | https://doi.org/10.1016/j.jmatprotec.2021.117390 |
| 2022 | Hyukmo Kang, Tianyi Wang, Heejoo Choi, Daewook Kim, Optics Express 30, 16442–16458 | 여러 연마 공구의 비순차 dwell 최적화(GEANS). 연구의 시뮬레이션 비교에서 계산 효율 1000배 이상 개선 보고; TAKT 런타임으로 전이 금지 | https://doi.org/10.1364/OE.457505 ; https://pubmed.ncbi.nlm.nih.gov/36221487/ |
| 2023 | Tianyi Wang 등, Journal of Synchrotron Radiation 30, 65–75 | 높이와 기울기를 각각 관리하는 혼합 형상 보정 및 Si 광학 거울 시험 | https://doi.org/10.1107/S160057752201058X ; https://journals.iucr.org/s/issues/2023/01/00/ju5048/index.html |
| 2023 | B. Espenhahn, L. Schumski, D. Meyer, D. Stöbener, A. Fischer, Flow Measurement and Instrumentation 93, 102407 | 연삭 중 투명 피가공물과 PIV로 냉각수의 접촉부 유동을 조사. 공급 유량과 유효 유입을 구분해야 함. 초록 확인 | https://doi.org/10.1016/j.flowmeasinst.2023.102407 ; https://bimadmin-www.vm.uni-bremen.de/en/research/publications/ |
| 2024 | Jana L. Gevertz, Irina Kareva, npj Systems Biology and Applications 10, 2 | 약동·약력학에서 계수 식별에 필요한 최소 측정 시점을 실험 설계로 선택 | https://doi.org/10.1038/s41540-023-00325-1 |
| 2024 | Tianyi Wang, Xiaolong Ke, Lei Huang 등, Light: Advanced Manufacturing 5, 21 | TIF 역문제의 비음수·평활성·시간·잔차 목적 및 여러 알고리즘을 통합 비교하는 리뷰 | https://doi.org/10.37188/lam.2024.021 |
| 2024 | Yaoyu Zhong, Mingjin Xu, Wenjun Kuang, Fubin Wan, Zhifan Lin, Yansong Fan, Qingqing Hu, Fufang Xu, Applied Sciences 14, 5379 | 용융 실리카의 균열층 및 추가 흡수층을 다중 센서로 구분. 동일 SSD라는 이름이 다른 물리량을 뜻할 수 있음 | https://doi.org/10.3390/app14135379 |
| 2025(온라인 2024) | B. Denkena, H. Klemme, D. Stoppel, Production Engineering 19, 65–75 | 강재 평면연삭의 CNC 내부 신호와 독립 동력계에 의한 휠 상태 추정 비교 | https://doi.org/10.1007/s11740-024-01295-x |
| 2025 | Joong-Cheul Yun, Dae-Soon Lim, Materials 18, 4890 | Si/GaP/사파이어/SiC와 휠 결합재 탄성률의 상호작용을 같은 실험 틀에서 비교; 휠별 SSD 깊이 전수 맵은 미확보 | https://doi.org/10.3390/ma18214890 |
| 2025 | Byung-Hyun Hwang, Kyoung-Su Park, Precision Engineering 96, 851–863 | 인라인 레이저 변위 계측과 α/β 각도 피드백을 결합한 웨이퍼 장비. 원시 데이터는 요청 제공 | https://doi.org/10.1016/j.precisioneng.2025.08.001 |
| 2025 | Tianyi Wang, Lei Huang, Xiaolong Ke 등, Optics Express 33, 50201–50214 | CUDO의 함수형/행렬형 dwell 문제 해석적 통합. 초록에서 계산 시간 개선 보고; 모든 실제 제약을 해석해가 해결한다는 결론 아님 | https://doi.org/10.1364/OE.577940 ; https://pubmed.ncbi.nlm.nih.gov/41414539/ |
| 2026 | Yue Liu, Philip K. Maini, Ruth E. Baker, Mathematical Biosciences 399, 109710 | profile likelihood 기반 계수 추정 실험과 경쟁 모델을 구별하는 최적 제어 실험을 구분 | https://doi.org/10.1016/j.mbs.2026.109710 ; https://ora.ox.ac.uk/objects/uuid%3A1be2267b-8857-4e2b-bf16-5305ec9737b2 |
| 2026 | Harshit Nashier, Jeong-Yeol Han, Optics Express 34, 27201–27212 | 81개 재료-공정 조건에서 반복 측정한 TIF 제거량의 ML 회귀 비교. 초록 확인. 데이터 원시 파일 및 불확도 not found | https://doi.org/10.1364/OE.604521 ; https://pubmed.ncbi.nlm.nih.gov/42596391/ |

해석: 2021–2026년의 이 자료들이 보여 주는 방향은 하나의 제거율 회귀에서 벗어나 시간 의존 제거, 공간 영향, 상태 추정, 계수 식별 및 위험에 따른 증거 요구로 확장하는 것이다. 이 방향은 자료의 질적 종합이지 분야 전체의 논문 수나 시장 동향을 정량 조사한 결과는 아니다.

## 2. (a) 공정 경계와 계측 — 타 산업에서 배운 측정 구조

### 2.1 공정과 센서의 상태 분리

[제안] 기존 S112의 공정 경계에 상태 추정 층을 추가한다. 각 웨이퍼의 실제 재료 상태 x와 센서의 기록 y, 명령 u_cmd와 실제 조작 u_act를 따로 저장한다. 휠은 제품과 함께 소비되는 상태가 아니라 장비가 다음 웨이퍼로 승계하는 상태다. 열 상태도 동일 장비에서 가공 사이에 이어진다. 힘 센서를 장착한 시험의 컴플라이언스가 생산 셋업과 다른 경우 그 차이를 계측 교란으로 기록한다.

Denkena 등의 강재 실험은 100Cr6, Al₂O₃ 세라믹 결합 휠, 절입 0.5 mm, 가공 폭 20 mm, 이송 300 mm/min, 절삭속도 20 m/s, 스핀들 3820 rpm 조건을 사용했다. §3.1, Table 1에 CNC 신호, §4.1 Fig. 3에 실제 위치 피드백과 토크 기반의 구간 분할, §5.2 Fig. 7에 동력계 설치에 의한 컴플라이언스 변화가 있다. 이 실험의 CNC 로그는 1000 Hz였다. 이러한 장비·센서·속도·재료 조건 자체는 Si 연삭 레시피가 아니다. https://doi.org/10.1007/s11740-024-01295-x ; https://link.springer.com/article/10.1007/s11740-024-01295-x .

| 입력 또는 독립 관측 | 제안 계측법·기록 단위 | 이웃 분야 근거와 전이 제한 |
|---|---|---|
| 실제 축 인피드 z, 속도 f | 위치 피드백(µm), f=(z[k+1]−z[k])/Δt (µm/s); 영점, 엔코더 분해능, 샘플 시각, 접촉/비접촉 분리. 가공 중 위치 오차와 무부하 영점은 별도 | CNC 신호 구간 분할 및 실측 비교 https://doi.org/10.1007/s11740-024-01295-x |
| 휠 n_s, 척 n_w | 각 속도 엔코더(rpm, 회전 부호), 실제 휠 접촉 지름 D_s(mm), 원주속도 v_s=π D_s n_s/(60×1000) (m/s); 척 반경별 v_w(r)=2πr n_w/(60×1000) (m/s). 반경의 서로 다른 접촉률은 별도 계산 | 접촉 가공점/그릿 자국 잔류 높이 https://doi.org/10.1016/j.jmatprotec.2021.117390 ; https://www.disco.com.sg/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf |
| 휠 상태 w_z, w_load, w_grit | 축 마모량(µm)과 적재/막힘 상태(명시된 무차원 지표), 돌출높이/입경(µm)을 분리. 동일 휠 ID의 드레싱 전후 레이저/현미경과 실제 연삭부피, 토크, 힘을 동시 기록 | 휠 광학 스캔, 힘·전류 비교 및 수명 종점의 실험적 정의 https://doi.org/10.1007/s11740-024-01295-x ; 휠 결합재와 돌출높이 https://doi.org/10.3390/ma18214890 |
| 힘 F_n, 토크 M, 순수 동력 P | N, N·m, W. 무부하 동력 기준 P_0(n,T), 동력계 힘과 전류를 동시 측정. P_g=P_s−P_0, 회전축에서 P_g≈(2πn_s/60)M_g (단위·모델 정의, 기계 손실/전기 손실 교정 필요) | 비원통형 기어 휠의 동적 힘과 동력 추정 https://doi.org/10.1016/j.ymssp.2023.110915 ; https://doi.org/10.1007/s11740-024-01295-x |
| 냉각수 공급 q_in, T_c, p_c | 노즐 직전 교정 유량계(L/min), 온도(°C), 압력(Pa), 노즐 ID와 단면(mm²). 공급수/실제 유효 접촉 유입 q_eff 및 배출수 상태 구분. 가능하면 유동 가시화/배출 열수지 시험 | PIV 접촉 전 정체영역 관찰 https://doi.org/10.1016/j.flowmeasinst.2023.102407 |
| 무부하 열변위 b_T | 워밍업·정지 조건에서 변위 기준계(µm), 스핀들/척/냉각수 온도. 실제 제거량 및 하중에 의한 변위와 별개 | Yun Zhang, Zhanguang Liu, Qingyu Liu, Dong Wang, Xuekun Li(2024), Digital Engineering 2, 100012, §4.1 Fig. 9 및 Table 1 https://doi.org/10.1016/j.dte.2024.100012 |
| 최종 형상 h(r,θ), 게이지 상태 | 초기/최종 동일 좌표의 Si 두께(µm), 척 위 하중 상태와 분리·온도 안정 후를 구별. 2축 틸트 명령·실제값, 센서 지지체 보정, 계측 마스크 기록 | 높이·기울기 교차검증 https://doi.org/10.1107/S160057752201058X ; 웨이퍼 인라인 측정 https://doi.org/10.1016/j.precisioneng.2025.08.001 |
| 독립 SSD | 파괴 단면 또는 검증된 비파괴 센서, 깊이(µm), 각도·반경, 검출한계, 관찰면적, 결함 정의별 기록 | 다중 모달 SSD 정의의 차이 https://doi.org/10.3390/app14135379 ; https://doi.org/10.3390/ma18214890 |

[제안] 고속 원신호와 시뮬레이터 공정 상태 스텝은 같을 필요가 없다. 원신호는 고유 타임스탬프와 anti-aliasing/필터 이력을 갖고, 구간별 평균·최대·RMS·분산을 상태 전이 시 요약한다. 예를 들어 등간격 표본 N개의 RMS는 sqrt(Σ x_j²/N)로 단위는 x_j와 동일하다. 샘플 수와 유효 시간 분모를 명시한다. 필요한 bandwidth는 실제 접촉 과도와 회전 주파수, 계측 잡음 실험으로 정한다. 강재 논문의 1000 Hz를 반도체의 표준값으로 삼지 않는다. CNC 신호의 저주파 제한과 고주파 힘 정보 차이는 위 논문의 §5.2 참조. https://doi.org/10.1007/s11740-024-01295-x .

### 2.2 냉각수: 공급량을 냉각 성능으로 착각하지 않기

[확립된 특정 관찰] Espenhahn 등(2023)의 PIV 연구 초록은 입구 유속을 높일 때 휠 원주속도의 약 80% 부근에서 유효 유입/냉각 능력이 제한되는 상황을 보고하고 접촉 직전 유체 정체를 관찰했다. 이 비율은 해당 연삭 구성에서 보고한 것이며 반도체 DI수 노즐·휠·척의 최적값이 아니다. 공개 원시 PIV 벡터 필드는 not found(논문 데이터는 요청 제공). https://doi.org/10.1016/j.flowmeasinst.2023.102407 .

[제안] 노즐 평균 유속 v_j= (q_in×10⁻³/60)/(A_j×10⁻⁶) [m/s], q_in [L/min], A_j [mm²]. 유효 유량 q_eff=η(q_in,v_j/v_s,geometry,w)q_in [L/min], 0≤η≤1은 접촉부 유입으로 정의한 경우의 보존 제약. η는 보편 80%가 아니며 독립적으로 식별해야 한다. 유체 열 제거율을 단순하게 계측하는 후보는

$$P_c=\rho c_p (q_{\rm eff}\,10^{-3}/60)(T_{\rm out}-T_{\rm in}) \quad[\mathrm W].$$

ρ [kg/m³], c_p [J/(kg·K)], 온도차 [K]. 제어체적 출구 온도와 실제 통과량의 열수지로만 쓰고 전체 냉각수 회로의 온도를 웨이퍼 국소온도로 대입하지 않는다. η(q)와 열전달계수의 대상 장비 독립 범위: not found. 참고: https://doi.org/10.1016/j.flowmeasinst.2023.102407 .

## 3. (b) 축약 모델의 이웃 분야적 재설계

### 3.1 광학 정밀가공의 제거 영향함수(TIF)

[확립] Wang, Huang, Kang, Choi, Kim, Tayabaly, Idir(2020), Scientific Reports 10, 8135, RIFTA의 식 (1)–(2)는 제거 프로파일을 독립 측정된 beam removal function과 dwell time의 convolution/행렬곱으로 모델링한다. 이는 새로운 연도 범위 이전의 기초 사례로만 인용한다. 2021년 Zhang과 Wang은 시간 의존 제거 문제를 연구했고, 2024년 Wang 등의 리뷰는 평활성과 비음수, 효율, 역문제의 비유일성을 함께 다룬다. https://doi.org/10.1038/s41598-020-64923-3 ; https://doi.org/10.1016/j.ijmecsci.2021.106795 ; https://doi.org/10.37188/lam.2024.021 .

이산화한 광학 제거량의 정의를 재표기하면

$$\Delta h_i=\sum_{j=1}^{m} K_{ij}t_j,\qquad K_{ij}\ge0,\quad t_j\ge0.$$

i는 관측 위치, j는 공구 위치 또는 제어 모드, K [µm/s]는 해당 위치에 단위 시간 머물 때 위치 i에서 제거되는 두께, t [s]는 dwell, Δh [µm]는 제거량. 이산 dwell 합이므로 면적을 다시 곱하지 않는다. 제거 부피는 ΔV=10⁻³Σ_i A_i Δh_i [mm³], A_i [mm²]. 이는 기존 S112의 물질 보존과 호환된다.

광학의 실제 예: Wang 등(2023), §5.1 Fig. 12의 Si 거울용 이온빔 TIF는 반경 5 mm, FWHM 4.4 mm, 피크 제거율 5.5 nm/s, 적분 제거율 98.8 nm·mm²/s였다. 거울 시험은 20×150 mm 유효 영역에서 진행했다. 이 값으로 웨이퍼의 연삭계수를 초기화하면 안 된다. 이온빔은 비접촉 제거이며 연삭의 하중, 접촉강성, 입자 파괴를 재현하지 않는다. https://doi.org/10.1107/S160057752201058X ; https://journals.iucr.org/s/issues/2023/01/00/ju5048/index.html .

[제안] 웨이퍼에서는 공간상의 각 지점 dwell을 독립적으로 조절할 수 없으므로, K를 반경별 실제 접촉을 설명하는 작은 연산자로 사용한다. 예를 들어 반경 i의 접촉 비율은 CAD 경로 또는 실제 접촉 패턴으로

$$c_i=\frac{1}{2\pi}\int_0^{2\pi} I_i(\phi;\mathrm{wheel,\ chuck,\ tilt})\,d\phi,\quad 0\le c_i\le1.$$

I_i는 회전각 φ [rad]에서 유효 접촉을 갖는 경우 1, 아니면 0인 함수(대표 반경 또는 면적 내 평균). 무차원 c_i는 절삭날이 지나가는 총 접촉 기회 비율이며 실제 절삭량 자체가 아니다. 상대속도, 입자 돌출과 하중은 별도 계수로 들어간다. 절대적인 c_i 수치 및 장비별 실측 맵: not found. 이 개념은 광학 TIF와 DISCO의 가공점 설명을 연결한 제안이다. https://doi.org/10.1038/s41598-020-64923-3 ; https://www.disco.com.sg/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf .

### 3.2 새로 제안하는 M1: 하중 공유와 접촉률을 가지는 상태 공간 모델

기존 M0는 반경별 기하 한계 g와 1차 탄성 지연을 가진다. 아래 M1은 별도의 하중-변위 시험에서 얻은 컴플라이언스를 다중 반경에 연결한다. 이 식 전체가 문헌에 동일하게 실려 있지는 않으며 S112를 확장하는 모델 제안이다. 기하 이외의 잔류 높이 필요성은 Yao 등(2022), 접촉시간 분포는 DISCO(2025), 결합재와 그릿 상태 의존은 Yun과 Lim(2025)이 각각 뒷받침한다. https://doi.org/10.1016/j.jmatprotec.2021.117390 ; https://www.disco.com.sg/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf ; https://doi.org/10.3390/ma18214890 .

상태 x_k=(h_1,…,h_N,w_z,w_load,w_grit,T_s,T_c^*,b_0)이다. h_i와 w_z, b_0는 µm, T_s,T_c^*는 °C, w_load,w_grit은 사전에 정의한 상태 변수다. 입력 u_k=(z,n_s,n_w,q_in,T_in,α,β)이며 z [µm]는 아래방향 양의 실제 인피드, n [rpm], q_in [L/min], T_in [°C], α,β [rad]. g_i는 무부하 유효 지지면과 숫돌 사이의 간격, h_i는 제거 후 무하중 상태로 정의한 Si 두께다.

$$g_{i,k}=g^{\rm geom}_{i,k}+w_{z,k}+b_{T,i,k}+b_{0,k}.$$

모든 항 µm. 휠 측정면 위치에 w_z와 b_T가 이미 포함되면 이중 적용하지 않는다. b_T는 열로 인해 무부하 간격이 늘어나는 방향을 양으로 정의한다. 각 반경 구간의 평균 접촉 정상력 F_i [N]와 공통 구조의 변위 δ_i [µm]:

$$e_i=h_i-g_i,\qquad \delta_i=\sum_{j=1}^N C_{ij} F_j,$$

$$F_i=K_{c,i}[e_i-\delta_i]_+,\qquad
v_i=a_i(c_i,v_s,v_w,w,T,q)F_i,\qquad \dot h_i=-v_i.$$

[x]_+=max(x,0); C_{ij} [µm/N]는 구조·지지계의 정적 컴플라이언스 행렬; K_{c,i} [N/µm]는 국소 유효 접촉강성; a_i [µm/(N·s)]는 해당 구간의 평균 두께 제거율/평균 힘. a_i≥0; 비접촉 구간 F_i=0. K와 a에 이미 반경 구간의 실제 접촉 기회가 반영됐으면 c_i를 한 번 더 곱하지 않는다. 힘은 각 반경 구간의 총 평균 힘이므로 전체 F_n=Σ_i F_i; 압력은 p_i=F_i/(10⁻⁶ A_i) [Pa] (A_i [mm²]). 구간을 세분할 때 K_{c,i},a_i의 면적 의존성을 일관되게 정의해야 한다. 한 가지 방식은 면적당 접촉강성을 일정하게 놓고 K_{c,i}∝A_i, 압력당 제거율이 동일하면 a_i∝1/A_i로 놓는 것이다. 실험 전의 구현 선택이며 실제 재료 법칙은 아니다.

C가 대칭 양의 준정부호이고 K_{c,i}>0인 활성 구간이라면 다음 complementarity 문제로 힘을 구할 수 있다.

$$F\ge0,\quad s=(\mathrm{diag}(1/K_c)+C)F-e\ge0,\quad F_i s_i=0.$$

이는 다음 볼록 QP와 동치다.

$$\min_{F\ge0}\tfrac12 F^\top[\mathrm{diag}(1/K_c)+C]F-e^\top F.$$

목적식 단위 N·µm, s [µm]. 가공 외 구간에는 별도로 F_i=0을 적용한다. 전체 행렬을 매 틱 FEM으로 계산하지 않고 독립적인 변위 시험 또는 오프라인 해석에서 얻은 작은 행렬이나 공통 하중 모드(예: C=c_0 11ᵀ+diag(c_i^{local}))를 저장한다. 기하상 원주가 잘 평균화되고 저주파 하중에서 정적 강성이 적절할 때만 사용한다. C의 실제 측정값 및 유효 주파수 범위: not found. 이 수학적 유도는 보고서의 제안이다. 측정 셋업의 컴플라이언스와 힘 예측 간섭은 https://doi.org/10.1007/s11740-024-01295-x 참고.

스칼라, 고정 접촉 조건에서 C=c [µm/N], K_c [N/µm], a [µm/(N·s)]라 하면

$$F=\frac{[h-g]_+}{1/K_c+c},\qquad
v=\frac{[h-g]_+}{\tau},\qquad \tau=\frac{1/K_c+c}{a}\quad[\mathrm{s}].$$

따라서 M1은 M0의 1차 지연을 포함하는 상위 모델이다. 별도 컴플라이언스/힘 관측이 없고 최종 h만으로 τ를 맞추면 c, K_c, a의 개별값은 일반적으로 분리되지 않는다. 이는 3.2 식의 대수적 귀결이며 §5에서 실험으로 해결한다.

고정 g, 접촉 유지 시의 이산 정확해:

$$h_{k+1}=g+(h_k-g)\exp(-\Delta t/\tau),\quad h_k\ge g.$$

비접촉에서는 h_{k+1}=h_k. g가 선형으로 감소하는 일정 f [µm/s] 구간에서는 e=h−g, ė=f−e/τ이므로

$$e_{k+1}=e_k e^{-\Delta t/\tau}+f\tau(1-e^{-\Delta t/\tau}).$$

실제 구조의 다중 접촉과 변수 변화에서는 내부 서브스텝으로 QP와 적분을 수행하고, 비음수 제거, 접촉 사건, 단계 전환, 재료 보존, 그리드 수렴을 확인한다. 빠른 명령 후퇴/상승은 contact-off 사건으로 분할한다. 물질 제거의 불가역성 때문에 단순 목표 두께 clamp를 적용하면 과삭을 숨기게 된다. 이를 사용하지 않는다.

### 3.3 열과 휠의 느린 상태

[제안] 공통 엔진의 열 네트워크를 재사용하되 웨이퍼의 국소 발열·분배 및 구조 열변위는 별도 교정한다. 최소 열 상태 예:

$$C_T\dot T_s=P_{\rm heat}-G_T(q_{\rm eff})(T_s-T_{\rm in}),\qquad b_{T,i}=\ell_i(T_s-T_{\rm ref}).$$

C_T [J/K], G_T [W/K], P_heat [W], ℓ_i [µm/K]. T_s는 스핀들 등 정의된 유효 열 노드 온도, T_in은 측정한 냉각 기준 온도; P_heat를 전기 동력 전체와 동일시하지 않는다. 무부하 회전/냉각 램프에서 먼저 열 모델을 맞추고 실제 가공에서는 힘과 열을 분리해 재확인한다. Yun Zhang 등(2024)의 내부 원통연삭기는 §4.1에서 0.1 µm 정확도로 명시한 레이저 변위 센서, 0.1°C 정확도로 명시한 PT100, 23500–26600 rpm의 다섯 가지 무부하 조건과 6 s 샘플링을 사용했다. 보상 후 X축 잔류 변위 최대 3.4 µm 미만 보고. 이는 제조사/논문이 명시한 센서 accuracy이지 실제 조립 상태의 확장불확도가 아니며 Si 두께 오차 허용치도 아니다. 원시 로그 요청 제공. https://doi.org/10.1016/j.dte.2024.100012 .

휠 수명 상태의 간단한 후보:

$$\Delta V_w=\Delta V_{\rm Si}/G,\qquad
w_{z,k+1}=w_{z,k}+\Delta V_w/A_{\rm eff}\times 10^3.$$

G는 제거된 Si 체적/휠 마모 체적(무차원, 둘 다 mm³), A_eff [mm²]는 축 마모로 환산되는 유효 휠 면적, w_z [µm]. 휠 재료의 축 방향 손실을 직접 잰 경우에는 이 식과 중복 누적하지 않는다. 휠 clogging과 입자 탈락/돌출은 이 식으로 표현되지 않으므로 드레싱 사건과 별개 상태로 저장한다. 독립 G의 해당 휠 수치 범위, A_eff 및 w_load 동역학: not found. 방법 참고: https://doi.org/10.1007/s11740-024-01295-x ; https://doi.org/10.3390/ma18214890 .

### 3.4 제어 및 OR: 도달할 수 있는 형상만 최적화

광학 TIF 역문제에서 가져오는 것은 제약식이지 이온빔의 위치별 dwell 자체가 아니다. [제안] 인피드 구간, 스파크아웃 시간, 사전 승인된 각도·속도·냉각수 등을 레시피 변수 u로 놓고, 현재 안전한 작동점 주변의 작은 증분 Δu에 대한 두께 응답 J=∂h_end/∂u를 유한차분/독립 시험으로 구한다. u_j마다 단위가 다르므로 J_{ij}의 단위는 µm/(u_j의 단위). 정규화한 제어변수 ξ_j=(u_j−u_{0,j})/s_j로 쓰면 J의 대응 열은 µm이다. 타 산업의 다중 도구 영향행렬 및 비음수 최적화 근거: https://doi.org/10.1364/OE.457505 ; https://doi.org/10.37188/lam.2024.021 .

$$\min_{u}\ w_\mu |\bar h_A-h^*|+w_T TTV_\Omega+w_t t_{\rm end}+w_E E_{\rm elec},$$

$$h_i\ge h_{\min},\quad TTV_\Omega\le L_T,\quad SSD_{\rm upper}\le L_D,\quad u\in{\cal U}_{\rm calibrated}.$$

평균 및 TTV, h_min과 L_T, SSD와 L_D [µm], t_end [s], E_elec=∫P_el dt [J], 가중치 w는 각각 비용/µm, 비용/s, 비용/J의 단위를 갖는 선언된 사용 목적상의 값. 비용이 아니라 무차원 점수로 환산할 경우 다른 이름과 단위를 쓴다. 가중치의 보편 수치 not found. SSD 상한을 신뢰할 수 없는 경우 최적화가 SSD 적합을 인증하지 못하도록 한다. h_i≥h_min은 이미 얇아진 곳을 복원하는 식이 아니다. 불가능하면 infeasible을 반환한다. 모델 M1의 전체 forward 실행으로 최종 후보를 다시 검증하며 선형화 J만으로 멀리 이동하지 않는다.

[관행/한정] Hwang과 Park(2025)는 8인치 웨이퍼를 위한 자체 연삭기에서 레이저 변위 센서와 회전행렬 기반 α/β 피드백으로 웨이퍼를 탈착하지 않고 보정하는 방법을 제안했다. 출판사 초록에는 TTV 개선 평균 510%, 분포 오차 74.6% 감소가 기재되어 있다. 510%의 개선률 분모/정확한 정의 및 공개 원시 수치가 확보되지 않았으므로 이 값을 통상의 감소율, 성능 목표, 우리 시뮬레이터 비교 점수로 사용하지 않는다. §2–4 전문과 그림 좌표는 접근 제한; 원자료는 저자 요청 제공. https://doi.org/10.1016/j.precisioneng.2025.08.001 ; https://www.sciencedirect.com/science/article/abs/pii/S0141635925002399 .

[제안] 모델 검증에서 두 가지 시험을 분리한다. open-loop에서는 사전에 고정한 입력 이력을 넣고 최종 독립 두께를 예측한다. closed-loop에서는 같은 초기 상태와 센서 지연·잡음·드리프트 조건에서 제어기가 입력을 생성하고, 외부 계측으로 성능을 판단한다. 실제 홀드아웃의 최종 맵을 읽어 같은 실행의 각도를 수정하면 open-loop 검증이 아니다. 위 Hwang/Park와 광학 피드백 연구의 전이 가능한 부분은 이처럼 관측과 제어의 역할을 명시하는 것이다. https://doi.org/10.1016/j.precisioneng.2025.08.001 ; https://doi.org/10.1107/S160057752201058X .

## 4. (c) 수치 근거와 전이 가능한 범위

### 4.1 독립 계측 또는 문헌 실험의 숫자 — 값의 의미를 분리

| 문헌 및 조건 | 확인된 수치 | 의미와 허용되지 않는 전용 |
|---|---|---|
| Yun·Lim(2025), Materials, §2, Table 1, Fig. 5–8; 4인치 Si/GaP/사파이어/4H-SiC, 휠 5종 | 휠 결합재 탄성률 E_b=95.24–131.38 GPa, 휠/웨이퍼 원주속도 23.5/1.6 m/s(역회전), 설정 인피드 0.5 µm/s, 제거 목표 200 µm, 중앙 입경 약 51 µm, 다이아몬드 체적분율 약 12.5% | 굵은 그릿 및 해당 결합재에 대한 조건. E_b는 재료 탄성률이지 장비의 N/µm 강성이 아님. https://doi.org/10.3390/ma18214890 |
| 동일 논문 Table 1 | Si(100)의 E=135±15 GPa, K_IC=0.63±0.024 MPa√m; 4H-SiC(0001) Si-face E=422±48 GPa, K_IC=2.64±0.019 MPa√m | 논문 표에 보고된 값. ±의 정확한 통계 정의/독립 교정 추적 정보 not found. 결정 방향 및 시험법 확인 없이 일반 재료 상수로 고정하지 않음. https://doi.org/10.3390/ma18214890 |
| 동일 논문 Fig. 7–8 | SiC BGW4 E_b=122.07 GPa에서 저자 보고 정상 가공 하중 범위 45.92–49.67 N, 제거속도 753.87–794.94 µm/h, Ra 0.627–0.638 µm | 해당 조합 결과; Si 미세 휠의 종점 제어 계수 아님. https://doi.org/10.3390/ma18214890 |
| Denkena 등(2025), §3, §5.3 | 강재 100Cr6, 고정 절삭 조건에서 휠 상태 추정 R²=0.98(내부 CNC 신호), 0.99(동력계); 동력계 선택 모델 RMSE 61.3 mm² | 특정 수명 지표의 회귀 성능; µm 단위 두께 오차가 아님. https://doi.org/10.1007/s11740-024-01295-x |
| Wang 등(2023), 광학 이온빔 Fig. 12 | TIF 반경 5 mm, 피크 5.5 nm/s, 적분 98.8 nm·mm²/s | 실제 영향함수를 독립 측정한 형식의 모범 사례. Si 연삭 수치는 아님. https://doi.org/10.1107/S160057752201058X |
| Espenhahn 등(2023) | 특정 접촉 유입 실험에서 약 0.8의 입구속도/휠 원주속도 비율 언급 | PIV 실험의 관찰, DI수 공급량의 최적 비율 아님. https://doi.org/10.1016/j.flowmeasinst.2023.102407 |
| Zhong 등(2024), 용융 실리카 | 5 µm 그릿, 절삭속도 3.9–19.6 m/s, 절입 1–4 µm, 공작물 회전 20 rpm/이송 1 mm/min(Table 1) | 유리 시편의 cross grinding 조건; 웨이퍼 in-feed와 다른 기구. https://doi.org/10.3390/app14135379 |

[논쟁/제한] Yun과 Lim의 논문 초록에는 SiC 돌출높이가 9.0에서 1.2 µm로 증가했다고 서술하는 내부적으로 모순되는 문장이 색인되어 있다. 해당 수치 쌍의 방향은 확정하지 않는다. 또 Eq. (2)의 기준값 선택 설명이 색인 본문에서 unity reference와 기하평균 두 방식으로 나타나므로 실제 회귀계수와 기준값의 조합을 재확인하기 전에는 실행 계수로 등록하지 않는다. 이 오류 가능성을 덮기 위해 임의로 숫자나 소수점을 고치지 않는다. https://doi.org/10.3390/ma18214890 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12609232/ .

이 논문의 회귀 구조를 단위에 맞게 쓰면

$$h_p=b\ln(E_b/E_0)+\alpha_p\sqrt{K_0/K_{IC}}+C_p.$$

h_p [µm]는 그릿 돌출높이, E_b,E_0 [GPa], K_IC,K_0 [MPa√m], b,α_p,C_p [µm]. E_0,K_0는 같은 단위의 기준값. 저자들이 실험 기반 회귀로 제안한 식이며 h_p에서 최종 두께까지의 완결 모델이 아니다. 독립적인 계수 범위 및 대상 Si 휠로 이전할 수 있는 추정값: not found. 해당 연구가 사용한 가중 최소제곱은 조건별 분산에 따른 가중치를 사용했으나, 반복/원시 데이터를 요청해야 할 상황이다. https://doi.org/10.3390/ma18214890 .

### 4.2 무엇이 확인되지 않았는가

| 계수 또는 operating window | 단위 | 대상 장비에 바로 쓸 수 있는 문헌 범위 | 다음 측정 |
|---|---|---|---|
| C_{ij}, K_{c,i}, a_i, τ_i | µm/N, N/µm, µm/(N·s), s | not found | 하중-변위, 힘-실제 제거량, 스파크아웃 시계열 |
| c_i 및 회전·피드 변화에 따른 a_i | 무차원, µm/(N·s) | not found | 접촉 기하 검증, 짧은 제거 패턴 |
| G, 휠 막힘/돌출 상태 전이 | 무차원 등 | not found | 드레싱 전후 휠 독립 측정과 누적 Si 부피 |
| η(q), C_T, G_T, ℓ_i | 무차원, J/K, W/K, µm/K | not found | 무부하 열이력, 열변위, 유동 및 가공 열수지 |
| 실제 wafer/chuck/tape별 모델 실패 온도·진동·하중 임계 | 각각 °C, 진동 단위, N | not found | 재료 및 지지 조건별 경계 시험 |
| SSD 깊이/각도/반경 관계의 대상 Si 계수 및 검출한계 | µm, rad, mm | not found | 별도 단면과 비파괴 관측 짝 검증 |

위 표는 타 산업에서의 수치가 대상 장비의 독립 계수로 적합한지 여부를 명시한 것이다. 대상의 휠 및 테이프 사양이 제공되지 않았으며, 기존 S112의 계수 조사와 합쳐도 보편적인 Si 초정밀 휠 실행용 계수표를 확보하지 못했다.

### 4.3 적용 가능 영역 및 실패 시 조치

[제안] 모델 validity envelope는 한계의 축별 min/max만이 아니라 재료·지지체·휠 범주와 검증된 입력 조합 및 과도상태를 포함한다. 각 독립 시험의 u_min,u_max, 초기 상태, 단계, 센서 불확도와 출처를 저장한다. 같은 범위라도 새 조합에서 동시 고부하·저유량·열 급변이 나타나면 외삽일 수 있다. 정규화된 입력 ξ의 훈련점까지 거리 d_min=min_l||ξ−ξ_l||₂(무차원)를 보조 경보로 사용할 수 있지만 d_min의 작음이 물리적 타당성을 보장하지 않는다. 기준은 검증 데이터 공개 전 선택한다.

- [논쟁/제한] 휠 상태가 다른 경우 시간 불변 TIF는 무효가 될 수 있다. 2021년 시간 의존 TIF 연구 참조: https://doi.org/10.1016/j.ijmecsci.2021.106795 .
- [논쟁/제한] 휠/척 기하가 같아도 그릿 잔류 높이와 접촉시간이 두께 형상을 다르게 만들 수 있다. Yao 및 DISCO의 관찰: https://doi.org/10.1016/j.jmatprotec.2021.117390 ; https://www.disco.com.sg/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf .
- [논쟁/제한] 센서 대역폭·동력계 부착·온도 상태가 바뀌면 동일한 힘 추정기라도 전이할 수 없을 수 있다. https://doi.org/10.1007/s11740-024-01295-x ; https://doi.org/10.1016/j.dte.2024.100012 .
- [제안] 접촉 손실, 테이프 지지 불균일, 비축대칭 외곽/그릿 자국, 채터 또는 국소 취성 파괴가 제품 관측에 중요해지는 경우 저차 모델을 재교정하거나 2D/특수 솔버로 올린다. 휠/테이프 변경을 기존 승인 범위에 자동 포함하지 않는다. 신뢰성 평가의 사용 목적별 판단 근거: https://standards.nasa.gov/node/263 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

## 5. 제어·통계 분야의 핵심 전이 — 독립 계수의 식별가능성

### 5.1 같은 최종 두께를 맞춘다고 같은 모델은 아니다

Lam, Docherty, Murray(2022), Mathematics and Computers in Simulation 199, 202–216는 구조적/실질적 식별가능성과 실험 설계의 방법들을 정리했다. Gevertz와 Kareva(2024)는 약동·약력학 ODE 모델에서 필요한 측정 시점을 profile likelihood로 선택하는 사례를 보여준다. Liu, Maini, Baker(2026)는 계수 식별과 경쟁 모델 판별의 목표가 다르다는 점을 연구했다. https://doi.org/10.1016/j.matcom.2022.03.020 ; https://doi.org/10.1038/s41540-023-00325-1 ; https://doi.org/10.1016/j.mbs.2026.109710 .

[제안/수학] 정규 잡음의 독립 관측을 가정한 가중 오차:

$$\chi^2(\theta)=\sum_{j=1}^{m}\frac{(y_j-\hat y_j(\theta))^2}{\sigma_j^2}.$$

y_j, ŷ_j는 동일 측정량/단위(두께 µm 또는 힘 N 등), σ_j는 해당 단위의 표준편차, m은 실제 관측 수. 상관된 관측에는 χ²=(y−ŷ)ᵀΣ⁻¹(y−ŷ)를 쓴다. Σ의 원소 단위는 각각 y_i와 y_j 단위의 곱이다. 모든 잔차를 관측 불확도 또는 선언된 오차 모델에 따라 무차원화한다. profile likelihood는

$$P_l(c)=\min_{\theta:\theta_l=c}\chi^2(\theta),\qquad \Delta P_l(c)=P_l(c)-\min_\theta\chi^2(\theta).$$

θ_l의 단위는 해당 계수 단위, P는 무차원. 정규 오차, 충분한 정보, 내부해 등 정규성 조건에서 단일 파라미터의 95% 근사 구간을 ΔP≤3.84(χ² 자유도 1의 0.95 분위수)로 계산할 수 있다. 유한 표본·경계·다봉 등에서 부트스트랩/모의실험으로 보정한다. 해당 접근은 Gevertz·Kareva Methods와 Supplementary Fig. 6에 기술된다. https://doi.org/10.1038/s41540-023-00325-1 . 일반적인 95% 분위수 설명: https://www.itl.nist.gov/div898/handbook/eda/section3/eda3674.htm (표준 통계 정의; 특정 웨이퍼 공차 아님).

예를 들어 3.2의 스칼라 모델에서 τ만 관측하면 c와 1/K_c가 합으로 들어가고 a가 분모로 들어간다. 같은 τ를 주는 서로 다른 계수 조합은 모든 같은 g(t)에 동일 h(t)를 줄 수 있다. 반면 정상력 F(t)와 정적 변위 δ(t)를 독립 측정하면 c=δ/F, a=v/F를 별도로 평가할 수 있다(스칼라·동일 힘 좌표·F>0라는 가정). K_c는 e−δ가 측정 가능한 조건에서 F/(e−δ)로 확인한다. 불확도가 큰 작은 분모를 제외하는 규칙은 사전 명시한다. 이 결과는 본 보고서의 수식 유도이며, 실제 계수값의 독립 확인을 뜻하지 않는다.

### 5.2 OR 관점: 가장 유익한 추가 계측을 고르기

[제안] 파라미터를 무차원화한 ξ에 대해 민감도 S_{jl}=∂ŷ_j/∂ξ_l, Fisher 정보 근사 I=SᵀΣ⁻¹S. 단위는 무차원. 측정할 수 있는 후보 집합 D와 시험 비용 B가 있을 때

$$D^*=\arg\max_{D:\sum_{d\in D}\mathrm{cost}_d\le B}\log\det(I_D+\epsilon I_p).$$

I_p는 p차원 단위행렬, ε>0은 수치 정규화 상수(무차원); 로그행렬식이 큰 실험은 선택한 국소 모델의 정보가 큰 후보이다. 정규화 또는 prior에 따라 순위가 달라지며, 국소 FIM이 충분해도 전역 식별을 보장하지 않는다. 선택 후 profile likelihood를 다시 확인한다. 문헌 근거: https://doi.org/10.1016/j.matcom.2022.03.020 ; https://doi.org/10.1038/s41540-023-00325-1 .

별도 모델 구분 실험은 M0와 M1의 예상 관측 차이를 크게 만드는 입력을 고른다.

$$J_{\rm discr}(u)=(\hat y_{M1}(u)-\hat y_{M0}(u))^\top\Sigma^{-1}(\hat y_{M1}(u)-\hat y_{M0}(u)).$$

J_discr 무차원. 두 모델의 예측 차가 작으면 계수 추정에 좋아도 모델 구별에는 나쁠 수 있다. 비용 및 승인된 안전 범위 내에서 먼저 후보를 스크리닝한다. 경쟁 모델 구분을 위한 실험을 최적 제어로 다루는 2026년 사례: https://doi.org/10.1016/j.mbs.2026.109710 ; https://ora.ox.ac.uk/objects/uuid%3A1be2267b-8857-4e2b-bf16-5305ec9737b2 . 이 식은 그 방법을 우리 목적에 단순화한 것이다.

| 독립 시험 | 고정/변경 변수 | 우선 식별하는 계수 | 잔여 교란 |
|---|---|---|---|
| C0 무부하 형상/열변위 | 휠 비접촉, 회전수와 냉각 변화 | b_0,b_T,ℓ,C_T,G_T | 하중 열발생 없음 |
| C1 정적 하중 | 승인된 위치·하중 수준, 전용 기준계 | C_{ij} 및 지지체 효과 | 동력계 설치 자체의 강성 변화 |
| C2 일정 인피드 및 짧은 hold | 실제 z, F_n, h의 동시 측정 | 유효 K_c, a, τ | 국소 힘 분배는 추가 관측 필요 |
| C3 두 단계 feed 및 속도 변환 | 총 인피드는 동일, 순서만 변화 | 과도상태, 비선형 a_i, c_i | 열 이력·휠 마모를 통제해야 함 |
| C4 휠 드레싱 전후/냉각 | 드레싱 및 유량 조건별 매칭 | w와 q_eff에 따른 계수 변화 | 처리 순서·노즐·다른 재료 |
| C5 SSD 파괴 측정 | 별도 웨이퍼/반경과 각도 표본 | 손상 관측 모델 | 검출한계, 표본 크기, 최대값 편향 |

표의 시험은 제안이며 횟수와 단계 값은 실제 도구의 안전 범위와 계측 정보량으로 선정한다. 근거: 힘/센서 https://doi.org/10.1007/s11740-024-01295-x ; 냉각 https://doi.org/10.1016/j.flowmeasinst.2023.102407 ; 식별 실험 https://doi.org/10.1038/s41540-023-00325-1 .

### 5.3 ML은 물리 계수의 대체가 아니라 잔차/상태 추정으로 한정

[확립된 보고] Nashier와 Han(2026)의 광학 연마 연구는 Al-Si, cordierite, SiC의 81개 고유 조건을 각각 3회 측정(243회), 조건 단위로 집계해 여러 회귀모델을 비교했다. GPR의 보고된 test R²는 각각 0.9759, 0.9176, 0.9879이다. 원문 직접 열람·분할 상세와 raw dataset 확인은 제한되었다. 훈련/검증 조건에서의 제거량/깊이 회귀이며 웨이퍼의 최종 TTV 정확도를 검증한 것이 아니다. https://doi.org/10.1364/OE.604521 ; https://pubmed.ncbi.nlm.nih.gov/42596391/ .

[제안] M1의 물리 업데이트를 기본으로 삼고 독립적으로 측정된 a_i의 제한된 범위 내에서 양의 보정인자를 학습한다. 예:

$$a_i=a_{i,\rm cal}\exp(\Delta_i(u,w,T)),\quad \Delta_i\in[d_{\min},d_{\max}].$$

a_i, a_cal [µm/(N·s)], Δ_i와 bound는 무차원. 이 방식은 a_i≥0을 보장하지만 부정확한 기하나 접촉을 자동 수정하지 못한다. 최종 h에 자유로운 회귀 잔차를 더해 음의 제거를 만들어내는 방식은 물질 상태로 쓰지 않는다. 센서 보정 모델이라면 관측층 y에만 적용한다. ML의 역할은 휠 상태나 열변위 등 측정하기 어려운 상태를 추정하는 것이다. 타 산업 사례: https://doi.org/10.1007/s11740-024-01295-x ; https://doi.org/10.1016/j.precisioneng.2022.05.008 .

평가 데이터는 wafer_id 단위 분리, 다음으로 wheel_id/드레싱 주기·lot·machine 단위 분리한다. 동일 웨이퍼의 반경점·각도점이나 같은 공정 반복의 인접 시각은 같이 묶는다. 모델/하이퍼파라미터 선택과 오차 보정, 최종 검증을 분리한다. 공정 변화가 시간 순으로 나타나는 경우 이후 기간을 검증으로 둔다. R²=1−Σ_j(y_j−ŷ_j)²/Σ_j(y_j−ȳ)²(무차원, ȳ는 평가 샘플 평균), 분모 0이면 정의하지 않는다. R²로 절대 µm 공차를 대체하지 않는다. 실험의 조건 단위 반복 집계 사례: https://doi.org/10.1364/OE.604521 .

### 5.4 불확도: 그룹 단위 conformal 방법과 한계

Angelopoulos, Bates, Fisch, Lei, Schuster(2024), ICLR, Conformal Risk Control은 단조 손실의 기대위험 제어까지 conformal 방법을 확장했다. 보증에는 해당 이론의 교환가능성 등 가정이 따른다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://arxiv.org/abs/2208.02814 .

[제안] 보다 간단한 split conformal 형식으로 동일 웨이퍼의 점들을 독립 calibration 샘플로 세지 않고 웨이퍼별 최대 오차를 하나의 점수로 사용한다.

$$S_l=\max_{i\in\Omega_l}|h_{li}^{\rm obs}-\hat h_{li}|\quad[\mu m],\quad
q_\alpha=S_{(\lceil(n+1)(1-\alpha)\rceil)}.$$

n은 서로 교환가능하다고 정당화된 calibration 웨이퍼 수, α는 허용 미포함 확률, S_(k)는 정렬 점수의 k번째 값. k>n이면 q=∞로 처리해 정보를 더 확보한다. 신규 동일 조건 웨이퍼의 전체 관측 위치에 대한 ±q_α 구간은 교환가능성 및 봉인된 predictor/관측 조건 아래의 marginal coverage 목표다. 예를 들어 α=0.05에서 유한 분위수의 최소 n=19라는 계산은 표본 공식의 귀결이지 19장으로 모든 장비·로트의 정확성이 검증된다는 뜻이 아니다. 반복이 드레싱 주기 안에서 의존하면 독립 단위를 주기/로트로 바꾸고 그 단위 전체 최대 오차를 사용한다. 새 휠 재료/기계/공정 창의 조건부 또는 외삽 보증은 not found. 이것을 제품 적합성 보증과 혼용하지 않는다.

## 6. (d) 공개 측정 데이터 및 불확도 — 무엇을 실제로 재현할 수 있는가

### 6.1 새로 확보한 Si 반경 데이터: DISCO 2025

출처: DISCO Engineering R&D Division, T-Pro(2025년 1월), DISCO Technical Review, Governing Factors of Processing Quality for the Silicon Wafer Thinning Process. https://www.disco.com.sg/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf .

| 공개 위치 | 관측 및 조건 | 확보 상태 |
|---|---|---|
| p.2, Fig. 2(b) | 스핀들 탄성 처짐이면 볼록하다는 가설 도식 | 실측 아님. 그래프를 데이터로 사용 금지 |
| p.2, Fig. 3(a),(b), §2.2 p.3 | 동일 SD600-VS 휠, self-grinding 직후 무각도 보정 조건 (1) 대 별도 가공 레시피 및 C/T 기울기 조정 조건 (2). 반경 방향 평균 프로파일 n=4씩. 보고 TTV 약 1.3 µm(오목)와 0.3 µm(더 평탄) | 공개 그림과 본문 수치; 원시 CSV, 센서 모델/불확도, 상세 feed/speed/coolant 이력 not found. PDF 스크린샷 캐시 오류로 점별 디지타이징 미실시 |
| p.4, Fig. 5 | 진동 유무에 따른 200 µm 다이의 ball-point bending 강도 | SSD 깊이 직접 관측 아님 |
| p.4, Fig. 6 | 최적화 가공점에서 25장의 연속 웨이퍼 TTV, 척 A/B/C/D 구분 | 시계열 그래프; 원시 데이터 및 추적 가능한 계측 불확도 not found |

[논쟁/제한] 이 제조사 자료는 단일 장비(DGP8762) 및 무테이프 조건에서 수직 하중 변위가 지배 요인이라는 가설과 반대 형상을 관찰했다. 저자는 반경별 접촉 시간의 차이를 설명으로 제안한다. 레시피와 기울기가 함께 바뀌어 있으므로 각각의 효과를 분리한 인과 추정은 불가능하다. 두 그래프의 절대 두께 축도 달라 동일 웨이퍼 전후 맵으로 사용할 수 없다. 제조사 자체 기술보고서이지 독립 제3자 검증이 아니며 테이프 가공으로 이전하지 않는다. 이 근거는 M0를 폐기하는 것이 아니라 접촉 가중치 모델 M1과 경쟁시켜야 한다는 근거다.

### 6.2 2025년 타 재료 백그라인딩의 손상 데이터

Yun과 Lim(2025), Fig. 8은 4H-SiC의 휠 5종에 대한 단면 TEM 관찰을 제시한다. 저자는 BGW1–3의 횡방향 균열 크기 1197, 852, 530 nm, BGW4에서 관찰 균열 없음, BGW5에서 29 nm를 보고한다. 원 자료의 용어는 lateral crack size/internal cracking으로, 전체 wafer SSD 깊이의 최대값이 아니다. Fig. 6은 파편/치핑이며 Fig. 7은 하중 및 제거율이다. 본문 결론은 wheel-resolved SSD depth map 자체를 후속 연구 대상으로 남겼다. TEM의 장비 추적 가능 불확도, 반경별 위치와 관찰 영역 통계, 원시 파일: not found(자료는 저자 요청 제공). https://doi.org/10.3390/ma18214890 ; https://www.mdpi.com/1996-1944/18/21/4890 .

### 6.3 용융 실리카 다중 모달 SSD — 파괴 관측과 검출 정의를 검증하기 위한 보조 데이터

Zhong 등(2024), Applied Sciences 14, 5379, Table 1–2 및 Fig. 3–6. 시편 Ø50 mm×10 mm, 5 µm diamond grit cross grinding. MRF spot/wedge와 현미경, 광열 약흡수, 형광 공초점으로 손상을 깊이별 관측했다. Table 2의 일부 공개 측정값은 다음과 같다(µm, 이웃 재료 실험으로만 사용).

| 시편 | cluster SSD | multimodal SSD | crack SSD |
|---|---:|---:|---:|
| #1 | 0.8 | 2.2 | 1.2 |
| #2 | 1.8 | 3.6 | 3.0 |
| #4 | 3.6 | 5.3 | 6.1 |
| #5 | 2.5 | 9.1 | 5.6 |

전체 표와 조건은 원문 Table 1, 2에서 참조한다. https://doi.org/10.3390/app14135379 ; https://www.mdpi.com/2076-3417/14/13/5379 .

[논쟁/제한] 같은 논문의 §2는 광열 흡수 정확도 약 0.1 ppm, 형광 공초점 위치 반복정확도 약 ±1 µm 및 결함 검출 분해능 약 1 µm를 보고한다. 이는 SSD 깊이의 확장불확도가 아니다. 위치 정밀도/공초점 검출/쐐기 깊이 좌표 및 검출통계의 전체 합성 불확도 not found. #4처럼 다중모달 SSD가 전통적 crack SSD보다 작게 나온 경우도 존재하며, 관찰 영역이 제한되고 최대 손상이 공간적으로 희소하다는 것이 저자들의 해석이다. 이 표는 우리의 observation operator가 같은 이름의 다른 물리량을 혼용하지 않는지 확인하기 위한 사례다.

[제안] 손상 상태 D를 단일 scalar가 아니라 (D_crack, D_amorphous 또는 transformed, D_cluster, 관측면적, 검출한계)로 저장한다. 무하중 Si 두께 h의 최소값과 D_max를 혼합하지 않는다. 계측값 below-LOD는 영이 아니라 좌측 검열 또는 명시된 검출불가 상태로 저장한다. 반경별 SSD를 실제 측정하는 Si 홀드아웃을 별도로 만들고 유리에서 얻은 SSD/cluster 비율을 재료 상수로 복사하지 않는다.

### 6.4 광학 거울의 공개 공간 형상 측정 — 관측 및 역문제 소프트웨어 테스트

Wang 등(2023), Journal of Synchrotron Radiation, Table 1 및 §5 Fig. 11–14, §5.4 최종 계측 교차비교: https://journals.iucr.org/s/issues/2023/01/00/ju5048/index.html ; https://doi.org/10.1107/S160057752201058X .

- [확립된 특정 결과] Table 1은 사용 목적에 맞춘 높이 RMS <1 nm, 접선 방향 기울기 RMS <0.2 µrad, 횡방향 <0.5 µrad의 거울 사양을 사전 제시한다. Fig. 12는 측정 TIF, Fig. 13은 높이 기반 가공 후 계측, Fig. 14는 혼합 방식 후 결과이다. 혼합 보정 후 0.69 nm RMS/0.19 µrad/0.43 µrad를 보고했다. 이 값들은 두께 편차 TTV가 아닌 광학 표면 잔차이다.
- [제안] 2D 마스크, 영향행렬, 공간 보정 소프트웨어 및 기울기 연산의 테스트에 사용한다. Si 광학 거울이라고 하더라도 이온빔은 웨이퍼 백그라인딩과 다른 제거 기구이다. 직접 raw grid 및 웨이퍼식 추적 불확도 not found. RIFTA의 MATLAB/Python 예제는 https://github.com/TWANG006/RIFTA 에 공개되어 있다. 코드를 도입하기 전 라이선스와 데이터의 실험/합성 구분을 실제 확인해야 한다.

### 6.5 계측 오차: TTV의 최대·최소와 위치 상관

[제안/수학] 관측 방정식 y_j=(Hh)_j+b_{\rm gauge}+b_{\rm support,j}+ε_j. H는 등록된 위치의 보간/센서 공간 평균을 포함하는 무차원 선형 연산자(비선형 광학 변환이면 별도 H(h)), y,h,b,ε는 µm. 동일 계측 위치·edge exclusion·지지체 상태에서 비교한다. 기울기·형상·거칠기는 각각의 측정 연산자와 단위를 가진다. 광학 교차계측에서 공간 평균 창을 명시하는 방법: https://doi.org/10.1107/S160057752201058X .

고정된 두 점 a,b의 두께차의 표준불확도는

$$u^2(y_a-y_b)=u_a^2+u_b^2-2\,\mathrm{Cov}(y_a,y_b).$$

u_a,u_b [µm], 공분산 [µm²]. 공통 영점은 이상적으로 차에서 상쇄되지만 공간 보정 오차는 남는다. 최대·최소 위치가 잡음으로 달라지면 이 식만으로 TTV 전체의 불확도를 확정할 수 없다. 동일 측정 상태의 반복 맵과 좌표 등록, 마스크, 공분산 모델을 이용해 TTV 자체의 분포를 계산한다(각 모의 추출에서 max−min 재계산). 장비 분해능과 반복성, 표준불확도와 확장불확도를 다른 필드로 기록한다. 해당 개념의 계측 표준적 근거: https://www.bipm.org/en/committees/jc/jcgm/publications ; 기존 S112의 JCGM 106: https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

**이웃 분야를 조사한 후의 데이터 판정**: 대상 Si의 새로운 공개 반경 두께 그림은 확보했다. 그러나 동일 웨이퍼의 완전한 입력 시계열, 전후 전체 두께 원시 맵, 반경·각도별 SSD와 추적 가능한 합성 계측 불확도를 모두 만족하는 공개 데이터 세트는 not found. 따라서 그림 기반 비교와 독립 blind validation을 구별한다.

## 7. (e) 검증 계획 — 적층제조·의료·항공우주 방식의 전이

### 7.1 산업 간 검증 프로토콜

NIST AM Bench 2022는 금속과 폴리머 적층제조에서 통제된 시험, challenge 문제 및 측정 결과의 공개 보관을 운영한다. 공식 결과 페이지는 시험 설명과 측정 방법/불확도/주의사항을 함께 읽을 것을 권고한다. 데이터의 구조 및 운영 절차가 전이 가능한 것이며 적층제조의 잔류응력/변형이 웨이퍼 백그라인딩 데이터라는 뜻은 아니다. https://ambench2022.nist.gov/ ; https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results .

FDA 2023년 최종 지침은 의료기기 제출에서 물리·기전 모델의 사용 위험에 따른 신뢰성 근거를 요구하는 체계이고, NASA-STD-7009B(2024-03-05)는 모델/시뮬레이션의 개발·사용 단계의 신뢰성 평가 및 프로젝트별 승인 기준을 다룬다. 이 기준은 TAKT의 공인 인증 규격이 아니라 증거 관리 방식의 참조이다. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://standards.nasa.gov/node/263 .

[제안] TAKT 연구 라이브러리는 다음 네 계층을 별도로 판정한다.

| 계층 | 시험 | 통과가 의미하는 것 |
|---|---|---|
| V0 코드 검증 | 단위, 제거 부피, M1→M0 극한, 사건 분할, 상태 복원 | 수학/소프트웨어 일관성 |
| V1 부분 벤치마크 | 공개 그림 형상 재현, 독립 힘/열변위 실험 | 해당 관측량/조건에서의 재현성; 이미 공개된 답은 블라인드 아님 |
| V2 봉인 홀드아웃 | 다른 웨이퍼·드레싱 주기에서 입력만 받고 예측 고정 | 선언한 범위와 관측량의 독립 검증 |
| V3 사용목적 승인 | 신규 로트/기계, 센서 교차 검증, 제어 레시피 또는 생산 합격의 위험 분석 | 명시된 사용 목적에 한한 적용 가능성 |

상위 단계가 실패하면 하위 단계에서의 성공을 삭제하지 않지만 그것만으로 생산 의사결정을 허용하지 않는다.

### 7.2 S112-A1: 같은 총 인피드, 다른 순서 — 경쟁 모델 구분용 봉인 케이스

기존 S112-H는 일정 feed 뒤 hold를 제안했다. 이번에는 Liu·Maini·Baker(2026)의 모델 구분 실험 관점을 반영해 입력의 순서를 바꾸되 총량과 시간을 같게 하는 시험을 추가한다. https://doi.org/10.1016/j.mbs.2026.109710 . 아래 수치는 수학적 시험 설계 가정이며 실제 생산 장비의 안전한 속도·힘·공차로 승인된 것이 아니다. 장비의 교정된 레시피 창과 승인된 휠·척에서 실행하기 전 모든 숫자를 고정하고, 안전/계측 정보량 검토에서 부적합하면 별도의 새 시험 ID로 변경한다.

준비: 거친 연삭이 끝난 명목 106 µm의 Si 웨이퍼들, 같은 직경/휠/테이프/척 범주. 초기 h_map 및 지지면 상태는 각 웨이퍼마다 독립 측정. 기하 무부하 기준 g(0)=106 µm, 목표 g_end=100 µm라는 가상 설계 예. 실제 h와 g의 초기 불일치는 입력으로 읽고 강제 0으로 만들지 않는다. 드레싱 주기와 장비 열 상태를 블록으로 묶고 AB/BA 처리를 블록 안에서 무작위 순서 배정한다.

| 시각 [s] | 팔 A: 낮은→높은 feed [µm/s] | 팔 B: 높은→낮은 feed [µm/s] | 나머지 입력 |
|---|---:|---:|---|
| -10~0 | 접촉 전 준비, 비접촉 | 동일 | 예시 휠 3000 rpm, 척 280 rpm, DI수 7.5 L/min, 20°C; 실제 측정 기록; 안전 승인된 경우만 |
| 0~10 | 0.2 | 0.4 | 동일 승인 휠·척 각도, 속도, 냉각 설정 |
| 10~20 | 0.4 | 0.2 | 동일 |
| 20~22 | 0 (hold) | 0 (hold) | 동일, 실제 z 고정 여부 확인 |
| 22 이후 | 분리/후퇴 | 분리/후퇴 | 장비 안전 절차, 비접촉 판정, 세정·건조·열 안정 후 두께 측정 |

두 팔의 총 명령 인피드 6 µm, 접촉 명령 길이 22 s. 위 rpm·냉각수·온도·시각·초기 두께는 설명을 위해 임의로 선택한 설계값이며 어느 문헌의 홀드아웃 실측이 아니다. 실제 입력 파일에는 직경, θ 기준, 휠/척 ID와 방향, 휠 마모·드레싱 이력, z_enc(t), n_s(t), n_w(t), q(t), T_in(t), α(t), β(t), 시간 동기, 초기 h_map, 지지상태, 센서 교정 ID 및 파일 해시를 포함한다. 힘 이력은 사전 선언된 open-loop 예측의 별도 출력 검증용으로 봉인한다. 입력 역사 및 결과의 실제 실측 파일: not found(미실시).

### 7.3 사전 수학적 대조 예측

접촉이 유지되고 τ가 동일한 상수, e(0)=0, 두 feed 구간 길이가 T, 저속 f_L, 고속 f_H, hold 길이가 s라는 간단한 M0의 가정을 둔다. q=exp(−T/τ)라 하면 3.2 정확해의 두 구간 적용으로

$$e_{LH}-e_{HL}=(f_H-f_L)\tau(1-q)^2,$$

$$\Delta h_{\rm end}=(f_H-f_L)\tau(1-e^{-T/\tau})^2e^{-s/\tau}.$$

같은 최종 g이므로 최종 h 차이는 e 차이이다. f [µm/s], τ,T,s [s], Δh [µm]. 누적 명령 feed만 사용하는 M−1(비교용 가장 단순한 baseline)은 두 팔이 동일하다고 예측한다. M0는 높은 feed가 뒤에 있는 팔 A에 더 큰 잔류 두께를 예측한다. M1에서는 반경 i마다 하중 공유, 접촉률, 열·휠 상태가 다르므로 Δh(r)가 달라질 수 있다.

가상 코드 검증값: f_H−f_L=0.2 µm/s, T=10 s, s=2 s, τ=2 s일 때 Δh_end≈0.145 µm. τ=2 s는 계산 예일 뿐 측정 계수가 아니며 0.145 µm 또한 실험 결과가 아니다. 실제 시험에서 차이가 측정 불확도보다 작을 것으로 예상되면 봉인 전에 C0–C4의 정보로 hold 길이/입력 순서를 재설계하거나 판정불가로 계획한다. 이 시험으로 M0의 과도상태와 단순 M−1을 구분할 수 있지만 모든 M1 매개변수를 식별한다는 뜻은 아니다. 별도 C1/C2의 힘·변위 측정이 필요하다.

### 7.4 예측량, 단위, 사전 허용오차, 판정

사전 저장 예측량은 양 팔의 h(r,θ), 평균 두께, full-map TTV, 반경 평균 TTV, F_n(t), 전체 실제 제거량 ΔV, 그리고 팔 차이 Δh_end(r) [µm]. SSD는 별도 파괴시험으로 예측 및 검증한다. 비교는 동일 반경·각도 마스크, 온도/테이프 상태와 관측 연산자를 사용한다.

$$RMSE_h=\sqrt{\frac{\sum_{j=1}^{N}(h_j^{obs}-\hat h_j)^2}{N}},\qquad
E_{TTV}=|TTV^{obs}_\Omega-\widehat{TTV}_\Omega|.$$

N은 사전 정의한 유효 점 수(동일 웨이퍼에서의 위치 수이지 독립 반복 수가 아님), 두 오차 모두 µm. 반경 프로파일 오차는 사전에 지정한 반경 평균점의 분모를 별도 명시한다. 연속 웨이퍼 반복은 wafer 또는 드레싱 블록 단위 평균/신뢰구간으로 별도 집계.

$$E_\Delta=\sqrt{\frac{\sum_{i=1}^{N_r}[(\bar h_{A,i}^{obs}-\bar h_{B,i}^{obs})-(\hat{\bar h}_{A,i}-\hat{\bar h}_{B,i})]^2}{N_r}}.$$

N_r은 사전 지정한 반경 구간의 수, E_Δ [µm]. 서로 다른 웨이퍼의 초기 맵 차이를 각 팔의 입력에 반영한다. 불확도 및 블록간 변동성을 포함하는 반복 수 설계가 별도로 필요하다. 힘 RMSE [N]는 지정 시간창의 유효 동기 표본 수를 분모로 한다. ΔV 오차 [mm³] 및 시간 [s]는 TTV와 독립 평가한다.

**수치 합격치 선정 순서(제안).**

1. 모델 사용 목적(COU)을 레시피 후보의 상대 비교, 최종 TTV 절대 예측, 제품 합격 판정 중에서 먼저 선언한다. 세 목적의 위험은 다르다. 근거: FDA 2023 https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; NASA 2024 https://standards.nasa.gov/node/263 .
2. 실제 제품 상한 L_T와 목표 평균 두께 허용차, 후속 공정 SSD 조건을 가져온다. 이 수치가 없다면 모델 적합 목적의 공차는 not found이며 제품 합격 승인을 하지 않는다. L_T에서 실제 공정 변동·측정·모델 예측 오차 예산을 구분한다. 예: 가상 제품 L_T=1.0 µm, 모델 TTV 오차 예산 E_allow=0.25 µm를 배정할 수 있으나 이는 업계 규격이 아니다.
3. 독립 계측 및 예측 불확도 합성 U_diff를 정의한다. 단일 scalar 오차 e의 경우 관련된 측정/예측 공분산을 포함한다. E_TTV+U_diff≤E_allow면 적합, E_TTV−U_diff>E_allow면 부적합, 나머지는 판정 보류로 사전 선언한다. TTV는 비선형 극값이므로 구간 추정에 맞는 합성법을 사용한다. 이는 JCGM 106의 guard-band 접근을 모델 차이의 적합성 판단으로 차용한 것이지 문헌의 웨이퍼 허용치가 아니다. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .
4. A1의 모델 구분에 필요한 Δh의 최소 의미 차이와 E_Δ 허용치도 공정 결정 위험 및 반복 오차에서 고정한다. 가상 차이 0.145 µm를 관측하고 나서 합격치를 그에 맞춰 정하지 않는다. 반복 수는 예비 실험에서 얻은 독립 블록 차이의 표준편차 σ_d [µm]를 이용한 예시 근사 n≥[(z_{1−α/2}+z_{1−β})σ_d/δ]^2로 정할 수 있다. δ는 사전 정의된 검출할 평균 차이 [µm], α는 유의수준, β는 제2종 오류 목표, n은 독립 쌍/블록 수. 정규 근사·독립 쌍·지정된 검정 가정에 한하며 실제 분산과 δ가 없으면 n은 not found. 여러 반경/검증량을 검정한다면 주 지표와 다중비교 처리를 사전 지정한다. 계수 식별·실험비의 접근 근거: https://doi.org/10.1038/s41540-023-00325-1 .
5. M0/M1의 동일 case 예측을 함께 봉인한다. 새 모델에 추가된 계수는 calibration 데이터만 사용하고, 주 지표의 허용 악화와 목표 개선 정도를 사전 등록한다. 최종 관측을 공개한 후 고친 모델은 새 버전 및 새 홀드아웃이 필요하다. NIST AM Bench식 공개 답안과 측정 메타데이터 분리의 근거: https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results .

홀드아웃 결과 및 pass/fail: not found. 실제 장비의 허가된 입력 이력·계수·계측 불확도·결과가 없는 상태에서 합격을 주장하지 않는다.

## 8. 연구 라이브러리와 시뮬레이터 실행 구조로 이전할 방법

[제안] 모델 라이브러리의 핵심 산출물은 범용 계수 하나가 아니라 model-card + evidence-card + input/output-history + frozen validation이다. NIST의 데이터 보관/챌린지, NASA의 모델 수명주기, FDA의 사용 목적별 근거가 이 구조에 대응한다. https://ambench2022.nist.gov/ ; https://standards.nasa.gov/node/263 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions .

| 엔진 구성 | 소유 상태 | 검증 및 근거 |
|---|---|---|
| Material state | wafer h_map, SSD 관측 후보, 누적 제거량, 좌표/재료/지지 상태 | 제거량 보존, 비접촉 제거 0, 실제 h와 sensor y 분리 |
| Machine state | chuck geometry, tilt, thermal nodes, wheel state, 드레싱/마모 | 하중-변위 교정, 열/힘·센서 시험 및 상태 복원 |
| Process adapter | contact mask, influence coefficients, recipe input schedule, stage events | M1의 C/K_c/a 단위·범위, 경쟁 모델 시험 |
| Controller | 설정값, 관측 시점, 제어기 내부 추정 상태 | open-loop와 closed-loop 성능 분리 |
| Observation model | 계측 위치·시간·마스크·조건, 센서 교정 및 covariance | 실측과 동일한 관측 연산, 검출한계 |
| Evidence/decision | source_url, dataset locator, calibration/validation split, context_of_use, validity_envelope, tolerance, hash, result | 공개 그림 재현과 독립 검증 구분, not found/indeterminate 유지 |

구현 순서:

1. M0의 단위 및 정확해 테스트를 유지하고 접촉률 c_i의 기하 계산을 별도 테스트한다. Fig. 3의 서로 다른 절대 두께 축을 정규화한 형태 비교에서 사용하되 원시 맵이라고 표시하지 않는다.
2. C/K_c/a의 독립 교정값이 있을 때만 M1을 활성화한다. 공통 엔진의 열 네트워크를 사용할 수 있다면 무부하 열 시험에서 먼저 검증하고 공정 접촉 모델과 연결한다.
3. 작은 후보 모델 비교: M−1(명령 feed 적분), M0(기존 1차 지연), M1(공통 강성/접촉률), M1+열, M1+휠로 순서대로 비교한다. 동일 웨이퍼와 시험 계약을 유지하되 모델 개발·최종 승인용 데이터를 나눈다.
4. 제어 최적화는 승인된 물리 모델·센서와 입력 범위 안에서만 사용한다. 별도 검증된 영향행렬로 후보를 줄이고 마지막에는 전체 forward 모델로 검사한다. 후보 선택 시간과 검증 정확도는 따로 기록한다.
5. SSD 및 생산 합격은 별도 승인 상태로 둔다. 데이터가 모자라면 model_status=exploratory/partial-validation, predicted_observable과 uncertainty_status를 반환한다. 필요하면 OOD/unsupported로 중단한다.

이것은 연구용 구현 순서이며 특정 장비에서의 실행 시간이나 정확도 향상 수치는 not found. 선택된 알고리즘 및 가상 A1 설계 값은 본 보고서의 판단으로 제안한 것이며 사용자 승인된 공정 조건이 아니다.

## 9. 핵심 신규 문헌 목록과 확인 수준

| ID | 저자/기관, 연도, venue | 확인 수준 및 URL |
|---|---|---|
| A01 | Wang, Huang, Kang, Choi, Kim, Tayabaly, Idir, 2020, Scientific Reports 10, 8135 | 공개 HTML 전문, 광학 TIF 기초(기간 전): https://doi.org/10.1038/s41598-020-64923-3 ; https://www.nature.com/articles/s41598-020-64923-3 |
| A02 | Jiong Zhang, Hao Wang, 2021, International Journal of Mechanical Sciences 211, 106795 | 초록·대학 서지: https://doi.org/10.1016/j.ijmecsci.2021.106795 ; https://scholars.cityu.edu.hk/en/publications/generic-model-of-time-variant-tool-influence-function-and-dwell-t/ |
| A03 | Yao, Kang, Guo, Zhu, 2022, Journal of Materials Processing Technology 299, 117390 | 출판사 초록/본문 일부: https://doi.org/10.1016/j.jmatprotec.2021.117390 |
| A04 | Kang, Wang, Choi, Kim, 2022, Optics Express 30, 16442–16458 | 초록: https://doi.org/10.1364/OE.457505 |
| A05 | Wang, Huang, Ke, Zhu, Choi, Pullen, Negi, Kim, Idir, 2023, Journal of Synchrotron Radiation 30, 65–75 | 공개 HTML 전문 및 그림/표 위치: https://doi.org/10.1107/S160057752201058X ; https://journals.iucr.org/s/issues/2023/01/00/ju5048/index.html |
| A06 | Espenhahn, Schumski, Meyer, Stöbener, Fischer, 2023, Flow Measurement and Instrumentation 93, 102407 | 출판사 초록, 대학 목록: https://doi.org/10.1016/j.flowmeasinst.2023.102407 ; https://bimadmin-www.vm.uni-bremen.de/en/research/publications/ |
| A07 | Lam, Docherty, Murray, 2022, Mathematics and Computers in Simulation 199, 202–216 | 리뷰 초록: https://doi.org/10.1016/j.matcom.2022.03.020 |
| A08 | Gevertz, Kareva, 2024, npj Systems Biology and Applications 10, 2 | 공개 전문, Methods: https://doi.org/10.1038/s41540-023-00325-1 ; https://www.nature.com/articles/s41540-023-00325-1 |
| A09 | Wang, Ke, Huang 등, 2024, Light: Advanced Manufacturing 5, 21 | 공개 리뷰 HTML: https://doi.org/10.37188/lam.2024.021 |
| A10 | Zhong, Xu, Kuang, Wan, Lin, Fan, Hu, Xu, 2024, Applied Sciences 14, 5379 | 검색 색인 전문/표, 직접 접속 429: https://doi.org/10.3390/app14135379 |
| A11 | Yun Zhang, Zhanguang Liu, Qingyu Liu, Dong Wang, Xuekun Li, 2024, Digital Engineering 2, 100012 | 공개 색인 전문·Table 1: https://doi.org/10.1016/j.dte.2024.100012 |
| A12 | Denkena, Klemme, Stoppel, 2025(2024 온라인), Production Engineering 19, 65–75 | 공개 HTML 전문: https://doi.org/10.1007/s11740-024-01295-x |
| A13 | Yun, Lim, 2025, Materials 18, 4890 | PMC/출판사 색인 전문·표·그림, 직접 접속 제한: https://doi.org/10.3390/ma18214890 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12609232/ |
| A14 | Hwang, Park, 2025, Precision Engineering 96, 851–863 | 초록·section snippets, 원시 데이터 요청 제공: https://doi.org/10.1016/j.precisioneng.2025.08.001 |
| A15 | DISCO Engineering R&D Division, T-Pro, 2025, DISCO Technical Review | 기술보고서 PDF 텍스트와 그림 설명; 이미지 캐시 오류, 제조사 자료: https://www.disco.com.sg/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf |
| A16 | Wang, Huang, Ke 등, 2025, Optics Express 33, 50201–50214 | 초록: https://doi.org/10.1364/OE.577940 |
| A17 | Liu, Maini, Baker, 2026, Mathematical Biosciences 399, 109710 | 출판사/대학 리포지터리 서지 및 초록, 일부 본문 색인: https://doi.org/10.1016/j.mbs.2026.109710 ; https://ora.ox.ac.uk/objects/uuid%3A1be2267b-8857-4e2b-bf16-5305ec9737b2 |
| A18 | Nashier, Han, 2026, Optics Express 34, 27201–27212 | PubMed 색인 초록: https://doi.org/10.1364/OE.604521 |
| A19 | Angelopoulos, Bates, Fisch, Lei, Schuster, 2024, ICLR | 공식 학회 초록: https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
| A20 | FDA, 2023, Assessing the Credibility of Computational Modeling and Simulation in Medical Device Submissions | 공식 지침 페이지: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions |
| A21 | NASA, 2024, NASA-STD-7009B, Standard for Models and Simulations | 공식 표준 개요: https://standards.nasa.gov/node/263 |
| A22 | NIST, 2022, AM Bench | 공식 데이터·문제/결과 페이지: https://ambench2022.nist.gov/ ; https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results |
| A23 | Xiao, Wang, Dong, Wang, Xia, 2024, Mechanical Systems and Signal Processing 206, 110915 | 기어 연삭의 휠 상태 감시 초록: https://doi.org/10.1016/j.ymssp.2023.110915 |
| A24 | Wei, Ye, Miao, Pan, 2022, Precision Engineering 77, 열 오차 GPR 연구 | 출판사 초록: https://doi.org/10.1016/j.precisioneng.2022.05.008 |

결론: **기하+탄성 모델을 유지하되, 공간적 접촉/제거를 별도 관측 가능하게 하고, 계수 식별 실험 및 같은 총 인피드의 순서 변경 검증을 우선한다.** 공개 반경 그림과 새로운 손상 측정 자료를 확인했으나 실제 장비의 완전 입력 시계열·원시 두께 및 SSD 맵·합성 불확도는 확보되지 않았다. 현재 승인 상태는 모델 구조 설계 권고 / 계수 및 실제 정확도 승인 보류이다.

## 10. 이 시각이 우리 사례를 바꾸는 것 → 근거 URL (최종)

| ID | 변경 권고 | 직접 근거 URL |
|---|---|---|
| S112-A01 | 반경 접촉률/영향함수를 M0의 대안·확장으로 시험; 무하중 강성 단독 설명 금지 | https://doi.org/10.1016/j.jmatprotec.2021.117390 ; https://www.disco.com.sg/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf ; https://doi.org/10.37188/lam.2024.021 |
| S112-A02 | 하중-변위·힘-제거율·열변위를 각각 독립 측정하고 휠 상태와 센서 교란 분리 | https://doi.org/10.1007/s11740-024-01295-x ; https://doi.org/10.1016/j.dte.2024.100012 ; https://doi.org/10.3390/ma18214890 |
| S112-A03 | 냉각수 총량과 접촉부 유효 유입을 분리하고 범용 냉각 계수 전용 금지 | https://doi.org/10.1016/j.flowmeasinst.2023.102407 |
| S112-A04 | 비음수 제거·과삭 금지·도달 가능한 제어만 최적화하고 forward 모델로 후보 재검증 | https://doi.org/10.1038/s41598-020-64923-3 ; https://doi.org/10.1364/OE.457505 ; https://doi.org/10.1016/j.precisioneng.2025.08.001 |
| S112-A05 | 계수 식별가능성(profile likelihood)과 모델 구분 실험을 별도로 수행; A1 두 feed 순서 시험 추가 | https://doi.org/10.1038/s41540-023-00325-1 ; https://doi.org/10.1016/j.mbs.2026.109710 |
| S112-A06 | ML은 양의 물리 계수 보정/상태 추정에 제한하고 wafer/휠/로트 그룹별 검증 | https://doi.org/10.1364/OE.604521 ; https://doi.org/10.1007/s11740-024-01295-x ; https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
| S112-A07 | DISCO Fig. 3, 6의 반경·연속 TTV를 부분 비교에 추가하고 완전 raw/독립 불확도는 not found 표시 | https://www.disco.com.sg/eg/solution/technical_review/doc/TR24-01_Governing%20Factors%20of%20Processing%20Quality%20for%20the%20Silicon%20Wafer%20Thinning%20Process_20250120.pdf |
| S112-A08 | SSD 정의와 관측면적·검출한계 분리; 유리/SiC 손상 수치 직접 전이 금지 | https://doi.org/10.3390/app14135379 ; https://doi.org/10.3390/ma18214890 |
| S112-A09 | 모델의 사용 목적별 위험·수치 공차를 선확정하고 공개 벤치마크와 블라인드 예측/답안 분리 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/assessing-credibility-computational-modeling-and-simulation-medical-device-submissions ; https://standards.nasa.gov/node/263 ; https://ambench2022.nist.gov/ ; https://www.nist.gov/ambench/am-bench-2022-challenge-problems-and-measurement-results |
