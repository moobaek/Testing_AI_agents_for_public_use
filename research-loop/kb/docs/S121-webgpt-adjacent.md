---
id: S121-webgpt-adjacent
question_id: S121
domain: semiconductor-processes
source: webgpt-adjacent
title: 패키지 마킹 가독률과 트레이 추적 누락
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_MARK_PACK 행의 공정 모델·실측 연결 한계
---
# S121 · 웹 GPT 원문 · 시각: 이웃 분야 · 최근 동향

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S121 연구 보고서 — 판독 불능과 식별 연속성을 분리하는 인접 산업의 방법 및 2021–2026년 발전

- 조사 기준일: 2026-11-29.
- 비교 기준: 기존 일반 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S121/webgpt.md (master에서 GitHub 플러그인으로 읽음, 당시 blob SHA 33e4bd54e870674c61952de62c869c880c495347). 해당 보고서는 ISO/IEC 16022·15415·29158, SEMI T19·T23·E142, 광학 로짓, 물리/장부 맵, 검증기 성적서, 독립 계측 및 홀드아웃을 이미 다룬다. 이 글은 그 내용을 반복하는 대신 인접 산업의 실증, 운영 우회, 다중 객체 연결, 위험 제한, 사건 대조를 보강한다.
- 조사 방법: 일반 웹 검색으로 의료·의약품, 소매·물류, 산업 로봇, 영상 추적, 통계적 위험 제어, 프로세스 마이닝의 원 논문·공식 자료를 검색하고 접근 가능한 원문/표/공식 프로젝트 페이지를 확인했다. Deep Research는 사용하지 않았다.
- 표기: **확립**은 수학적 정의, 발행기관 규격 또는 해당 실험 범위에서 관측된 사실; **실무**는 공식 지침/공급자 운용 사례; **제안**은 TAKT에 대한 연구자의 설계·계산; **미확립/논쟁**은 일반화·인과·적용 범위가 확정되지 않은 사항이다. **not found**는 이번 공개 조사에서 해당 증거를 확인하지 못했다는 뜻이다.
- 가정: 출발점은 final electrical test에서 독립적인 제품 정답 ID가 연결된 시점이고, 종료점은 mark & pack 이후 트레이의 출하 판정이다. 한 소자는 동시에 두 슬롯에 존재할 수 없다고 가정하며, 초기에는 평면형 패키지의 Data Matrix 마크와 규칙적인 트레이를 대상으로 한다. 시뮬레이터의 tick은 사용자의 해당 공정 설정값을 따른다. 물류판의 30초 tick을 마킹 장비의 실제 takt로 전용하지 않는다.

## 0. 결론: 무엇을 더해야 하는가

**기존의 광학–신원 이중 모델에, 판독 시도의 누락을 포함하는 관측 모형, 불확실한 관측의 일대일 배정, 위험 제한형 보류 정책, 그리고 사건 기반 감사 원장을 추가할 것을 권고한다.** 인접 분야의 핵심은 모든 것을 판독 성공률 하나에 넣지 않는 것이다.

| 새로 보강할 관점 | 증거 | TAKT 전이 판단 |
|---|---|---|
| 시도하지 않음과 판독 실패 분리 | 의료 BCMA 연구에서 미스캔과 작업 우회 관측: https://pmc.ncbi.nlm.nih.gov/articles/PMC11784319/ | 즉시 구조 채택, 의료 수치는 이식 금지 |
| 올바른 위치/소자 매칭과 코드 해독 분리 | HOTA, ByteTrack: https://doi.org/10.1007/s11263-020-01375-2 ; https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/315_ECCV_2022_paper.php | 제한된 bipartite assignment와 UNKNOWN 채택 |
| 개별 물체 추적의 독립 자세 참조 | DeepTag: https://herohuyongtao.github.io/research/publications/deep-tag/ | 각도·거리·오차의 계측 설계 채택 |
| 상위 컨테이너 ID에서 하위 ID를 추론할 때의 조건 | FDA 2023, EPCIS 2.0/2.0.1: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/enhanced-drug-distribution-security-package-level-under-drug-supply-chain-security-act ; https://ref.gs1.org/standards/epcis/archive | 신원 보증의 유효기간과 무결성 조건 채택, 단순 tray ID만으로 release 금지 |
| 판독 신뢰도와 오출하 위험을 따로 보정 | Conformal Risk Control 2024, Learn then Test 2025: https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://doi.org/10.1214/24-aoas1998 | 검증된 조건에서 선택적 승인, 분포 변화 시 재보정 |
| 공개 외부 자료를 이용한 층별 재현시험 | BarBeR, DeepTag, OCEL, 2026 팔레트 실험: https://ditto.ing.unimore.it/barber/ ; https://herohuyongtao.github.io/research/publications/deep-tag/ ; https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://doi.org/10.3390/logistics10110263 | 영상, 좌표, 원장, 정책을 각각 시험; 실제 반도체 성능의 독립 검증은 별도 |

**미확립:** 본 조사에서도 실제 반도체 패키지에 대해 독립 측정한 contrast·module size·각도·거리 조건별 no-read/false-decode 계수와 트레이의 실물 before/after 슬롯별 genealogy 및 감사 원자료를 함께 제공하는 공개 데이터는 not found. 따라서 현 단계의 채택 범위는 모델 구조와 검증 절차까지다. 숫자 정확도를 확보했다는 판단은 보류한다.

## 1. 2021–2026년 발전의 흐름

| 발표 연도 | 연구/기관 및 발표처 | 이번 질문에 중요한 변화 |
|---|---|---|
| 2021 | Luiten, Ošep, Dendorfer, Torr, Geiger, Leal-Taixé, Leibe, International Journal of Computer Vision 129, 548–578 (온라인 2020) | HOTA가 검출과 연계의 성능을 나누어 평가. https://doi.org/10.1007/s11263-020-01375-2 |
| 2021 | Mulac, Mathiesen, Taxis, Granås, BMJ Quality & Safety 30, 1021–1030 | 병원에서 실제 바코드 정책 이탈을 관찰하고 스캔 실패, 라벨 문제, 잘못된 보관 칸을 분리. https://doi.org/10.1136/bmjqs-2021-013223 |
| 2021 | Jessurun, Hunfeld, Van Rosmalen, Van Dijk, Van Den Bemt, International Journal for Quality in Health Care, mzab142 | 자동 단위 투약 및 바코드 도입 전후의 독립 관찰. 비무작위·무대조 비교의 한계가 있음. https://doi.org/10.1093/intqhc/mzab142 |
| 2022 | Liao, Li, Lu, Applied Sciences 12(5), 2291 | 저품질 금속 DPM의 인접 셀 관계를 학습하고 이미지 복원 후 복호화. https://doi.org/10.3390/app12052291 |
| 2022 | Yifu Zhang et al., ECCV, ByteTrack | 낮은 신뢰 검출을 즉시 버리지 않고 이전 트랙에 제한적으로 연결. https://doi.org/10.1007/978-3-031-20047-2_1 |
| 2022 | GS1 EPCIS 2.0.0, 6월 22일 발행 | 컨테이너/개별 자산 관계, 사건 데이터와 정보 교환의 확장. https://ref.gs1.org/standards/epcis/2.0.0/ |
| 2023 | Zhuming Zhang, Hu, Yu, Dai, IEEE TPAMI 45(3), 2931–2944, DeepTag | 독립 플랫폼을 이용한 거리·기울기·오차 측정 및 다중 marker 비교. https://herohuyongtao.github.io/research/publications/deep-tag/ |
| 2023 | 미국 FDA, DSCSA package-level 최종 지침, 8월 | 포장 단위 추적에서 aggregation/inference를 고려하는 체계. https://www.fda.gov/regulatory-information/search-fda-guidance-documents/enhanced-drug-distribution-security-package-level-under-drug-supply-chain-security-act |
| 2024 | Vezzali, Bolelli, Santi, Grana, ICPR, BarBeR | 공개 바코드 영상 주석의 통합, PPE와 심벌별 비교. https://ditto.ing.unimore.it/barber/ |
| 2024 | Berti et al., OCEL 2.0 Specification, arXiv:2403.01975 | 복수 객체와 사건의 관계에 역할을 부여하고 객체 속성의 시간 변화를 기록. https://arxiv.org/abs/2403.01975 |
| 2024 | Angelopoulos, Bates, Fisch, Lei, Schuster, ICLR | 단조 손실의 기대 위험을 제한하는 conformal risk control. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html |
| 2025 | Williams, Kantilal, Man, Blandford, Jani, BMJ Health & Care Informatics | 도입 이후 장기간의 스캔 준수율과 불일치 알림 대응을 관찰. https://doi.org/10.1136/bmjhci-2024-101214 |
| 2025 | Vezzali et al., Engineering Applications of Artificial Intelligence 147, 110259 | 공개 바코드 위치 검출 벤치마크 확대와 재현성 논의. https://doi.org/10.1016/j.engappai.2025.110259 |
| 2025 | Angelopoulos, Bates, Candès, Jordan, Lei, Annals of Applied Statistics 19(2) | Learn then Test가 유한 표본 위험 제어를 다중 가설검정 문제로 정식화. https://doi.org/10.1214/24-aoas1998 |
| 2025 | GS1 EPCIS 2.0.1, 7월 1일; 소매 POS 2D guideline 1.1.0, 12월 | 판본 고정 가능한 이벤트 교환과 2D 심벌 적용별 시험 지침. https://ref.gs1.org/standards/epcis/archive ; https://ref.gs1.org/guidelines/2d-in-retail/1.1.0/ |
| 2026 | Guimier Pingault, Richard, Murison, Sylvoz, Py, Salomez-Ihl, Bedouch, Annales Pharmaceutiques Françaises 84(4), 696–702 | 수술기구 트레이 재구성의 DPM reader 설정을 Taguchi 실험으로 최적화. https://doi.org/10.1016/j.pharma.2026.02.002 |
| 2026 | Huang, Hu, Yu, Sundermeyer, Ilic, Busam, ECCV, XYZ-IBD (공식 프로젝트 명단) | 반사성·가려짐을 가진 실제 산업 부품의 6D 자세 벤치마크. https://xyz-ibd.github.io/ |
| 2026 | Morsalin, Patel, Richard, Gerbsch, Kardel, Logistics 10(11), 263, 11월 3일 | 실제 팔레트 라벨 영상의 OCR와 모의 WMS 대조를 결합, 판독각/거리/크기와 ID 정확도를 별도 평가. https://doi.org/10.3390/logistics10110263 |

위 표는 선정한 연구의 흐름이지 전 분야의 체계적 문헌고찰 또는 2026년 모든 논문의 순위가 아니다. 2026년 자료 중 일부는 출판사 검색 인덱스·초록으로 확인했으며 접근 제한을 아래에 표시한다.

## 2. (a) 공정 경계와 독립 계측: 의료·로봇·소매에서 가져올 것

### 2.1 의료 투약과 트레이 재구성: 계획된 스캔, 실제 스캔, 승인 행위를 구분한다

Mulac et al. (2021)의 두 병동 관찰은 44명의 간호사가 213명의 환자에게 884건의 의약품 투여를 수행하는 과정을 대상으로 했다. Table 2는 환자 단위의 유형별 이탈을 제시한다. 예를 들어 라벨 없음 70, 스캔 실패 26, 라벨 미부착 13, 잘못된 칸에 배치 5, 잘못된 라벨 부착 1이었다. 같은 유형을 한 환자에게 여러 번 관측하더라도 한 번으로 세므로 이 수치를 개별 투약 또는 개별 이동의 실패 확률로 해석할 수 없다. 원자료 위치: Table 2와 그 분모 주석, https://pmc.ncbi.nlm.nih.gov/articles/PMC8606443/ ; 서지: https://pubmed.ncbi.nlm.nih.gov/34285114/ .

Williams et al. (2025)은 영국 한 병원 조직의 5개 병동에서 BCMA 도입 후 16개월의 투약 기록 613,868건을 연구했다. 병동별 약물 스캔 준수율은 5.6–67%, 환자 스캔은 4.6–89%였다. 알림 분석은 한 달이며 낮은 준수율 병동을 제외했다. Table 4에서 586건의 불일치 알림 중 216건이 행동 변경으로 이어졌다. 잘못된 환자 손목밴드 알림 114건 중 93건이 행동 변경으로 이어졌으나, 알림은 실제 오류와 반드시 일치하지 않는다. 임상 관찰에서는 스캔을 시도하지 않고 우회하거나 환자 옆이 아닌 곳에서 스캔하는 사례도 확인했다. 출처 및 Figure 1, Table 3–4: https://doi.org/10.1136/bmjhci-2024-101214 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC11784319/ .

2026년 Guimier Pingault et al.의 수술기구 개별 추적 연구는 Data Matrix 판독 때문에 트레이 재구성 작업이 지연되는 문제를 다뤘다. 2022년 7월~2023년 2월 납품한 13대 Surgiscan 2D Surgical reader가 연구 대상이다. Taguchi 실험 자체는 두 날, 한 작업자와 무작위 선정한 한 reader를 사용했다. 원문 인덱스는 Table 1의 36회 실험 및 penalty를 포함한 평균 판독 소요시간 916 s를 보고한다. reader 설정 수준은 장치 내부값으로 물리 단위가 없으며 916 s는 해당 실험 단위의 시간이지 소자당 cycle time이 아니다. 출처: https://pubmed.ncbi.nlm.nih.gov/41698531/ ; https://doi.org/10.1016/j.pharma.2026.02.002 ; 공개 인덱스 https://www.sciencedirect.com/science/article/pii/S0003450926000271/pdf?md5=3069c5fb4b2c13d8a0c0baba193ed21e&pid=1-s2.0-S0003450926000271-main.pdf . 출판사 전문 직접 접근은 제한되었다. 개별 기구별 판독 등급, 물리 슬롯별 대조 기록, 보정된 조도·각도·불확도: not found.

**전이 제안:** 스캔 로그에만 분모를 두면 정책 우회가 많아질수록 실패가 사라지는 역설이 생길 수 있다. 의료 데이터를 반도체 오류율로 가져오지 않고, 다음 다섯 사건을 독립적으로 계측한다.

| 사건 | 독립 입력 또는 관측 | 단위·분모 | 왜 필요한가 |
|---|---|---|---|
| 예정된 판독 | final test 인계, tray fill recipe, expected trigger ID | 예정 사건 개 | 누락된 시도도 포함 |
| 시도 여부 | 카메라 hardware trigger, 실제 exposure timestamp, timeout | 시도 개/예정 개 | 우회·통신 실패·기계 미작동 구별 |
| 복호화 | 원영상, 반환 payload, decoder version, timeout | no-read/실제 시도, wrong payload/실제 시도 | 광학 관측 |
| 물리 위치 | 독립 위치 카메라/fixture, pick/place/이동 이력 | mm, degree, 슬롯 index | 신원과 위치를 따로 확인 |
| 후속 판단 | HOLD, re-read, reseat, authorized correction, release | 건/예정 출하, s/사건 | 알림 발생과 실제 오류 차단 구분 |

측정 설계 근거: 위 Mulac·Williams·Guimier Pingault 연구. 의료의 사람 중심 우회는 완전 자동화된 라인에서 같은 확률이나 인과로 존재한다고 가정하지 않는다. 트리거 미생성, 수동 override, 설비 통신 단절 등 해당 라인의 실제 원인만 등록한다.

### 2.2 카메라 계측: 실물 X-dimension과 관측 픽셀 해상도 분리

기존 보고서가 정한 ISO 품질 항목을 유지하되, 물리 등급과 decoder 입력을 다음처럼 별도 계약으로 저장한다. 아래는 신규 계측 제안이다.

| 측정량 | 기호, 단위 | 독립 참조와 측정 방법 |
|---|---|---|
| 직접 마킹 대비 | $CC=(\bar R_L-\bar R_D)/\bar R_L$, 분율; 100배 하면 % | 적용되는 29158 판본의 절차를 따르는 반사율 교정 verifier; raw grade와 aperture/조명 구분; 이 식의 두 평균은 그 표준 절차에서 정의한 신호 |
| 일반 이미지의 대비 대용량 | $C_I=(\bar I_L-\bar I_D)/(\bar I_L+\bar I_D)$, 분율 | 생산 영상에서 clipping/배경을 별도 기록; 분모 0이면 invalid. ISO CC와 같은 값이 아님 |
| 물리 모듈 크기 | $X,Y$ (µm/module) | 보정된 현미경/길이 표준으로 grid pitch 측정 |
| 투영된 해상도 | $r_{\min}=\min(r_x,r_y)$ (px/module) | 원영상의 보정 grid/homography로 계산, 소프트웨어 확대 전 해상도도 보존 |
| 자세·조명 | $\theta,\phi,\psi$ (degree), 거리 $z$ (mm), 조명 방향 별도 (degree) | $\theta=0$은 법선 방향. 교정 fixture, encoder, 독립 각도·거리 참조; 노출 ms, 조명 및 편광, 광량 기록 |
| 운동 흐림 | $b=v\tau/r_{\rm phys}$ (module) | $v$는 물체면 상대 속도 mm/s, $\tau$는 노출 s, $r_{\rm phys}=X/1000$ mm/module; 등속·한 축 근사일 때만 |
| 트레이 좌표 | $T_{\rm cam\leftarrow tray}$, 슬롯 중심 $\mathbf m_s$ (mm), tray ID와 layout revision | fiducial/독립 CAD 또는 길이 측정, 원점·축·회전 규약 및 각 슬롯의 실제 점유 참조 |
| 불확도 | $u_C,u_X,u_\theta,u_x,u_y$ (각각 분율, µm, degree, mm) 및 공분산 | 동일 자세 반복뿐 아니라 재장착, reader 재교정, lot 간 반복; 별도 독립 기기와 참조값의 불확도 기록 |

기본 규격의 역할(새로운 규범으로 대체하지 않음): https://www.iso.org/standard/87123.html ; https://www.iso.org/standard/76876.html ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping . 인접 측정 설계 근거: https://jwdai.github.io/Publications/jwdai-TPAMI23.pdf ; https://ditto.ing.unimore.it/barber/ ; https://doi.org/10.3390/logistics10110263 .

기하학적 모델 제안: 카메라와 트레이 변환을 $R,\mathbf t$, 내부 행렬을 $K$로 두면 이상적인 pinhole 관계는

$$
\tilde{\mathbf u}\propto K[R\mid \mathbf t]\tilde{\mathbf x}_{tray}.
$$

$\tilde{\mathbf x}_{tray}$는 mm 좌표의 동차 벡터, $\tilde{\mathbf u}$는 px 좌표의 동차 벡터, $R$은 무차원 회전, $\mathbf t$는 mm 평행이동이다. 렌즈 왜곡 보정 후의 평면 근사에서 기울어진 방향의 $r\simeq r_0|\cos\theta|$ (각도는 삼각함수 입력 시 rad로 변환)만 사용할 수 있다. 이 식은 반사율·shadow·포화 또는 조명에 따른 실제 대비를 계산하지 못한다. 원근 효과가 크면 모듈별 영상 pitch를 직접 측정한다. 로봇 vision 실험 참고: DeepTag Fig. 11–12 및 §5.2, https://jwdai.github.io/Publications/jwdai-TPAMI23.pdf ; Morsalin et al., Eq. (2)와 기하–OCR 분석, https://www.mdpi.com/2305-6290/10/11/263 .

### 2.3 소매에서의 적용별 grade와 내용 검증

GS1의 소매 POS 2D 지침 1.1.0(2025년 12월 승인) §7.2.1/§7.6은 품질 등급과 데이터 구조를 별도로 설명한다. 등급 보고의 예인 1.5/12/660은 종합 등급 1.5점, aperture 참조번호 12(지름 0.30 mm), 파장 660 nm의 조합이다. 이는 반도체 DPM의 허용 기준이 아니라 적용 분야가 품질 판정 조건을 명시하는 좋은 사례다. GS1 DataMatrix 가이드 역시 검증기 시험과 특정 reader의 단순 read 성공을 구별한다. 출처: https://ref.gs1.org/guidelines/2d-in-retail/1.1.0/ ; https://ref.gs1.org/guidelines/datamatrix/ .

**전이:** grade 단독 저장 대신 grade/광학 조건/심벌 판본/물리 payload/정답 ID/목적 슬롯을 연결한다. 소매 GTIN처럼 제품 유형만을 나타내는 식별자는 개별 반도체 serial의 동등물로 사용할 수 없다. 제품 식별 단위가 달라지는 경우 validation을 별도로 한다. 근거: 위 GS1 지침 §4.3–4.4와 SEMI T23 https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain .

## 3. (b) 추천 축약 모델: 관측·신원 연계·행동의 세 층

### 3.1 계획 분모를 포함하는 확률 분해와 선택 편향

다음 식은 Williams et al.과 Mulac et al.의 관측 구분을 옮긴 **본 보고서의 모델 정의**이며 논문의 반도체 계수가 아니다. 예정된 판독 사건 $e$에 대해 $S_e=1$이면 실제 시도, $Y_e=\bot$이면 시도 후 no-read, $Y_e=M_i$이면 실제 마크 $M_i$에 대한 정확한 복호화다. $I_i$는 독립 참조의 정답 ID다. $Z_e$는 조명·모듈 해상도·각도·reader 상태·제품/lot 등 입력, $H_e$는 직전 상태/시도 이력, $V_e$는 설비 availability·작업 모드다.

$$
s=P(S_e=1\mid V_e,H_e),\quad
u=P(Y_e=\bot\mid S_e=1,Z_e,H_e),\quad
w=P(Y_e\ne M_i\mid S_e=1,Y_e\ne\bot,Z_e,H_e).
$$

$$
P(\mathrm{skip})=1-s,\quad P(U)=su,\quad
P(W)=s(1-u)w,\quad P(C)=s(1-u)(1-w).
$$

모든 확률은 예정 사건당 또는 명시된 조건부 시도당 무차원이며 위 네 확률의 합은 1이다. $w$는 비공백 결과에 조건화되어 있다. $P(C)$는 마크 문자열에 대한 정확성이고 $P(Y_e=I_i)$와 다르다. 물리 위치는 이 수식에서 결정되지 않는다.

$$
r_{\rm skip}=\frac{N_{\rm planned}-N_{\rm attempt}}{N_{\rm planned}},\quad
r_{U\mid S}=\frac{N_U}{N_{\rm attempt}},\quad
r_{\rm missing\ evidence}=\frac{N_{\rm planned}-N_{\rm attempt}+N_U}{N_{\rm planned}}.
$$

$N$은 사건 개수이다. 재시도는 별도 attempt ID를 가지고, first-pass 지표에서는 각 예정 사건의 첫 시도만 센다. 이 경우 $N_{\rm attempt}$도 첫 시도를 실행한 예정 사건 수다. 전체 시도율과 first-pass율의 분모를 섞지 않는다. 분모 0은 NA이다. 미실행 스캔도 추적하고, 보류 때문에 관측되지 않은 실제 오류를 자동 정상으로 분류하지 않는다. 실증 근거: https://pmc.ncbi.nlm.nih.gov/articles/PMC8606443/ ; https://doi.org/10.1136/bmjhci-2024-101214 .

저비용 첫 구현은 보정 조건별 빈도표다. 충분한 표본이 있으면 기존 S121의 계층 로짓을 확장한다.

$$
\operatorname{logit}u_e
=\beta^\top \mathbf z_e+\gamma_{reader}+\gamma_{lot}+a_i
$$

$\mathbf z_e$는 단위가 정규화된 대비, $\log(r_{\min}/r_*)$, 각도 함수, blur, 고정패턴 손상 및 조명/decoder mode; $\beta,\gamma,a_i$는 무차원 log-odds 계수. 기울기 계수를 수집하기 전에는 해당 계수를 null로 둔다. 로짓의 단조 방향이 보장되는지도 조건별 검정이 필요하다. 금속 DPM과 OCR에서 decoder와 환경의 상호작용이 관측된 점을 참고한다: https://doi.org/10.3390/app12052291 ; https://doi.org/10.3390/logistics10110263 .

재시도 시 일관되게 실패하는 같은 마크가 존재할 가능성에 대비한다. $u_{ik}$가 k번째 시도의 조건부 실패확률일 때,

$$
P(U_1,\ldots,U_K)=\prod_{k=1}^K P(U_k\mid U_1,\ldots,U_{k-1},Z_{1:k}).
$$

이는 확률의 연쇄법칙이다. 같은 마크에 독립 실패확률 $u$를 매 tick 재추출해 $u^K$를 사용하는 것은 독립성·동일 조건이 성립할 때만 허용된다. 예로 품목별 잠재 난이도 $\pi_i\sim \mathrm{Beta}(a,b)$와 조건부 독립 Bernoulli를 제안하면 동일 조건 반복에서 평균 실패율 $a/(a+b)$, 양의 반복 상관 $1/(a+b+1)$, K회 모두 실패 확률 $B(a+K,b)/B(a,b)$가 된다. $a,b>0$은 무차원 shape, $B$는 beta 함수이며 두 식은 beta 적분으로 유도된다. 같은 물리 마크를 반복 촬영하는 계층적 실험 설계의 근거: DeepTag §5.2의 동일 자세 반복 및 팔레트 OCR 연구의 반복 촬영과 독립 재장착 부족 논의, https://jwdai.github.io/Publications/jwdai-TPAMI23.pdf ; https://www.mdpi.com/2305-6290/10/11/263 . 실제 반도체의 $a,b$와 재시도 전이표: not found.

### 3.2 영상에서의 모듈 신호: ML은 decoder 관측 모델의 옵션이지 표면 물성 모델이 아니다

Liao, Li, Lu(2022), Applied Sciences 12(5), 2291은 저품질 금속 레이저 마크의 인접 모듈 쌍을 분류하고, edge image를 복원해 복호화하는 방법을 시험했다. §6의 200개 테스트 코드와 82,636개 인접 모듈 쌍은 서로 다른 분모이다. Table 4의 코드 인식에서 VGG19 기반 방법은 99.5%, 비교한 Dynamsoft는 전처리 전 51.5%, 전처리 후 78.5%였다고 보고한다. Figure 18의 오모듈 수별 복호화는 해당 실험의 경험적 관계이며 ECC 200 전체의 정정 가능 모듈 개수를 뜻하지 않는다. 출처: https://www.mdpi.com/2076-3417/12/5/2291 ; https://doi.org/10.3390/app12052291 . 데이터 공개 statement는 not applicable이며 독립 grade/각도와 연결된 원영상 다운로드는 not found. 직접 열람 재시도는 429였으므로 출판사 색인에서 확인한 결과로 제한한다.

**전이:** decoder 버전을 교체하거나 전처리 레버를 적용하면 광학 상태가 같은 품목에서 관측확률이 바뀔 수 있도록 모델링한다. 고품질 표면이나 높은 등급을 만들어냈다고 기록하지 않는다. 후보 상태는 frozen raw image를 동일하게 재판독해 평가할 수 있다. 제안 모듈 수준 보조 모델에서 $\hat b_j$는 예상 셀 상태, $b_j$는 독립 심벌의 정답 셀 상태, $n$은 비교 모듈 수로 두고,

$$
r_{\rm cell}=\frac{1}{n}\sum_{j=1}^{n}{\bf1}(\hat b_j\ne b_j).
$$

이는 cell 오류 분율이다. 위치 패턴/데이터 영역/오류정정 코드워드의 위치와 상관이 다르므로, 이를 단순히 독립 Bernoulli 코드 실패확률로 바꾸지 않는다. 정답 payload에서 reference encoder로 생성한 codeword mapping과 실제 decoder 결과로 검증한다. 근거: 위 Liao 연구와 기존 규격 https://www.iso.org/standard/80926.html .

### 3.3 로봇의 위치 오차에서 슬롯 오배정을 유도하되 정상성과 기하 조건을 확인

DeepTag(Zhuming Zhang et al., IEEE TPAMI 2023)와 Cho & Kim(ION GNSS+ 2022, 1338–1349)의 로봇/항법 연구는 거리와 자세 변화 및 카메라 보정으로 인한 위치 오차를 분리하여 분석한다. Cho & Kim의 연구는 영상·보정 공분산과 비선형 추정/unscented transform을 이용해 원거리 marker 자세오차를 모델링했다. 해당 결과를 실제 소형 패키지의 mm 오차나 장비 공차로 이식하지 않는다. 출처: https://herohuyongtao.github.io/research/publications/deep-tag/ ; https://doi.org/10.33012/2022.18318 .

**제안 1: 국소 관측 오차.** 참 슬롯 중심이 $m$ (mm), 실제 관측 좌표가 $y=m+b+\epsilon$ (mm)이고 바이어스 $b$ (mm), $\epsilon\sim\mathcal N(0,\sigma^2)$ (mm²), 슬롯 pitch $p$ (mm)라고 가정한다. 1차원 무한 균일 배열에서 nearest-slot 분류 시

$$
q_{\rm slot}=1-\left[
\Phi\!\left(\frac{p/2-b}{\sigma}\right)
-\Phi\!\left(\frac{-p/2-b}{\sigma}\right)\right].
$$

$\Phi$는 표준정규 CDF, $q_{\rm slot}$은 관측당 슬롯 오분류 확률. 이는 정상적인 기계 적재를 전제로 **관측을 잘못 슬롯에 연결하는** 확률이지 실제 오적재 확률이 아니다. 2축 오차가 독립이고 직사각형 grid 내부라면 $1-(1-q_x)(1-q_y)$로 합친다. tray edge, 불규칙한 pocket, 좌표축 상관, 전역 회전, 다봉 분포, 잘못된 tray ID 또는 변환 revision은 이 식의 유효 범위 밖이다. 좌표 공분산이 있으면 이변량 정규 사각영역 적분 또는 보정된 경험분포로 대체한다. 실제 물리적 place error는 handler의 독립 위치 계측으로 별도 추정해야 한다. 위 수식은 구간 안에 들어오는 정규확률을 빼서 유도한 제안이다.

**제안 2: tray 공통 변환 상태.** $y_j=R_Tm_j+t_T+\epsilon_j$로 두고 $R_T,t_T$를 tray 단위 잠재 오류로 기록한다. 180° 회전이나 잘못된 원점은 여러 슬롯을 동시에 바꾼다. 개별 슬롯 오류를 독립 추출하는 방법만으로는 이런 공통 원인을 표현할 수 없다. 정상 오차는 calibration에서 $\epsilon_j$를 계측하고, 회전·layout mismatch는 별도 범주로 검증한다. 근거: DeepTag의 독립 자세 설정 및 2026 XYZ-IBD의 다중 카메라 참조 설계 https://jwdai.github.io/Publications/jwdai-TPAMI23.pdf ; https://xyz-ibd.github.io/ .

### 3.4 OR 및 다중 객체 추적의 일대일 배정

**확립(수학적 문제):** 최소 가중치 이분 매칭은 관측과 후보의 총 배정 비용을 최소화한다. Crouse(2016), IEEE Transactions on Aerospace and Electronic Systems 52(4), 1679–1696은 직사각형 할당 알고리즘 구현을 다뤘으며 SciPy의 linear_sum_assignment 문서는 직사각형 배정을 지원한다. 출처: https://doi.org/10.1109/TAES.2016.140952 ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html .

**2022 발전:** ByteTrack(Yifu Zhang et al., ECCV)은 낮은 confidence detection을 모두 폐기하지 않고 기존 tracklet과 연결하여 누락을 줄이는 방법을 실험했다. MOT17의 MOTA 80.3, IDF1 77.3, HOTA 63.1(관행적인 0–100 보고 스케일)을 보고했다. 자동차/사람 영상의 값이며 Data Matrix 또는 트레이의 오출하율이 아니다. 출처: https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/315_ECCV_2022_paper.php .

**전이:** 한 판독 프레임 또는 검사 시점에 관측 $j$, 슬롯 $s$의 후보를 만들고, 물리적으로 가능한 연결만 고려한다. $\mathbf y_j$는 관측한 tray 좌표(mm), $\mathbf m_s$는 독립 교정된 슬롯 중심(mm), $\Sigma_j$는 관측–참조 차이의 공분산(mm²), $P_{\rm id}(j,s)$는 payload/사전 신원 정보의 호환 확률(무차원), $P_{\rm hist}(j,s)$는 pick/place 이력 기반 호환 확률(무차원)이다.

$$
c_{js}=\tfrac12(\mathbf y_j-\mathbf m_s)^\top\Sigma_j^{-1}(\mathbf y_j-\mathbf m_s)
-\log P_{\rm id}(j,s)-\log P_{\rm hist}(j,s).
$$

이 비용은 조건부 독립을 단순 가정한 무차원 예시다. $\Sigma$가 후보마다 다르면 Gaussian negative log-likelihood의 log-determinant 항도 필요하다. 동일 관측에서 유도한 ID와 이력을 독립 증거처럼 곱하지 않는다. 확률 대신 보정된 점수를 쓰는 경우 posterior라고 부르지 않는다. 불가능한 쌍은 hard gate로 금지한다. dummy UNKNOWN/EMPTY와 penalty $c_{j0}$을 둔다.

$$
\min_{x}\ \sum_{j,s}c_{js}x_{js}+\sum_jc_{j0}x_{j0},
\quad
\sum_{s}x_{js}+x_{j0}=1,\quad
\sum_jx_{js}\le 1,\quad x_{js},x_{j0}\in\{0,1\}.
$$

$x_{js}$는 무차원 0/1 배정 변수다. UNKNOWN은 관측별로 허용한다. 비어 있는 실제 슬롯은 independent occupancy sensor로 구분하며, 관측 누락은 EMPTY의 증거가 아니다. 최선과 차선의 목적함수 격차가 작으면 보류한다. gap 자체는 오류 확률이 아니다. **ByteTrack에서 전이할 것은 약한 관측의 후보 유지이지 낮은 신뢰도 관측의 출하 승인 권한이 아니다.** 비슷하게 생긴 동일 제품 두 개가 바뀌어 독립 ID 단서가 없다면 배정은 비식별적이다. 잘못된 물리 매핑을 최적화 결과로 수정했다고 주장하면 안 된다.

### 3.5 분모와 시간 연계 지표를 분리: HOTA에서 배운다

Luiten et al. (IJCV 2021) §5 및 식 19–22에서 localization 기준 $\alpha$의 검출 정확도와 연계 정확도를 나누어 계산한다.

$$
DetA_\alpha=\frac{TP}{TP+FN+FP},\quad
AssA_\alpha=\frac{1}{TP}\sum_{c\in TP}A(c),
$$

$$
A(c)=\frac{TPA(c)}{TPA(c)+FNA(c)+FPA(c)},\qquad
HOTA_\alpha=\sqrt{DetA_\alpha AssA_\alpha}.
$$

TP/FN/FP는 참/누락/거짓 검출 수, TPA/FNA/FPA는 참 매칭 $c$가 속하는 GT와 예측 trajectory 사이의 올바른/누락/추가 연결 수이다. 정확한 원 논문 HOTA는 여러 localization threshold에서 계산된다. 출처: https://link.springer.com/article/10.1007/s11263-020-01375-2 .

트레이는 영상 추적과 다른 고정 슬롯 계약이므로 HOTA 자체보다 분해 철학을 채택한다. 다음은 TAKT 지표 제안이다.

| 관측값 | 정의·분모 | 단위 |
|---|---|---|
| $r_{\rm no-read}$ | 첫 실제 시도에서 no-read / 첫 실제 시도 | %, pp |
| $r_{\rm decoded\ wrong}$ | 잘못 복호화한 시도 / 전체 실제 시도, 추가로 non-null 조건부율 | %, ppm |
| $r_{\rm wrong\ slot}$ | 독립 참조상 점유된 슬롯 가운데 장부 또는 추정 ID가 다른 슬롯의 수 / 독립 참조상 점유 슬롯 수; UNKNOWN은 별도 보고하고 불일치에도 포함 | %, pp |
| $r_{\rm phantom}$ | 독립적으로 빈 슬롯에 ID를 기록한 수 / 독립적으로 빈 슬롯 수 | %, pp |
| $r_{\rm trajectory}$ | 예정된 item-transfer 경계들 중 동일 참 ID를 올바르게 연결한 수 / 예정 경계 수(미확인 포함) | %, pp |
| $r_{\rm escape}$ | 잘못된 ID 또는 위치를 가진 채 승인된 실제 품목 수 / 출하 승인된 품목 수 | ppm, % |
| $r_{\rm unsafe\ decision}$ | 잘못 승인한 tray 수 / 전체 예정 검증 tray 수 | %, tray당 확률 |
| $r_{\rm hold}$ | 보류된 tray 수 / 전체 예정 검증 tray 수 | %, tray당 확률 |

모든 집계에 독립 단위, scope, event cutoff를 기록한다. $r_{\rm escape}$와 $r_{\rm unsafe\ decision}$은 각각 승인 품목 조건부와 전체 예정 tray 분모로 서로 바꿔 쓰지 않는다. no-read 0인데 오배정이 있을 수 있고, hold 100%는 잘못 승인이 0인 동시에 생산성을 전혀 충족하지 못할 수 있다. 평균 score를 합격 기준으로 쓰지 않고 반드시 구성 지표와 각 오류 모드를 보여준다. 근거: HOTA의 분해와 BCMA의 행동·알림 구분 https://doi.org/10.1007/s11263-020-01375-2 ; https://doi.org/10.1136/bmjhci-2024-101214 .

## 4. (b) 사건 대조, 운영 위험 및 비용: 의약품 공급망과 통계·OR

### 4.1 트레이 ID만 읽어도 내부 소자가 확인되는가 — FDA/GS1의 조건부 추론

미국 DSCSA의 package-level 추적 최종 지침(FDA 2023)과 관련 법률은 case, pallet, tote 등 상위 포장으로부터 하위 포장 ID를 추론하는 접근을 검토한다. 법률은 내용물을 개별적으로 읽지 않고 추론 가능한 조건과 안전한 절차를 지침의 범위에 포함한다. 이는 반도체에 법적으로 적용되는 규범이 아니다. 근거: https://www.fda.gov/regulatory-information/search-fda-guidance-documents/enhanced-drug-distribution-security-package-level-under-drug-supply-chain-security-act ; https://www.govinfo.gov/content/pkg/USCODE-2023-title21/html/USCODE-2023-title21-chap9-subchapV-partH-sec360eee-1.htm .

GS1 EPCIS 2.0(2022-06-22), 2.0.1(2025-07-01)은 조직 사이 가시성 사건 교환을 위한 규격이다. AggregationEvent는 집계 관계, AssociationEvent는 다른 관계의 표현에 사용할 수 있다. eventTime과 recordTime은 구분되며 recordTime은 저장소 기록 시간이다. errorDeclaration 및 정정 사건 예제는 앞서 기록한 오류를 감사할 수 있게 한다. 원 규격·예제 위치: https://ref.gs1.org/standards/epcis/archive ; https://ref.gs1.org/epcis/AggregationEvent ; https://ref.gs1.org/epcis/AssociationEvent ; https://ref.gs1.org/docs/epcis/2.0.0/examples/ ; https://epcisworkbench.gs1.org/ui/faq .

**전이 제안:** 트레이 $T$의 내부 ID 목록을 직접 확인한 시점 $t_0$에서 confidence 상태를 VERIFIED로 기록한다. 이후 개봉, 개별 이동, 잘못된 tray orientation, 승인되지 않은 수동 override, 로그 누락 또는 seal/신뢰 조건 위반이 발생하면 적절한 scope를 UNVERIFIED로 전환한다. 상위 tray ID는 현재 content와 order를 단독으로 증명하지 못한다.

$$
B_t(T)=\operatorname{fold}(B_0(T),E_{1:t}^{\rm valid}),
$$

여기서 $B_t$는 장부 매핑, $E$는 타임스탬프·사건 ID·source/target·역할·revision을 포함한 기록이다. 독립 참조의 실제 매핑 $A_t$는 물리 사건을 따라 따로 진행한다. append-only 대조 원장은 과거 기록을 침묵 속에 덮어쓰지 않는다. 정정의 대상 사건, 이유, 승인자, 관측 근거를 유지한다. 같은 event ID를 재수신해도 두 번 이동시키지 않는다. 물리와 장부의 시간 불일치 지표는

$$
L_e=t^{record}_e-t^{event}_e\quad [s]
$$

로 저장한다. 이 지연은 측정된 시각 차이로서 센서 timestamp와 business event timestamp를 섞지 않으며 시계 동기화 불확도를 기록한다. 최종 승인 직전 pending transaction이 있으면 별도 상태로 보류한다. 위의 원장 전이는 제안이고 EPCIS가 내부 반도체 슬롯 좌표계나 오류율까지 정한다고 주장하지 않는다.

### 4.2 프로세스 마이닝: 한 사건에 item, slot, tray, handler를 같이 연결

Berti et al.(2024), OCEL 2.0 Specification, arXiv:2403.01975는 여러 객체에 연결된 이벤트, 시간에 따라 변하는 객체 속성, event-to-object/object-to-object 관계의 qualifier를 표현한다. 객체가 관련된 사건을 한 개의 order ID로 단순 평탄화하는 대신 역할을 구분할 수 있다. 공식 metamodel: https://www.ocel-standard.org/ ; 논문: https://arxiv.org/abs/2403.01975 .

Knopp·Graves의 공개 Logistics 예제는 14개 event type, 7개 object type, 35,761개 사건, 14,013개 객체의 **시뮬레이션 생성 데이터**와 colored Petri net을 제공한다. 공개 사이트의 Artifacts > Event Log > General Properties, Object Relationships와 Simulation Model 위치에 설명이 있다. https://www.ocel-standard.org/event-logs/simulations/logistics/ ; 데이터 DOI https://doi.org/10.5281/zenodo.8289899 . Inventory Management 예제 역시 생성된 SQLite 원장과 OCEL JSON/XML/CSV 등을 제공하는 합성 자료다: https://www.ocel-standard.org/event-logs/simulations/invent_manag/ .

**전이:** MarkAttempt, ReadAttempt, Pick, Place, MapCommit, Compare, Hold, Correct, Release를 각각 단일 사건으로 정의하되 대상 객체의 qualifier를 sourceSlot, targetSlot, item, readPoint, operator/handler, beforeRevision, afterRevision 등으로 명시한다. 이를 통해 conformance 검사에서 순서, 무허가 release, 중복 commit, missing event를 식별한다. 로그만으로 실물 상태를 재구성하려는 순환 검증을 피하기 위해 independentAuditRef를 연결한다. 합성 Logistics 원장은 로그 변환·재생 기능의 검증에는 쓸 수 있지만 실제 반도체 오배정률의 보정에는 사용할 수 없다.

### 4.3 위험 제어: 검증기 grade threshold와 신원 승인 threshold를 다르게 운영

Angelopoulos, Bates, Fisch, Lei, Schuster(ICLR 2024), Conformal Risk Control은 유계 단조 손실에 대해 교환가능한 보정 및 새 데이터의 기대 손실을 통제하는 방법을 제시했다. 위험 함수의 목표값은 응용 측에서 정한다. 출처: https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html .

전이 제안: $n$개 독립 tray 또는 교환가능한 lot 단위 보정 자료에서 승인 정책의 보수성 $\lambda$가 커질수록 승인 집합이 축소되는 가족을 정한다. $L_j(\lambda)\in[0,B]$는 잘못 승인한 tray의 지시변수(예를 들어 $B=1$) 등 고정된 유계 손실, $\hat R_n(\lambda)=\sum_jL_j(\lambda)/n$은 보정 평균 손실이다. 단조성 및 논문의 다른 조건을 만족하면 CRC의 보정 형태는

$$
\hat\lambda=\inf\{\lambda:(n\hat R_n(\lambda)+B)/(n+1)\le\alpha\}.
$$

여기서 $\alpha$는 사용자가 사전 지정하는 무차원 기대 위험 상한이다. 이는 marginal expected loss에 대한 결과이지 모든 제품, 모든 lot, 모든 시간대에 동일한 최대 위험을 보증하지 않는다. 보류 비율이 증가하면 잘못 승인/전체 tray는 감소할 수 있지만 잘못 승인/승인 tray의 조건부 위험이 반드시 단조인 것은 아니다. 후자는 CRC 식을 그대로 사용하지 않는다. 소자별 자료를 동일 tray에서 대량 뽑아 독립 tray 수처럼 계산하지 않는다. 제품군 변경, reader 교체, 새로운 표면·조명, 좌표 변환 오류에서 교환가능성이 무너지면 별도 검증한다. 논문 원문: https://openreview.net/pdf/482dcb57a6da0d60fce0a3b533b80bcbe99b03f6.pdf ; 공식 발표 페이지와 저자 요약: https://research.google/pubs/conformal-risk-control/ .

Angelopoulos, Bates, Candès, Jordan, Lei(Annals of Applied Statistics 2025), Learn then Test는 후보 정책의 위험을 다중 가설검정으로 다루는 방법을 제안했다. 예를 들어 후보 임계치 집합 $\Lambda$에서 $H_\lambda:R(\lambda)>\alpha$라는 위험 미충족 가설을 검사한다. 제안의 단순 구현은 독립 tray의 이항 손실을 사용하고, 허용 실패 확률 기준에 대한 일측 검정 및 다중성 보정으로 안전하다고 판정된 후보만 선택한다. 조건부 escape율은 표본과 분모 정의를 별도 확정한다. 단일 최적 임계치를 데이터로 고른 뒤 같은 자료에서 유의수준을 계산하는 방법을 피한다. 원 논문: https://doi.org/10.1214/24-aoas1998 ; 저자 기관 요약과 재현 코드 안내: https://gsbpreserve.stanford.edu/view/32366/learn-then-test-calibrating-predictive-algorithms-achieve-risk-control .

**미확립:** 이 두 이론의 응용은 모델이 미측정 실제 identity를 새로 알아낸다는 뜻이 아니다. 반도체 tray 출하에 이 기법을 사용하여 검증한 공개 실적은 not found. 안전/추적성 제약 위반은 최적화 비용의 일반 항목처럼 임의 trade-off하지 않는다.

### 4.4 경제학/OR: 확인, 보류, 재판독의 비용과 오류 위험을 분리

실제 수술기구 트레이 reader의 느린 동작이 작업 흐름에 영향을 주는 연구(Guimier Pingault et al., 2026) 및 병원 준수율·알림의 연구(Williams et al., 2025)에서 판독 기술의 사용과 작업 비용을 따로 고려할 필요성을 얻는다. 출처: https://doi.org/10.1016/j.pharma.2026.02.002 ; https://doi.org/10.1136/bmjhci-2024-101214 .

**제안하는 결정 모형**은 모든 비용을 동일 화폐 단위 또는 동일한 프로젝트 비용 단위로 변환한 뒤 제약 최적화한다.

$$
\min_\pi E_\pi[c_t T+c_rN_r+c_hN_h+c_aN_a+c_qN_q+c_eN_e],
\quad
P_\pi(\mathrm{unsafe\ release})\le\alpha,\quad
\mathrm{invariants}=true.
$$

$T$는 총 추가 처리시간(s), $c_t$는 비용/s, $N_r$은 재판독 수(회), $N_h$는 보류 tray 수(개), $N_a$는 독립 감사 수(회), $N_q$는 재작업 또는 폐기 품목 수(개), $N_e$는 실제 escape 품목 수(개), 각각의 $c$는 해당 분모당 비용이다. $c_e$가 추정 불가하거나 경제적 손실 이외의 추적성 요구가 있으면 비용 대신 hard constraint로 처리한다. 같은 처리비용의 이중 계상을 방지하기 위해 $c_r$ 등은 $c_tT$에 포함하지 않은 증분 비용으로 정의한다. $\alpha$와 비용표는 고객/운영자가 결과를 보기 전에 정해야 하며 실제 값 not found. 재판독은 조명이나 자세가 바뀌는 조건에서 예상 위험 감소를 평가하고, 모호한 association에는 독립 위치/ID 참조를 우선한다. 이 목적함수는 본 연구의 결정 모델로서 위 의료 연구가 특정 최적 비용계수를 제공한 것은 아니다.

## 5. (c) 공개 수치와 운전 영역: 전용할 수 있는 계수인가?

### 5.1 직접 수치가 있는 인접 실험

| 연구·측정 대상 | 보고 수치 및 분모 | 조건·원문 위치 | 이식 금지/이식 가능 |
|---|---|---|---|
| Vezzali et al., ICPR 2024 / EAAI 2025, BarBeR | 8,748 이미지, 9,818 주석 객체 중 2D 1,756; 2D PPE 1.21–71.1 px/element | 12개 공개 자료를 통합한 Dataset > Features 표 및 JSON 구조. https://ditto.ing.unimore.it/barber/ ; https://doi.org/10.1016/j.engappai.2025.110259 | 혼합 심벌 데이터의 범위이며 DM 전용 최저 해독 해상도 아님; 위치 검출/문자열 대조와 PPE 별 검증 방법만 이식 |
| Liao et al., Applied Sciences 2022 | 200개 코드, 82,636 모듈쌍, 특정 decoder 코드 인식 51.5–99.5% 사이 | 금속 레이저 mark 스마트폰 저품질 이미지, §6 Table 3–4 및 Fig. 18. https://doi.org/10.3390/app12052291 | 동일 마크에 decoder를 바꾸는 레버; 양산 반도체 no-read율로 전용 금지 |
| Zhuming Zhang et al., IEEE TPAMI 2023 DeepTag | 새 데이터: 거리 10–100 cm, 기울기 0–75°, 100 영상/자세, 1280×960, 고정 노출 20 ms | §5.2, Fig. 11–12, Normal 조건 ≤50 cm 및 ≤60°, 나머지 Difficult. https://jwdai.github.io/Publications/jwdai-TPAMI23.pdf | 독립 자세 단계와 관측 조건을 구분; cm 범위를 반도체 reader 운전 창으로 전용 금지 |
| 같은 DeepTag, 별도의 Yu dataset | AprilTag 36h11 기존 방법 위치 error 1.402 mm, jitter 0.074 mm; DeepTag error 0.609 mm, jitter 0.034 mm | Table 1, p. 2940; 프로그래머블 로봇 팔, 거의 정면인 별도 자료. https://jwdai.github.io/Publications/jwdai-TPAMI23.pdf | error와 jitter의 차이, 참조 동작 필요; 어느 값도 트레이 $\sigma$가 아님 |
| Mulac et al., BMJ QS 2021 | 스캔 실패 26, 잘못된 칸 5, 라벨 잘못 부착 1 | 관찰 213 환자, 환자별 유형 집계, Table 2. https://pmc.ncbi.nlm.nih.gov/articles/PMC8606443/ | 오류 유형 참고. 분모가 이동 수가 아니므로 슬롯 오배정률 환산 불가 |
| Jessurun et al., IJQHC 2021 | 하나 이상 투약 오류: 도입 전 291/1490, 후 258/1630, 조정 OR 0.70 (95% CI 0.51–0.96) | 6개 병동, 2018–2020, 무대조 전후 관찰, Table 3. https://pmc.ncbi.nlm.nih.gov/articles/PMC8678992/ | 효과 추정 시 독립 관측·군집 고려; 개별 기술의 인과 및 반도체 개선량으로 전용 금지 |
| Williams et al., BMJ HCI 2025 | 병동별 약물 스캔율 5.6–67%, 행동 변경 216/586 알림 | 5개 병동 16개월, mismatch 분석 별도 한 달, Fig. 1/Table 4. https://doi.org/10.1136/bmjhci-2024-101214 | 시도/알림/행동 분해; 자동 라인 확률 아님 |
| Guimier Pingault et al., Ann Pharm Fr 2026 | 13 reader 대상, 한 reader Taguchi 36회, 평균 916 s(실험 단위, penalty 포함) | Table 1과 Methods/Results 인덱스. https://doi.org/10.1016/j.pharma.2026.02.002 | 장치 설정 실험·작업시간 측정 방법만 전이 |
| Huang et al., ECCV 2026 XYZ-IBD | 15 산업 부품 유형, 크기 5–30 cm, 75 scene, 약 22k 영상, 91k 6D pose annotation | 공식 데이터 설명, 반사성 부품·가려짐·다중 카메라. https://xyz-ibd.github.io/ | 기하 관측 도전 세트; serial 식별 및 pocket reconciliation 아님 |
| Morsalin et al., Logistics 2026 | 12–16 pt, 1.00–1.50 m, 0–60°의 factorial 108 영상; 별도 정면 판독 120건 중 exact 97건(80.8%) vs Tesseract 45건(37.5%) | 실제 물류 라벨, Ava robot camera, 모의 WMS. §2.8, §3.5 Table 5. https://doi.org/10.3390/logistics10110263 | 해상도·거리·각도 상호작용, 독립 identifier 정확도; OCR 글자 크기를 DM 모듈 크기로 바꿔 쓰지 않음 |

### 5.2 2026 물류 실험의 대조 판독 결과가 주는 구체적인 교훈

Morsalin et al. (2026-11-03, Logistics 10(11), 263)의 별도 정면 검증은 2025-11-04에 24개 영상에서 120개의 serial 판독을 수집했다고 한다. 글자 크기 14 pt에서 1.25 m는 18/18 exact, 1.50 m는 8/18 exact; 16 pt에서 1.50 m는 12/12였다. 이 값은 Table 5의 조건별 비교이며, 108영상 factorial 실험과 분모가 다르다. 같은 자료로 88.5%의 confidence 기준을 보정하여 Table 7의 운전 영역을 제시했다. Table 5 정답 검증은 0°였으므로 각도를 포함한 전체 envelope의 독립 검증으로 볼 수 없다. 저자들은 동일 pose와 인쇄 label의 반복 촬영으로 독립적인 재장착 반복이 부족하다고 지적했다. 출처: https://www.mdpi.com/2305-6290/10/11/263 ; https://doi.org/10.3390/logistics10110263 .

WMS와 대조한 실험에서 등록된 label 84건 중 70건이 승인되고 14건이 거절되었으며, 미등록 label 36건은 모두 거절됐다. 잘못 읽은 23건이 우연히 다른 유효 serial에 해당하지 않았다. 저자 보고 미등록 label 거짓 승인 0/36의 exact 95% 상한은 9.7%였다(양측 exact 구간의 상단). 실제 주문/슬롯에 대한 배정 확인은 연구의 향후 작업이다. 원문 §3.5 및 WMS validation, §4.4, 보충 Table S1: https://www.mdpi.com/2305-6290/10/11/263 ; https://www.mdpi.com/article/10.3390/logistics10110263/s1 . 보충표 파일 자체는 이번 조사에서 다운로드하지 않았고, 108개 원영상 및 신뢰도는 저자 요청 조건이라는 공개 statement를 확인했다.

**우리에게 중요한 반례:** payload가 등록된 ID인지 확인하는 집합 membership 검사와, 지금 슬롯에 들어가야 할 정확한 개별 ID인지 검사하는 것은 다른 술어다.

$$
g_1={\bf1}(\hat I\in\mathcal I_{\rm registered}),\qquad
g_2={\bf1}(\hat I=I_{\rm expected}(T,s)).
$$

$g_1,g_2$는 무차원 0/1, $\hat I$는 관측 ID, $\mathcal I$는 등록 ID 집합, $I_{\rm expected}$는 명시된 주문/트레이/슬롯 계획에 근거한 ID다. $g_1=1$이 $g_2=1$을 보장하지 않는다. $g_2$ 또한 실제 물체와 라벨이 독립적으로 일치한다는 확인 없이 true identity의 증거가 되지 않는다. 따라서 WMS의 0/36을 반도체 tray 오출하율 0으로 해석하지 않는다.

### 5.3 필요한 계수의 발견 여부와 적용 창

| 모델 항목 | 단위·조건 | 공개 반도체 독립계수 및 판정 |
|---|---|---|
| $s$ 시도 실행 확률 | 예정 trigger당; 모드·reader availability·override별 | not found. 의료 준수율은 구조 참고만 |
| $u,w$ 조건부 실패/잘못 복호화 | 실제 attempt 및 non-null attempt당; $CC,r,\theta,z$와 reader version별 | not found. 기존 일반 조사와 이번 인접 연구는 다른 분모/표면 |
| $\beta_C,\beta_r,\beta_\theta$ 등 | 사전 정규화된 입력당 log-odds | not found. 등급 기준을 로짓계수로 치환 금지 |
| $a,b$ 또는 $\operatorname{Cov}(U_{i1},U_{i2})$ | 같은 물리 mark의 반복 자료 | not found. 반복촬영 영상 수를 독립 개별품 수로 세지 않음 |
| $b_x,b_y,\Sigma$ | mm, mm²; 독립 grid/fixture에서 재장착 포함 | not found. DeepTag error/jitter는 외부 mm 스케일 사례 |
| $p_{\rm misplace},p_{\rm swap}$ | 참 이동 사건당 | not found. 의료의 환자별 발생 건수는 변환 불가 |
| $p_{\rm missed\ commit},p_{\rm wrong\ transform}$ | 실제 기록 또는 tray 전환 사건당 | not found. GS1·OCEL은 정보 표현 체계 |
| $P(\mathrm{unsafe}\mid\mathrm{released})$ | 실제 승인 품목 또는 tray당; 단위 명시 | not found. 모의 WMS의 0/36은 대체 불가 |
| $u_{CC},u_X,u_\theta,u_{\rm pose}$ | pp, µm, degree, mm; 교정·반복·재장착 포함 | 우리 부품/검증기/handler 조합에 대한 공개 값 not found |
| 시간·재시도·폐기·감사의 경제 계수 | s/사건, 비용/회 또는 비용/품목 | not found. 수술기구 실험의 916 s 단위를 개별품에 전용 금지 |

운전 창 $\mathcal D$를 단일 X 또는 grade 하한으로 선언하지 않는다. **제안:** $\mathcal D$를 제품 표면, mark 방식, 광원/편광/노출, decoder version, 물리 모듈 크기, 실제 px/module, 각도, 거리, blur, 고정패턴 상태, tray layout·좌표 transform revision, handler recipe가 함께 보정/검증된 조합의 집합으로 정의한다. 외삽이면 OOD, 다른 recipe의 coefficient를 자동 공유하지 않는다. 반복성은 높은데 위치 바이어스가 큰 경우나 high confidence인데 wrong payload가 나온 경우를 따로 보류한다. 근거: https://jwdai.github.io/Publications/jwdai-TPAMI23.pdf ; https://doi.org/10.3390/app12052291 ; https://doi.org/10.3390/logistics10110263 ; https://ditto.ing.unimore.it/barber/ .

## 6. (d) 공개 grade·원자료·tray 대조 기록과 증거 수준

### 6.1 신규로 찾은 verifier grade 사례

OMRON Barcode Verifier Technical Guide의 Examples of defect detected using barcode verification, 인쇄 페이지 13–14에는 LVS의 예시 grading 화면과 결함 셀 분석 화면이 있다. 아래는 표준 요구값이 아니라 공급자 기술 가이드가 보여준 예시이다.

| 위치 | 심벌·조건 및 예시 결과 | 증거 한계 |
|---|---|---|
| p. 13, Example 2 — Cell contrast is low | QR, overall 1.5/16/660, cell 31.6 mil, decode PASS, contrast 29%로 1.5점 | 일반 인쇄 심벌 예시(ISO/IEC 15415), 반도체 DPM grade가 아님 |
| p. 14, Example 3 — A barcode is partially flawed | Data Matrix DPM, overall DPM1.3/28/660/D, CC 65%로 4.0점, unused EC 29%로 1.3점 | ISO/IEC 29158 예시 화면, 장치 교정 성적서/실물별 uncertainty/전체 raw pixel matrix not found |

출처: https://www.omron-ap.com/data_pdf/mnu/q341-e1-02_lvs.pdf . 발행 연도 명확히 확인 not found. PDF 본문 및 화면 설명을 확인했으나 원격 screenshot 요청은 cache miss로 실패하였다. 이 사례는 품질 값 간 우선순위 및 grade 보고 문자열을 파싱하는 참고 자료이며 독립적으로 검증한 생산 grade 표본은 아니다. 계측기 인증·표준불확도까지 갖춘 새 인접 산업의 paired grade–reader 성적서: not found. 기존 보고서의 Axicon 성적서/레이저 DOE와 중복 인용하지 않는다.

GS1 2D barcode verification guideline은 검사 전에 품질 수용 기준 및 표본 계획을 정하도록 하는 실무 참고 자료다. 지침의 grade 표는 검사 규격값이지 관측 grade 원자료가 아니다. 출처: https://ref.gs1.org/guidelines/barcode-verification/2D/ .

### 6.2 자료 등록 후보: 어느 층을 시험할 수 있는지 명확히 표시

| 공개 자료 | raw 위치, 입력·정답 | 계측 불확도/접근성/증거 종류 |
|---|---|---|
| BarBeR, Vezzali et al. 2024/2025 | https://ditto.ing.unimore.it/barber/ 의 Features, Dataset Structure, Download; JPG와 VGG JSON, polygon·type·PPE·encoded string | 다운로드 계정 필요. 개별 DM grade, 교정 uncertainty, tray history not found. 바코드 localization/payload 시험 후보 |
| Dynamsoft 공개 데이터 저장소(공급자 benchmark, 일부 2025 표기) | https://github.com/Dynamsoft/datasets-from-dynamsoft ; skewed-datamatrix 42 이미지/JSON; video-based-testing의 wide_to_close_datamatrix_1080p, batch_datamatrix_1080p 및 frame CSV | 저장소 README 공개; 실제 각도 degree·물리 X·grade·독립 측정 uncertainty not found. 원본 영상/annotation 자체를 이번에 다운로드하지 않음 |
| DeepTag, Zhuming Zhang et al. 2023 | https://herohuyongtao.github.io/research/publications/deep-tag/ 의 Dataset, camera parameter TXT, readme 및 다운로드; 논문 §5.2, Table 1–2, Fig. 11–12: https://jwdai.github.io/Publications/jwdai-TPAMI23.pdf | 자료 크기 104.0 G(공식 표기), 별도 noise 38.5 G 및 motion blur 3.9 G; 공개 링크지만 이번 다운로드·재실행은 하지 않음. 플랫폼/카메라 독립 참조의 전체 표준불확도 not found; error/jitter는 관측 성능이지 기기 uncertainty와 동일하지 않음 |
| 2026 XYZ-IBD, Huang et al. | https://xyz-ibd.github.io/ 의 Download > Validation Data, Testing Data, Object Models; https://bop.felk.cvut.cz/datasets/ | mm급 주석이라고 보고, 개별 참 pose의 독립 불확도 certificate not found. 실제 반사 부품 자세 검증용, serial·tray map 미포함. CC BY-NC-SA 4.0(BOP 안내)이며 상용 배포 전 라이선스 확인 |
| 의료 BCMA 관측, Mulac 2021 / Williams 2025 | Table 2: https://pmc.ncbi.nlm.nih.gov/articles/PMC8606443/ ; Figure 1/Table 4: https://pmc.ncbi.nlm.nih.gov/articles/PMC11784319/ | 유형별 집계와 알림 대조. 개별 환자/기구/슬롯 원로그·물리 계측 불확도 not found. 독립 관찰의 분모·오류 범주를 설계할 근거 |
| 수술기구 트레이 DPM reader 실험 2026 | https://doi.org/10.1016/j.pharma.2026.02.002 ; Table 1의 공개 인덱스, https://pubmed.ncbi.nlm.nih.gov/41698531/ | 실제 트레이 재구성 작업에 직접 유사. 개별 원기구 ID와 슬롯별 before/after 대조표, 독립 verifier grade·uncertainty not found. 출판사 전문 접근 제한 |
| 팔레트 OCR & WMS 2026 | https://www.mdpi.com/2305-6290/10/11/263 의 Table 5, Table 7, 검증 결과 §3.5; per-image Supplementary Table S1 링크 https://www.mdpi.com/article/10.3390/logistics10110263/s1 | 120 serial 대조, 실험실 모의 WMS; 108 원영상은 요청 기반. 실제 위치 truth/시계·각도 불확도, 산업 운전 중 tray audit not found. 이 조사에서 보충표 직접 열람/재분석하지 않음 |
| GS1 EPCIS 2.0 | https://ref.gs1.org/docs/epcis/2.0.0/examples/ 의 aggregation_event.xml, association_event_examples.xml, error_declaration_and_corrective_event.jsonld/xml | 비규범 예제, 실물 검사 기록 아님; schema/정정/replay 테스트 |
| OCEL Logistics·Inventory | https://doi.org/10.5281/zenodo.8289899 ; https://www.ocel-standard.org/event-logs/simulations/logistics/ ; https://www.ocel-standard.org/event-logs/simulations/invent_manag/ | 합성 event logs/CPN/SQLite. 진짜 이동오류나 계측 불확도 없음. 로그 어댑터 및 객체 관계 replay만 검증 |
| 실제 반도체/인접 산업의 공개 paired tray reconciliation | item-level truth ID, 독립 pocket position, 물리 변경 전후 시각, 장부 revision, read attempt/grade, 보정 성적서 동시 제공 | **not found** |

### 6.3 독립 참조를 갖는 로봇 기하 데이터가 주는 검증 방식

XYZ-IBD의 2025 공개 preprint(저자 명단은 이후 공식 ECCV 페이지와 다름)는 anti-reflective spray와 다중 시점 depth fusion을 이용해 반사 물체의 참 pose annotation을 준비하는 방식을 설명한다. 출처: https://arxiv.org/abs/2506.00599 ; 2026 공식 페이지 https://xyz-ibd.github.io/ . 이 방식에서 중요한 점은 **생산 관측과 별도 참조로 측정하는 것**이다. 반도체 제품을 실제 표면과 다르게 도포하여 생산 reader의 판독 성능을 시험하자는 뜻은 아니다. 독립 참조 검사용 치구·별도 광학계·상류 독립 ID처럼 실제 시험에 영향을 주지 않는 참조 수단을 택한다. grade·위치 참조의 불확도와 생산 decoder score를 혼동하지 않는다.

## 7. (e) 결과를 보기 전에 정의하는 홀드아웃 검증 — H-S121-ADJ

### 7.1 외부 자료 시험과 반도체 독립 정확도 시험을 분리

- H-EXT-OPT: BarBeR/Dynamsoft의 DM 부분집합에서 이미지를 source dataset/물리 mark/영상 sequence 단위로 분할. 동일 영상의 연속 프레임을 train/test로 무작위 분할하지 않는다. 예측값은 코드 localization, non-null, exact payload, 처리시간이다. grade나 보정된 물리 각도가 없는 파일은 그 특성 회귀에 사용하지 않는다. 근거: https://ditto.ing.unimore.it/barber/ ; https://github.com/Dynamsoft/datasets-from-dynamsoft .
- H-EXT-POSE: DeepTag의 하나의 marker/거리·기울기 조건 또는 별도 recording을 통째로 보류하여 독립 stage의 상대 이동과 예측 pose를 비교한다. 위치 오차 mm, 각도 오차 degree, detection recall/precision을 따로 측정한다. AprilTag 자료를 Data Matrix decode 정확도의 검증으로 채택하지 않는다. https://herohuyongtao.github.io/research/publications/deep-tag/ .
- H-EXT-LOG: GS1의 correction 예제 및 OCEL Logistics를 이용해 변환/replay/중복 사건을 시험한다. 실제 소자 물리 일치의 독립 실측으로 계산하지 않는다. https://ref.gs1.org/docs/epcis/2.0.0/examples/ ; https://doi.org/10.5281/zenodo.8289899 .
- H-PHYS: 실제 semiconductor package의 독립 verifier, 생산 reader, handler, tray 및 독립 위치/ID 감사가 모두 필요한 새 실험. 실제 입력 파일과 결과는 not found. 본 절의 절차는 사전 등록용 제안이며 실행 결과를 주장하지 않는다.

### 7.2 구체적인 시간 이력과 예측 계약

제안 시험 H-S121-ADJ-01은 독립 생산 lot 및 이전에 학습하지 않은 tray batch를 사용한다. 시험용 4×4 tray를 예시로 두며, 실제 tray 치수/pitch/개수는 현장 도면·실측으로 대체한다. 아래 t=0,1,…는 실제 s가 아닌 순서 index다. 각 사건의 실제 시간은 s 단위 timestamp와 함께 입력한다. 실제 제품을 위험하게 출하하지 않는 격리된 테스트 환경에서만 의도적인 오류 검증을 한다.

| 시점 | 사전에 공개할 입력 이력 | 모델의 동결 예측 | 결과를 본 뒤 개봉할 독립 정답 |
|---|---|---|---|
| t0 | lot/제품/mark recipe, 목표 ID와 tray layout, 교정 상태 | 예상 mark 관측 상태와 대상 목록 | 독립 verifier CC·MR·grade·X/Y, 독립 실제 마크 내용 |
| t1 | 정상 조명·정면 pose, 첫 스캔 예정 사건 목록 | 예정 수/실제 시도 확률, no-read 및 wrong-read 기대 건수 | 카메라 trigger/exposure와 timeout 원로그, 독립 payload |
| t2 | 미리 선정한 기울기/거리/조명 변화, 동일 마크의 재판독 명령 | 조건부 재시도 실패, 독립 첫 시도 대비 변화량 | 별도 각도계/참조, 실제 각 attempt 결과 |
| t3 | 정상 이송 명령, target tray/slot, 실제 명령 시각과 handler mode | 실제 이동 오류 및 기록 오류 분포, 예상 처리시간 | 별도 위치/ID 감사, physical completion timestamp, map revision |
| t4 | 일부 관측 누락/지연·중복 기록 조건 또는 통신 장애 시험 계획 | candidate/UNKNOWN 분포, 기대 기록 지연·보류 | 독립 사건 이력, 보류 시점의 실제 매핑 |
| t5 | tray의 자세 변화 또는 인접 소자 혼동이 가능한 시나리오(예: 서로 비슷한 외관) | 오배정 기대 건수, assignment gap 및 mismatch detection | 독립 재장착 좌표 측정, 소자별 참 ID와 슬롯 |
| t6 | frozen threshold, 정상/예외 승인 규칙, 추가 감사 명령 | 승인/보류/재판독·재작업 시간 및 기대 escape | 최종 independent audit, 승인 및 정정 사건, 전체 정답 map |

두 가지 별도 trial을 둔다. 구조 시험은 알려진 물리 swap·잘못된 장부 입력을 명시적으로 주입하여 보존식과 탐지/정정이 제대로 작동하는지 확인한다. 확률 성능 시험은 물리 오류 결과 자체를 모델 입력으로 넘기지 않고, 사전 명령·환경·기기 상태만 제공한다. 독립 감사 결과는 평가 시 개봉한다. 이 구별은 합성 로그/기하 참조와 실제 조작 모델이 다르다는 위 GS1/OCEL/DeepTag 자료에서 얻은 설계 제안이다.

### 7.3 오차 정의와 불확도

| 관측 | 예측 및 측정의 비교 | 오차 단위 |
|---|---|---|
| 대비 | $100(\hat{CC}-CC)$ | pp |
| 물리 module | $\hat X-X$, $\hat Y-Y$ | µm/module |
| 이미지 해상도 | $\hat r-r$ | px/module |
| 자세/위치 | 각도 차이 및 $\|\hat{\mathbf m}-\mathbf m\|_2$ | degree, mm |
| grade | $\hat G-G$ 및 사전 grade 경계에서의 판정 오류 수 | grade point, 건 |
| no-read | $\hat N_U=\sum_e s_eu_e$; $\hat N_U-N_U$ | 예정 사건 수 기준 건, 또는 pp |
| wrong payload | $\sum_e s_e(1-u_e)w_e-N_W$ | 건, 시도당 ppm 별도 |
| 기록 지연 | $\hat L_e-L_e$ | s |
| tray map | $\sum_{s\in S}{\bf1}(\hat A(s)\ne A(s))$; EMPTY/UNKNOWN 명시 | 슬롯 개 |
| 신원 continuity | 독립 참조의 연결 성공 및 switch count 비교 | 경계 개, pp |
| 승인 오류 | 독립 감사에 의한 unsafe release 수, 승인 분모 및 전체 예정 분모 | 품목 ppm, tray %, 건 |
| 작업 시간 | $|\hat T-T|$ 및 반복 trial RMSE | s/tray |

합계는 사전 고정한 예정 사건 집합에서만 산출한다. 평균 및 상관을 고려한 prediction interval을 함께 기록한다. 표준불확도 $u(\cdot)$는 기기의 교정 성적서, 독립 참조의 길이·각도·반사율, 반복, 재장착, timestamp 동기화에서 각각 평가한다. 제안하는 차이의 불확도 계산은 $u_e^2=u_{\hat y}^2+u_y^2-2\operatorname{Cov}(\hat y,y)$이고, 독립일 때만 마지막 항이 0이다. 비선형 변환과 공통 tray transform에서는 공분산을 유지하거나 Monte Carlo로 전파한다. 판단의 기본은 기존 조사와 동일한 JCGM 100:2008 및 106:2012를 참조한다. https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 . 독립 반복과 조건의 차이의 실제 사례: https://jwdai.github.io/Publications/jwdai-TPAMI23.pdf ; https://doi.org/10.3390/logistics10110263 .

### 7.4 수용 한계를 결과 확인 전에 정하는 계약

1. intended use: 내부 공정 개선용/출하 판정용을 구분한다. 사용자·고객이 필요한 최대 identity escape 위험 $\alpha_E$와 최소 처리량/최대 보류시간을 선언한다. 반도체 공장의 실제 허용값 not found.
2. $\delta_{CC}$ (pp), $\delta_X$ (µm), $\delta_r$ (px/module), $\delta_\theta$ (degree), $\delta_{slot}$ (mm 또는 슬롯 개), $\delta_U$ (pp), $\delta_t$ (s) 등 각 허용 한계는 장치 조정에 의미 있는 최소 차이와 독립 계측 능력에 근거해 먼저 고정한다. 예를 들어 nearest-slot 알고리즘의 위치 허용오차는 실제 pocket 경계에서 안전 여유를 빼고 산정하며, 실제 pitch를 측정하기 전에 mm 수치를 정하지 않는다.
3. 단순 보수 판정 제안: 연속 측정량에 대해 $|e|+k u_e\le\delta$일 때 PASS, $|e|-k u_e>\delta$일 때 FAIL, 그 사이는 INCONCLUSIVE. $k$는 미리 정하는 무차원 coverage factor이다. 평균 정확도, 분포 꼬리, 불변식 검증은 별도 판정한다.
4. 각 policy의 독립 tray 또는 독립 lot를 표본 단위로 고정하고, 조건별 반복 데이터가 같은 tray에 속한다면 군집을 유지한다. rare-event zero-count의 예로 독립 Bernoulli 단위에서 0건이 관찰될 확률 $(1-p)^n$을 이용하면 일측 $1-\gamma$ 상한 $p_U=1-\gamma^{1/n}$이 된다. 따라서 0건일 때 $p_U\le p_*$를 주장하기 위한 최소 $n$은 $\lceil\log(\gamma)/\log(1-p_*)\rceil$이다. 수학적 예시로 $\gamma=0.05$, $p_*=10^{-3}$이면 최소 2,995개 독립 단위가 필요하다. 이는 사용자 요구가 아닌 계산 예이다. 독립성 없는 반복을 그 n으로 채우면 안 된다. 기존 exact interval 근거: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm . 최신 risk calibration 근거: https://doi.org/10.1214/24-aoas1998 .
5. calibration/train, policy threshold tuning, 최종 holdout을 분리한다. 같은 물리 mark/동일 tray/sequence의 반복은 동일 partition에 넣는다. 최종 holdout을 보기 전에 input manifest·정답 봉인·표준 판본·모델 버전·계수·seed·판정 계약 hash를 고정한다. 결과 확인 뒤 변경하는 한계는 신규 검증 revision으로 등록한다. 팔레트 논문의 정면 검증만으로 각도 운전 창까지 독립 검증할 수 없었던 점을 반영한다: https://doi.org/10.3390/logistics10110263 .
6. 0 duplicate physical ID, 0 unlogged physical removal, 0 forbidden release는 결정론적 구조 시험의 필수 invariant다. 실제 확률적인 오류 위험이 0이라고 단정하는 계약은 아니다. 모든 예상 policy 후보에서 오류·hold·시간을 동시에 보고, CRC/LTT 방식의 보정은 충분한 독립 참조와 유효 운전 영역 내에서만 선택적으로 사용한다. https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://doi.org/10.1214/24-aoas1998 .

### 7.5 결정론적 단위 fixture: 등록 ID가 모두 맞아도 슬롯 불일치

아래는 가상 2×2 tray의 시간 순서와 기대 결과다. 독립 정답을 제공하는 소프트웨어 구조 검증용이며 실제 실험 결과가 아니다. 기존 일반 보고서의 단순 swap fixture에 '등록된 올바른 코드, 잘못된 슬롯', '스캔 미실행', '지연 commit'이라는 인접 분야의 판정 문제를 추가한다.

| 사건 | 실제 위치 s1,s2,s3,s4 | 장부 | 계획된 판독 및 처리 | 기대 관측·판정 |
|---|---|---|---|---|
| e0 | A,B,C,D | A,B,C,D | 4개 ID 독립 확인 | all match |
| e1 | A,B,C,D | A,B,C,D | A의 스캔 trigger 누락; B,C,D 정상 decode | 예정 4, 첫 시도 3, skip 1, U=0; 새 독립 확인이 필요한 A는 UNKNOWN |
| e2 | A,C,B,D | A,B,C,D | B,C 교환(의도적 주입), 둘 다 실제 코드 정확히 읽음 | registry membership 2/2, 두 슬롯 불일치, HOLD |
| e3 | A,C,B,D | A,C,B,D | 승인된 정정이 기록되기 전까지 pending, 이후 compare-and-set commit | 정정 전 mismatch 2, 정정 후 기록 일치 4; 계획 목적 위치 위반 여부 별도 확인 |
| e4 | A,C,B,D | A,C,B,D | 중복 정정 이벤트 동일 ID 재수신 | 상태 변경 0, 감사 로그 중복 방지; 목적지 계획 승인 없이 출하하지 않음 |

e1의 skip rate = 1/4 = 25%, first-pass conditional no-read = 0/3 = 0%, missing evidence rate = 1/4 = 25%. e2의 독립 점유 슬롯 mismatch = 2/4 = 50%인 반면 스캔한 두 코드의 registry membership 성공률은 100%다. e3의 장부 일치가 곧 계획과 일치한다는 의미는 아니다. 수치들은 가상 fixture의 정의로부터 유도했다. 근거가 된 실제 반례/운영 구조: https://pmc.ncbi.nlm.nih.gov/articles/PMC11784319/ ; https://doi.org/10.3390/logistics10110263 ; https://epcisworkbench.gs1.org/ui/faq .

## 8. 구현 범위와 단계별 채택 조건

| 단계 | 구현 및 측정 제안 | 채택 조건 |
|---|---|---|
| P0 | mark 품질 상태, planned read, actual trigger, payload, physical tray, ledger tray, independent audit, HOLD/RELEASE를 별도 상태로 정의 | 합성 fixture에서 전이·보존식·중복 commit·잘못된 승인 검증 |
| P1 | 고정된 조건별 실측 빈도, 독립 보정된 좌표/오차와 시간 이력, 버전별 decoder replay | 실험 분모 및 실제 계측 불확도 확보. OOD가 정상으로 반환되지 않을 것 |
| P2 | 일대일 assignment + UNKNOWN, tray common transform, 조건부 재시도 및 비용/시간 모델 | 독립 tray/lot 홀드아웃에서 방향·위치·read 지표 및 실패 모드 검증 |
| P3 | conformal risk control 또는 LTT의 선택적 승인, 별도 threshold calibration과 운영 모니터링 | 교환가능성/독립 단위/위험 분모/정책 제약 사전 승인, 새 reader/제품에서 재보정 |
| P4 | AMS 연계: skip/광학 U/잘못된 payload/위치 오배정/기록 지연/hold 증가별 원인·레버 분리 | 실제 고장 주입 및 현장 시험에서 레버 적용 효과를 독립 평가 |

제안하는 내부 계약은 (1) physical truth는 시뮬레이터나 독립 감사만 쓸 수 있고 reader 결과가 덮어쓰지 않으며, (2) 후보 배정은 장부 신원을 갱신하기 전에 승인 사건을 요구하고, (3) marker quality state와 reader mode state는 독립 상태이며, (4) 사건의 정확한 발생 시각/순서를 보존하고, (5) snapshot/restore 시 실제 위치, 장부 revision, pending commit, retry history, RNG 상태를 함께 저장한다는 것이다. 인접 근거는 https://ref.gs1.org/epcis/AggregationEvent ; https://www.ocel-standard.org/ ; https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/315_ECCV_2022_paper.php ; https://doi.org/10.3390/app12052291 . tick은 물리 시간 진행에 사용하지만 판독/이송 오류는 그 사건의 실제 시도에서만 평가한다. 고정된 snapshot과 입력 history로 동일한 재생이 가능한지 검증한다.

### 확립, 실무, 논쟁 및 제약

- 확립: 검출·연계의 구분(HOTA), 일대일 매칭의 수학적 정의, 규격화된 집계·정정 사건 구조, 특정 데이터에서의 reader/pose/재고 검증 결과. 출처: https://doi.org/10.1007/s11263-020-01375-2 ; https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html ; https://ref.gs1.org/standards/epcis/archive ; https://doi.org/10.3390/logistics10110263 .
- 실무: 적용별 verifier grade 조건과 스캔/내용 검증 구별, 의료의 독립 관찰과 스캔 우회 조사, 공급망 컨테이너의 조건부 추론. 출처: https://ref.gs1.org/guidelines/2d-in-retail/1.1.0/ ; https://doi.org/10.1136/bmjhci-2024-101214 ; https://www.fda.gov/regulatory-information/search-fda-guidance-documents/enhanced-drug-distribution-security-package-level-under-drug-supply-chain-security-act .
- 미확립/논쟁: 다른 소재나 decoder에서 학습한 coefficient의 절대 일반화, 높은 confidence의 확률 의미, 평균 score를 안전성의 대리 지표로 사용하는 것, 집계 또는 barcode membership만으로 identity continuity를 보증하는 것. 출처: https://doi.org/10.3390/app12052291 ; https://doi.org/10.3390/logistics10110263 ; https://doi.org/10.1214/24-aoas1998 . 본 보고서는 인과 및 전이 효과를 주장하지 않고 적용 범위를 제한한다.
- 조사 한계: 일부 PMC/PubMed 원페이지 및 MDPI/ScienceDirect DOI 재열람이 CAPTCHA, 403, 429 또는 cache miss로 차단되어 해당 자료는 검색 결과에 공개된 원문 인덱스/표/초록 범위에서 사용했다. DeepTag와 OMRON PDF의 텍스트 및 표/화면 설명을 확인했으나 screenshot 도구 요청은 cache miss였다. CRC의 공식 발표 페이지와 논문 검색 본문을 사용했으며 이번 보고서에서 이론 증명 전체를 재검증하지 않았다. 공개 데이터셋의 원이미지·보충표·CPN을 직접 다운로드하여 재실행하지 않았다. 유료 ISO/SEMI 규격 전문 적합성 시험은 실시하지 않았다. 실제 반도체 tray reconciliation 원자료, paired verified grade/reader/pose의 독립 계수, 양산 instrument uncertainty는 **not found**.
- 결정을 내린 부분: 세 층의 구조, 후보 매칭 비용, beta-binomial 재시도 옵션, 정상 위치오차의 국소 근사, risk calibration 후보, holdout 조건, 가상 2×2 fixture는 모두 연구자의 설계 선택이다. 사용자가 승인한 운영 기준이나 실측 결과가 아니다. 추가 탐색을 통한 독립 검증 전에는 unvalidated 상태 유지.

## 9. 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL 최종 매핑

| 권고 | 구체적인 변경 사항 | 출처 URL |
|---|---|---|
| A01 | 계획된 스캔 분모를 남겨 skip과 optical failure를 별도 상태로 처리 | https://pmc.ncbi.nlm.nih.gov/articles/PMC8606443/ ; https://doi.org/10.1136/bmjhci-2024-101214 |
| A02 | reader 레시피 변경은 광학 표면 상태가 아닌 관측 모형을 변경; 동일 이미지 비교 | https://doi.org/10.3390/app12052291 ; https://doi.org/10.1016/j.pharma.2026.02.002 |
| A03 | 물리 X·PPE·각도·거리·광학 조건을 독립 계측하고 조건별 envelope를 정의 | https://ditto.ing.unimore.it/barber/ ; https://herohuyongtao.github.io/research/publications/deep-tag/ ; https://doi.org/10.3390/logistics10110263 |
| A04 | verifier grade와 실제 판독성·정답 ID를 분리하고 적용별 측정 계약을 보존 | https://www.omron-ap.com/data_pdf/mnu/q341-e1-02_lvs.pdf ; https://ref.gs1.org/guidelines/2d-in-retail/1.1.0/ ; https://ref.gs1.org/guidelines/datamatrix/ |
| A05 | 위치 바이어스·공분산·tray 공통 transform을 독립 보정; 오배정과 실제 오적재 분리 | https://doi.org/10.33012/2022.18318 ; https://jwdai.github.io/Publications/jwdai-TPAMI23.pdf ; https://xyz-ibd.github.io/ |
| A06 | 일대일 후보 배정, hard gate 및 UNKNOWN; 낮은 score를 자동 release하지 않음 | https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.linear_sum_assignment.html ; https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/315_ECCV_2022_paper.php |
| A07 | 검출·슬롯 연계·신원 연속성·escape·hold를 별도 지표로 산출 | https://doi.org/10.1007/s11263-020-01375-2 ; https://doi.org/10.3390/logistics10110263 |
| A08 | tray/컨테이너 ID에서 내부 ID를 추론할 때 확인 이후 사건 및 무결성을 요구 | https://www.fda.gov/regulatory-information/search-fda-guidance-documents/enhanced-drug-distribution-security-package-level-under-drug-supply-chain-security-act ; https://ref.gs1.org/standards/epcis/2.0.0/ |
| A09 | eventTime/recordTime, 정정 이력, object qualifier 및 멱등 replay 적용 | https://ref.gs1.org/epcis/AggregationEvent ; https://ref.gs1.org/docs/epcis/2.0.0/examples/ ; https://arxiv.org/abs/2403.01975 |
| A10 | 공개 외부 영상·pose·이벤트 데이터로 기능별 시험, 물리 검증으로 과대해석 금지 | https://ditto.ing.unimore.it/barber/ ; https://github.com/Dynamsoft/datasets-from-dynamsoft ; https://xyz-ibd.github.io/ ; https://doi.org/10.5281/zenodo.8289899 |
| A11 | 정책별 위험 상한 및 보류·재판독 비용을 결과 전 선언; 위험 보정과 holdout 분리 | https://proceedings.iclr.cc/paper_files/paper/2024/hash/f3549ef9b5ff520a7e41ff3cc306ab2b-Abstract-Conference.html ; https://doi.org/10.1214/24-aoas1998 |
| A12 | 양산 grade/reader/slot/참조 ID의 동시 독립 감사 및 불확도 확보 전 계수 채택 보류 | https://doi.org/10.3390/logistics10110263 ; https://doi.org/10.1016/j.pharma.2026.02.002 ; https://doi.org/10.59161/JCGM106-2012 (직접 반도체 데이터 not found) |
