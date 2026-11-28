---
id: S117-webgpt
question_id: S117
domain: semiconductor-processes
source: webgpt
title: 패키지 개별 분리의 절단 손실과 박리
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_SINGULATION 행의 공정 모델·실측 연결 한계
---
# S117 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S117 연구 보고서 — 몰딩된 패키지 배열의 개별 절단(singulation) 수율 손실 축약 물리 모델

조사일: 2026-11-28. 목적: TAKT와 같은 이산시간 제조 시뮬레이터에서 몰딩 완료품을 개별 패키지로 분리할 때, 절단 조건·재료·지지 상태로부터 치핑, 모서리 균열, 계면 박리 및 그로 인한 패키지 단위 수율 손실을 예측하기 위한 최소 모델과 독립 검증 계약을 제안한다.

## 0. 요약 및 채택 판정

**권고: 절단 경로/지지 상태 기반의 국소 하중 모델 + 벌크 파괴인성 및 혼합모드 계면 에너지 방출률 판정 + 패키지별 확률적 불량 판정의 3층 모델을 채택하되, 정량 수율 예측은 보류한다.**

- [확립] 균열이 이미 있는 탄성체에서 응력확대계수 또는 에너지 방출률을 재료의 임계값과 비교하여 성장 개시를 평가하는 파괴역학의 틀은 확립되어 있다. 이종재료 계면은 모드 혼합비와 기준 길이의 정의가 중요하다. Rice (1988), Journal of Applied Mechanics 55(1), 98–103, https://doi.org/10.1115/1.3173668 ; Hutchinson & Suo (1991), Advances in Applied Mechanics 29, 63–191, https://doi.org/10.1016/S0065-2156(08)70164-9 .
- [직접 관측] Wu, Tan, Xue, Ng & Li (2022), IEEE IMPACT의 DFN 시험에서 일반 절단(normal cut)과 스트립 내부에서 시작하는 chopper cut의 C-SAM 박리 관측 비율은 각각 0.31%, 3.35%였다. 시작 위치 부근 집중과 회전수·냉각 조건의 영향도 보고했다. 이것은 특정 DFN 실험의 결과이지 보편 불량률 또는 제품 간 전이 가능한 계수가 아니다. https://doi.org/10.1109/IMPACT56280.2022.9966629 ; https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page391.html ; https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page392.html .
- [독립 물성] Shirangi, Müller & Michel (2009), ICF12는 별도 Cu/EMC 이중재 시편의 혼합모드 인성과 습열 이력을 측정했다. 실온 무열화 시편의 4점 굽힘과 ENF 평균은 각각 26.0 및 58.7 J/m²로 보고되었으며, 동일 ENF 계열에서도 상태에 따라 달라졌다. 이것은 절단 하중 또는 절단 수율의 계수가 아니다. https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 .
- [독립 물성] Nakamura, Yamaguchi, Tanaka & Okubo (1993), Polymer 34(15), 3220–3224의 특정 실리카 충전 EMC에서 벌크 Kc 1.6–2.2 MPa·√m가 측정되었다. 계면 Gc와 혼용할 수 없으며 열충격용 데이터다. https://cpsm.kpi.ua/polymer/1993/15/3220-3224.pdf .
- [미확보] 동일 제품·동일 로트에 대해 절단 경로별 시간-힘-온도-지지 이력, 단면 원시 좌표, 절단 전후 C-SAM 대응 영상, 불량 정수 및 계측 불확도를 모두 갖춘 공개 데이터: not found. 절단 하중 변환 계수, 패키지별 초기 미세균열 분포 및 불량 확률 계수의 독립 실측값: not found.
- [판정] 공통 엔진에 인터페이스, 보존식, 재현성 시험, 물성 카드, 공개 자료의 제한적 비교를 구현하는 것은 가능하다. 그러나 현재 자료만으로 양산 수율 절대값 정확도, 새로운 EMC/기판 전이 정확도, 자동 최적 레시피를 승인하지 않는다. 이 판정은 본 보고서의 설계 권고이며 ASME V&V 10-2019의 신뢰성 평가 틀을 참고했다. https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 .

## 1. 범위, 가정, 조사 방법 및 근거 수준

### 1.1 공정 경계

본 보고서의 기본 대상은 transfer molding 또는 이에 준하는 몰딩과 필요한 경화가 끝난 MAP(molded array package) 또는 strip을 다이아몬드 블레이드로 관통 절단하는 공정이다. 웨이퍼 상태의 Si die dicing과는 별개다. QFN/DFN은 리드프레임과 몰딩 수지를 가로질러 자르는 대표 사례다. BGA/기판 기반 패널은 절단 대상 재료가 달라 별도 프로파일로 둔다. Freescale Semiconductor, AN1902 Rev.7.0 (2014), §3.3 및 Fig.2–5: https://community.nxp.com/pwmxy87654/attachments/pwmxy87654/kinetis/34885/1/AN1902.pdf ; DISCO QFN 처리 자료: https://www.discousa.com/kr/solution/library/dicing/qfn.html ; ADT 응용 가이드: https://www.adt-co.com/wp-content/uploads/2024/07/Blades-A3-270624-WEB.pdf .

공정 시작은 몰딩/경화 및 앞선 단계가 끝난 스트립이 지그 또는 테이프에 고정되어 절단 기준 좌표를 갖는 시점으로, 종료는 절단·필요 세척 및 분리·직후 외관/치수/C-SAM 검사를 완료한 시점으로 정의한다. 실제 공정 순서에서 marking, plating, tape removal 등은 제품에 따라 다르므로 고정 순서로 강제하지 않는다. Cypress Semiconductor, Transition to Saw QFN (2008), Fig.5, p.9: https://community.infineon.com/gfawx74859/attachments/gfawx74859/KnowledgeBaseArticles/3383/1/TransitiontoSawQFN.pdf ; MaxLinear, QFN/DFN Assembly Generic QC Flow & Control Plan: https://www.maxlinear.com/document?id=22112 .

본 모델에서 wettable flank의 부분 절단→도금→관통 절단은 별도의 패스 이력을 갖는다. 레이저 절단, punching, chemical etching, routing은 같은 수율 함수를 재사용하지 않는 별도 어댑터로 정의한다. Soreda & Antilano (2019), International Research Journal of Advanced Engineering and Science, Fig.1.0 및 Fig.2.0: https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N4P217Y19.pdf ; Rodriguez & Gomez (2019), 동 학술지 4(1), p.294: https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N1P306Y19.pdf .

### 1.2 근거 태그와 접근 한계

| 태그 | 의미 |
|---|---|
| 확립 | 표준, 파괴역학 유도식, 반복 검증된 원리. 대상 재료에서 계수 확인이 여전히 필요 |
| 직접 관측 | 저자가 해당 시편/제품에 실제 적용하여 보고한 실험 결과 |
| 관행/업체 | 제조사 가이드, 공정 관리 절차, 장비 적용 범위. 독립 검증 자료로 승격하지 않음 |
| 제한/논쟁 | 조건 의존성, 다른 자료의 차이, 가설 또는 전이 근거 부족 |
| 제안 | 이 보고서에서 만든 모델, 변수 정의 또는 시험 계약. 문헌 공식 그 자체와 구별 |
| not found | 조사 범위 내에서 해당 수치, 원자료, 정의 또는 접근 가능한 근거를 확인하지 못함 |

검색 범위: IEEE IMPACT/EPTC, 반도체 후공정 논문, Polymer, Engineering Fracture Mechanics, Acta Materialia, ASTM, IPC/JEDEC, 제조사 응용자료, NIST/ASME, 특허 실시예. 검색어는 molded package/array singulation, QFN/DFN package saw, chipping, delamination, kerf, feed, cross section, fixture, EMC/Cu fracture toughness, mixed mode, cohesive zone, acoustic microscopy 등을 조합했다. 공개 본문을 열어 읽은 자료와 공개 초록/검색 색인만 읽을 수 있었던 자료를 구별하였다. 특히 Wu 2022의 proceedings HTML은 직접 열기 요청에 cache miss가 발생해 출판 원문 페이지의 검색 색인 텍스트(389–392)를 이용했다. 논문 전체 도표 이미지는 확인하지 못했다. 여러 PDF의 페이지 스크린샷 요청도 실패했으며, J-STD-035의 공개 본문 p.1 스크린샷은 확인했다. PDF 표의 웹 추출 텍스트 및 도표 수치 라벨을 이용하되, 보이지 않는 원시 수치를 추정하여 채우지 않았다. 유료 논문을 읽었다고 주장하지 않는다. 본 보고서는 체계적 문헌고찰의 완전성을 주장하지 않으며 새 실험은 수행하지 않았다.

## 2. (a) 입력·출력, 공정 관측량 및 계측 설계

### 2.1 제품, 기계, 치구를 분리한 입력 계약

[관행] 실제 장비에는 테이프 고정 및 진공 지그 고정 방식이 있고, 블레이드 종류에 따라 마모와 치수 불량 양상이 달라질 수 있다. DISCO, QFN Package Processing: https://www.discousa.com/eg/solution/library/dicing/qfn.html . 따라서 아래는 그 장비 구성을 포괄하기 위한 **제안 스키마**다. 기호는 특별히 표시하지 않으면 SI로 저장하며 표시 단위를 별도로 둔다.

| 변수 | 단위 | 획득 방법 및 메타데이터 |
|---|---|---|
| array_id, package_id, cut_id, pass_id | 식별자 | 원 스트립의 행·열과 제품 ID, 시작/종료 좌표, 경로 순서. 양쪽 인접 패키지 연결 |
| x(t), y(t), z(t), v_f(t) | m, m/s (표시 mm, mm/s) | 실제 엔코더 기록. 진입/가속/정속/감속/정지, Z 진입 순서를 분리 |
| N(t), R(t), b_b(t) | rpm, m, m | 회전계, 블레이드 외반경, 실측 폭/두께. 드레싱 시각, 절단 누적거리, 런아웃 |
| d_g, blade_bond, concentration | µm, 범주, 제조사 정의 | 다이아몬드 입도, 결합재, 입자 농도 및 블레이드 ID |
| h_cut(t), w_s, e(t) | m | 절입 깊이, 설계 street 폭, 절단 중심 오프셋. 광학/비접촉 높이계와 정합 |
| F_x,F_y,F_z, P_sp | N, W | 동력계/로드셀, 스핀들 토크·전력. 공회전 baseline, 시간 동기, 신호 대역폭 |
| Q_w,T_in,T_edge | m³/s, K, K | 교정 유량계, 냉각수 입구 및 가능하면 절단 모서리 온도. 노즐 형상 및 방향 |
| fixture_type,p_vac,A_eff,L_s,k_s | 범주, Pa, m², m, N/m | 지그·테이프 구분, 진공 차압, 유효 면적, 지지 간격, 힘-변위로 얻은 유효 지지 강성 |
| t_i, E_i, ν_i, α_i, Tg_i | m, Pa, 무차원, K⁻¹, K | 층별 두께 및 재질. 단면·도면, 굽힘/인장, TMA/DMA, 측정 온도 및 주파수 |
| c_i, cure_i, σ_res | kg/m³ 또는 정의된 질량분율, 무차원, Pa | 초기 수분·경화도·잔류응력/곡률 및 몰드/보관 이력. 단위 정의 필수 |
| a0, A0, Gc(ψ,T,c), Kc | m, m², J/m², Pa√m | 초기 결함, 계면별 인성 곡선, 벌크 인성. 별도 시험과 불확도 |
| surface/stack ID | 범주 | EMC grade/lot, 실리카 크기·충전량, Cu 또는 Ni/Pd/Au 도금·거칠기, substrate, solder mask, die attach, Si 위치 |
| N_in, D0, N_inspected | 개 | 투입 패키지 위치 수, 선행 공정 불량 상태, 검사 완료된 고유 패키지 수 |

근거: Wu 2022의 재료·절단 DOE 및 C-SAM, https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page389.html ; https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page390.html ; Shirangi 2009의 물성 계측 및 환경 이력, https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 ; Calabretta et al. (2022), https://doi.org/10.1016/j.engfracmech.2022.108339 ; ADT, https://www.adt-co.com/wp-content/uploads/2024/07/Blades-A3-270624-WEB.pdf . 실제 장비용 로드셀/온도 센서 배치, 공정 중 유효 지지강성 수치, 신호 대역폭: not found. 이들은 측정 권고이지 확인된 표준 장비 사양이 아니다.

### 2.2 Kerf·위치 오차·치핑을 분리 계측

[제안] 절단 중심선에 수직한 단면에서 손상되지 않은 두 절단 벽 위치를 u_L(s,z), u_R(s,z), 설계 street 중심을 u_0(s)라 한다. s는 경로 방향 거리(m), z는 두께 방향 좌표(m)다.

$$
w_k=u_R-u_L,\qquad e=(u_L+u_R)/2-u_0,\qquad
m_{\min}=(w_s-w_k)/2-|e|.
$$

모두 m이며 현장에서는 µm로 출력한다. m_min은 대칭 street를 가정한 최소 남은 여유폭이다. 실제 치핑 영역은 별도 마스크로 저장하고 정상 절단벽으로부터 활성부 쪽 최대 침입 깊이 c_max(µm), 균열 끝까지 길이 a_max(µm), sidewall taper, 버 최대 길이 b_max(µm)를 따로 보고한다. 치핑이 포함된 전체 손상 폭을 정상 kerf와 혼동하지 않는다. 단면의 top/middle/bottom에서 폭을 얻어 깊이별 테이퍼를 기록한다. 절단 전 fiducial 및 pitch를 측정하고 절단 후 동일 좌표계로 등록한다. 테이프 신장 후 벌어진 패키지 간격은 원래 kerf가 아니므로 등록 보정 없이 사용하지 않는다.

[관행/근거] DISCO의 kerf check 자료는 광학 인식 오류 및 블레이드 두께에 따른 kerf 설정을 구분한다. https://www.disco.co.jp/eg/products/manual_dl/book_kerfcheck.html . MEPTEC Report Vol.24 No.4 (2020 Winter)의 Fig.2는 웨이퍼 절단에 대한 kerf width, margin, position 등을 구분한다. 패키지에 적용하는 위 수식은 기하 정의를 차용한 제안이다. https://www.meptec.org/Downloads/MTReport_24.4.pdf .

추천 측정 절차:

1. 교정 눈금으로 픽셀 길이 s_pix(µm/pixel)를 얻고 밝기/경계 검출 조건을 고정. 두 경계 픽셀 차이 Δn에 대해 w_k=s_pix Δn.
2. 시작·중앙·종료 및 교차점의 cut section을 원시 영상과 함께 보존. 각 위치의 반복 측정, 방향, 시편 연마/절단 손상 여부 기록.
3. 광학 외관으로 치핑·버를, 단면 광학/SEM으로 내부 균열과 실제 층 구성·깊이를 확인. C-SAM으로 특정 깊이 계면의 결함 투영 면적을 확보. C-SAM B-scan은 단면 방향 정보이며 파괴 단면 SEM과 동일 관측이 아니다.
4. 영상 검출 임계값, 작업자, 장비, 해상도, 검출한계 LOD, 검사 불능 부위 및 교정 정보를 저장한다.

근거: IPC/JEDEC J-STD-035 (1999), §2.1–2.4 공개 p.1: https://www.ipc.org/TOC/J-STD-035.pdf ; J-STD-035A-2022의 범위: https://webstore.ansi.org/standards/ipc/IPCJEDECSTD035A2022 ; Wu 2022의 microscope, C-SAM, SEM 사용: https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page390.html . 본 보고서에서 특정 QFN 장비의 실제 픽셀당 길이, 측정 반복 표준편차, C-SAM 주파수/초점/검출한계 및 검증된 kerf 측정 불확도: not found.

### 2.3 지지 상태와 절단 경로

[제안] 지그 진공 차압에 대한 이상적 누름힘은

$$F_{\rm hold}=|\Delta p|A_{\rm eff},\quad k_s=\Delta F/\Delta \delta.$$

F_hold는 N, Δp는 Pa, A_eff는 m², k_s는 N/m, δ는 m. 진공 유지력을 절단방향 마찰력 또는 동적 강성과 동일시하지 않는다. 실사용 테이프는 점탄성·박리·지지 면적 변화를 별도 관리한다. 스트립의 연결이 끊어질 때 각 패키지의 지지 경계가 바뀌므로 cut graph에서 활성 연결을 제거하고, 새 지지 조건의 응답표를 선택한다. 절단 시작부, 자유단, 남은 브리지, 직교 패스 교차점, scrap 위치를 기록한다. 근거: 제조사의 지그/테이프 구분 https://www.discousa.com/kr/solution/library/dicing/qfn.html ; Wu 2022의 normal/chopper 경로 및 시작부 집중 현상 https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page391.html . k_s나 hold-to-load 변환의 공개 숫자: not found.

### 2.4 불량·수율의 분모와 공정 귀속

[제안] 계면 j의 박리 면적 비율은 d_j=A_delam,j/A_ref,j. A_delam,j는 C-SAM의 검증된 박리 투영 면적(m²), A_ref,j는 검사 가능한 해당 계면 면적(m²). 패키지 전체 평면 면적, 모든 리드의 합, 개별 리드 접착 면적은 서로 다른 분모이므로 반드시 명시한다. 검출 불능 부분을 양품으로 처리하지 않는다. B-scan/SEM 균열 길이와 C-SAM 면적은 다른 지표로 관리한다. 관련 표준: https://www.ipc.org/TOC/J-STD-035.pdf .

패키지 i의 공정 직전 상태 B_i^0, 절단 직후 상태 B_i^1을 제품 판정 규칙에 따라 0=양품, 1=불량으로 정의한다. 평가용으로는 결측을 별도 상태로 둔다. 신규 불량 지표 I_i=1(B_i^0=0 and B_i^1=1).

$$
p_{\rm new}=\frac{\sum_i I_i}{N_{\rm pre-good,paired}},\qquad
Y_{\rm step}=1-p_{\rm new},\qquad
p_{\rm inspect}=\frac{N_{\rm reject}}{N_{\rm inspected}},\qquad
Y_{\rm gross}=\frac{N_{\rm released-good}}{N_{\rm in}}.
$$

N_pre-good,paired는 양호한 선행 상태와 절단 후 상태를 모두 확인한 패키지 수다. N_inspected는 검사 완료된 고유 패키지 수, N_in은 투입 위치 수, N_released-good은 출고 판정 양품 수. 불량률 %는 100p, ppm은 10^6p. 수식은 이 보고서의 지표 정의다. 균열·박리·버·치수 불량이 한 패키지에 중복되면 원인별 개수는 별도 기록하되 수율 분자는 합집합으로 1개만 센다. 선행 몰딩 불량, 미절단, 분실, 보류, 검사 미완료를 별도 집계하고, 최종 전기시험 불량을 전부 절단 불량으로 귀속하지 않는다. 검사 관리 사례: https://www.maxlinear.com/document?id=22112 ; 절단 후 측정 사례: https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page390.html .

## 3. (b) 표준·지배 방정식 및 축약 모델

### 3.1 적용할 표준 및 1차 근거

| 문헌 또는 표준 | 용도 | 적용 한계 | URL |
|---|---|---|---|
| ASTM D5045-14(2022), 플라스틱의 평면변형률 파괴인성 | 벌크 EMC의 SENB/CT로 K_Ic, G_Ic | 균질 유효 물성, 선형탄성 및 두께 유효성 필요; 이종 계면에 직접 적용 금지 | https://store.astm.org/d5045-14r22.html |
| ASTM D6671/D6671M-22 | MMB 혼합모드 측정 원리 | 주 대상은 단방향 연속섬유 탄소섬유 적층재. EMC/Cu 적합 규격이라고 주장하지 않음 | https://store.astm.org/d6671_d6671m-22.html |
| IPC/JEDEC J-STD-035(1999), J-STD-035A(2022) | 비밀봉 패키지 비파괴 음향 검사 | 제품별 허용 박리 면적/불량 기준을 자동 제공하는 보편 수율식 아님 | https://www.ipc.org/TOC/J-STD-035.pdf ; https://webstore.ansi.org/standards/ipc/IPCJEDECSTD035A2022 |
| ASTM E4-24 | 정적/준정적 힘 시험기 교정 및 추적성 | 동적 절단 힘 센서의 전체 주파수 응답 교정은 별도 | https://store.astm.org/standards/e4 |
| Freescale AN1902 Rev.7.0 (2014) | MO-220/QFN 및 MO-229/DFN 형상 관련 참조 | 제품 도면별 치수 및 공차 확인 | https://community.nxp.com/pwmxy87654/attachments/pwmxy87654/kinetis/34885/1/AN1902.pdf |
| ASME V&V 10-2019 | 계산 고체역학 검증·확인·불확도 평가 | 정해진 절단 수율 합격 허용오차를 주는 규격 아님 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 |

몰딩된 배열 절단 전용의 보편 하중→치핑/박리→수율 계산 표준, 전 제품 공통 chip-out µm 허용한계, 제품과 무관한 절단 전후 C-SAM 불량 판정 수치: not found. 유료 표준은 공개 scope만 활용했고 본문 세부 수치나 준수 여부를 확인하지 않았다.

### 3.2 1층: 절단 부하와 열 상태(제안 축약식)

경로의 재료별 실제 제거 단면 A_cut,i(s) (m²)는 CAD 또는 실측 단면에서 얻고 v_f≥0이면

$$
v_s=2\pi R N/60,\quad
f_{\rm rev}=60v_f/N,\quad
\dot V_i=A_{{\rm cut},i}v_f,\quad
P_c=P_{\rm loaded}-P_{\rm idle}.
$$

v_s는 블레이드 주변속도(m/s), f_rev는 1회전당 이송거리(m/rev), N은 rpm, R은 m, Vdot_i는 m³/s, P_c는 W. f_rev는 N>0일 때만 정의하며 그릿별 미절삭 두께와 같지 않다. 직사각형 관통 절단이면 A_cut≈w_k h_cut이나 다층 패턴/부분 절단은 실제 층별 교차면적을 사용한다. 공회전 전력은 같은 RPM·냉각 조건에서 빼고 전기 입력 전력은 효율 보정 없이 기계 절삭 전력으로 간주하지 않는다. 권고 물리량은 장비의 회전속도·feed·블레이드 선택 근거 https://www.adt-co.com/wp-content/uploads/2024/07/Blades-A3-270624-WEB.pdf 와 절단 DOE https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page390.html 를 바탕으로 한 기하·에너지 정의다.

보조 응답식:

$$
P_c\simeq \sum_i u_i\dot V_i,\qquad F_t=P_c/v_s,\qquad
\mathbf F_{\rm local}=\mathcal F(F_t,v_f,N,h_{\rm cut},b_b,d_g,\text{wear},k_s,\text{entry/exit},\text{stack}).
$$

u_i는 재료별 유효 비절삭 에너지(J/m³=Pa), F_t는 평균 접선력(N), F_local은 국소 하중 벡터(N). F_t는 절삭 전력에서 추정한 평균값이며 순간 그릿 충격이나 feed 방향 힘을 직접 나타내지 않는다. u_i와 F_local 응답표는 각각 다층 시편 동력/제거량 실험과 동기화된 힘 센서 실험으로 독립 식별한다. 혼합층 효과는 측정 잔차로 검증한다. 이 식을 실제 QFN에 정량 적용할 공개 보정 계수 범위: not found.

[제안] 최소 열 상태:

$$
C_{\rm th}\frac{dT_e}{dt}=\chi P_c-H(Q_w)(T_e-T_w)-K_b(T_e-T_b).
$$

T_e는 모서리 유효 온도(K), T_w는 냉각수 입구 온도(K), T_b는 기판/지그 온도(K), C_th는 국소 유효 열용량(J/K), χ는 공작물 국소 열 유입 분율(0~1의 모델 제약), H 및 K_b는 W/K, Q_w는 m³/s. 한 구간 내 계수·입력 일정이면 λ=(H+K_b)/C_th, T_ss=(χP_c+HT_w+K_bT_b)/(H+K_b), 다음 상태는 T_e(t+Δt)=T_ss+(T_e(t)-T_ss)exp(-λΔt). H+K_b=0이면 에너지 적분으로 처리한다. 수분·경화·잔류응력은 초기/이력 상태로 별도 전달한다. 열 상태는 위험을 매개하지만 블레이드 마찰면의 실제 최고온도라고 주장하지 않는다. 열/냉각 중요성의 직접 실험 근거: https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page392.html ; 온도와 계면 인성의 독립 근거: https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 . χ, H(Q), C_th, K_b의 공개 실측 범위: not found. 센서 온도와 실제 균열 위치 온도의 전이 측정이 필요하다.

### 3.3 2층: 벌크 모서리 균열 및 박리의 물리 판정

[확립, 선형탄성 모드 I의 단순화] 단일 재료의 작은 모서리 균열에 대하여

$$
K_I=Y_g\sigma_n\sqrt{\pi a},\qquad
G=K_I^2/E',\qquad
E'=\begin{cases}E&\text{plane stress}\\ E/(1-\nu^2)&\text{plane strain}.\end{cases}
$$

a는 균열 길이(m), σ_n은 국소 인장 응력(Pa), Y_g는 무차원 형상/경계 계수, E는 Young률(Pa), ν는 Poisson비, K_I는 Pa√m, G는 J/m². K_I≥K_Ic 또는 해당 조건 G≥G_Ic일 때 성장 개시를 평가한다. 균열 없는 자유 모서리의 특이응력, 큰 소성 영역, 불균질 그릿 규모의 파괴, 강한 점탄성 상태에는 이 식을 그대로 쓰지 않는다. 균열 성장 개시와 검출 가능한 chip-out 면적/깊이는 같은 사건이 아니다. ASTM D5045 scope: https://store.astm.org/d5045-14r22.html ; Hutchinson & Suo: https://doi.org/10.1016/S0065-2156(08)70164-9 .

[확립] 이종재료 계면에서 에너지 방출률의 정의는

$$G=-\left.\frac{\partial\Pi}{\partial A}\right|_{\rm boundary\ controls},\qquad G\ge G_c(\psi,T,c,\text{history}).$$

Π는 시스템의 총 잠재에너지(J), A는 성장 균열 면적(m²), ψ는 명시된 기준 길이에서의 모드 각도, T는 온도, c는 수분 상태. 선형탄성·작은 균열 선단 비선형 영역 조건에서 Rice (1988)의 이종재료 해를 참조한다. 복소 응력확대계수 K에 대하여 위상은 기준 길이 ℓ_ref의 변경에 따라 달라지므로 서로 다른 해석 정의의 G_I/G_II 또는 ψ를 비교할 때 기준 길이와 모드 분해 방법을 동일하게 맞춘다. 균질재의 단순 K_I²/E'를 이종 계면에 직접 적용하지 않는다. Rice: https://esag.harvard.edu/rice/139_Ri_ElFracMechInterf_JAM88.pdf ; https://doi.org/10.1115/1.3173668 ; Hutchinson & Suo: https://doi.org/10.1016/S0065-2156(08)70164-9 .

[확립, 수치 계산] VCCT의 단순 2D 형태에서

$$G_I\simeq \frac{F_n\Delta u_n}{2b\Delta a},\quad G_{II}\simeq\frac{F_s\Delta u_s}{2b\Delta a},\quad G_T=G_I+G_{II}.$$

F_n,F_s는 닫힘 작업에 대한 절점력(N), Δu_n,Δu_s는 대응 상대변위(m), b는 면외 균열 전면 폭(m), Δa는 가상 진전 거리(m). 부호는 닫힘 작업의 양의 에너지 규약으로 통일한다. 일반 3D에서는 mode III도 포함한다. 계면의 총 G 및 모드 분해에 대해서는 메시 수렴, crack-face contact, mode 기준 길이를 명시한다. Krueger (2004), Applied Mechanics Reviews 57(2), 109–143: https://pages.mtu.edu/~gmodegar/MEEM6130/AMR_2004_109.pdf ; NASA/CR-2002-211628: https://www.cs.odu.edu/~mln/ltrs-pdfs/icase-2002-10.pdf .

[제안, 조건부 경험식] 모드 혼합비 r=G_II/G_T (mode III 무시, G_T>0), Benzeggagh–Kenane 형태:

$$G_c(r)=G_{Ic}+(G_{IIc}-G_{Ic})r^\eta,\quad R_{\rm int}=G_T/G_c(r).$$

G_Ic, G_IIc는 순수 개구·미끄럼 인성(J/m²), η는 무차원 적합 지수, R_int는 무차원 위험 지수. G_T=0이면 위험 0, 압축 접촉은 별도 해석. 원식은 유리섬유/에폭시 적층재 측정의 경험식이며 EMC/Cu 보편 법칙이 아니다. Benzeggagh & Kenane (1996), Composites Science and Technology 56(4), 439–449, https://doi.org/10.1016/0266-3538(96)00005-X . EMC/Cu의 대상 재료에서 적어도 여러 mixity의 측정이 있고 동일 규약을 사용한 경우만 BK 적합을 권고한다. 그렇지 않으면 직접 측정된 G_c(ψ) 표를 내삽하고 바깥은 미검증으로 반환한다. Shirangi의 4PB 26.0과 ENF 58.7은 순수 모드 I/II 끝점이 아니다. 이를 고정 G_Ic/G_IIc로 입력하거나 두 점으로 η까지 추정하지 않는다.

### 3.4 선택 가능한 CZM 및 오프라인 축약

[확립된 모델 계열, 제안 구현] 사전에 존재하는 균열 없이 damage initiation까지 다루려면 bilinear cohesive-zone model(CZM)이 대안이다. 예로 개구·전단 traction t_n,t_s(Pa), 임계 traction t_n0,t_s0(Pa)에 대한 quadratic initiation:

$$
\left(\frac{\langle t_n\rangle}{t_{n0}}\right)^2+
\left(\frac{t_s}{t_{s0}}\right)^2=1,\qquad
G_c=\int_0^{\delta_f}t(\delta)d\delta .
$$

여기서 ⟨t_n⟩=max(t_n,0), δ는 상대분리변위(m), δ_f는 완전 분리변위(m). 단일 모드 삼각 traction-separation law이면 G_c=t_0δ_f/2, 초기 cohesive 강성 k_0=t_0/δ_0(Pa/m), δ_0는 손상 개시 변위. 혼합모드와 unload-reload 규약은 별도 선택한다. D(0~1)를 손상 변수로 저장하고 인장/전단 traction을 (1-D)k_0δ로 표현할 수 있다. 압축 접촉은 별도 law를 써야 한다. 이 특정 법칙 선택은 본 보고서 제안이다. Calabretta, Sitta, Oliveri & Sequenzia (2022), Engineering Fracture Mechanics 266, 108339, DCB/4PB 및 CZM 역해석: https://doi.org/10.1016/j.engfracmech.2022.108339 ; Um, Lee, Lee, Ha & Kim (2023), Engineering Fracture Mechanics 289, 109429, EMC/PCB ADCB/ENF와 single-leg bending 비교: https://doi.org/10.1016/j.engfracmech.2023.109429 . Calabretta는 CZM 매개변수의 직접 계측법이 명확하지 않은 문제도 지적한다. 패키지 절단용 k_0,t_0,δ_0,δ_f의 독립 계측 범위: not found. 전부 같은 수율 데이터로 역추정해 독립 검증했다고 주장하면 안 된다.

공통 엔진에는 전체 FEM을 매 틱 실행하는 대신 오프라인 응답표를 두는 것을 권고한다.

$$
(G_I,G_{II},K_I)=\mathcal R(a,\mathbf F,T_e,c,\sigma_{\rm res},\text{stack},\text{support},s).
$$

선형탄성·고정 균열 형상 구간에서는 하중 및 초기변형률을 표준화한 무차원 벡터 q에 대해 G≈qᵀM_G q(J/m²), K_I≈m_Kᵀq(Pa√m)를 만들 수 있다. q는 각각 F/F_ref, ΔT/T_ref, ε_res/ε_ref 등으로 정규화된 입력이며 M_G는 해당 상태·형상의 FEM/쿠폰 응답 행렬, m_K는 영향계수 벡터다. 잔류응력과 절단하중의 교차항을 무시하지 않는다. q의 기준 단위, 데이터 범위, 메시, 접촉 조건, 재료 카드 버전을 저장한다. 비선형 접촉 전환 및 큰 손상은 별도 응답표 또는 out_of_domain. [근거] VCCT 및 모드 해석: https://pages.mtu.edu/~gmodegar/MEEM6130/AMR_2004_109.pdf ; 잔류응력 중요성의 예: Shirangi 2009 Fig.5, https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 . 이 축약 응답식 자체의 절단 검증값은 not found.

### 3.5 3층: 확률적 패키지 수율과 이산시간 업데이트

[제안] 초기에 각 패키지/edge/interface의 결함 길이 a0와 저항 특성을 쿠폰 실험 및 절단 전 검사에 기초하여 한 번 샘플링하고, 물리적 부하 최대치에 따라 개시 여부를 갱신한다.

$$
R_{i,e,k}=\max(K_{I,i,e,k}/K_{Ic,i,e},G_{T,i,e,k}/G_{c,i,e}),\quad
r_{i,e,k+1}=\max(r_{i,e,k},R_{i,e,k}).
$$

두 위험비 중 해당되는 경로만 사용한다. 벌크/계면 각각 별도 임계값과 상태를 갖게 한다. R≥1은 해당 균열 경로에서의 성장 개시 사건이다. 균열이 재료 내부로 굴절하는 경쟁 경로는 별도 점검한다. 성장 길이 및 최종 불량 여부는 단면으로 검증해야 한다. 기본 모델은 개시 위험만 다룬다. 균열 성장 속도의 직접 측정값: not found. 시간 의존 피로를 모사할 때는 별도의 피로 시험을 요구하며, 매 시간 간격마다 임의 치핑 확률을 반복 적용하는 방식은 피한다. 근거: https://doi.org/10.1016/S0065-2156(08)70164-9 ; https://www.sciencedirect.com/science/article/pii/S0026271416300518 (패키지 MC/LF 계면 subcritical fatigue의 존재, 절단 계수로 전이하지 않음).

별도 확률형 축약 모델이 필요할 경우, 미해결 초기 결함/국소 저항 분포를 Weibull형 threshold로 나타내는 후보:

$$
H_{i,e,k}=\left(\frac{r_{i,e,k}}{\lambda_e}\right)^{m_e},\quad
p_{i,e}=1-\exp(-H_{i,e,\rm end}),\quad
p_{{\rm inc},k}=1-\exp[-(H_{i,e,k+1}-H_{i,e,k})].
$$

λ_e>0 및 m_e>0은 무차원 척도/형상 계수, H는 무차원 누적 위험량. 이것은 고정된 edge/결함 모집단의 최대 하중에 대한 생존 함수 형태를 선택한 것이며 시간 피로법칙이 아니다. NIST의 Weibull 생존함수와 CDF 정의: https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm?trk=article-ssr-frontend-pulse_little-text-block . 독립 자료로 보정된 λ_e,m_e: not found. 물리 임계값의 변동을 이미 표본화했으면 같은 변동을 다시 Weibull로 중복 적용하지 않는다. 하중 의존 손상과 재료 저항 변동의 역할을 각각 구분한다.

절단 길이에 대한 대안 모델은 위험 길이 밀도 ρ_e(R,x) [m⁻¹]를 직접 별도 보정해 ΔH=ρ_eΔs를 더하는 것이다. 동일 공간의 반복 패스는 노출 이력을 정의하여 중복 계수를 피한다. ρ_e의 공개 측정 범위: not found. 시간 틱 자체를 불량의 단위로 하지 않는다.

패키지별 상관 구조를 포함하면

$$
Y_i=\mathbb E_z[P(\text{모든 판정 통과}\mid z,\text{history})],\qquad
\widehat N_{\rm reject}=\sum_{i=1}^{N}(1-Y_i).
$$

z는 strip/lot/공유 cut 조건을 포함하는 잠재 공통변수. 조건부 독립이 검증된 경우에만 내부에 Π_e(1-p_i,e)를 쓴다. 절단 street가 인접한 두 패키지에 영향을 주고 시작부에 집중될 수 있으므로 위치와 공통 하중을 유지한다(근거: Wu 2022 Fig.6, https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page391.html). 집계 평균률만 있는 데이터에서 edge별 독립성/Weibull 모수를 식별할 수 없다. 각 패키지 최종 상태는 수율 판정 시점에 확정하고, 이미 불량인 패키지에 신규 손실을 재차 청구하지 않는다.

### 3.6 이산시간 구현과 필수 검증

[제안] 내부 시간은 제조 시뮬레이터의 상위 틱과 구별한다. 실제 절단 경로의 교차점, 블레이드 진입/이탈, 지지 연결 변화에 맞춰 내부 substep 또는 이벤트로 나눈다. 열 해석에는 위의 구간 해석해를 쓰고 하중 피크와 최대 위험비를 저장한다. 상위 틱을 절반으로 줄여 동일 물리 이력에 대해 동일 수율 기대값과 seed 고정 결과가 나오도록 시험한다.

상태: geometry/stack ID, cut cursor, remaining bridges, fixture response ID, wear/cumulative distance, T_e, initial flaw/threshold random seed, per-edge R_max, damage/latent flags, inspection/reject mask, event log. 절단 이벤트에서 상태 갱신→제품 ID 매핑→최종 검사 판정. save/restore 시 난수 상태와 아직 완료되지 않은 cut progress를 함께 복원한다.

검증 목록: 단위 일치; zero-feed에서는 길이 증가 없음(단, 정지 중 마찰이나 열이 발생할 수 있으면 별도 상태); 이전 단계 불량 보존; 패키지 수 보존; 좁은 kerf와 offset의 기하 대칭성; 고정된 하중을 단순 분할해도 최대 위험 상태 불변; 동종재료/단순 굽힘 해석과 수치 응답표 비교; 기준 영역 밖 unknown 반환; 시드 및 상태 재생 일치. 이 구현 시험은 실제 수율 정확도 시험과 구별한다. ASME V&V 10-2019, https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 .

## 4. (c) 공개 계수, 측정 조건 및 운전 범위

### 4.1 독립적인 벌크 및 계면 물성 데이터

다음 수치는 특정 문헌의 실험 상태에만 속한다. min–max는 연구 내 관측값 또는 조건 범위이지 모든 상용 EMC의 허용 범위나 confidence interval이 아니다.

| 물성 | 값 | 측정 조건/원자료 위치 | 출처 URL |
|---|---|---|---|
| 벌크 EMC Kc | 1.6, 1.9, 2.0, 2.2 MPa√m | 실리카 평균 입경 6, 12, 15, 31 µm 순서; 70 wt% 실리카; SENB 3점 굽힘, 시편 10×4×44 mm, span 40 mm, 10 mm/min; Table 2 p.3221 | https://cpsm.kpi.ua/polymer/1993/15/3220-3224.pdf |
| 벌크 EMC Gc | 210, 300, 310, 350 J/m² | 위와 동일 순서; 논문 단위 10^-1 kJ/m²를 SI로 환산; Table 2 | https://cpsm.kpi.ua/polymer/1993/15/3220-3224.pdf |
| EMC 굽힘 탄성률/강도 | 13.5–14.4 GPa; 127–138 MPa | 같은 4종 수지; 3점 굽힘 시편 10×4×80 mm, span 64 mm, 5 mm/min; Table 2 | https://cpsm.kpi.ua/polymer/1993/15/3220-3224.pdf |
| EMC Tg | 168–170°C | 같은 재료; TMA, Table 2 | https://cpsm.kpi.ua/polymer/1993/15/3220-3224.pdf |
| 별도 상용 EMC E(T) | 30, 25, 2, 1.4, 1 GPa | 25,85,140,200,250°C의 3PB; Shirangi Table 1 | https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 |
| EMC 및 Cu leadframe CTE | EMC 7(아래 Tg),25(위 Tg); LF 17 ×10^-6/K | TMA; Shirangi Table 1 | https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 |
| EMC 및 LF E, ν | LF E=135 GPa, ν=0.33; EMC ν=0.24 | Shirangi Table 1; ν는 영상 상관 인장 측정 | https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 |
| Cu/EMC 혼합모드 Gc | 26.0 및 58.7 J/m² | 건조 실온 4PB와 ENF, 각기 mode I 우세 및 mode II 근접; Fig.4, 산점도 및 평균. 순수 모드값 아님 | https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 |
| Cu2O/epoxy-resin 계면 Gc, Kc | 1.4 J/m², 0.05 MPa√m | Badwe, Mahajan & Sieradzki (2015 online/2016), Acta Materialia, DCDC 및 pull test; 공개 초록 수치. 특정 산화물/수지 계면, EMC와 다름 | https://doi.org/10.1016/j.actamat.2015.10.009 ; https://www.sciencedirect.com/science/article/pii/S1359645415300100 |

Nakamura et al. (1993), Polymer 34(15), 3220–3224. 시편 transfer mold 175°C 2 min 후 175°C 5 h cure. 충전물 종류와 계면 응착에 따라 인성과 강도가 다르게 변하므로 강도를 Kc로 대체하지 않는다. Table 1/2와 Fig.3, https://cpsm.kpi.ua/polymer/1993/15/3220-3224.pdf . 보고된 Kc의 표준불확도, 개별 파단력 원시 데이터 및 실온의 정확한 시험 온도: not found. 웹 표 추출에서 조성 합계와 관련한 불일치 가능성이 있으므로 명시된 실리카 함량 이외의 조성 비율을 재구성하지 않았다.

### 4.2 Cu/EMC 계면의 온도·습도·잔류 이력

Shirangi, M.H., Müller, W.H., Michel, B. (2009), 12th International Conference on Fracture (ICF12), Ottawa, Determination of Copper/EMC Interface Fracture Toughness during Manufacturing, Moisture Preconditioning and Solder Reflow Process of Semiconductor Packages. 공개 원문 Table 1/2, Fig.1–8: https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 ; 학회 저자 색인: https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/search/authors/view?affiliation=&country=&firstName=M.H.&lastName=Shirangi&middleName= .

시편: Cu 50×10×0.4 mm, EMC 1.0 mm, 몰딩 약 175°C, 60 bar, 90 s, post mold cure 175°C 6 h. ENF span 34 mm, 실온 0.1 mm/min, 고온 10 mm/min. 각 행의 Gc는 논문 도표의 평균/라벨 수치이며 오차막대의 수치 데이터는 확인되지 않았다.

| 상태/ENF 시험 온도 | Gc (J/m²) | 원자료 |
|---|---:|---|
| 무열화, 25°C | 58.7 | Fig.6/7/8, group 1 |
| 85°C 건조 2주, 25°C 시험 | 55.4 | Fig.6, group 2 |
| 175°C 건조 2주, 25°C 시험 | 10.2 | Fig.6, group 3 |
| 85°C/85%RH 2주, 25°C 시험 | 26.3 | Fig.6/7, group 4 |
| 위 2주 흡습 후 125°C 24 h bake, 25°C 시험 | 44.9 | Fig.7, group 5a |
| 85°C/85%RH 4주 후 동일 bake, 25°C 시험 | 28.8 | Fig.7, group 5b |
| 무열화, 175°C 시험 | 20.8 | Fig.8, group 6 |
| 무열화, 210°C 시험 | 12.6 | Fig.8, group 7 |
| 무열화, 250°C 시험 | 11.0 | Fig.8, group 8 |

전 행 출처: https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 . 고온에서는 변위율과 탄성률, 모드 혼합도가 같이 바뀐다. 단일 Gc(T) 재료 상수로 단정하지 않는다. 예컨대 210°C의 낮은 변위율 0.1 및 1 mm/min에서는 해당 시험에서 박리가 나타나지 않았다고 보고한다. Fig.5는 P=31 N, a=10.9 mm인 실온 건조 ENF에서 기계하중만 VCCT 40.04 J/m², 해석식 39.97 J/m², 열응력 포함 30.02 J/m², 경화+열응력 포함 57.57 J/m²를 비교한다. 잔류응력은 동일 시편의 G를 크게 바꿀 수 있으므로 단순 임계값만 바꾸기보다 구동력도 별도 반영한다. 이 네 값은 계산 결과이며 독립 계측된 Gc 네 개가 아니다. 시편별 원시 힘-변위 시계열 및 계측기 교정 불확도: not found.

다른 독립 실험: Um et al. (2023), EMC/PCB, 온도/수분 조건 및 ADCB, ENF, single-leg beam 별도 검증의 공개 초록은 확인했다. 해당 계면의 정량 Gc 표 원문 접근: not found. https://doi.org/10.1016/j.engfracmech.2023.109429 . Sadeghinia, Jansen, Ernst, Pape, Maus, van Driel & Zhang (2014), International Journal of Adhesion and Adhesives, 100°C 초과/100% RH pressurized steam 계면 시험: https://doi.org/10.1016/j.ijadhadh.2013.12.002 . 절단에 대응하는 상태별 수치표는 본 조사에서 not found. Calabretta et al. (2022) 원문은 기관 저장소에서 제한되어 공개 초록·서론으로 시험 개요만 확인: https://www.iris.unict.it/handle/20.500.11769/525585 .

### 4.3 장비/레시피 수치 — 보편 물성 범위와 구분

| 출처/대상 | 실제 공개 값 | 근거 수준 |
|---|---|---|
| ADT, QFN resin blade | OD 2/3/4 inch, grit 45–105 µm, 두께 0.2–0.5 mm, feed 20–100 mm/s; RPM은 2인치 20–40 krpm, 3인치 15–25 krpm, 4인치 8–15 krpm | 제조사 application guide |
| ADT, BGA metal sintered | grit 35–70 µm, 두께 0.1–0.5 mm, feed 20–250 mm/s; 2인치 30–45, 3인치 20–30 krpm. 문서에 4인치 8–15 krpm 표기도 있으나 OD 목록과 일치하지 않아 확인 필요 | 제조사 application guide |
| ADT, wettable H/E QFN 첫 절단 | P07 resin, 2인치, 45–88 µm, 20–40 mm/s, 20–25 krpm | 제조사 shallow cut 권고 |
| ADT, 두 번째 관통 절단 | D02 resin, 2–3인치, 45–88 µm, 50–80 mm/s, 22–30 krpm | 제조사 full cut 권고 |
| US9221153B2 실시예 3/4 | 6×6×0.75 mm QFN; 각각 45/50 mm/s, 25 krpm, 2.0 L/min; 버 두께방향 길이 <20 µm, 측면 확장 ≤30 µm | 특허 자체 보고, 독립 검증 아님 |
| US6800018B2 Example II | 블레이드 OD 7.62 cm, 두께 300 µm, 18 krpm, 75 mm/s, 진공 chuck 위 테이프, 30 strips×5 arrays, 치핑 없음 주장 | 특허 자체 보고; package 분모 미공개 |

ADT 전 행 출처: https://www.adt-co.com/wp-content/uploads/2024/07/Blades-A3-270624-WEB.pdf (PACKAGE SINGULATION, AUTOMOTIVE). 특허 전 행: https://patents.google.com/patent/US9221153B2/en ; https://patents.google.com/patent/US6800018B2/en . 특허는 숫자 있는 시작점으로만 사용한다. 블레이드 두께를 kerf 실측값으로, 권고 범위를 수율 검증 envelope로 해석하지 않는다. rpm과 직경이 달라지면 주변속도가 바뀌므로 rpm 범위를 제품 간 일괄 합치지 않는다.

### 4.4 실제 필요한 나머지 계수와 독립 식별 방법

| 계수 | 단위 | 별도 측정 제안 | 공개 대상 패키지 실측 범위 |
|---|---|---|---|
| u_EMC,u_Cu,u_substrate | J/m³ | 단일/혼합층 가공 시 동력 및 제거량 측정 | not found |
| F_local 응답 계수 및 entry impact factor | N 또는 무차원 | 진입/종료/교차점의 동력계와 속도 로그 | not found |
| k_s, fixture transfer response | N/m, 무차원 | 장착된 패널의 국소 힘-변위 및 주파수 응답 | not found |
| χ,C_th,H(Q),K_b | 무차원,J/K,W/K | 열량 수지 및 절단 근처 온도 transient | not found |
| Y_g(a/geometry), M_G, m_K | 무차원,J/m²,Pa√m | 대상 CAD 및 지지 조건의 해석, 별도 하중 실험 | not found |
| G_Ic,G_IIc,η 또는 Gc(ψ,T,c) | J/m², 무차원 | 재료/도금/거칠기 일치 DCB/ENF/MMB, 3개 이상 모드 조건 권고 | 일부 혼합모드 수치 §4.1–4.2, 대상 소재 곡선 not found |
| cohesive peak traction 및 penalty stiffness | Pa, Pa/m | 하중-변위 곡선과 DIC 등으로 공동 식별, 독립 validation | not found |
| 초기 flaw size/area 분포 | m, m² | 절단 전 C-SAM 및 희생 단면, 검출한계와 좌측 검열 반영 | not found |
| λ_e,m_e 또는 ρ_e | 무차원, m⁻¹ | 별도 고정 레시피/응력 시험과 패키지별 label | not found |
| 검사 sensitivity/specificity | 확률 | blind 단면 정답 및 C-SAM 분류 비교 | not found |

표의 측정 방법은 제안이다. 근거: Calabretta et al. https://doi.org/10.1016/j.engfracmech.2022.108339 ; Um et al. https://doi.org/10.1016/j.engfracmech.2023.109429 ; ASTM https://store.astm.org/d5045-14r22.html ; https://store.astm.org/standards/e4 ; Wu et al. https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page390.html ; NIST https://www.nist.gov/pml/nist-technical-note-1297 .

### 4.5 모델이 실패하거나 재교정이 필요한 경계

[제안] valid domain은 ADT 카탈로그 범위가 아니라 실제 데이터의 다차원 범위(블레이드 ID·마모, 재료/도금/경화, 두께, street, fixture, 속도/진입, 유량, 온도/습도/잔류응력, 결함 길이)의 교집합이다. 한 변수의 min–max만 충족해도 미시험 조합이면 out_of_domain으로 분류한다.

| 경계 | 처리 및 근거 |
|---|---|
| EMC Tg 인근/이상, 하중률 변경 | 탄성률 및 계면 인성이 급변하거나 점탄성이 중요하므로 T·rate 의존 응답으로 변경. Shirangi 2009 Table 1, §3.5, Fig.8: https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 |
| 자유단, 진입 충격, scrap 충돌, 지지 풀림 | 준정적 응답표 무효 가능. 별도 동적 부하 계측. Wu 2022 Fig.4/6: https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page391.html |
| 큰 소성변형/버, blade clogging·breakage | 벌크 취성 파괴식으로 구리 버를 예측하지 않음. 별도 절삭/소성 모델 및 공정 이상 판정. https://patents.google.com/patent/US20220115332A1/en ; https://www.discousa.com/eg/solution/library/dicing/qfn.html |
| 균열 규모가 filler와 비슷하거나 process zone이 큼 | 균질 LEFM 부적합 가능; microstructure/CZM 및 단면 검증. https://cpsm.kpi.ua/polymer/1993/15/3220-3224.pdf ; https://doi.org/10.1115/1.3173668 |
| BGA, PCB, ceramic, 다른 도금/EMC | 별도 계면/재료 카드. EMC/PCB 인성 연구: https://doi.org/10.1016/j.engfracmech.2023.109429 ; ADT 재료별 블레이드: https://www.adt-co.com/wp-content/uploads/2024/07/Blades-A3-270624-WEB.pdf |
| MSL/reflow 이후 박리 | 잠재 손상의 후속 공정 성장과 직후 절단 불량을 분리. https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page390.html ; https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 |
| laser/punch/etch | 경계 하중 및 제거 방식이 달라 별도 process model. https://community.nxp.com/pwmxy87654/attachments/pwmxy87654/kinetis/34885/1/AN1902.pdf ; https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N1P306Y19.pdf |

대상 QFN/DFN 절단 속도별 LEFM-to-CZM 전환 임계조건, 국소 동적 하중/온도의 수치 유효영역, 테이프 지지 실패 임계강성: not found.

## 5. (d) 공개 절단 단면, 패키지 불량 및 계측 불확도

### 5.1 가장 직접적인 Nexperia 실험

Siying Wu, Shwu Miin Tan, Jianlu Xue, Cheong Huat Ng, Zhigang Li (2022), Effect of Package Singulation Parameters on Dual Flat Non-leaded Package Delamination, IEEE International Microsystems, Packaging, Assembly and Circuits Technology Conference (IMPACT). DOI https://doi.org/10.1109/IMPACT56280.2022.9966629 .

공개 proceedings 원문 페이지의 검색 색인 위치:
- p.389(뷰어 페이지 번호): https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page389.html
- p.390, Tables 1–4, 시험 방법과 Fig.1: https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page390.html
- p.391, Figs.3–6, 절단 형태와 C-SAM 비교: https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page391.html
- p.392, Figs.7–11 관련 설명: https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page392.html

| 실험 | 조건 및 관측 결과 | 위치 | 한계 |
|---|---|---|---|
| normal vs chopper | rough LF, EMC A, medium RPM/feed. normal 0.31%, chopper 3.35% C-SAM 박리 units. normal은 시작점이 스트립 밖, chopper는 시작부 집중 | Table 2, Fig.4/6, pp.390–391 | 분모 N, 정수 k, actual RPM/feed, 지지강성, pre-cut paired C-SAM, 신뢰구간 not found |
| 작은/큰 grit | 작은 grit에서 치핑이 작고 blade life는 짧았다고 보고 | Fig.3, p.391 | 절단부 확대 사진은 문헌상 존재; 이미지 정량 독출, 실제 grit µm, kerf 단면 좌표, 불확도 not found |
| spindle/feed DOE | EMC B, rough LF, chopper, 3×3 High/Medium/Low 조합. Leg9 low/low에서 직후 박리 없음 | Table 3, Fig.7/9, pp.390/392 | 속도 실수값, 전 조합 k/N, 원시 strip 맵 not found |
| Leg9 후속 MSL | 11 units, 125°C 24 h bake, 85°C/85%RH 158 h soak, reflow 3회; 후속 C-SAM 박리 없음 | Fig.8, p.392 및 p.390 시험법 | 0/11은 후속 검사 표본이지 직후 전체 수율 아님; reflow 상세 profile 및 sampling scheme not found |
| 유량 변화 | EMC B, high RPM, medium feed, chopper, low vs high Q. high 조건에서 직후 박리 없음 보고 | Table 4, Fig.11 관련 p.392 설명 | 실제 L/min, N 및 계측 불확도 not found |
| LF/EMC 재료 | leadframe preplating 및 roughness, EMC A/B. SEM 표면 및 박리 gap 확인 | Fig.1 p.390 및 실험절 | cut section 원시 이미지와 crack/gap 길이 정량값, SEM calibration not found |

수치와 조건 출처는 표 상단에 명시한 Wu 원문 페이지 URL이다. normal–chopper 차이는 3.04 percentage points(3.35−0.31)의 관측 차이며, 상대비 10.8배(3.35/0.31)의 단순 산술값이다. N이 없어서 통계적 유의성, 신뢰구간, raw counts를 계산할 수 없다. 반올림된 비율로 k와 N을 역산하지 않는다. 직접 열기에 실패하여 그림 이미지 자체는 본 조사에서 검증하지 못했음을 다시 명시한다.

0/11 후속 MSL 표본에 대해 독립 동일 확률 Bernoulli 가정 하에서 95% 단측 정확 상한은 p_U=1−0.05^(1/11)≈0.2384(23.84%)다. 이는 본 보고서 계산이고, 원문에 나온 불확도가 아니다. 표본 선택이나 strip 상관이 있으면 단순 이항 가정이 성립하지 않을 수 있다. 0건 관측은 0% 위험의 증명이 아니다. 정확 이항 방법 출처: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

### 5.2 보조 자료: 실제 절단 사진/단면 및 정량 제한

| 연구/자료 | 관측 및 위치 | 공개 원자료/한계 |
|---|---|---|
| Rodriguez, Maming & Gomez (2019), International Journal of Scientific Engineering and Science 3(9), 67–69 | Fig.1 sidewall chipping, Fig.2 topside chipping, Fig.3/4 구조 단면, Fig.6 개선 절단 개념 | https://ijses.com/wp-content/uploads/2019/10/59-IJSES-V3N9.pdf ; 사진과 설계 단면을 구분. 개별 치핑 길이 원시표 및 k/N, uncertainty not found |
| Rodriguez & Gomez (2019), International Research Journal of Advanced Engineering and Science 4(1), 294 | Device Z의 chip-out이 해당 제품 사양 125 µm를 초과(Fig.2), Fig.1/3 공정 개념 | https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N1P306Y19.pdf ; 실제 초과값, N, 불확도 not found. 125 µm를 다른 제품의 spec으로 쓰지 않음 |
| Gomez & Rodriguez (2020), Journal of Engineering Research and Reports 10(2), 19–23 | modified mold chase/sidewall 연구 | https://journaljerr.com/index.php/JERR/article/view/192 ; https://doi.org/10.9734/JERR/2020/V10I217033 ; PDF 열기 실패, 개별 정량 단면 not found |
| Zhiwen Li, A.J. Garete, C.N. Chan, J. Xue (2021), IEEE IMPACT, pp.237–240 | gate/vent 위치별 절단 후 박리와 filler 분포 단면 비교, SEM/AFM 및 button shear | https://doi.org/10.1109/IMPACT53160.2021.9696606 ; 공개 초록 색인 https://digit-uat.eurekamag.com/research/096/048/096048160.php ; 수치표/그림 원시값 not found |
| Nakamura et al. (1993), Polymer 34(15) | Fig.2 연마 EMC SEM, Fig.4 열충격 후 표면 균열율, Fig.5 실제 시험품의 SEM 단면 | https://cpsm.kpi.ua/polymer/1993/15/3220-3224.pdf ; 사전 인위적 박리 및 열충격 시험, singulation 손상 데이터 아님. 내부 균열은 Fig.4 분자에서 제외됨. 절단 공정 원자료 대체 불가 |
| US6800018B2 Example III | feed/rpm (10 mm/s,18k), (10,20k), (30,18k)에서 burr length 32.6,25.7,27.2 µm. 이어지는 wear 표 및 Fig.3/4에 blade radial wear/power 정보 | https://patents.google.com/patent/US6800018B2/en ; 검색 색인 공개 실시예, 원시 측정 횟수/분산/단면 불확도 not found. Example II의 30 strips는 package count가 아님 |
| US9221153B2 Example 3/4 | §4.3의 버 크기 상한, 레시피 | https://patents.google.com/patent/US9221153B2/en ; 독립 재현 데이터 및 측정 좌표 not found |
| M.R.M. Zali & A.B.A. Aziz (2025), IEEE EPTC | 초록에서 낮은 고압수 조건의 dimple burr 제거 100%와 protrusion burr 발생, 더 높은 압력의 tape 손상 비교 | https://doi.org/10.1109/EPTC67330.2025.11392627 ; 압력 실수값, 전체 package 분모, 불확도 not found. 100% 제거를 전체 수율 100%로 읽지 않음 |

결론: 공개 자료에 손상 사진, 일부 정량 버·박리율, 실제 계면 시험이 있지만 **절단 전후 동일 package ID와 실제 단면 측정, 완전한 입력 이력, 정확한 k/N 및 계측 불확도를 결합한 공개 데이터는 not found**. 열충격 단면이나 설계 단면 그림, 특허 상한을 실제 양산 kerf의 paired 데이터로 대체하지 않는다.

### 5.3 계측 불확도 및 검사 오류

[확립된 불확도 일반 원칙] NIST TN1297 (1994), §§5–7: https://www.nist.gov/pml/nist-technical-note-1297 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

[제안] 측정값 y=f(x_1,…,x_m)의 합성 표준불확도는

$$
u_c^2(y)=\sum_j(\partial_j f)^2u^2(x_j)+2\sum_{j<k}\partial_jf\,\partial_k f\,{\rm cov}(x_j,x_k),\quad U=k_{\rm cov}u_c(y).
$$

u_c는 y와 같은 단위, k_cov는 무차원 coverage factor, U는 확장불확도다. NIST의 통상 k_cov=2 관례가 모든 분포에서 정확한 95%를 뜻하지 않으며, 실제 근거를 제시한다. 예를 들어 독립 픽셀 스케일/경계 검출이면 u²(w_k)=(Δn)²u²(s_pix)+s_pix²u²(Δn) 및 정합/시편 준비 불확도를 추가한다. 검출 분해능 q로 인한 균일 양자화 오차만 고려하면 표준불확도 q/√12이며 분해능 전체를 기기 정확도로 간주하지 않는다.

| 계측 대상 | 불확도 성분을 기록할 항목 | 원문 논문 실제 기기 수치 |
|---|---|---|
| kerf/chip/crack 길이 | 교정 눈금, 배율, distortion, segmentation, 작업자, 절단/연마 인공 결함, 반복성 | not found |
| C-SAM 면적 및 count | 주파수/초점, depth gate, threshold, scan pitch, edge artifact, blind reference 검사 | not found |
| F 및 P_c | zero drift, 감도, 힘 방향 cross-talk, dynamic response, 공회전 baseline, 동기 오차 | not found |
| v_f,N,Q_w,T | 엔코더/회전계/유량계/온도계 calibration, sampling bandwidth, 지연 | not found |
| Gc,Kc | 힘, 변위, crack length, 시편 폭/두께, E 및 mode 분해, residual stress, 반복 표본, 모델 오차 | 도표 산포 일부 존재, 개별 기기 불확도 not found |

근거: NIST TN1297 위 URL; ASTM E4 https://store.astm.org/standards/e4 ; IPC/JEDEC 음향 방법 https://www.ipc.org/TOC/J-STD-035.pdf . 표의 세부 구성은 권고 측정 계획이다.

관측된 불량률은 검사 오차도 포함할 수 있다. [제안] 검출 민감도 Se=P(검사불량|실제불량), 특이도 Sp=P(검사양품|실제양품)이 별도 blind reference로 측정되면

$$p_{\rm obs}=Se\,p_{\rm true}+(1-Sp)(1-p_{\rm true}).$$

분모는 패키지이며 확률 단위. Se+Sp≤1이거나 불확도가 큰 경우 역보정이 불안정하므로 모델 식별 불능으로 처리한다. C-SAM/SEM 간 discrepancy와 sampling uncertainty를 별도 기록한다. 해당 제품에 대한 Se/Sp 공개 실측: not found.

## 6. (e) held-out 검증 사례 및 사전 합격 기준

### 6.1 공개 물성 서브모델 검증 후보 V1 — ENF

정량 절단 검증 자료의 결손을 숨기지 않기 위해, 독립적으로 확인할 수 있는 파괴 구동력 서브모델의 공개 사례를 먼저 둔다. Shirangi 2009, Fig.1/2/5의 ENF 비교는 다음 조건을 공개한다.

| 입력 | 값/정의 |
|---|---|
| 제품 형상 | Cu/EMC beam 길이 50 mm, 폭 10 mm, EMC 1.0 mm, Cu 0.4 mm |
| support | span 34 mm, Cu side up |
| 제조 이력 | mold 175°C 약 60 bar 90 s, post-cure 175°C 6 h, 실온 냉각 |
| 시험 | dry room-temperature ENF, 변위율 0.1 mm/min |
| 비교할 상태 | 초기 균열 a=10.9 mm, P=31 N |
| 물성 입력 | E_EMC=30 GPa(25°C), E_Cu=135 GPa; ν 각각 0.24,0.33 |
| 1차 관측량/비교량 | 기계 하중만의 G (J/m²), 논문 Fig.5 분석식·VCCT 계산 비교 |
| 시간 이력 누락 | 전체 힘-변위 raw series와 잔류 cure strain/계측 uncertainty not found |

출처(모든 값): https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 .

공개 ENF 해석식을 독립적으로 구현할 경우(Shirangi §3.2의 식), SI 사용:

$$
G=\frac{3P^2a^2}{2b^2}
\left[\frac{1}{t_1^3 E_1+t_2^3E_2}-\frac{t_1E_1+t_2E_2}{D}\right],
$$
$$D=4t_1t_2E_1E_2(t_1+t_2)^2+(t_1^2E_1-t_2^2E_2)^2.$$

P는 N, a,b,t_i는 m, E_i는 Pa, D는 Pa²m⁴, G는 J/m². 치수 일치 및 잔류응력 없는 가정에서만 사용한다. Fig.5의 기계하중만 결과(40.04 J/m² VCCT, 39.97 J/m² analytic)는 수치 코드 verification reference이며 실측 G 자체가 아니다. 본 조사에서 코드를 실행해 재현하지 않았고 이 값은 이미 공개 결과를 읽었으므로 진정한 blind validation은 아니다. 새 구현에서 결과를 숨긴 검증 담당자가 사전 고정된 입력과 해석 모드에 대해 비교할 수는 있다. 독립 물리 validation으로는 별도 미공개 ENF 시편의 파단력·균열 개시 변위를 예측해야 한다. 보정과 검증 시편을 분리하고 Gc는 V1의 파단력으로 다시 맞추지 않는다.

V1 추천 사전 수치 verification 허용오차 예시: 동일 가정/정밀도에서 analytic 대비 절대 오차 ≤0.5 J/m². 이 값은 본 보고서의 개발용 제안으로 공개 결과를 이미 본 상황에서 실제 사전등록된 허용오차가 아니며 양산 적합 기준도 아니다. 독립 담당자는 실제 수행 전에 수치 정밀도·입력 반올림·메시 수렴 요구로 새 기준을 고정할 것. 물리 acceptance는 별도의 계측 불확도와 intended use에 따라 지정한다. ASME V&V 10: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 .

### 6.2 공개 공정 비교 후보 V2 — Wu 2022의 분리 조건

공개 자료로 가능한 최소 검증은 정량 수율이 아니라 ordinal/categorical challenge다.

- Calibration 금지 조건으로 지정할 후보: EMC A, rough LF, medium spindle/feed, normal 대 chopper cut. Tables 2, Fig.6의 레시피 범주 및 절단 시작 상대 위치 사용.
- 출력: chopper의 시작부와 normal 시작부의 최대 R_int 또는 관측 박리율 순서. 물리적 입력 force/temperature history는 not found이므로 수치 예측을 실행했다고 주장하지 않는다.
- 오차 단위: 실제 수율 입력을 모두 확보한 경우 |100(p_hat−p_obs)| percentage points, 위치별 C-SAM area ratio 오차 percentage points.
- 현재 상태: 두 실제 결과를 이미 읽었고 rpm/feed numeric, k/N, 단면 및 센서 불확도가 없어 blind 검증 완료 불가. 방향성 비교에 한정. 기준을 본 후 맞추거나 3.35%를 훈련·검증 양쪽에 넣으면 무효.

출처: https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page390.html ; https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page391.html .

### 6.3 진정한 held-out 사례 V3 — 신규 몰딩 스트립, 블라인드 실험 계약

다음은 실험을 아직 하지 않은 상태의 **제안 검증 프로토콜**이며 실제 보유한 데이터셋이 아니다. V3의 측정 결과, sample IDs 및 로그: not found. 정량 패키지 수율 모델의 승격에는 V3 또는 동등 자료를 요구한다.

**설계.** 재료/stack/fixture를 고정한 한 종류의 QFN 또는 DFN을 대상으로 사전에 정한 hold-out lot 및 cut recipe를 봉인한다. 학습은 별도의 lot와 독립 쿠폰 시험에서만 한다. 블레이드 wear 단계·feed/RPM·유량·경로 시작 방식의 후보를 선언된 검증 영역 안에서 선정한다. 공개 ADT의 2인치 QFN 범위(20–100 mm/s,20–40 krpm) 안의 예시로 30 mm/s, 25 krpm과 60 mm/s,25 krpm을 비교 후보로 삼을 수 있다. 이는 카탈로그 범위로부터 택한 설계 가정이지 해당 소재에 안전하거나 최적이라는 입증이 아니다. 장비 승인 레시피와 시험 안전을 우선한다. 실제 fixture, Q, blade, kerf, stack, cut length의 수치는 측정하여 봉인할 값이며 현재 not found. ADT 근거: https://www.adt-co.com/wp-content/uploads/2024/07/Blades-A3-270624-WEB.pdf .

**입력 이력.** 각 cut에서 시작 시각부터 진입, 가속, 정속, 감속, 이탈 및 세척까지 actual time series (t,x,y,z,v_f,N,F_x,F_y,F_z,P_sp,Q,T_edge,p_vac)를 동일 시간축에 기록한다. 각 pass의 blade ID, cut depth, dress history, strip support/remaining bridges, layer map, mold/cure/storage temperature/humidity 및 pre-cut C-SAM mask를 기록한다. 고속 계측 가능한 구간의 sampling 설정은 센서 응답과 피크 보존 시험으로 사전 결정한다. 시간 스탬프 동기·결측 처리 규칙을 봉인한다. 이 입력은 예측팀에 제공하되 후측 결과는 비공개로 유지한다. 측정 필요성의 근거: https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page390.html ; https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 ; https://www.discousa.com/eg/solution/library/dicing/qfn.html .

**관측량.** 절단 전 및 후의 같은 패키지 위치 ID를 대응시킨 C-SAM, 외관·치수, 시작/중앙/끝/교차점의 사전 정의된 희생 단면. 무작위 위치뿐 아니라 위험층화 표본도 포함하되 수율 분모는 전체 또는 적절히 가중된 확률 표본을 쓴다. 사후 MSL은 별도 secondary endpoint. 검사자가 모델 예측을 보지 못하게 한다. C-SAM의 정의와 방법 근거: https://www.ipc.org/TOC/J-STD-035.pdf ; https://webstore.ansi.org/standards/ipc/IPCJEDECSTD035A2022 .

| Endpoint | 예측과 실측 오차 단위 | 사전 평가 규칙(제안) |
|---|---|---|
| kerf w_k 및 offset e | MAE, bias, RMSE: µm | top/mid/bottom별, 제품 도면 공차와 계측 능력 기준 |
| crack/chip max depth | MAE 및 상위 quantile 오차: µm | LOD 미만은 censored; 심각 결함 false negative 별도 |
| 계면 j의 d_j | MAE 및 bias: percentage points | 같은 계면 분모, 사전 gate/threshold 고정 |
| package binary failure | Brier score (무차원), log loss; sensitivity와 specificity | 패키지 단위, same-cut cluster 구조 고려 |
| 신규 불량률 p_new | 100(p_hat−p_obs) pp, ppm, count error | 독립 strip/lot 군집 신뢰구간, 제품 판정 규칙 고정 |
| 물리 서브모델 | peak force N, temperature K, G J/m² 또는 파단력 N | 별도 하중/온도/쿠폰 측정, 입력과 출력 혼동 금지 |

오차 정의:

$$
e_j=\hat y_j-y_j,\quad
MAE=n^{-1}\sum_j|e_j|,\quad RMSE=\sqrt{n^{-1}\sum_je_j^2},\quad
{\rm Brier}=N^{-1}\sum_i(\hat p_i-I_i)^2.
$$

n은 해당 연속량의 paired 관측 수, N은 패키지 binary 예측 수, I_i는 관측 이진 label. MAE/RMSE 단위는 y와 동일. 신규 불량률의 절대 pp 오차는 100|p_hat−p_obs|, 백만분율은 10^6|p_hat−p_obs|. 개별 불량률의 통계적 불확도와 계측기 불확도를 따로 보관한다. 이 표의 수식과 판정은 본 보고서에서 정의한 검증 계약이다.

### 6.4 결과를 보기 전에 허용오차를 결정하는 방법

[제안] 먼저 intended use를 정한다. 예를 들어 레시피 비교에서 수율 차이가 어느 정도이면 경제적으로 의미 있는지 공정 책임자가 Δ_decision(pp)로 지정한다. 이 값은 실험 결과에서 추출하지 않는다. 치수 예측 허용오차 τ_w(µm)는 제품 도면의 tolerance budget에서 모델이 차지할 수 있는 몫, 손상 길이 허용오차 τ_c(µm)는 판정 기준 부근에서 허용 가능한 오류, 수율 오차 τ_p(pp)는 의사결정 민감도 및 품질 계약으로 정한다. 고객 규격 및 수율 손실 비용의 실제 값: not found. 따라서 본 보고서는 보편 τ 수치를 주장하지 않는다.

시험 전 아래를 함께 봉인한다: 제품 도면, 검사 방법/LOD, 측정 불확도 예산, 허용오차 및 근거, 학습/holdout lot, 분석 코드 버전, 예측값 해시, calibration coefficient 및 적용 영역, 결측·중복·불량 분모 처리, 반복/군집 표본수, 모델 업데이트 금지 조건. 공개 숫자를 이미 읽은 V1/V2는 과거 blind test로 소급 선언하지 않는다.

독립 예측/측정의 예시 판정:
$$
u_{\rm diff}^2=u_{\rm pred}^2+u_{\rm meas}^2-2\,{\rm cov}(\hat y,y),\quad
U_{\rm diff}=k_{\rm cov}u_{\rm diff}.
$$

보수적 engineering rule로 |e|+U_diff≤τ이면 통과, |e|−U_diff>τ이면 실패, 그 사이면 불확정으로 둔다. 수율률/효과 비교에는 비정규 및 군집 구조가 있으므로 적절한 CI 전체가 사전에 지정한 등가 구간(−τ_p,+τ_p)에 들어오는지 별도 판단한다. τ를 관측 후 늘리지 않는다. 측정 불확도가 τ에 비해 크면 측정 능력을 먼저 개선한다. 이는 NIST/ASME의 일반 불확도 및 검증 개념을 참고한 본 보고서의 guard-band 제안이며 공식 규격의 강제 합격식이 아니다. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 .

독립 동일 확률 표본에서 0건 불량 시 one-sided confidence level 1−α의 상한:

$$p_U=1-\alpha^{1/N},\qquad N\ge\left\lceil\ln(\alpha)/\ln(1-p_*)\right\rceil.$$

예시 설계(본 보고서 가정): 95% 단측으로 p_* = 0.01(1%)보다 낮은 상한을 목표로 하면 0건 관측을 전제로 N≥299; 0.001(0.1%)라면 N≥2995. 이 숫자는 실제 장비 요구량이나 측정 결과가 아니라 이항 수식 계산이며 0건이 보장된다는 뜻도 아니다. 같은 strip에서 여러 패키지가 함께 영향을 받으면 독립 패키지 수로 이 수식을 사용하지 말고 strip 단위 반복, pilot 기반 cluster variance, 재표본화 또는 계층 모형으로 계획한다. NIST exact binomial: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; 실제 시작부 불량 집중의 근거: https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page391.html .

## 7. 확립/관행/논쟁·미확보의 분리 및 적용 결정

| 주장 | 판정 | 이유/출처 |
|---|---|---|
| 균열 성장 임계값 비교는 물리적 모델링의 타당한 핵심이다 | 확립(적용 조건부) | Rice 1988; Hutchinson & Suo 1991. https://doi.org/10.1115/1.3173668 ; https://doi.org/10.1016/S0065-2156(08)70164-9 |
| 지그/테이프, blade bond 및 wear는 절단 모사에서 분리한다 | 관행 및 모델 권고 | https://www.discousa.com/kr/solution/library/dicing/qfn.html |
| 높은 RPM은 언제나 박리율/치핑/버를 줄인다 | 채택 거부 | Wu DFN에서는 높은 RPM에서 박리 증가 방향을 보고; US6800018B2의 버 값은 다른 조건에서 증가한 RPM에 따라 감소한 사례. 관측량·제품·blade가 다르므로 모순으로 단정하거나 공통 단조성을 부여하지 않음. https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page392.html ; https://patents.google.com/patent/US6800018B2/en |
| 큰 냉각수 유량은 언제나 모든 결함에 유리 | 채택 거부 | Wu 2022의 특정 냉각 조건에서 박리 개선, Zali & Aziz 2025의 고압수 실험에서 tape 손상 보고. 유량과 jet pressure는 다른 변수. https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page392.html ; https://doi.org/10.1109/EPTC67330.2025.11392627 |
| 계면 Gc를 재료명 하나로 결정할 수 있다 | 채택 거부 | 이력/온도/모드 효과 실측. https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 ; https://doi.org/10.1016/j.engfracmech.2023.109429 |
| 벌크 EMC Kc로 Cu/EMC 박리나 금속 버를 직접 예측할 수 있다 | 채택 거부 | 별도 파괴 경로와 변형 기구. https://cpsm.kpi.ua/polymer/1993/15/3220-3224.pdf ; https://doi.org/10.1016/S0065-2156(08)70164-9 ; https://patents.google.com/patent/US20220115332A1/en |
| C-SAM 박리 감지율 = 최종 전기시험 불량률 | 채택 거부 | 관측과 불량 기준이 다름. https://www.ipc.org/TOC/J-STD-035.pdf ; https://www.maxlinear.com/document?id=22112 |
| 공개 수치로 새 패키지의 양산 수율 정확도 확정 | not found/보류 | §5.1–5.3, 실제 계수·분모·전후 대응 데이터 결손 |

## 8. 공통 물리 엔진 편입안

[설계 제안] profile ID package_singulation_mechanical_v0. 모델의 소유권을 공통 engine(단위·물리 시간·coupling·replay·uncertainty)과 process adapter(패키지 재료·경로·지지·검사 spec)로 구분한다. CAD face role은 saw_street, free_edge, interface, tape_contact, jig_contact, active_keepout 등으로 명시하고 좌표 정합을 확인한다. 모델 출력은 (1) geometry_removed, (2) peak_bulk_K, (3) peak_interface_G 및 mixity, (4) risk ratio, (5) latent damage/unknown, (6) unit-level predicted reject probability 및 interval, (7) process gross/conditional yield와 분모, (8) provenance 및 validity flag다.

최소 버전 M0: kerf·절단 경로·패키지 ID 연결 및 보존식, 공개 사례 비교. M1: 쿠폰 인성 카드와 측정된 local-load response, 열 상태, threshold 위험. M2: 별도 패키지 표본으로 확률 보정, blind V3 및 기기 uncertainty. M3: 승인된 영역 내 최적화(시간·공구 마모·수율·품질 제약 동시 평가). M2 통과 전에는 가격/경제 레버의 절대 수율 개선을 증명했다고 표시하지 않는다.

데이터 카드마다 material/fixture/blade/geometry ID, 원문 URL, 표/그림 위치, 접근 수준, 수치 단위 및 기준길이, 보정/검증 구분, 추출 방법, uncertainty, 적용영역, failure conditions를 넣는다. not found는 0이 아닌 null 및 reason으로 저장한다. 불량률 없는 물성 문헌에서 공정 수율을 만들거나 특허 주장에 confidence를 과다 부여하지 않는다. 이 적용안은 연구자의 구현 선택이며 기존 코드에 이미 구현되었다는 사실 주장이 아니다. 일반 V&V 근거 https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 .

## 9. 최종 권고–출처 대응표

| ID | 권고/판정 | 근거 URL (전체 표기) | 남은 검증 또는 결손 |
|---|---|---|---|
| S117-R01 | 웨이퍼 dicing과 몰딩 배열 singulation을 별도 공정으로 등록, 제품별 절단 패스 분리 | https://community.nxp.com/pwmxy87654/attachments/pwmxy87654/kinetis/34885/1/AN1902.pdf ; https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N4P217Y19.pdf | 실제 제품별 flow 및 도면 |
| S117-R02 | kerf, street/offset, chip-out, 단면 깊이, burr를 각각 계측 | https://www.disco.co.jp/eg/products/manual_dl/book_kerfcheck.html ; https://www.meptec.org/Downloads/MTReport_24.4.pdf ; https://irjaes.com/wp-content/uploads/2020/10/IRJAES-V4N1P306Y19.pdf | paired numerical cut sections, uncertainty not found |
| S117-R03 | tape/jig 및 절단 경로·시작점·남은 브리지 구분 | https://www.discousa.com/eg/solution/library/dicing/qfn.html ; https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page391.html | fixture stiffness, transient force not found |
| S117-R04 | 실제 feed/RPM/절입/재료 제거량/힘/전력/냉각수 이력 기록 | https://www.adt-co.com/wp-content/uploads/2024/07/Blades-A3-270624-WEB.pdf ; https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page390.html ; https://store.astm.org/standards/e4 | local cutting load coefficients not found |
| S117-R05 | 국소 열 상태와 수분/경화/잔류응력을 독립 관리 | https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page392.html ; https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 | T_edge, H(Q), χ 실측 not found |
| S117-R06 | 벌크 균열은 K_I/K_Ic, 계면은 G/Gc 및 mode mixity; 혼용 금지 | https://store.astm.org/d5045-14r22.html ; https://doi.org/10.1115/1.3173668 ; https://doi.org/10.1016/S0065-2156(08)70164-9 ; https://cpsm.kpi.ua/polymer/1993/15/3220-3224.pdf | 동일 소재 인성 및 flaw distribution 확보 |
| S117-R07 | 혼합모드 계면 곡선 직접 측정; BK는 검증된 경우만 사용 | https://doi.org/10.1016/0266-3538(96)00005-X ; https://store.astm.org/d6671_d6671m-22.html ; https://doi.org/10.1016/j.engfracmech.2023.109429 | 대상 G_Ic/G_IIc/η not found |
| S117-R08 | FEM/VCCT 오프라인 응답표 및 선택적 CZM | https://pages.mtu.edu/~gmodegar/MEEM6130/AMR_2004_109.pdf ; https://doi.org/10.1016/j.engfracmech.2022.108339 | 독립 하중 검증, CZM 계수 not found |
| S117-R09 | 자료 한정의 운전 범위만 선언, 장비 권고 범위와 실증 영역 구분 | https://www.adt-co.com/wp-content/uploads/2024/07/Blades-A3-270624-WEB.pdf ; https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 ; https://patents.google.com/patent/US9221153B2/en | 실제 조합별 envelope not found |
| S117-R10 | package-level 누적 위험·중복 제거·shared cut 상관 모델 | https://www.itl.nist.gov/div898/handbook/apr/section1/apr162.htm?trk=article-ssr-frontend-pulse_little-text-block ; https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page391.html | 독립 Weibull/길이 위험 계수 not found |
| S117-R11 | 절단 전후 동일 ID C-SAM/외관/단면, 결측과 MSL 분리 | https://www.ipc.org/TOC/J-STD-035.pdf ; https://webstore.ansi.org/standards/ipc/IPCJEDECSTD035A2022 ; https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page390.html ; https://www.maxlinear.com/document?id=22112 | raw paired map 및 k/N not found |
| S117-R12 | 계측 불확도와 이항/군집 표본 불확도를 구분 | https://www.nist.gov/pml/nist-technical-note-1297 ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm | 실제 계측기 calibration 및 cluster variance not found |
| S117-R13 | V1 공개 ENF 수치 verification, V2 절단 순서 비교, V3 독립 블라인드 validation 및 사전 tolerance | https://www.gruppofrattura.it/ocs/index.php/ICF/ICF12/paper/download/1679/9107 ; https://ingway.s3.amazonaws.com/impact/2022/files/basic-html/page391.html ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty | 새 V3 실측과 사전등록 미수행 |
| S117-R14 | M0/M1 조건부 편입, M2 검증 전 양산 절대수율 승인 보류 | https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-solid-mechanics/2019 ; https://doi.org/10.1109/IMPACT56280.2022.9966629 ; https://doi.org/10.1016/j.engfracmech.2022.108339 | 같은 제품에서 하중-단면-불량률 연결 독립 검증 not found |
