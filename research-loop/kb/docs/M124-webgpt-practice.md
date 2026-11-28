---
id: M124-webgpt-practice
question_id: M124
domain: manufacturing-processes
source: webgpt-practice
title: 표면실장의 부품 위치 오차와 후속 공정 경계
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SMT_PLACEMENT 행의 공정 모델·실측 연결 한계
---
# M124 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# SMT 리플로 전 부품 장착 정밀도 — 현장 실무, 표준 및 장비 공급사 관점

조사일: 2026-11-29. 대상: TAKT 공장 시뮬레이터 및 공통 물리 엔진의 SMT 장착 공정 어댑터. 기존 일반 조사 M124의 원문을 GitHub에서 읽었다(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M124/webgpt.md, blob 8a5e242d31867c7d80f3c551ae9ca28441457a4d). 기존 보고서의 물리 연구와 학술적 회귀 모델을 재조사하는 대신, 실제 장비의 운전 모드, 유지보수, 수용성 검사, 추적성, 실장업체의 공정 시험에 집중했다. 일반 웹 검색과 발행처 자료를 사용했다. Deep Research는 사용하지 않았다.

## 0. 결론 — 현장에서는 정확도 한 숫자보다 운전 조건과 측정 경계를 관리한다

**채택 제안: 운전 모드·부품·헤드/노즐 조합별 장착 자세의 조건부 오차 분포 + 기준점 정렬 및 의도적 위치 보정 + 노즐 상태에 따른 실패 사건 모델. 리플로 중의 이동은 독립적인 다음 공정의 전이로 분리한다.**

실무에서 확인되는 근거는 다음과 같다. Panasonic의 NPM-D3는 고생산 모드와 고정밀 모드의 장착 정확도 및 처리량을 따로 명시한다. Fuji는 노즐 유량·미끄럼 저항·끝단 영상·사용 이력까지 관리하며, Panasonic과 Koh Young은 인쇄검사 및 장착검사에 기반한 장비 보정을 제공한다. 따라서 장착 결과는 단순한 장비 좌표 오차뿐 아니라 운전 레시피, 장착 목표 보정, 유지보수 상태에 의존하는 모델로 표현하는 편이 실제 현장 구조와 맞는다. 이는 벤더 기능에 관한 확인이지 특정 벤더 제품의 독립 성능 검증은 아니다. 출처: https://industrial.panasonic.com/kr/products-fa/AHAH000/npm-d3-2 ; https://smt.fuji.co.jp/en/topics/3439 ; https://industrial.panasonic.com/kr/products-fa/solution/smt/autonomous-line ; https://kohyoung.com/en/koh-young-process-optimizer-kpo-mounter/

| 판정 대상 | 실무 관점의 결론 |
|---|---|
| 장착기 시험과 실제 제품 검사 | 확립된 구분. IPC-9850A의 장비 특성화와 IPC-9716의 AOI 검사 공정 관리를 분리한다. https://www.ipc.org/TOC/IPC-9850A.pdf ; https://www.electronics.org/TOC/IPC-9716_TOC.pdf |
| 장착 속도 | 실무 사양은 주로 CPH와 운전 모드별 정확도를 함께 제공한다. 실제 축 속도/가속도 및 오차 계수는 별도 로그로 식별한다. https://industrial.panasonic.com/kr/products-fa/AHAH000/npm-d3-2 |
| 노즐 상태 | 유량·기계적 슬라이딩 저항·영상·픽업률·교체 기록을 사용할 수 있다. 범용 수치 관계는 not found. https://smt.fuji.co.jp/en/topics/3439 ; https://smt.fuji.co.jp/en/topics/2806 |
| 실장 후 리플로 자기정렬 | 산업 시험 사례가 있으나 부품/랜드/페이스트/열이력 조건에 종속된다. 리플로 전 장착 오차를 사후 합격으로 소급 수정하지 않는다. https://www.electronics.org/system/files/technical_resource/E18%26S07-1.pdf ; https://circuitsassembly.com/ca/editorial/menu-features/30631-from-the-archives.html |
| 데이터 교환 | IPC-CFX의 설치·검사·공정 메시지 활용 가능. 모든 기기가 모든 필드를 기록하거나 원본 영상까지 제공한다는 뜻은 아니다. https://www.electronics.org/about-cfx-global-standard-smart-manufacturing-enablement |
| 완전한 공개 검증 자료 | 동일 부품의 등록 원본 전후 영상, 알려진 실제 장착 자세, 개별 공정 이력, 추적 가능한 계측 불확도를 동시에 제공하는 공개 데이터셋: not found. 산업 사례 그림은 부분 증거로만 채택한다. |
| 독립 홀드아웃 | 아래에 사전등록 시험 계약을 제안하지만 실제 신규 실측은 수행하지 않았다. 검증 합격: not found. |

본 보고서에서 **확립**은 표준 공개 범위 또는 기하·계측의 수학적 정의, **실무**는 제조사/실장업체가 공개한 시험·기능·지침, **조건부**는 특정 제품과 조건에서만 보고한 성능, **제안**은 시뮬레이터에 맞춘 새 설계, **not found**는 이번 조사에서 필요한 자료를 확보하지 못한 경우를 뜻한다. 제조사 발표를 일반 독립 실측과 동일하게 취급하지 않는다.

가정: 평면 강체 PCB, 진공 노즐로 픽업하는 표면실장 부품, 인쇄 또는 제팅한 솔더 페이스트, 리플로 전후 각각의 검사 지점. 기본 장착 모델은 수동 칩으로 시작한다. CSP/QFN은 비교 자료 및 별도 프로파일로 취급하며 동일 회귀 계수를 공유하지 않는다. 엔진 내부 좌표는 m, rad, 시간은 s, 현장 보고 단위는 μm와 °를 권장한다. 공장 거시 틱과 헤드 장착 사건의 내부 시간은 별도다. 본 가정은 표준 강제사항이 아닌 설계 선택이다.

## 1. (a) 공정 경계 — 무엇을 기록해야 실장기의 오차인지 알 수 있는가

### 1.1 실제 설비의 경계와 식별자

| 경계 | 측정해야 하는 입력 및 출력 | 현장 근거와 기록 방법 |
|---|---|---|
| 인쇄 직후 | CAD land, 실제 패드 위치, 페이스트 중심/체적/높이, PCB ID, 시간 | SPI로 측정. 인쇄 위치를 장착 목표에 전달하는 feed-forward가 존재한다. https://industrial.panasonic.com/kr/products-fa/solution/smt/autonomous-line |
| 보드 투입/고정/정렬 | 패널 ID, 개별 PCB 위치, fiducial 원시 좌표 및 보정 변환, 클램프/기판 휨 | Fuji는 기판 높이와 휨을 고려한 장착 기능을 공개한다. 평면 보정만으로 Z 오차까지 없어진다고 가정하지 않는다. https://smt.fuji.co.jp/en/solution/quality |
| 픽업 및 반송 | feeder/head/nozzle ID, 부품 reel/lot, 흡착 압력·유량, 픽업 결과, 인식 결과, 이동 모드, 실제 움직임 | Fuji는 피더 인덱싱 보정, 헤드·노즐·피더 식별 및 자동 유지보수 기능을 공개한다. https://smt.fuji.co.jp/en/topics/3299 ; https://smt.fuji.co.jp/en/product/ahcr/ |
| Z 접촉 및 해제 | 접근 속도, 하중 N, 유지시간 s, 명령 자세, 실제 해제 자세, 진공 해제 시각 | 부품별 하중·영상 인식 지침 예: TI QFN/SON. 해제 직후 독립 계측이 없다면 그 자체의 오차는 식별 불가. https://www.ti.com/lit/an/slua271c/slua271c.pdf?ts=1750257112111 |
| PRE-AOI | 동일 PCB의 동일 reference designator, 실제 부품 중심과 각도, 누락/오삽, 검사 레시피, 교정 ID | IPC-9716은 AOI 성능·운영 관리 체계를 다룬다. https://www.electronics.org/TOC/IPC-9716_TOC.pdf |
| 리플로 입구 → 냉각 후 POST-AOI | 실제 부품 온도 이력, 벨트 속도, 분위기, 합금/페이스트 lot, 전후 자세 및 결함 | TI와 Indium은 실제 제품 및 재료별 열 프로파일 설정을 다룬다. https://www.ti.com/lit/an/slua271c/slua271c.pdf?ts=1750257112111 ; https://www.indium.com/wp-content/uploads/2025/03/SAC305-PicoShot-WS-5M-PDS-100307-R1-1.pdf |

권장 식별 키: line_id, machine_id, panel_id, board_id, board_position, refdes, feeder_id, head_id, nozzle_id, part_number, lot_id, recipe_revision, calibration_id, inspection_id, operation_id, timestamp. IPC-1782의 공개 2016년 소개는 위험에 따라 소재/공정 추적성을 차등 적용하는 네 수준의 구조를 설명한다. 2023년 Rev B가 공식 개정표에 존재하므로 공개된 초기판의 내용을 B판 조항으로 인용하지 않는다. https://www.electronics.org/TOC/IPC-1782.pdf ; https://www.electronics.org/ipc-document-revision-table

핵심 측정값은 CAD 목표와 실제 장착 목표를 분리하는 것이다. 인쇄 위치에 장착 목표를 이동시키는 feed-forward가 실행되면, CAD 대비 오차가 커져도 명령 추종 오차는 작을 수 있다. 반대로 post-AOI가 좋아졌다고 해서 pre-AOI의 장착 편향이 작았다고 결론 내릴 수 없다. Panasonic의 공정 간 보정 사례: https://industrial.panasonic.com/kr/products-fa/solution/smt/autonomous-line

### 1.2 Fiducial 오차의 실제 측정

TI의 응용보고서 SNOA040B(초판 1999, 2013년 개정), §9.7–9.9는 글로벌 및 로컬 fiducial 사용과 비전 정렬을 설명한다. Altium의 DFM 안내서는 fiducial 형상/공간에 관한 설계 권고를 제공한다. 예를 들어 1–3 mm의 마크 크기 및 보드 내 마크 크기 변동 약 25 μm를 안내하는데, 이는 마크 제작·설계 지침이지 카메라의 위치 검출 불확도가 아니다. https://www.ti.com/lit/an/snoa040b/snoa040b.pdf?ts=1779855994100 ; https://resources.altium.com/p/e-book-navigating-pcb-manufacturing-part-2

권장 검사 절차(제안): 인증된 광학 기준판에서 카메라 스케일/왜곡을 확인한다. 실장기 정렬에 사용한 글로벌 fiducial 외에 독립 검사점과 실제 land 중심을 측정한다. 같은 위치에서 반복 촬영한 검출 산포와 PCB를 다시 로딩한 산포를 별도 측정한다. 보드 원점과 좌표계의 정렬 잔차를 저장한다.

$$
r_j=z_j-(\widehat R f_j+\widehat t),\qquad
{\rm RMS}_f=\sqrt{\frac{1}{n_f}\sum_{j=1}^{n_f}\|r_j\|^2}.
$$

f_j는 기준점의 참조 좌표, z_j는 검출 좌표, R은 무차원 2×2 회전행렬, t와 r_j는 m, n_f는 독립 검사점 수다. RMS는 m이다. 정합에 사용한 점에서의 잔차와 별도로 검증점에서 평가한다. 2점 강체 정합이 잘 맞았다는 사실만으로 패드 전체가 정확하게 배치되었다고 할 수 없다.

작은 각도에서 목표점까지의 위치 벡터 r=(r_x,r_y)를 쓰면:

$$
\delta p_f=\delta t+\delta\phi\,Jr,\quad
J=\begin{bmatrix}0&-1\\1&0\end{bmatrix}.
$$

δφ는 rad, δt 및 δp_f는 m이다. 같은 PCB 내 부품의 오차가 같은 δt, δφ를 공유하므로 부품마다 독립적으로 다시 추출하지 않는다. 이는 기하학적 제안이며 장비 보정 자료에서 계수를 얻는다. 계측/시험의 표준 근거: https://www.ipc.org/TOC/IPC-9850A.pdf ; https://www.electronics.org/TOC/IPC-9716_TOC.pdf

상용 실장기의 순수 fiducial 검출 표준편차, 재클램핑 반복성, land 제작 오차, 카메라 교정 오차가 각각 분리된 범용 수치: **not found**.

### 1.3 노즐 반복성을 분리하는 실무 시험

Fuji의 노즐 관리 장비 자료(벤더 웹사이트, 발행연도 not found)는 노즐 ID, 통과 유량(L/min), 슬라이딩 저항의 하중(mN 및 기준 대비 %), 끝단 이미지의 파손·이물 검사를 관리한다고 설명한다. 적용 가능한 노즐 직경 범위 예시는 헤드에 따라 0.2–3.7 mm, 0.3–10 mm, 0.3–15 mm이다. 이 수치들은 검사/세정 장비의 적용 범위이고 정확도나 정상 노즐 유량 합격 한계가 아니다. https://smt.fuji.co.jp/en/topics/3439

같은 공급사의 유지보수 안내에는 픽업률, 사용기간, 세정 이력과 교체/정지 판단이 나온다. 헤드 자동 검사 시스템은 진공 및 진공 파괴 압력과 유량, 축 이동 시간, 접촉 감지 등을 점검한다. https://smt.fuji.co.jp/en/topics/2806 ; https://smt.fuji.co.jp/en/product/ahcr/

| 반복 시험(본 보고서 제안) | 독립적으로 얻으려는 값 |
|---|---|
| 고정 노즐을 동일 위치에서 반복 촬영 | 영상 알고리즘의 중심·각도 검출 산포 |
| 한 헤드와 노즐에서 기준 부품을 반복 픽업·인식·반송·접착판 해제 | 헤드/노즐/동작이 포함된 실제 장착 반복성 |
| 같은 헤드에서 노즐 A/B 교체, 같은 노즐 형식의 서로 다른 물리 ID 반복 | 노즐별 편향 및 교체 효과 |
| 보드 고정을 반복하고 노즐은 고정 | 보드 정렬 변동 |
| 정상·세정 전·세정 후의 점검값과 실장 결과 연결 | 유지보수와 조건부 편향/산포/실패율의 관계 |

각 시험에서 n개의 부호 있는 축별 오차 e_i를 얻어:

$$
\widehat b=\frac{1}{n}\sum_i e_i,\qquad
s=\sqrt{\frac{\sum_i(e_i-\widehat b)^2}{n-1}}.
$$

n은 해당 조건에서 유효한 반복 장착 수, b와 s는 μm 또는 °로 보고한다. 픽업 실패, 미인식, 탈락 수를 별도 분모와 함께 보존한다. 영상 반복성에 장비 동작이 포함되지 않으면 이를 전체 노즐 반복성으로 사용할 수 없다. 시험 구조의 근거: IPC-9850A의 접착 매체/기준 기판 및 장비 특성화 범위 https://www.ipc.org/TOC/IPC-9850A.pdf ; ISO 22514-3:2020 공개 범위 https://committee.iso.org/standard/69642.html ; Fuji 노즐·헤드 점검 https://smt.fuji.co.jp/en/topics/3439 ; https://smt.fuji.co.jp/en/product/ahcr/

노즐 유량의 절대 양과 위치 오차 사이의 기울기(μm/(L/min)), 접촉 저항과 회전 오차 사이의 계수, 잔류 진공에 따른 부품 미끄럼 분포: **not found**. 실제 장비 로그에서 추정할 대상으로 남긴다.

### 1.4 부품 크기: 이름보다 제품 도면과 실제 치수

Murata의 0402M MLCC 두 예는 동일한 명목 치수라도 제조사 도면의 공차가 다름을 보여준다. 아래 값은 부품 공급사의 제품별 규격이다. 실제 로트의 표준편차는 아니다.

| 제품 및 자료 위치 | L × W × T (mm) | 단자 치수 e, g (mm) | 출처 |
|---|---|---|---|
| GJM0225C1C5R9WB01, 2026-04-14, p.2 | 0.40±0.02 × 0.20±0.02 × 0.20±0.02 | e=0.07–0.14, g≥0.13 | https://search.murata.co.jp/Ceramy/image/img/A01X/G101/ENG/GJM0225C1C5R9WB01-01A.pdf |
| GRM022R60J105ME01, 2026-06-10, p.2 | 0.40±0.05 × 0.20±0.05 × 0.20±0.05 | e=0.07–0.155, g≥0.13 | https://search.murata.co.jp/Ceramy/image/img/A01X/G101/ENG/GRM022R60J105ME01-01A.pdf |

e와 g는 각 원도면에 정의된 단자 영역 및 간격 관련 치수이며 기호의 정의는 제조사 도면을 그대로 사용한다. 두 제품의 e,g 차이는 부품의 목표 중심뿐 아니라 실제 단자와 PCB land의 겹침을 모델링해야 하는 이유다. 본 보고서는 0402 등의 문자 코드만으로 부품 크기를 확정하지 않고 mm 치수, 단자 윤곽, 질량, 극성, 부품별 land CAD를 별도 속성으로 보존할 것을 권장한다.

실제 개별 부품의 치수 분포, 무게 분포, 단자 형상·젖음성의 로트별 공분산: 위 제품 사양서에서 **not found**.

### 1.5 장착 속도 및 유틸리티: CPH는 축 속도가 아니다

제안하는 운영 기록:

$$
{\rm CPH}_{attempt}=\frac{3600N_{attempt}}{t_{elapsed}},\quad
{\rm CPH}_{installed}=\frac{3600N_{installed}}{t_{elapsed}},\quad
Y_{pick}=\frac{N_{pick\,success}}{N_{pick\,attempt}}.
$$

t_elapsed는 초, N은 해당 기간의 시도/정상 설치 건수, CPH는 개/h, Y_pick은 무차원이다. 검사 후 양품 처리량은 그 검사 기준을 붙인 별도 지표로 둔다. 픽업 재시도와 불량을 분모에서 제거하지 않는다.

장비 사양의 CPH와 실제 생산 구간의 위 지표는 시험 정의가 다를 수 있다. 단일 부품의 반송 속도 v(m/s), 가속 a(m/s²), 정착시간 t_settle(s), 헤드 병렬 수, 인식시간, PCB 교체시간을 별도 입력으로 둔다. TI의 SNOA040B는 당시 일반 장착 시간의 예로 부품당 0.09–0.12 s, flip-chip의 예로 3.5–5.0 s/shot를 제시한다. 이는 특정 기술 시대의 응용보고서 예시이며 현재 고속 SMT 장비의 축속도나 보편적인 장착 시간은 아니다. https://www.ti.com/lit/an/snoa040b/snoa040b.pdf?ts=1779855994100

공통 엔진에 제공할 유틸리티는 전력 및 압축공기·진공 상태다. 실제 소비량 측정의 제안식:

$$
E_{el}=\int P_{active}(t)dt,\quad V_N=\int Q_N(t)dt.
$$

P_active(W)는 실측 유효전력, E_el(J)는 전기에너지, Q_N은 명시된 기준 상태 체적유량(m³/s), V_N은 기준 상태 체적(m³). kWh는 J/3.6×10^6으로 환산한다. 정격 피상전력 kVA를 그대로 유효전력 kW로 쓰지 않는다. 장착 자세에 대한 에너지 소비량의 직접 비례식은 사용하지 않는다.

Panasonic NPM-DX 공급사 카탈로그(2026-01)는 본체 전원 5.0 kVA 및 공기원 최소 0.5 MPa, 200 L/min(ANR)의 공급 사양을 제시한다. 이들은 공장 설비 설계에 필요한 연결 사양이지 실측 소비량 또는 노즐의 흡착 압력이 아니다. https://eu.connect.panasonic.com/sites/default/files/media/document/2026-01/NPM-DX_en_26_0101_1.pdf

진공 흡착의 1차 물리식은:

$$
F_{vac}=\Delta p\,A_{eff}.
$$

Δp=p_ambient−p_nozzle(Pa), A_eff(m²), F_vac(N). 예를 들어 일반 수평 흡착컵의 수직 또는 수평 이송을 위한 Schmalz의 이상화된 선정식은 각각 F_req=S m(g+a_z), F_req=S m(g+a_{xy}/\mu) 형태다(각 하중 사례의 전제에 따름). m(kg), g,a(m/s²), 마찰계수 μ와 안전계수 S는 무차원. Schmalz의 일반 설계 안내는 안전계수 2 이상을 권고하지만 해당 수치를 초소형 SMT 노즐의 검증된 합격 기준으로 전용하지 않는다. 실제 누설, 피흡착면, 동적 기울어짐, 접촉 면적에 따라 달라진다. https://www.schmalz.com/en-ch/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/vacuum-suction-cups/design-of-the-suction-cup ; https://www.schmalz.com/en-fi/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup

Fuji는 관통공이 있는 interposer의 공기 누설 대응으로 전용 노즐/배관과 반송 조건의 변경을 설명한다. 그러므로 공압 공급→유효 흡착압/유량→유지 가능 여부 또는 경험적으로 보정된 위치 오차라는 경로가 적절하다. 진공이 낮아지면 정확도가 일정 비율로 나빠진다는 범용 모델은 근거가 없다. https://smt.fuji.co.jp/en/topics/3232

## 2. (b) 현장 표준과 governing equations

### 2.1 표준 문서의 실제 역할과 공개 접근 한계

| 문서(발행기관·연도) | 실제 적용 범위 | M124 적용과 한계 |
|---|---|---|
| IPC-9850A, 2011-11, Surface Mount Placement Equipment Characterization | 장착기 정밀도와 처리량의 공동 특성화. 공개 소개 §1.3–1.4, 유리 기준 기판과 접착 매체. 실제 생산 처리량은 제품 조건에 의해 달라질 수 있음 | 장비 벤치마크용. 공식 개정표에는 No Longer Maintained로 표시됨; 곧바로 모든 계약에서 무효라는 뜻은 아님. 전문 및 최신 계약 시험 한계 not found. https://www.ipc.org/TOC/IPC-9850A.pdf ; https://www.electronics.org/ipc-document-revision-table |
| IPC-9716, 2024-12 | AOI 공정 제어 및 운영, 공개 목차 §4.1.1 정확성/반복성/재현성, §7.2–7.10 적격성/교정/기준 범위/AOI 간 비교, §8.5–8.8 SPC·판정·오경보·미검출 | 계측기를 먼저 검증하는 실무 표준. 전문 합격 수치와 상세 절차는 공개본에서 not found. https://www.electronics.org/TOC/IPC-9716_TOC.pdf ; https://www.electronics.org/ipc-document-revision-table |
| ISO 22514-3:2020 | 기계 성능의 단기 연속 관측 연구. 공개 범위는 30회 미만 관측이 부적절하고 마모·자기상관의 영향 및 초고속 대량 자동수집 상황에 제약이 있음을 설명 | 노즐/헤드 시험 설계 참고. 같은 보드에 고밀도 장착된 수천 개를 무조건 독립 표본으로 취급하지 않는다. 전문 계산·조건 not found. https://committee.iso.org/standard/69642.html |
| ISO 9283:1998, Manipulating industrial robots — Performance criteria and related test methods | 산업용 로봇 성능 기준과 시험 | 일반 로봇의 위치/자세 시험 참고. SMT 전체 공정의 수용성 표준이 아니다. https://www.iso.org/standard/22244.html |
| IEC 61191-2:2017 | 표면실장 납땜 조립품 요구사항. 발행처 설명상 해당 판은 IPC-A-610F와 조화 | 납땜 후 결과 판정용. 장착기 좌표 반복성 시험으로 사용하지 않는다. https://webstore.iec.ch/en/publication/27512 |
| IPC-A-610J 및 J-STD-001J, 2024 | 조립품 수용성과 납땜 요구사항 | 계약상 등급 및 실제 단자 형상에 따라 post 기준을 적용. 상세 제품별 수치 not found. https://www.electronics.org/news-release/ipc-releases-j-revisions-two-leading-standards-electronics-assembly |
| IPC-1782, 2016, Rev B 2023-10 | 위험도에 따른 소재/공정 추적성 | 노즐 ID와 공정·검사 결과를 연결할 근거. 공개 초판만 확인. https://www.electronics.org/TOC/IPC-1782.pdf ; https://www.electronics.org/ipc-document-revision-table |
| IPC-2591/CFX v2.0, 2025-03 | 생산장비 데이터 교환 및 표준 메시지 | 설비 인터페이스 어댑터의 근거. 장비별 구현/버전별 필드 지원은 계약과 현장 시험으로 확인. https://www.electronics.org/about-cfx-global-standard-smart-manufacturing-enablement |
| ILAC-G8:09/2019 | 계측 적합성 판정 규칙 및 가드밴드 | 제품 허용차와 계측 불확도를 사전 합의한다. 모델 수치 허용오차는 별도의 의사결정 예산. https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://www.iasonline.org/wp-content/uploads/2021/03/ILAC_G8_09_2019.pdf |

SEMI, VDA, VDI, ASTM, SAE에서 SMT 장착기의 pre-reflow 좌표 오차와 노즐/속도 계수를 동시에 규정하는 해당 범위의 공개 표준: **not found**. 관련 산업의 일반 표준을 번호만 나열하여 직접 근거로 오인시키지 않는다.

### 2.2 장착 목표를 포함하는 저차 상태 모델

아래 식은 Panasonic 등의 현장 제어 구조를 반영한 **본 보고서의 설계식**이지 IPC 또는 벤더가 지정한 공식 알고리즘이 아니다.

부품 i, 보드 b, 장착기 모드 m, 헤드 h, 노즐 n, 부품군 c, 작업 레시피 r. CAD 목표 자세 q*=(x*,y*,θ*), 실제 물리 자세 q, 부호 있는 오차 e=q−q*. 위치 m, 각도 rad(각도 차이는 wrap). c_FF는 SPI 기반의 의도적 목표 이동, c_FB는 검사 피드백 기반 장비 보정이다.

$$
q_{cmd,i}=q_i^*+c_{FF,i}+c_{FB,i},
$$

$$
e_{pre,i}=c_{FF,i}+c_{FB,i}+J_{f,i}\delta f_b+
b_{mh ncr}+\epsilon_{mh ncr,i}+\Delta e_{wet,i}.
$$

b는 해당 조건의 편향, ε는 평균 0의 조건부 잔차, Δe_wet은 해제부터 PRE-AOI까지의 젖은 페이스트 및 취급에 의한 이동. 각 벡터의 앞 두 성분 m, 마지막 성분 rad. J_fδf는 §1.2의 보드 좌표 오차 전파를 자세로 확장한 항이다. CAD 대비 오차 e_pre와 장착 명령 대비 오차 e_pre−c_FF−c_FB를 각각 출력한다.

해제 자체의 독립 측정이 없으면 b+ε+Δe_wet을 합친 조건부 잔차를 학습하고 세 성분을 따로 추정하지 않는다. 이미 보드 오차를 포함한 총 실장 반복성 사양을 사용하는 경우 J_fδf를 이중 가산하지 않는다. 같은 보드/노즐 상태는 관련 사건 동안 공유한다. 벤더 기능 근거: https://industrial.panasonic.com/kr/products-fa/solution/smt/autonomous-line ; https://kohyoung.com/en/koh-young-process-optimizer-kpo-mounter/ ; https://smt.fuji.co.jp/en/solution/quality

실무적 시작점은 모드별 경험적 테이블이다.

$$
(b,\Sigma,p_{fail})=
\mathcal T(machine,mode,head,nozzle,part,recipe,condition).
$$

Σ는 자세 오차의 공분산으로 위치 분산 m², 회전 분산 rad², 교차 공분산 m·rad. p_fail은 픽업 실패/인식 실패/탈락 등의 조건부 확률. 정규분포는 적합성 검토 후 사용할 수 있는 제안 초기 분포일 뿐이다. 미지의 노즐이나 새 부품 형식에 대해서는 not calibrated로 반환한다.

Panasonic은 SPI→프린터 보정, SPI→장착기의 feed-forward, 검사 기반 장착기 피드백을 설명한다. Koh Young KPO Mounter는 헤드, 홀더, 노즐, 피더, reel 및 부품 등 원인 단위의 진단과 보정을 제공한다고 설명한다. https://industrial.panasonic.com/kr/products-fa/solution/smt/autonomous-line ; https://kohyoung.com/en/koh-young-process-optimizer-kpo-mounter/

이를 시뮬레이션하기 위한 선택적 최소 제어식(벤더 내부 구현은 아님):

$$
c_{FF}=G_{FF}e_{SPI},\qquad
c_{FB,k+1}=\operatorname{clip}(c_{FB,k}-G_{FB}\overline{(e_{pre}-c_{FF})}_k).
$$

여기서 e_SPI는 해당 부품의 실제 페이스트 중심 대비 CAD 패드 중심 오프셋; 단순 병진 모형에서는 2차원, G_FF/G_FB는 동단위 축별 무차원 이득, 평균은 보정 대상 동일 그룹의 유효 검사 건수로 나눈 값이다. clip은 장비가 허용한 보정 한계. 식은 CAD 목표+FF를 목적 위치로 설정한 경우를 가정한다. 이미 정렬 또는 형상 보정을 수행하는 장비 내부와 이 모델을 중복 적용하지 않는다. 검사 후 다음 대상 보드부터 적용하는 지연, 샘플 수, 가동/정지 여부를 기록한다. 실제 보정 이득, 필터, saturation 및 개선률의 독립 검증 값은 **not found**. 실제 보정 로그가 있으면 생성 제어식 대신 로그의 c_FF, c_FB를 우선 재생한다.

### 2.3 측정 오차와 제품 기하 판정

PRE-AOI의 관측 y_pre와 POST-AOI 관측 y_post는 실제 물리 자세와 다르다.

$$
y_{pre}=e_{pre}+\eta_{pre},\quad
y_{post}=e_{post}+\eta_{post},\quad
\Delta y=y_{post}-y_{pre}.
$$

η는 해당 AOI/등록의 측정 오차다. 같은 축의 차이 측정의 표준불확도:

$$
u_\Delta^2=u_{pre}^2+u_{post}^2-2\operatorname{Cov}(\eta_{pre},\eta_{post}).
$$

모든 항은 같은 물리 단위(예: μm²). 독립성이 확인된 경우에만 공분산을 0으로 둔다. 기기 영상 해상도나 벤더 정확도 사양을 그대로 u 또는 확대불확도로 간주하지 않는다. AOI의 반복성·재현성·교정·장비 간 비교 및 판정 관리 근거: https://www.electronics.org/TOC/IPC-9716_TOC.pdf ; https://www.iasonline.org/wp-content/uploads/2021/03/ILAC_G8_09_2019.pdf

실제 제품은 패드/단자 관계를 기하학적으로 평가해야 한다. 단자 대표점 u_j(m)의 위치 변화:

$$
\delta p_j=e_{xy}+[R(e_\theta)-I]u_j.
$$

각 회전 rad, 병진 및 단자 오차 m. 작은 각도에서 회전 기여는 대략 r|e_θ|(m)이다. 단자 실제 폭 W_t, 대응 패드와 단자의 투영 겹침 길이 w_overlap에 대하여 예시 보조 지표:

$$
O_t=1-\frac{w_{overlap}}{W_t},\quad
0\le O_t\le 1,\quad W_t>0.
$$

단위는 무차원(100을 곱해 %). 이는 시뮬레이터의 기하학적 비겹침 비율이며 IPC-A-610의 특정 side overhang 조항을 복제한 것이 아니다. 회전·단자 길이·패드 면적은 실제 다각형 교차 연산으로 평가한다. 실제 제품별 계약 허용치를 붙이지 않고 합불을 내리지 않는다. 근거: https://webstore.iec.ch/en/publication/27512 ; https://www.electronics.org/news-release/ipc-releases-j-revisions-two-leading-standards-electronics-assembly ; https://www.ti.com/lit/an/slua271c/slua271c.pdf?ts=1750257112111

### 2.4 리플로는 별도의 공정 전이

산업체 시험에서 보고된 자기정렬은 같은 장착 편향이라도 리플로 조건과 패드·범프 형상에 따라 다르다(§4). 따라서 리플로 전 장착 모델이 리플로 이후 위치를 대신 계산하지 않는다.

$$
e_{post}=e_{pre}+\Delta e_{reflow}.
$$

본 보고서의 조건부 끝점 근사:

$$
e_{post}=e_{eq}+A_r(e_{pre}-e_{eq})+\xi_r.
$$

e_eq는 레시피 r과 패드/페이스트 상태에 따른 평형 자세, A_r은 동단위 축에서 무차원 잔류율(가장 단순히 대각행렬), ξ_r은 잔차. 적용 가능한 초기 오프셋 영역을 실험으로 한정한다. 겹침 소실, 브리지, 들림, 미젖음, tombstone은 별도 상태전이로 처리한다. 자료가 없으면 A_r을 0으로 두어 완전 자기정렬시키지 말고 NOT_CALIBRATED 표시 또는 비교용 영이동 기준모델을 사용한다.

물리적 해석은 계면에너지 U(J), 계면장력 γ(N/m), 면적 A_s(m²)의 관계 U≈Σγ_s A_s를 출발점으로 한다. 안정 평형 근방에 한해 한 축의 과감쇠 근사 C·de/dt=−K(e−e_eq), k=K/C, a=exp(−kΔt_liquid)를 사용할 수 있다. 병진 K(N/m), C(N·s/m), k(s⁻¹); 회전 K(N·m/rad), C(N·m·s/rad). 단, 산업 장착 시험의 전후 사진만으로 K,C를 각각 식별할 수 없다. 기존 M124 일반 조사에 물리 원문이 정리되어 있으므로 반복하지 않는다. 현장 적용 범위의 근거: Flextronics CSP 시험 https://www.electronics.org/system/files/technical_resource/E18%26S07-1.pdf ; TI QFN/SON 지침 https://www.ti.com/lit/an/slua271c/slua271c.pdf?ts=1750257112111 ; Indium 재료별 열 프로파일 https://www.indium.com/wp-content/uploads/2025/03/SAC305-PicoShot-WS-5M-PDS-100307-R1-1.pdf ; 기존 조사 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M124/webgpt.md

## 3. (c) 실제 수치: 장비 공급사 및 제조 실무에서 쓰는 값

### 3.1 생산성-정확도 사양을 한 쌍으로 유지

| 공급사/장비 | 공개 장착 정확도 | 공개 처리량과 조건 | 적용상 주의 및 URL |
|---|---|---|---|
| Panasonic NPM-D3 | 고생산 ±40 μm, 고정밀 ±30 μm(옵션 ±25 μm) | 16노즐 헤드×2, 고생산 84,000 CPH(최적), IPC-9850(1608) 63,300 CPH, 고정밀 76,000 CPH(최적). 제조사 조건 | 같은 장비의 운전 모드도 구별. 표준편차의 직접 측정값은 not found. https://industrial.panasonic.com/kr/products-fa/AHAH000/npm-d3-2 |
| ASMPT SIPLACE TX micron | 선택 사양 20/15/10 μm, 3σ | 93,000 및 85,500 CPH의 최대 처리량 선택지; 장비/구성에 따른 값. 일반 단일 레인 보드 375×460 mm, 15 μm 사양 진공 컨베이어 300×240 mm, 10 μm 사양 250×100 mm | 높은 정확도와 최대 생산성·최대 PCB 크기를 서로 다른 구성에서 임의 결합하지 않는다. 공급사 주장. https://smt.asmpt.com/en/products/placement-solutions/siplace-tx-micron/ |
| Fuji interposer, H01V/RH01 사례 | 각각 ±30/±25 μm, Cpk≥1 | 각각 4,000/5,200 CPH. 헤드/시스템과 부품 범위가 다르며 누설 대응 | 속도와 정확도의 인과 기울기가 아니라 다른 구성의 사양. https://smt.fuji.co.jp/en/topics/3232 |
| Assembléon AX, Kataoka/Klaver, 01005 production goes industry wide, 공개 벤더 백서(연도/발표처 not found) | 50 μm @4σ, 40 μm @3σ, 회전 영향 포함이라는 제조사 설명; 피더 인덱싱 반복성 30 μm | p.2 및 pp.10–12, 01005 배치 시험. 30 μm의 분포 정의는 not found | 전체 장비/피더 성능을 독립 노즐 기계 반복성으로 사용하지 않는다. https://smtnet.com/library/files/upload/01005_Placement.pdf |

Panasonic 고생산 모드의 공개 수치로 계산하면 IPC 시험 처리량/최적 처리량=63300/84000≈0.754이다. 84,000 CPH의 역수 환산은 약 42.9 ms/개, 76,000 CPH는 약 47.4 ms/개다. 이는 멀티헤드 장비 전체의 등가 간격이지 하나의 헤드가 특정 거리를 움직이는 실제 시간은 아니다. 위 숫자로 v(m/s) 또는 서보 오버슈트의 계수를 추정하는 것은 불가능하다. 출처: https://industrial.panasonic.com/kr/products-fa/AHAH000/npm-d3-2

대칭 허용차 ±A의 통계 지표를 해석하면:

$$
C_p=\frac{2A}{6\sigma},\quad
C_{pk}=\frac{A-|\mu|}{3\sigma}.
$$

A, μ, σ는 동일 단위(μm 또는 °), 지수는 무차원. 안정된 단변량 분포에서 적용하는 통상적 능력지수 정의이며 실제 Cpk≥1일 때만 σ≤(A−|μ|)/3이라는 조건부 관계가 성립한다. Fuji의 ±25 μm/Cpk≥1 사양을 편향 0의 대칭 단일 축으로 해석하면 σ≤8.33 μm라는 계산상 상한이 된다. 이는 실제 측정 σ도, 노즐 단독 σ도 아니다. ASMPT 10–20 μm가 해당 축의 정확한 3σ 표현이라면 1σ 환산은 3.33–6.67 μm이나 회전 포함 성능 등 다른 정의가 적용될 수 있으므로 원 시험 프로토콜을 확인한다. 능력지수 및 장비 시험 근거: https://www.itl.nist.gov/div898/handbook/pmc/section1/pmc16.htm ; https://committee.iso.org/standard/69642.html ; https://smt.fuji.co.jp/en/topics/3232 ; https://smt.asmpt.com/en/products/placement-solutions/siplace-tx-micron/

실제 부품·속도·노즐의 독립 DOE로 식별된 범용 기울기 ∂bias/∂v, ∂σ/∂v, 장비의 모드 전환에 따른 실제 양산 Cpk 변화, 공급사 간 동일 조건 비교: **not found**. 실측 확보 전에는 모델의 공통 계수가 아니라 장비별 사전 시나리오 또는 시험 목표로만 적재한다.

### 3.2 제조사 기술 지침의 숫자와 한계

| 자료 | 실무 수치/조건 | 엔진에 적용할 의미 |
|---|---|---|
| TI, Kummerl·Lange·Nguyen, SLUA271C, 2002-06/2023-12 개정, §5.1–5.2 및 Fig.5-1 | QFN/SON의 작은 초기 어긋남(문서 표현상 pad center 기준 50% 미만)에서 자기정렬을 기대하며 50% 초과는 리플로 전에 제거할 것을 안내. 초기 장착력 1.5 N을 제안하고 안착에 필요한 최소값으로 최적화; 지나친 힘은 페이스트 밀려남·부품 손상 위험. 실장 인식에서 silhouette와 lead-frame 인식 차이를 설명 | QFN/SON 제품군별 지침. 원문의 50% 표현을 모든 칩의 단자 폭 기준 허용오차 또는 범용 물리 경계로 환산하지 않는다. 실제 장착력·인식 방법을 레시피에 기록. https://www.ti.com/lit/an/slua271c/slua271c.pdf?ts=1750257112111 |
| Indium, PicoShot WS-5M SAC305, PDS 100307 R1, 2024, p.2 | 제팅용 특정 페이스트의 예: 일반 ramp 1.0–2.5 °C/s, peak 230–260 °C, TAL 45–60 s; 프로파일 도표의 액상 기준 약 220 °C. 공기 환경 설계 및 선택적 질소 분위기(<200 ppm O₂) 안내 | 페이스트별 레시피 조건이다. 모든 SAC305 스텐실 인쇄 페이스트의 표준 조건이 아니며 위 수치로 자동 자기정렬 계수를 만들지 않는다. https://www.indium.com/wp-content/uploads/2025/03/SAC305-PicoShot-WS-5M-PDS-100307-R1-1.pdf |
| Indium 기술 블로그, Minimizing Tombstoning, 발행연도 not found | 장착 하중/Z, 페이스트 양, 열 및 젖음 비대칭을 조정하는 실무 설명 | 정렬 복원만으로 tombstone이나 불량률을 계산하지 않는다. 정량화된 범용 경계 not found. https://www.indium.com/blog/minimizing-tombstoning/ |
| Fuji 노즐 관리 장비 | 세정·검사 장비별 nozzle 직경 범위(§1.3). 이 설비의 공기 공급 0.35–0.5 MPa, 46 L/min(ANR) | 노즐 관리 설비 소비량의 참고. 실장 헤드의 흡착력, 픽업 공압과 혼동 금지. https://smt.fuji.co.jp/en/topics/3439 |

### 3.3 산업체 실제 오차 예산: CSP의 52–58 μm는 무엇인가

Arra, Geiger, Shangguan, Sjöberg(Flextronics), IPC/APEX 2004, 공개 기술논문 pp. S07-1-7–8, Fig.11 및 식(3)–(6)은 0.4 mm pitch CSP 실장에 대해 부품 위치 오차뿐 아니라 패드 치수, fiducial 기준 패드 위치, 페이스트 위치를 함께 고려하는 사례를 제공한다. 200 μm 패드 직경에서 ±100 μm 기준 및 Cp=1.33의 예산을 사용해 전체 3σ 오차 허용량을 약 75 μm로 둔다. 원문의 산업 설계 예산이지 모든 CSP의 보편적인 합격 규격은 아니다. https://www.electronics.org/system/files/technical_resource/E18%26S07-1.pdf

공개 식을 같은 3σ 단위 및 독립 성분이라는 전제에서 재계산하면:

$$
B_{place,NiAu}=\sqrt{75^2-45^2-15^2}=58.1\ \mu m,
$$

$$
B_{place,OSP}=\sqrt{75^2-45^2-15^2-25^2}=52.4\ \mu m.
$$

75는 전체 예산, 45는 fiducial 기준 pad 위치, 15는 패드 폭 공차 ±30 μm에서 유도한 가장자리 기여, 25는 페이스트 위치 기여이며 모두 μm이다. OSP 예산에서는 페이스트 항을 추가한다. 원문 Eq.(5)의 텍스트 추출에서는 지수 표기가 불완전하여 Eq.(6) 및 제곱합 문맥대로 위와 같이 재계산했다. 원문이 제시한 근삿값은 약 58 및 52 μm이다. 실제 개별 실장기의 관측 산포가 아니다. https://www.electronics.org/system/files/technical_resource/E18%26S07-1.pdf

동 문헌은 약 200 μm bump를 카메라에서 4–5픽셀로 볼 수 있는 인식 조건, 약 50 μm/pixel 이하의 설계 해상도 예를 다룬다. 이 또한 장비가 보고하는 좌표의 확대불확도가 아니다. 패드 위치와 페이스트 위치가 실제로 상관되거나 보정 제어로 연결될 경우 독립 제곱합 전제는 검증해야 한다. 솔더마스크, 부품 자체의 변형 등 모든 효과를 포함한 예산은 아니다. 일반 엔진에 52 μm를 하드코딩하는 대신 실제 제품 도면/시험에서 이 예산 구조를 다시 계산한다.

### 3.4 운전 범위와 실패 상태

| 실패 또는 적용 범위 밖 조건 | 필요한 엔진 동작 및 실무 근거 |
|---|---|
| 부품 인식 실패, 픽업 실패, 운반 중 탈락, 노즐 막힘 | 위치 정규분포의 큰 값이 아닌 독립 실패 사건. 정상 장착 수에 넣지 않는다. https://smt.fuji.co.jp/en/topics/2806 ; https://smt.fuji.co.jp/en/topics/3439 |
| 기판 휨, 국부 높이 이상, 다른 PCB 고정/반송 구조 | 평면 위치 모형만으로 품질을 보증하지 않으며 장비 고유 보정과 Z 허용범위를 별도 확인. https://smt.fuji.co.jp/en/solution/quality ; https://smt.asmpt.com/en/products/placement-solutions/siplace-tx-micron/ |
| 가속 중 누설이 큰 부품/특수 interposer | 헤드·전용 노즐·배관과 반송 조건을 바꿔 새 시험. https://smt.fuji.co.jp/en/topics/3232 |
| 패드 겹침 부족 또는 지나친 하중 | 리플로 자기정렬이 수리할 것으로 가정하지 않고 제거/재장착/결함 분기. QFN 사례의 조건은 TI 지침을 해당 부품에 한해 사용. https://www.ti.com/lit/an/slua271c/slua271c.pdf?ts=1750257112111 |
| 미젖음·들림·tombstone·브리지 또는 열 이력 범위 밖 | 정상 평형 근방의 수축 모델 금지. 결함별 별도 모델 또는 미보정. https://www.indium.com/blog/minimizing-tombstoning/ ; https://circuitsassembly.com/ca/editorial/menu-features/30631-from-the-archives.html |
| 고정밀 모드 이외, 다른 크기의 보드/부품 | 다른 데이터 층으로 취급. 최고 정확도와 최대 CPH를 동시에 적용 금지. https://industrial.panasonic.com/kr/products-fa/AHAH000/npm-d3-2 ; https://smt.asmpt.com/en/products/placement-solutions/siplace-tx-micron/ |

수치형 실패 경계 중 일반 노즐 누설량, 가속 한계, 픽업 위치 범위, 젖은 페이스트에서의 허용 이송 충격, 실제 장착 위치의 온도별 변화율, 리플로 감쇠율 및 범용 capture-region: **not found**. 위 공급사 범위는 허용 작동 조건 또는 제품별 가이드이며 검증된 물리 모델의 전체 유효 영역을 대신하지 않는다.

## 4. (d) 공개 산업 전후 사진과 실제 실장 시험

완전 등록된 원본 전후 사진의 요구사항을 엄격하게 적용한다. (i) 동일 부품 ID, (ii) 실제/명령 초기 배치, (iii) 전후 원본 이미지, (iv) 길이 스케일 및 등록 변환, (v) 추적 가능한 장비 불확도, (vi) 실제 이력이 모두 필요한 경우 이번 조사에서 완전 충족 데이터는 **not found**. 아래는 기존 일반 조사와 다른 산업 실장 사례로, 그림의 위치와 결손을 함께 명시한다.

### 4.1 Flextronics 01005: 45 μm 초기 오차에서의 자기정렬 보고

Mattsson, Geiger, Shangguan, Castello(Flextronics), SMTA International 2004 발표, Circuits Assembly에서 2019-01-11 재게시한 산업 사례. https://circuitsassembly.com/ca/editorial/menu-features/30631-from-the-archives.html

- Fig.11: 01005 dummy capacitor의 리플로 전 약 45 μm 오프셋을 보여 주는 사례.
- Fig.12: SnAgCu 및 질소 환경에서 리플로한 뒤 저자들이 완전히 정렬되었다고 보고한 사진.
- Fig.13: 조인트 3곳, 공기 1곳에서 취득한 열전대 프로파일.
- 2차 시험의 인쇄는 100 μm 스텐실, OSP 마감 및 무연 솔더 조건이다. 사례의 capacitor 치수는 약 0.39×0.19 mm, 단자 약 0.08 mm.
- 저자들은 1,600회 장착 시험에서 2.4% recognition reject를 보고했으나, 표기된 정확한 사건별 분모·재시도 관계는 확인되지 않는다. 리플로 전 현미경 검사에서 결함을 관찰하지 않았다고 보고하며, 공기 환경의 816개에서는 poor wetting이 관찰되고 질소 환경(약 45 ppm O₂)의 800개에서는 결함을 관찰하지 않았다고 보고한다. 두 환경의 초기 장착 상태·모든 개별 결과가 완전 통제된 무작위 비교인지 not found. 숫자를 그대로 전 공정 불량률로 합성하지 않는다.
- Fig.10의 SPI 반복 시험 및 저자의 GR&R 수치(01005 약 15%, 0201 약 9%, ±50% 허용범위를 사용, 평가자 영향 제외)는 페이스트 체적 검사 관련 수치이다. 장착 좌표의 불확도가 아니다.

해당 자료는 전후 공정에서 무엇을 검사하는지 보여 주는 실무적으로 유용한 사례다. Fig.11/12의 개별 reference designator, XY 방향별 실측값, 원본 전후 이미지 파일, fiducial 등록행렬, 좌표 확대불확도, 실제 위치별 열전대 이력: **not found**. 따라서 약 45 μm와 저자 설명을 해당 사례의 증거로 저장하되 수치형 독립 검증 또는 완전 복원률로 적재하지 않는다.

### 4.2 Flextronics의 CSP X-ray 대응 사례

Arra, Geiger, Shangguan, Sjöberg, IPC/APEX 2004 공개 산업 기술논문. https://www.electronics.org/system/files/technical_resource/E18%26S07-1.pdf

pp. S07-1-7–8의 Fig.9–10은 동일 CSP의 리플로 전후 X-ray 예시로 설명되어 있다. 0.4 mm pitch, Sn4Ag0.5Cu ball 및 Sn3.9Ag0.6Cu 페이스트 조건에서 약 50% off-pad 초기 배치를 다루며 저자는 자기정렬 결과를 논의한다. Fig.11과 Eq.(3)–(6)은 §3.3의 배치 오차 예산이다.

전후 그림의 원본 센서 파일, 개별 ball 중심의 숫자 좌표, X-ray 왜곡/스케일 교정, 기기 위치 불확도 및 정확한 개별 열이력: **not found**. PDF 그림의 독립 시각 재계측을 수행하지 못했으므로 저자의 설명을 넘어 복원율이나 잔류 위치를 새로 주장하지 않는다.

### 4.3 Celestica/JPL CSP 양산 견고성 시험

Chen, Chang, Romas, Bragg, Quan, Smith, Sterian, Ghaffarian, Manufacturing Robustness of CSP on an SMT Line, NASA NEPP 공개 저장소의 산업/연구기관 공동 논문(정확한 발표 연도·학술대회 판본 not found). https://nepp.nasa.gov/DocUploads/B3E515F4-7197-4FB2-B3C91BB81B0489BC/smta.pdf

§4 및 Fig.2에는 양면 접착 테이프를 사용한 50% 오프셋 확인 사진이 있다. C,N 두 uniform ball-array CSP에 대하여 60%, 65%, 70%의 오프셋 조건별로 각각 세 장의 보드를 시험하고 리플로 후 X-ray에서 정렬되었다고 저자들이 보고한다. 초기 배치는 별도 테이프 시험으로 확인했으므로 동일 부품의 실제 pre/post 좌표쌍이 아니다. 질소 10-zone 오븐, 산소 500 ppm 미만 조건; Fig.3에 열 프로파일이 있으나 시간축의 정량 입력 이력을 본 조사에서 확보하지 못했다. 저자는 한계 탐색을 위해 더 많은 보드와 2–5%씩의 단계적 변경을 제안한다. 상한 자체를 입증한 데이터는 not found.

원본 영상, 해당 부품별 초기 배치 및 실제 관측 오차, 측정 불확도, 통계적 실패율의 한계: **not found**. 특정 CSP 사례의 결과는 타 부품군의 70% 초기 오프셋 수용 기준이 될 수 없다.

### 4.4 Panasonic의 03015M 장착 공정과 APC

Fischthal, Cieslinski(Panasonic), Beyond 0402M Placement: Process Considerations for 03015M Microchip Mounting, IPC 공개 기술논문(정확한 발표연도 not found). https://www.ipc.org/system/files/technical_resource/E15%26S26_01.pdf

Fig.3 인쇄/장착/리플로 예시; Fig.4 기판 휨 지도; Fig.5 side-view; Fig.13 APC 개념; Fig.14 기존 공정 pre/post, Fig.15 APC 공정 pre/post, Fig.16 결함 비교. 대상 03015M(0.30×0.15 mm), 16노즐 헤드 두 개를 사용하는 장비 조건을 다룬다. 저자는 공정 보정의 효과를 보고하지만 실제 개별 좌표·각 부품 등록 쌍·확대불확도·원 데이터는 not found. 이 사례는 단순한 기계 위치 분포보다 인쇄와 장착의 제어 연결을 모델링해야 할 이유를 제공한다.

### 4.5 Assembléon 양산 배치 시험 — 전후 이미지와 다른 종류의 검증

Kataoka, Klaver, 01005 production goes industry wide, Assembléon 벤더 백서(정확한 연도/발표처 not found). https://smtnet.com/library/files/upload/01005_Placement.pdf

Fig.13은 다른 reel과 robot을 사용한 72+72개 배치, 50 μm 간격의 예시로서 리플로 전후 대응쌍은 아니다. Fig.14 및 pp.10–12는 12×12 grid, 보드 12장×1,152개=13,824개 장착, 50/100 μm 간격, 0/90/180/270° 방향, 3장마다 reel/feeder 교체를 하는 시험을 설명한다. 픽업/장착 결함 0건을 보고한다. 이 사례를 활용한 계산 예:

$$
p_{upper}=1-\alpha^{1/N}.
$$

독립 동일 확률 Bernoulli 시행에서 0건 실패가 관측된 경우 1−α의 단측 상한이다. N=13,824, α=0.05이면 p_upper≈0.000217, 약 217 ppm이다. 실제 보드·노즐·reel 군집 상관 때문에 이 독립 가정은 보장되지 않는다. 0건을 모집단의 결함률 0으로 선언하지 않는다. 실제 좌표 분포의 원자료, 계측 불확도 및 동일 부품의 리플로 전후 대응 사진: **not found**.

### 4.6 공개 자료 판정표

| 자료 및 위치 | 초기 위치 정보 | 전후 자료 | 기기 불확도 / 원자료 판정 |
|---|---|---|---|
| Flextronics 01005, Fig.11–13 https://circuitsassembly.com/ca/editorial/menu-features/30631-from-the-archives.html | 45 μm 예시 | 저자 설명의 전후 사진 및 열 프로파일 | 원본 등록·좌표 불확도 not found; SPI GR&R은 별개 |
| Flextronics CSP, Fig.9–11 https://www.electronics.org/system/files/technical_resource/E18%26S07-1.pdf | 약 50% off-pad 사례 | X-ray 전후 예시 및 오차 예산 | 좌표쌍 CSV·교정·불확도 not found; 그림을 숫자로 읽지 않음 |
| Celestica/JPL, §4 Fig.2–3 https://nepp.nasa.gov/DocUploads/B3E515F4-7197-4FB2-B3C91BB81B0489BC/smta.pdf | 별도 테이프 검증 및 60/65/70% 조건 | 리플로 후 검사 결과, 열 프로파일 | 동일 부품 등록 전후쌍 not found |
| Panasonic, Fig.13–16 https://www.ipc.org/system/files/technical_resource/E15%26S26_01.pdf | APC 비교 | 전후 예시 및 결함 비교 | 명령/실측 개별 좌표·등록 불확도 not found |
| Assembléon, Fig.13–14 https://smtnet.com/library/files/upload/01005_Placement.pdf | grid 간격 및 방향, 보드/피더/reel 조건 | 배치 결과; 리플로 대응 아님 | 원 위치표·확대불확도 not found |

현장 생산 이미지가 공개되지 않은 상황에서도 산업 논문의 그림은 기하/절차 이해에 유용하다. 다만 원본이 아니라 논문에 포함된 사진/도표는 정합 오차, 센서 해상도, 원본 픽셀 스케일을 충분히 검증하기 어렵다. 이 보고서에서는 도표의 새 디지타이징이나 이미지 등록을 수행하지 않았다.

## 5. 장비 인터페이스 — IPC-CFX를 사용한 운영 데이터 계약

이 절의 목적은 학술 모델에서 가정하는 입력의 실제 취득 가능 여부를 파악하는 것이다. IPC-2591 CFX 공식 안내 및 버전 이력에서 v2.0이 2025년 3월 발행된 것을 확인했다. https://www.electronics.org/about-cfx-global-standard-smart-manufacturing-enablement

| 공개 SDK 구조 | 확인한 데이터 예 | 어댑터의 사용 규칙 |
|---|---|---|
| InstalledComponent | ReferenceDesignator, InstallationTime(선택), Stage 등 | 부품과 공정 사건 연결. 설치 시간이 없는 경우 누락으로 저장. https://cfx.aiscorp.com/html/T_CFX_Structures_InstalledComponent.htm |
| InstalledMaterial | UnitIdentifier, UnitPositionNumber, 설치/미설치 수량 및 소재 관련 구조 | 패널·단위 제품·사용 재료를 추적. https://www.connectedfactoryexchange.com/cfxdemo/sdk/html/Properties_T_CFX_Structures_InstalledMaterial.htm |
| UnitsInspected | Unit/transaction 식별 및 검사 예제; 위치 관련 DX/DY/DZ, RXY/RZX/RZY, CRD 등 | 설비별 좌표 기준과 정확한 단위 확인 후 내부 SI로 변환. 공개 예제는 실측 데이터셋이 아니며 AOI 관련 예의 InspectionMethod 표기 등은 실제 장비와 확인. https://cfx.aiscorp.com/html/T_CFX_Production_TestAndInspection_UnitsInspected.htm |
| UnitsProcessed | 공정 메시지의 오븐 컨베이어 속도, 존 읽기/설정 예 | 실제 부품 조인트 열전대 값이라고 간주하지 않고 별도 thermal_trace_id에 연결. https://cfxbroker.connectedfactoryexchange.com/html/T_CFX_Production_Processing_UnitsProcessed.htm |

이 자료는 표준 메시지/SDK 예시이며 각 장비의 실제 연동 성공을 확인한 것이 아니다. 일부 SDK 페이지는 검색 결과/문서 발췌를 확인했으나 재열람 시 캐시 오류가 발생했다. 실제 장비가 보내는 모든 필드의 정확한 단위와 좌표계, raw_image 파일 전달 여부, 서보 시계열, 하중·진공 기록의 완전한 공개 계약: **not found**.

제안하는 내부 이벤트 레코드:

- placement_command: board_id/refdes, CAD_pose, corrected_target_pose, correction_source, machine_mode, head/nozzle/feeder/lot, recipe_revision.
- placement_result: pickup_attempt_count, recognition_status, installed_status, actual_release_pose(있을 때만), cycle_start/end, motion_trace_id, pressure_trace_id, force_trace_id.
- inspection_result: phase(SPI/PRE/POST), registered_pose, pixel_scale, raw_image_uri, calibration_id, uncertainty_covariance, algorithm_version, pass/fail 및 missing 원인.
- reflow_result: actual_part_temperature_trace_id, oven_zone_setpoints, conveyor_speed, atmosphere, paste_id/lot, defect_class.
- maintenance_event: nozzle_id, elapsed_use, accumulated_cycles, flow/load/image check, cleaning/replacement outcome.

원본 메시지와 내부 정규화 결과를 같이 보존한다. 선택 필드를 0으로 채우지 않는다. 제품 제조 추적성 및 운영 메시지에 대한 근거: https://www.electronics.org/TOC/IPC-1782.pdf ; https://www.electronics.org/about-cfx-global-standard-smart-manufacturing-enablement ; https://smt.fuji.co.jp/en/topics/3439

## 6. (e) 홀드아웃 검증 — 현장에서 수행할 시험 및 사전 판정 계약

### 6.1 공개 자료를 사용하는 경우의 한계

§4의 45 μm 사진 사례, CSP의 예산식 및 X-ray 그림, APC 비교 그림, 13,824개 배치 시험을 문헌 재현·단위 검증·시나리오 범위 선택에 쓸 수 있다. 이미 공개 정답을 조사자가 읽었으며, 완전한 독립 입력 이력과 원시 측정값도 없다. 이들을 블라인드 검증 합격이라고 부르는 것은 금지한다.

완전한 등록 전후 이미지와 알려진 실제 초기 자세, 공정 이력 및 불확도를 가진 공개 held-out case: **not found**. 그러므로 다음 시험은 신규 자료를 생성하는 사전등록 계획이며 실제 합격 결과가 아니다.

### 6.2 사전등록할 검증 case M124-P1 및 M124-R1

배치 격자와 feeder/reel 변경을 포함한 산업체 시험(Assembléon) 및 동일 부품의 전후 비교 사례(Flextronics)를 참조하여, 다음과 같은 별도의 신규 시험을 제안한다. https://smtnet.com/library/files/upload/01005_Placement.pdf ; https://circuitsassembly.com/ca/editorial/menu-features/30631-from-the-archives.html

| 항목 | 고정할 시험 조건(모두 본 보고서의 제안) |
|---|---|
| 대상 | 0.40×0.20 mm 명목 크기의 실제 선택한 Murata 수동 칩 한 제품번호, 신규 PCB lot, 인증된 실제 land 도면, 스텐실 페이스트 한 종류/lot. 치수 참고 https://search.murata.co.jp/Ceramy/image/img/A01X/G101/ENG/GJM0225C1C5R9WB01-01A.pdf |
| 보류 단위 | 보정에 사용하지 않은 작업일 및 보드 12장을 시작 설계로 제안. 장비 모드·노즐·방향 균형을 갖춘 4블록, 서로 다른 보드/feeder/reel을 구분. 필요한 최종 표본 수는 훈련 보드 간 변동과 사전 요구 정밀도로 결정하고 동결 |
| 의도 명령 | 예: CAD 중심 기준 (0,0), (+20,0), (0,−20), (+20,−20) μm와 0/90/180/270° 몸체 방향. 이 오프셋은 제품의 실제 겹침 여유를 도면에서 확인한 뒤 동결하는 시험 설정값이지 기존 벤더 측정치가 아님 |
| M124-P1 입력 이력 | 인쇄 및 SPI 시간과 실제 체적·위치, fiducial 및 검증점, 명령 q_cmd, 실제 FF/FB, 보드 로딩 및 정렬, pickup/recognition/move/settle/contact/release 시각과 v(t), a(t), 압력·유량·Z 하중, mode/head/nozzle/feeder/reel, 세정 전후 상태, PRE-AOI 직전 시간 |
| P1 두 팔 | 장비가 지원하면 보정된 고생산·고정밀 모드를 분리. 각 모드에서 독립 보드를 사용하고 명목 CPH가 아닌 실제 이력 저장. Panasonic 모드 사례 https://industrial.panasonic.com/kr/products-fa/AHAH000/npm-d3-2 |
| P1 예측 | 보류 PRE-AOI를 입력에 넣지 않고 q_pre의 조건부 평균·공분산, 겹침 지표 및 픽업/실장 실패 확률을 예측한다 |
| P1 정답 | 독립 계측기의 CAD 대비 e_x,e_y(μm), e_θ(°), corrected-target 대비 오차, 원본 PRE 이미지, 장착 성공·실패, 확대불확도. 가능하면 해제 직후도 촬영 |
| M124-R1 입력 | 동일 부품의 실제 pre 측정 자세, 실제 패드/단자 및 SPI, 인쇄·장착→오븐 입구 이력, 페이스트/합금 lot, 제품 승인 리플로 레시피, 벨트 및 분위기, 실제 부품/조인트 T(t)와 액상 시간. Indium의 제팅 페이스트 수치를 다른 스텐실 재료에 적용하지 않음 |
| R1 예측과 정답 | 고정 레시피의 e_post와 Δe_reflow, 방향별 μm·°; 동일 refdes의 등록 POST 이미지 및 독립 검사 결함 결과 |
| 훈련과 보류 분리 | board/day/lot 단위 분리. 시험 결과 및 검사 이미지에 대한 접근을 제한하고 입력 스냅샷, 장비 상태, 모델 계수·코드 해시, 난수 seed, 데이터 분할, 판정 계약을 결과 개봉 전에 고정 |
| 기기 검증 | AOI별 교정 기준판/반복 시험/검사기 간 비교를 먼저 수행. IPC-9716 공개 목차의 검사기 검증 구조 참조 https://www.electronics.org/TOC/IPC-9716_TOC.pdf |

실제 입력 수치인 v(t), a(t), 실제 노즐 압력과 하중, 실제 PCB의 land 치수, 제품별 합격 기준, thermal trace 및 검증 보드 측정값: **not found**. 이 계획에서 필요한 실측 값이 확보되기 전에는 완전한 실행 가능한 검증 입력 파일이 아니다.

추가 강건성 시험: 새 노즐 ID/세정 전후/재장착에 대해 보정 영역 내에서 하나씩 변경한다. 서로 다른 노즐과 모드를 동시에 변경해 단일 원인의 계수를 주장하지 않는다. 장비 공급사에서 지원하지 않는 특수 조건을 강제로 실행하지 않는다. 유량/하중/영상의 실제 점검 가능성 근거: https://smt.fuji.co.jp/en/topics/3439 ; https://smt.fuji.co.jp/en/product/ahcr/

### 6.3 측정 및 오차 지표

같은 보드/부품 ID에서 pre/post를 대응하고 독립 fiducial 검사점의 잔차를 남긴다. 원본 영상의 측정 대상, 중심/각도 알고리즘, 영상 스케일, 교정 추적 정보 및 전후 등록행렬을 함께 저장한다. 확대불확도와 오경보/미검출을 별도 검증한다. 관련 실무 표준: https://www.electronics.org/TOC/IPC-9716_TOC.pdf ; https://www.iasonline.org/wp-content/uploads/2021/03/ILAC_G8_09_2019.pdf

조건부 평균 예측 \hat e_{ij}, 실측 y_{ij}, j=x,y,θ, n=유효 대응 측정 수, r_{ij}=\hat e_{ij}−y_{ij}:

$$
Bias_j=\frac1n\sum_i r_{ij},\qquad
MAE_j=\frac1n\sum_i|r_{ij}|,\qquad
RMSE_j=\sqrt{\frac1n\sum_i r_{ij}^2}.
$$

위치 μm, 회전 °로 평가(회전 차는 wrap). 이차원 위치 RMSE는 sqrt(Σ(r_x²+r_y²)/n)이며 두 축을 합쳐 2n으로 나눈 RMS와 다르다. 예측분포에 대한 평가:

$$
Coverage_{1-\alpha}=
\frac{N(y_i\in I_i^{1-\alpha})}{N_{valid}},\qquad
FailureRate=\frac{N_{failed}}{N_{attempt}}.
$$

I_i는 미리 선택한 수준의 예측구간 또는 영역, N_valid는 해당 측정/검사 대상의 유효 수, N_attempt는 처음 시도 수. 재시도, 탈락, 미검사, 무효 측정은 별도 집계한다. 물리적으로 랜덤한 오차의 난수 샘플을 실제 특정 부품의 오차와 일대일로 맞추도록 요구하지 않고 조건부 평균의 오차, 보드별 분산 및 분포 coverage를 검증한다. 보드 내 상관을 감안하여 독립 보드 단위의 신뢰구간을 사용한다. 이 지표는 제안 정의로 ISO 기계능력 연구의 적용 조건 및 현장 AOI 검증의 제약을 반영한다. https://committee.iso.org/standard/69642.html ; https://www.electronics.org/TOC/IPC-9716_TOC.pdf

AOI false call과 escape는 독립 기준판 또는 수동/정밀 재검사 결과와 대조한다. 예시 정의 FPR=N(실제 양품인데 AOI 불합격)/N(실제 양품), FNR=N(실제 불량인데 AOI 합격)/N(실제 불량). 분모가 0이면 not applicable. 공장의 검사 경보율과 혼동하지 않는다. IPC-9716 목차의 관리 항목과 연계한 제안이다. https://www.electronics.org/TOC/IPC-9716_TOC.pdf

### 6.4 결과를 보기 전에 허용차를 정하는 방법

ILAC-G8:09/2019는 측정 적합성 판정에서 허용 한계 TL, 수용 한계 AL, 가드밴드 w=TL−AL 및 판정 규칙의 합의를 다룬다. https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://www.iasonline.org/wp-content/uploads/2021/03/ILAC_G8_09_2019.pdf

TAKT의 모델 오차 허용량은 제품 수용 한계와 구별한다. 사전에 다음 계약을 확정한다.

1. Intended use: 장비 모드/노즐 선택의 운영 비교인지, 실제 납땜 후 수용성 예측인지 구별한다.
2. CAD와 고객 계약에서 실제 허용된 위치·각도·단자 겹침의 제품 마진 M_j를 구한다. 회전은 가장 먼 유효 단자 끝의 거리 r_max로 위치 여유에 환산한다.
3. 허용 모델 오차 δ_j=q_j M_j(0<q_j<1, 설계 담당자 사전 승인)를 배정하고, 회전의 경우 작은 각도에서 δ_θ(rad)≤δ_tip/r_max를 사용할 수 있다. 이 배분은 공학적 의사결정 제안이며 IPC의 수치가 아니다.
4. 독립 검사로 U_j(같은 물리 단위)를 구한 뒤 보수적 개별 판정 예로 |r_j|+U_j≤δ_j를 사용한다. 이는 해당 residual에 관련된 계측 확대불확도를 사용하는 guard-band 제안이다. 확대불확도, 포함인자, 반복성 및 공유 교정 오차를 기록한다. 확률 모델에 대해서는 개별 난수 잔차가 아니라 보드 평균의 신뢰상한, 예측 산포/coverage 및 제품 규격 밖 비율의 사전 허용범위를 비교한다.
5. 신규 보류 보드에서 목표값이 합격하고, 기존 모델(모드별 고정 오차 분포, 리플로 영이동 baseline) 대비 요구된 성능을 충족하는지 판단한다. 공차를 개봉 후 확대하지 않는다. 결과가 불충분하거나 측정 불확도가 크면 inconclusive로 둔다.

수치 예(실측 아님, 표준 한계 아님): 실제 제품 도면을 검토한 결과 어떤 축의 남은 허용 여유를 40 μm라고 가정하고 그 25%를 모델 오차 예산으로 배정하면 δ=10 μm다. 독립 측정 확대불확도를 3 μm로 확보하는 것을 전제하면 위 개별 판정의 잔차 허용량은 7 μm다. 최종 제품 여유 40 μm와 배분 25%, U=3 μm 모두 설명을 위한 설계 가정이다. 실제 제품을 측정하지 않았으므로 실제 허용량 및 실측 U는 not found. 실제 U가 δ를 초과하면 측정 또는 시험 설계를 개선하지 않고 합격 판정을 내려서는 안 된다.

## 7. 실무와 학술 모델의 차이

| 학술·모형에서 쉽게 가정하는 것 | 실무에서 확인되는 차이 및 M124 대응 |
|---|---|
| 장착 오차의 평균과 분산만 있으면 충분 | IPC-9850A 장비 성능, IPC-9716 검사기 성능, 제품 실제 합격은 서로 다른 시험이다. https://www.ipc.org/TOC/IPC-9850A.pdf ; https://www.electronics.org/TOC/IPC-9716_TOC.pdf |
| 축 속도를 변화시키면 연속함수로 오차가 변함 | 벤더 공개 데이터는 모드/헤드/보드 조건 단위 사양. 연속 기울기는 not found. 모드별 모델부터 시작. https://industrial.panasonic.com/kr/products-fa/AHAH000/npm-d3-2 ; https://smt.asmpt.com/en/products/placement-solutions/siplace-tx-micron/ |
| 단일 위치 오차가 곧 장착기 오차 | SPI 보정으로 목표 위치 자체가 바뀌고 AOI 피드백도 적용. https://industrial.panasonic.com/kr/products-fa/solution/smt/autonomous-line ; https://kohyoung.com/en/koh-young-process-optimizer-kpo-mounter/ |
| 임의의 연속 변수 조합을 자유롭게 실험 가능 | 설비 고유 노즐/헤드 및 적용 조건, PCB 크기, 인식과 유지보수 조건 존재. https://smt.fuji.co.jp/en/topics/3232 ; https://smt.fuji.co.jp/en/topics/3439 ; https://smt.asmpt.com/en/products/placement-solutions/siplace-tx-micron/ |
| 실패는 큰 위치 오차로 표현 | 픽업/인식 실패와 누락은 별개의 사건. 실제 현장 노즐 관리에서 이런 사건을 관리. https://smt.fuji.co.jp/en/topics/2806 |
| 리플로 자기정렬은 항상 이득 | OSP/질소/공기, 부품/패드 및 재료 조건에 따라 젖음/정렬 결과가 달라지는 산업 보고. https://www.electronics.org/system/files/technical_resource/E18%26S07-1.pdf ; https://circuitsassembly.com/ca/editorial/menu-features/30631-from-the-archives.html |
| 많은 부품이 배치되면 독립 표본 수가 충분 | 같은 보드·노즐·reel에 종속될 수 있는 시험 구조. ISO 22514-3의 기계능력 시험 범위 제약을 참고하고 보드 단위로 분리. https://committee.iso.org/standard/69642.html ; https://smtnet.com/library/files/upload/01005_Placement.pdf |
| 공개 사진에서 픽셀 단위로 정확도를 알 수 있음 | 산업 자료 그림은 정량 등록 및 교정 불확도를 생략한 경우가 있다(§4). IPC-9716의 계측기 성능 확인이 필요. https://www.electronics.org/TOC/IPC-9716_TOC.pdf |

확립된 내용은 단계별 검사와 시험 목적 구분, 기하학과 계측의 정의다. 일반적인 실무로 공개된 것은 장비 모드별 사양, 노즐 유지보수, 재료별 리플로 레시피, 검사 및 장착 목표의 연결이다. 논쟁적이거나 조건부인 것은 초기 어긋남의 허용 범위와 자기정렬의 정도, 고속화와 위치 산포의 관계, 벤더 자동 보정 성능의 독립 현장 효과다. 특정 산업 시험의 상반된 결과를 평균 내어 보편 물리 상수로 만들지 않는다.

## 8. TAKT 공통 엔진에 적재할 형태

아래는 구현·데이터 계약 제안이며 이번에 실제 시뮬레이터 코드를 변경하거나 현장 실험을 수행하지 않았다.

- 모델 ID: smt_placement_mode_conditioned_v1; 독립 후속 모델 smt_reflow_endpoint_recipe_v1.
- 공장 틱 사이에 여러 장착 사건을 처리하는 이벤트 스케줄을 사용한다. 부품당 등가 CPH 간격을 축 운동의 실제 물리시간으로 대체하지 않는다.
- 실장 완료에 따라 물리적 자세가 한 번 갱신된다. 노즐·헤드·보드의 공유 상태, 실제 보정 입력, 사건의 난수 상태와 시각을 저장·복원한다.
- 원본 부품 형상과 pad/terminal 다각형을 연결해 center pose와 overlap을 별도 출력한다.
- 실제 유효전력/공기 사용량을 유틸리티 장부에 기록한다. 공급 사양만 있는 경우 capacity_requirement로 표시하고 measured_usage로 기록하지 않는다.
- 모드 또는 유지보수 변경의 효과를 what-if로 비교할 때 보정된 물리 파라미터와 벤더 사양 prior를 구별한다. 관련 레버의 실제 효과 계수는 독립 검증 전에는 불확실하다.
- 계측기 상태가 부적합할 때 물리적 위치를 임의로 변경하지 않고 inspection_uncertain 또는 missing으로 기록한다.
- 리플로 단계에서 실제 열 이력이 없는 경우 고정 레시피의 끝점 모델만 허용한다. 신규 재료나 기하 조건의 외삽은 OOD로 명시한다.

| 데이터 계층 | 필수 메타데이터 |
|---|---|
| vendor_spec | 벤더/모델, 제품·부품군, 모드/헤드/보드 범위, IPC 시험 여부, 표기 정확도 정의, CPH 정의, 원 URL과 페이지 |
| machine_characterization | 인증 기준판, 반복 시험의 n, bias/s/cov, 픽업 실패율 및 분모, 속도/노즐/조건, 교정 불확도, 원기록 ID |
| product_calibration | 제품 도면/lot, PCB/paste/노즐 상태, 원본 SPI/PRE/POST, 실제 보정값 및 계측 모델 |
| model_parameter | 값 및 단위, 실제 식별 방법, 장비/부품/모드 적용 범위, 출처, calibration_set, heldout_set, 계수 신뢰구간, 적격성 판정 |
| evidence_state | SPEC_ONLY, PROCESS_CASE, CALIBRATED, HELDOUT_VALIDATED, NOT_FOUND, OOD 등. SPEC_ONLY를 현장 검증으로 자동 승격 금지 |

현장 표준·공급사 근거: https://www.ipc.org/TOC/IPC-9850A.pdf ; https://www.electronics.org/TOC/IPC-9716_TOC.pdf ; https://www.electronics.org/about-cfx-global-standard-smart-manufacturing-enablement ; https://smt.fuji.co.jp/en/topics/3439 ; https://industrial.panasonic.com/kr/products-fa/AHAH000/npm-d3-2

## 9. 조사 한계 및 아직 찾지 못한 근거

조사 범위는 공식 IPC/ISO/IEC/ILAC 문서, 장비 제조사 Panasonic/ASMPT/Fuji, 부품 및 재료 제조사 TI/Murata/Indium, 진공 장비 Schmalz, 실장업체 Flextronics/Celestica/Assembléon의 공개 문서와 표준 데이터 인터페이스다. 검색 주제는 placement accuracy machine characterization, fiducial, nozzle maintenance flow, mode CPH, AOI process control, IPC-CFX, 01005 self alignment, CSP X-ray pre/post, APC 03015M, reflow placement tolerance 등이었다.

표준 전문이 유료이거나 공개 목차/서문으로 제한되었다. IPC-9850A 및 IPC-9716, IPC-1782, ILAC-G8, Indium PDS 등은 공개 페이지/스크린샷을 확인했다. 일부 산업 논문 및 벤더 PDF(Arra, Fischthal, Assembléon, NASA NEPP, TI, Murata, Panasonic 등)의 스크린샷은 캐시 오류가 발생했고 공개 본문·텍스트·그림 설명을 사용했다. 원시 그림의 새 등록 및 디지타이징은 하지 않았다. 따라서 그림 내 좌표를 독립적으로 재계측했다는 주장은 하지 않는다. 일부 발행일/정확한 학술대회 정보가 없는 산업 백서는 not found로 명시했다.

- 실제 노즐 단독 기계 반복성 및 진공/하중/속도와 장착 오차를 연결하는 범용 독립 계수: not found.
- 서로 다른 생산 장비에 공통인 장착 속도/오차 연속 함수 및 비선형 실패 경계: not found.
- 완전한 등록 전후 원본 이미지·실제 명령·위치·계측 불확도·시간 이력을 묶은 공개 데이터셋: not found.
- 실제 제품별 수용성 표준의 계약 판본 전문과 실제 제조사 적합성 검사 성적서: not found.
- 실장 및 리플로의 신규 독립 held-out 실제 입력·예측값·정답·합격 결과: not found.
- CFX 기반 이 시스템의 장비별 완전 연동 및 제공되는 실측 필드 검증: not found.

찾지 못했다는 표시는 공개 자료의 부존재를 증명하지 않는다. 현장 사양은 대체 자료로 명시하고, 모델 구조·시험 조건·공차 배분 등 본 보고서가 정한 선택은 구현을 위한 제안으로 남긴다.

## 10. 최종 권고 — 이번 시각이 우리 사례에서 바꾸는 것 → 출처

| ID | 우리 사례의 변경 사항 | 출처 URL |
|---|---|---|
| P1 | 장착기 특성화, PRE-AOI의 측정 능력, POST 조립품 수용성의 검증 판을 분리 | https://www.ipc.org/TOC/IPC-9850A.pdf ; https://www.electronics.org/TOC/IPC-9716_TOC.pdf ; https://webstore.iec.ch/en/publication/27512 |
| P2 | 고정 정확도 한 값 대신 장비·모드·헤드·노즐·PCB 범위별 파라미터 테이블. CPH와 실제 운동속도 분리 | https://industrial.panasonic.com/kr/products-fa/AHAH000/npm-d3-2 ; https://smt.asmpt.com/en/products/placement-solutions/siplace-tx-micron/ ; https://smt.fuji.co.jp/en/topics/3232 |
| P3 | 노즐의 유량·저항·팁 상태 및 픽업률과 세정·교체 이력 연결; 개별 픽업 실패 분기 | https://smt.fuji.co.jp/en/topics/3439 ; https://smt.fuji.co.jp/en/topics/2806 ; https://smt.fuji.co.jp/en/product/ahcr/ |
| P4 | 실제 공급 공압과 노즐 유효 진공을 구분; 흡착 안전 스크리닝만 적용하고 직접 오차 계수는 실측 | https://eu.connect.panasonic.com/sites/default/files/media/document/2026-01/NPM-DX_en_26_0101_1.pdf ; https://www.schmalz.com/en-fi/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup ; https://smt.fuji.co.jp/en/topics/3232 |
| P5 | CAD 목표, SPI feed-forward와 AOI feedback을 포함한 실제 명령, 측정 자세를 따로 저장 | https://industrial.panasonic.com/kr/products-fa/solution/smt/autonomous-line ; https://kohyoung.com/en/koh-young-process-optimizer-kpo-mounter/ |
| P6 | 개별 제품번호·실제 단자 CAD 및 제조 공차를 사용. CSP의 오차 예산은 제품별로 계산 | https://search.murata.co.jp/Ceramy/image/img/A01X/G101/ENG/GJM0225C1C5R9WB01-01A.pdf ; https://search.murata.co.jp/Ceramy/image/img/A01X/G101/ENG/GRM022R60J105ME01-01A.pdf ; https://www.electronics.org/system/files/technical_resource/E18%26S07-1.pdf |
| P7 | 리플로 전후 자세는 독립 공정 상태; 자기정렬 capture 범위와 실패 판정을 패키지/재료별로 보정 | https://circuitsassembly.com/ca/editorial/menu-features/30631-from-the-archives.html ; https://www.ti.com/lit/an/slua271c/slua271c.pdf?ts=1750257112111 ; https://www.indium.com/wp-content/uploads/2025/03/SAC305-PicoShot-WS-5M-PDS-100307-R1-1.pdf |
| P8 | 공개 그림의 증거 등급을 정성·집계·원자료로 분리. 실제 등록 및 기기 불확도 없으면 독립 정량 검증 금지 | https://www.electronics.org/system/files/technical_resource/E18%26S07-1.pdf ; https://nepp.nasa.gov/DocUploads/B3E515F4-7197-4FB2-B3C91BB81B0489BC/smta.pdf ; https://www.ipc.org/system/files/technical_resource/E15%26S26_01.pdf |
| P9 | IPC-CFX 및 위험 기반 추적성을 참고해 board/refdes/nozzle/recipe/inspection ID 연결 | https://www.electronics.org/about-cfx-global-standard-smart-manufacturing-enablement ; https://cfx.aiscorp.com/html/T_CFX_Structures_InstalledComponent.htm ; https://cfx.aiscorp.com/html/T_CFX_Production_TestAndInspection_UnitsInspected.htm ; https://www.electronics.org/TOC/IPC-1782.pdf |
| P10 | 독립 보드·노즐·reel의 보류 시험, 실패 분모, 결과 공개 전의 모델 공차와 가드밴드 승인 | https://smtnet.com/library/files/upload/01005_Placement.pdf ; https://committee.iso.org/standard/69642.html ; https://www.iasonline.org/wp-content/uploads/2021/03/ILAC_G8_09_2019.pdf ; https://www.electronics.org/TOC/IPC-9716_TOC.pdf |
