---
id: S101-webgpt-data
question_id: S101
domain: semiconductor-processes
source: webgpt-data
title: 웨이퍼 세정에서 입자 제거율과 초순수 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_CLEAN 행의 공정 모델·실측 연결 한계
---
# S101 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 웨이퍼 리니스 입자 제거 축약 모델 — 재사용 가능한 증거와 독립 검증

조사일: 2026-11-29 (KST). 조사 범위: 공개 실험 데이터, 논문 그림·표, 계측 표준 및 참조물질, 재현 코드, 수치 벤치마크, 공개 대회. Deep Research 미사용.

## 0. 결론과 조사 범위

기존 S101 일반 조사 원문을 GitHub master에서 읽었다. https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S101/webgpt.md (blob 287f772c5f90c39e029b40d70298db59e025bce7). 그 보고서의 Kinoshita PSL 세정, 기존 전후 맵, 일반 PRE 설명을 반복하는 대신, 다른 연구팀의 재현 가능한 입력 조건과 데이터 위치를 우선한다.

**채택 권고:** 입경 구간별 표면 부착 입자와 액막 내 부유 입자를 별도의 상태로 가진 보존형 2구획 모델을 사용한다. 입자 탈착, 재부착, 액막 배출을 분리하고 리니스와 건조를 별도 이벤트로 둔다. 첫 판은 무늬 없는 단일 Si 웨이퍼·순수 물·제어된 실리카 오염 실험으로 한정한다. Handa 등의 2017년 실험은 유량·회전수·시간의 변화에 대한 검증 후보이고, 2020년 연구는 재부착과 잔류의 검증 후보이다. https://www.jstage.jst.go.jp/article/pscjspe/2017A/0/2017A_7/_pdf/-char/ja ; https://doi.org/10.1149/2162-8777/ab9fe9

**증거의 한계:** 동일 웨이퍼의 전후 나노입자 개별 좌표, 크기, 독립 측정된 탈착/재부착 계수, 완전한 유량 이력과 계측 불확도를 모두 포함하는 공개 머신리더블 리니스 데이터세트는 이번 조사에서 not found. 공개 논문 그림과 표로 제한적인 교차 검증은 가능하나, 그것만으로 공통 물리 엔진의 실제 공정 정확도를 합격 처리하지 않는다. 공개된 그림은 공개 라이선스가 명시된 원시 데이터와 동일하지 않다.

분류 규칙(이 보고서 자체의 판정 규칙):
- A: 동일 목적의 원시 실험 자료, 입력·출력·단위·불확도·재사용 권리 확인.
- B: 해당 목적의 출판된 실험 그림/표, 일부 조건 또는 불확도 미공개.
- C: 다른 기구·공정 또는 계측·수치 검증에만 쓸 수 있는 자료.
- D: 직접적인 재사용 가능 증거를 찾지 못함. not found.

A를 확보하지 못했으므로 아래 B/C 자료를 합쳐도 A가 되지는 않는다. 확립된 내용은 보존 법칙, 정의, 명시된 조건의 관측 결과로 제한한다. 일반적인 계측 관행과 본 보고서의 제안, 저자들이 제시한 해석·모델 가정은 각각 구분한다.

## 1. 공개 증거 목록: 물리 공정의 직접 후보

### D01. 순수 물 스핀 리니스: 입경·회전수·리니스 시간 변화

Naoyuki Handa, Satomi Hamada, Masayoshi Imai, Yutaka Wada, Hiroshi Sobukawa, Hirokuni Hiyama, Kenji Amagai (2017), *Particle removal characteristics in liquid flow during wafer rotation*, 일본 정밀공학회 추계 학술대회 논문집, A04, pp. 7–8. https://www.jstage.jst.go.jp/article/pscjspe/2017A/0/2017A_7/_pdf/-char/ja

- 입수: J-STAGE 원문 PDF, 2쪽. p.7 실험 방법 및 Fig.1, p.8 Fig.2–4. © 2017 JSPE. 데이터 별도 라이선스 및 CSV, 개별 검사 파일, 수록 데이터의 재배포 허가: not found. 공개 열람을 재배포 허가로 해석하지 않는다.
- 조건: 지름 300 mm bare Si, 구형 SiO2 50 nm 및 100 nm, 중심에 수직인 내경 3 mm 노즐, 순수 물 1 L/min, 100/300/500 rpm, 10/20/30 s. Fig.2는 10 s에서 회전수 변화, Fig.3은 100 nm, Fig.4는 50 nm에서 100/500 rpm 시간 변화. 모든 조건의 완전 요인 실험표는 not found.
- 출력: 전후 입자수 변화에 관한 저자 정의 Particle Count [a.u.]. 절대 입자 수의 환산 분모·스케일, 개별 좌표, 검사기 모델 및 크기별 검출확률, 정확한 반복 수 및 측정 불확도: not found.
- 검증 가능: 같은 실험군의 회전수 및 시간에 따른 상대 잔류/변화 경향. 특히 50 nm의 500 rpm에서는 시간에 따른 감소가 뚜렷하지 않다고 저자들이 설명한다. 일정한 k로 유량만 늘리면 계속 지수적으로 제거된다는 가정의 반증 후보이다.
- 검증 불가: 부착 상태에서의 순수 탈착 속도, 절대 개수, 모든 입경에 공통인 제거율, 유량에 대한 계수 함수(실험 Q는 고정). 난류/확산에 대한 설명은 저자 해석이지 독립 측정한 k_det가 아니다.
- 결함: 그래프 a.u.를 PRE 또는 #/wafer로 바꾸면 안 된다. 이번 조사에서 PDF 페이지 스크린샷 요청이 실패했으므로 시각적 점 추출을 수행하지 않았다. PDF의 검색 가능한 본문·그림 설명에서 조건과 경향만 확인했다. 수치 디지타이징과 불확도 평가는 별도 작업이다.

### D02. 실제 리니스의 핵심인 이미 탈착된 입자의 재부착 실험

N. Handa, H. Hiyama, K. Amagai, A. Yano (2020), *Experimental and Modelling Investigation of Re-Adhesion Mechanism of Detached Nanoparticles to Wafer Surface in Spin Rinse Process*, ECS Journal of Solid State Science and Technology 9(6), 064001. https://doi.org/10.1149/2162-8777/ab9fe9 ; 출판사 제공 미리보기 https://www.researchgate.net/publication/342651398_Experimental_and_Modelling_Investigation_of_Re-Adhesion_Mechanism_of_Detached_Nanoparticles_to_Wafer_Surface_in_Spin_Rinse_Process

- 입수: DOI 초록 및 출판사 미리보기의 Experimental, Results, Fig.3·4 안내. 출판 논문 7쪽. © ECS, 공개 데이터 라이선스 not found. 본문 전체 접근은 제한되었으며 미리보기 이후의 Table I 완전 수치, 계산 소스, 원시 검사 결과 및 파일 바이트 수는 not found.
- 실험 구조: 300 mm Si, 내경 4 mm 중심 노즐, 초기 DIW 습윤 → 50 nm SiO2 현탁액 5 s 공급 → DIW 30 s → 1000 rpm으로 올려 건조. 검사기는 KLA-Tencor Surfscan SP3. 현탁액 공급 시점과 DIW 공급 시점의 회전수를 별도로 바꾼다.
- 출력: 실험 전후 입자수 차이, Fig.4(a),(b)의 반경별 잔류 입자 면밀도. 전체 유량·농도·건조 시간·반복 불확도는 접근한 본문에서 not found. Fig.4 좌표 원시 표/검사기 export not found.
- 검증 가능: 공급 단계와 배출 단계의 회전수 효과를 나눠 비교하는 설계, 반경별 잔류, 경계층 물질전달을 쓰는 모델의 구조. 저자들은 Sherwood 수와 잔류의 연관성을 보고했다.
- 검증 불가: 강하게 부착된 입자의 탈착률. 실험은 처음부터 물과 입자 현탁액을 주입하여 이미 떨어진 입자의 거동을 모사한 것이므로 D01과 마찬가지로 기계적 세정의 탈착 계수 실험으로 간주하지 않는다.

후속 연구 N. Handa, H. Hiyama, K. Amagai, A. Yano (2021), ECS JSS 10(4), 044002, *Experimental and Modeling Investigation of the Mechanism for Preventing Readhesion via Zeta Potential in the Spin-Rinse Process*, https://doi.org/10.1149/2162-8777/abf16a ; 출판 기록 https://crossmark.crossref.org/dialog-content?doi=10.1149%2F2162-8777%2Fabf16a&domain=pdf . 초록에서는 제타전위에 의한 반발과 건조 중 제거를 포함한 모델을 제시한다. 이 연구의 원시 계측표·코드·수치 계수·전체 실험 조건은 not found(원문 접근 제한). 이를 근거로 건조 이벤트를 생략하지 않되, 구체 계수를 추정해서 넣지 않는다.

같은 연구진의 일본어 기술보고서 Handa, Hiyama, Amagai, Yano (2023), *Ebara Engineering Review* 265, pp.17–23: https://repository.exst.jaxa.jp/dspace/handle/a-is/1367906 ; 발행처 목록 https://ebara.com/jp-ja/jihou/jihou_backnumber/ . JAXA 기록에 연결된 PDF https://www.ebara.co.jp/jihou/no/list/detail/__icsFiles/afieldfile/2023/04/26/265_06_1.pdf 는 이번 도구에서 열리지 않았다. 따라서 독립 검증 세트로 중복 계상하지 않으며 상세 데이터/라이선스 not found.

### D03. 독립적인 인접 세정법의 크기별·시간별 실험

Seungwook Lee, Jeonggeon Kim, Donggeun Lee (2025), *Development and experimental validation of a new cleaning model to predict the removal efficiency of 10–130 nm contaminant particles on Si wafers using sprayed microdroplets: Emphasis on optimizing cleaning time*, Aerosol Science and Technology 59(6), 765–778. https://doi.org/10.1080/02786826.2025.2449666 ; 저자 소속기관 PDF https://npt.pusan.ac.kr/sites/npt/download/%5B70%5D%20AST2025-S%20LEE.pdf

- 입수: 기관 PDF 14쪽, 원문 Fig.4(액적 조건), Fig.7(SEM 전후 예시), Fig.8(크기별 밀도), Fig.9(크기별 PRE 및 시간·속도 조건). 출판사 HTML의 Table 1 CSV 다운로드 안내는 기존 연구 비교표이지 개별 실험 원시 데이터가 아니다. 보충자료가 DOI에 연결되어 있다는 표기는 있으나 이번 접근에서 실제 보충파일·크기·라이선스·MC 소스 및 개별 SEM 원본 파일을 확인하지 못했다(not found). © 2025 AAAR; 무료 열람과 자유 재사용은 별개.
- 조건: 1 cm × 1 cm Si 쿠폰, Ti 나노입자(평균 약 20 nm), FE-SEM 이미지 전후 각 15개 무작위 위치를 ImageJ로 계수. 분무 액적 약 10–40 µm, 실험 장치의 제어 속도 14–100 m/s; Fig.9의 비교 조건은 14/33/50 m/s 및 1/2/3 s. 이는 분무 충격이며 연속 유막 리니스와 다르다.
- 검증 가능: 분무 어댑터의 크기별 밀도(#/µm²)와 PRE, 시간 포화, 상태 전이. Fig.9에서 높은 충돌 속도일 때 시간 효과가 포화되는 설명은 물막 형성에 따른 충격 완충 가설과 연결된다.
- 검증 불가: 300 mm 전체 웨이퍼의 개별 입자맵 또는 순수 스핀 리니스의 k_det/k_dep. 동일 좌표의 개별 입자 추적도 무작위 표본 SEM과 구분한다. 절대 유량 L/wafer, 해당 그림의 독립 스캐너 불확도는 not found.
- 결함: 응집 및 표본 위치에 따른 편차가 있어 픽셀 분할과 실제 개수의 동등성을 가정하지 않는다. PDF 스크린샷이 시간 초과되어 그래프 점의 수치 판독을 수행하지 않았다.

같은 연구 흐름의 국내 공개 논문: Seungwook Lee, Donggeun Lee (2024), *Prediction of particle removal efficiency of contaminant particles on wafer using Monte Carlo model*, Particle and Aerosol Research 20(3), 103–114. https://doi.org/10.11629/jpaar.2024.20.3.103 ; https://koreascience.kr/article/JAKO202430443240979.page . 모델 개발과 실험 비교를 보고하나 2025년 연구와 독립인 실험군인지 및 원시 코드/데이터 라이선스 not found. 두 자료의 성능 숫자를 합쳐 검증 표본 수를 늘리지 않는다.

### D04. 전후 웨이퍼 맵과 실제 개수가 함께 있는 공개 그림

David H. Wang, Yue Ma, Fuping Chen, Liangzhi Xie, Xi Wang, Xiaoyan Zhang, Juyoung Lee, Dongjoo Kim, Jeongyun Lee, Pyo Leem, Geunmin Choi (2013), *Removal of Fine Particle using SAPS Technology and Functional Water*, Solid State Phenomena 195, pp.185–190, Ultra Clean Processing of Semiconductor Surfaces XI. https://doi.org/10.4028/www.scientific.net/SSP.195.185 ; 저자 기업 공개 PDF https://www.acmr.com/wp-content/uploads/Remove-fine-particles.pdf

p.189 Fig.4 Inspection Map의 공개 그림에 표시된 전후 카운트(3쌍), 아래 PRE는 이 카운트에서 본 보고서가 재계산한 값이다. 원본 그림의 PRE는 반올림되어 있다.

| 샘플 | before [#/wafer] | after [#/wafer] | 제거 차이 [#/wafer] | PRE [%] |
|---|---:|---:|---:|---:|
| BASE #6 (일반 spray) | 145 | 113 | 32 | 22.07 |
| SPLIT 1 (SAPS+기능수) | 95 | 57 | 38 | 40.00 |
| SPLIT 2 (SAPS+기능수) | 40 | 25 | 15 | 37.50 |

출처: 위 PDF Fig.4, p.189. 이 표는 그림에 명기된 관측치이며 물리계수로 환산하지 않는다. Fig.4 앞의 설명에서 post-CMP 특정 세정 단계의 비교임을 확인했다. 전체 논문은 6쪽, © 2013 Trans Tech Publications. 맵의 개별 결함 좌표, Fig.4의 정확한 크기 bin·검출확률·스캐너 모델·반복 불확도, 물 유량과 절대 megasonic power 이력, 원시 CSV, 데이터 라이선스는 not found. Table I의 DOE 조건이 Fig.4 각 시료의 레시피와 동일하다고 가정하지 않는다. PDF 스크린샷 요청이 실패하여 그림의 텍스트 추출 및 그림 설명에 나타난 카운트만 사용했고 맵 좌표는 추출하지 않았다.

검증 가능: 전후 정수 개수의 입력·출력 계약, PRE 계산/반올림, 전후 맵 표시 및 정합 UI의 그림 수준 검토. 검증 불가: 순수 DIW 스핀 리니스의 계수, 시간 동역학, 입자 식별의 정답 좌표. 기능수·초음파 세정은 별도 모델 분류(C)이다. 업체의 성능 설명은 독립 실험의 정량 정확도 보증이 아니다.

추가 후보: Lam Research 연구진의 2014년 ECS JSS 리뷰 *Particle Cleaning Technologies to Meet Advanced Semiconductor Device Process Requirements*, Fig.27은 55 nm 초과 입자 맵의 전후 예시를 제공한다. https://www.researchgate.net/profile/Carlos-Cairos/publication/267485561_JSS_FOCUS_ISSUE_ON_SEMICONDUCTOR_SURFACE_CLEANING_AND_CONDITIONING_Particle_Cleaning_Technologies_to_Meet_Advanced_Semiconductor_Device_Process_Requirements/links/5450ba570cf249aa53dac9bf/JSS-FOCUS-ISSUE-ON-SEMICONDUCTOR-SURFACE-CLEANING-AND-CONDITIONING-Particle-Cleaning-Technologies-to-Meet-Advanced-Semiconductor-Device-Process-Requirements.pdf . 접근한 검색 결과에서 그림 위치 및 의도적 오염 후 레이저 스캔 방법을 확인했지만 원문 전체·저자 상세·좌표·라이선스·불확도는 not found. D04보다 낮은 우선순위의 그림 위치 참고 후보로만 기록한다.

## 2. 측정 계약과 계측 재현 자료

### 2.1 공정 경계(제안)

경계 시작은 상류 세정의 최종 상태를 인계받는 시점, 종료는 마지막 DIW 공급이 끝난 습윤 상태이다. 검사기가 건조 뒤에만 측정한다면 관측 경계를 건조 후까지 넓히되 건조 모델을 별도 상태 전이로 기록한다. D02는 후자의 사례이며 상류 탈착과 리니스 배출을 구분한다. https://doi.org/10.1149/2162-8777/ab9fe9 ; https://doi.org/10.1149/2162-8777/abf16a

다음 필드는 구현 계약 제안이다. 원문이 이 스키마로 제공된다는 뜻은 아니다.

| 필드 | 단위·정의 | 획득/출처 또는 근거 |
|---|---|---|
| wafer_id, lot_id, scan_id, stage_id | 식별자; 동일 웨이퍼 연결 | 검사기 export 및 레시피 로그, D02 |
| material, surface, particle material, size_type | 재질·막·표면 상태·실제 직경 또는 LSE | SEMI M53 공개 범위 https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces |
| x,y, notch orientation, mask, edge exclusion | mm, 면적 마스크 | SEMI M53에서 M20 좌표 표준 참조; 위 URL |
| N_before,i, N_after,i | 구간 i의 개수 #/wafer 또는 #/measured area | D04 https://www.acmr.com/wp-content/uploads/Remove-fine-particles.pdf |
| Q_in(t), Q_out(t), V_film(t), water use | L/s, L/s, L, L/wafer | 유량계 교정·타임스탬프; D01 명시 입력 https://www.jstage.jst.go.jp/article/pscjspe/2017A/0/2017A_7/_pdf/-char/ja |
| omega(t), T(t), pH(t), conductivity, zeta | rad/s 또는 rpm, K, 무차원, S/m, V | 레시피·센서, D01/D02 및 2021 후속 |
| c_in,i(t), c_out,i(t) | #/L; blank 포함 | 별도 액중 입자 계측; 실제 공개 동시 시계열 not found |
| scanner_recipe, bin_edges, capture, false counts, repeatability | nm, 무차원, #/scan, #/scan | SEMI M50 https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method |

크기 구간 i는 [d_i,d_(i+1))로 정의하고 누적 threshold count와 혼동하지 않는다. 동일 면적·동일 검출 기준에서

$$PRE_i=100(1-N_{after,i}/N_{before,i}),\quad N_{before,i}>0.$$

분모 0이면 PRE는 NA; 음수 PRE를 삭제하거나 0으로 자르지 않는다. 전체 PRE는 입경별 PRE 단순 평균이 아니라 전체 전후 개수의 비로 정의한다. 빈 웨이퍼의 particle addition은 N_after−N_before [#/wafer]로 따로 기록한다. D04와 D03의 전후 측정 개념에 따른 제안이며, 개별 매칭이 없으면 실제 제거와 신규 부착을 분리하지 못한다. https://doi.org/10.1080/02786826.2025.2449666 ; https://www.acmr.com/wp-content/uploads/Remove-fine-particles.pdf

$$A_{scan}=\pi(R-e)^2-A_{excluded},\quad \sigma_i=N_i/A_{scan}.$$

R과 edge exclusion e는 mm, A는 mm², sigma는 #/mm². 원형 유효영역에서 제외 영역이 겹치지 않는 경우의 정의이며 실제 검사 마스크가 있으면 그 면적을 사용한다. 쿠폰 SEM 표본 밀도를 300 mm 전면으로 외삽할 때는 표본 설계와 공간 불균일의 불확도를 별도로 추정한다. D03의 SEM 표본 추출은 https://doi.org/10.1080/02786826.2025.2449666 .

$$W_{rinse}=\int_{t_s}^{t_e}Q_{in}(t)dt,\qquad W_{rinse,n+1}=W_{rinse,n}+Q_{in,n}\Delta t.$$

Q는 L/s, t와 Δt는 s, W는 L/wafer. rpm→rad/s 변환은 2π·rpm/60. D01의 명목 1 L/min × 10/20/30 s는 각각 1/6, 1/3, 1/2 L/wafer (유량·시간으로 본 보고서가 계산). 이는 초기 습윤, 현탁액 공급, 배관 purge, 건조 비용을 포함하지 않는다. 실제 유량계 적산치 not found. 출처 https://www.jstage.jst.go.jp/article/pscjspe/2017A/0/2017A_7/_pdf/-char/ja .

배치 장비는 신수 총량/처리된 웨이퍼 수와 개별 웨이퍼 유효 노출량을 별도 지표로 둔다. 재순환 유량을 신수 사용량으로 중복 계산하지 않는다. 이는 제안한 장부 정의이다.

### 2.2 SEMI 표준: 공개 범위와 유료 본문 구분

| 참조물 | 입수/범위 | 가능한 검증 | 불가능 및 결함 |
|---|---|---|---|
| SEMI M53-0220 (2025 재승인), *Practice for Calibrating Scanning Surface Inspection Systems...* | 공개 초록, 유료 PDF 1종; 본문 크기 not found; 이용약관 적용. https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces | SSIS LSE 직경의 비교 가능성 | LSE를 비-PSL 입자의 실제 직경으로 변환하는 표준이 아님; DUV로 PSL 산란응답이 변할 수 있음 |
| SEMI M50-0923, *Test Method for Determining Capture Rate and False Count Rate... by the Overlay Method* | 공개 초록, 유료 PDF 1종; 원문 및 라이선스 전문 미열람. https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method | 크기별 포획률, 오검출률, 반복 스캔 정합의 측정 설계 | 리니스 계수나 장비별 불확도 값이 포함된 공개 데이터가 아님 |
| SEMI M20 좌표, M58 DMA 입자 부착 시험, M52 SSIS 사양 | M53 참조 표준 목록에서 명칭 확인; 각각 본문과 원시자료 not found. M53 URL 위와 같음; M52 발행 기록 https://downloads.semi.org/web/wstdsbal.nsf/890bac27e9c14cac882575e50057fde7/1bebaf3d9841a74b88258ba80061fd6a%21OpenDocument%26TableRow%3D2.3 | 좌표·장비·참조물 정의의 후보 | 전문을 읽지 않았으므로 구체 절차/수치 준수 주장 불가 |

### 2.3 독립 계측 계수: 수치와 단위가 있는 자료

D05. Naoko Tajima, Sommawan Khumpuang, Shiro Hara, Kenjiro Iida, Kensei Ehara, Hiromu Sakurai (2016), *A Procedure for Making Particle Number Standard Wafers: Calibration of Wafer Surface Scanners*, Journal of Aerosol Research 31(4), 266–277, https://doi.org/10.11203/jar.31.266 ; https://www.jstage.jst.go.jp/article/jar/31/4/31_266/_article .

공개 J-STAGE 초록과 PDF 링크, 12쪽 논문. 0.81 µm PSL 입자를 한정된 영역에 놓고 SEM으로 개수를 세어 에어로졸 도입량과 비교했다. 변환 계수 정의는

$$N_w=\gamma_{w|p} N_p.$$

N_w는 웨이퍼 입자수, N_p는 도입 에어로졸 입자수, gamma는 무차원. 이 연구에서 예측 입자수의 상대 확장 불확도 ±9.6%를 보고했다. 이 값은 0.81 µm 입자 표준 웨이퍼 제조 방법의 불확도이지 50 nm 리니스 검사기의 ±9.6%를 의미하지 않는다. 정확한 gamma 숫자·raw table 다운로드 및 데이터 라이선스 not found(초록 확인). D05를 독립 표준 웨이퍼 제작·포획률 시험 설계에 쓰되 나노입자 제거계수에는 사용하지 않는다.

D06. Thomas A. Germer, George W. Mulholland, Jung Hyeun Kim, Sheryl H. Ehrman (2002), *Measurement of the 100 nm NIST SRM 1963 by laser surface light scattering*, Proceedings of SPIE 4779, 60–71, https://doi.org/10.1117/12.451747 ; NIST 기관 기록 https://www.nist.gov/publications/measurement-100-nm-nist-srm-1963-laser-surface-light-scattering . 441.6 nm p-편광으로 Si 기판의 PSL을 측정하여 직경 99.7 nm, 확장 불확도 1.7 nm(95% 수준)를 보고했다. 이는 입경 불확도이지 입자수 불확도가 아니다. 원시 산란 파일·재사용 라이선스 not found. 실제 참조물질 재고를 이 오래된 논문으로 보증할 수 없다.

중요한 결함: *Measurement of 100 nm and 60 nm Particle Standards by Differential Mobility Analysis*의 공개 원문은 기존 SRM 1963 일부 바이알에 응집이 있어 교체하려는 배경을 기록한다. https://pmc.ncbi.nlm.nih.gov/articles/PMC4659453/ . 최신 공급/인증서는 NIST 참조물질 목록 https://www.nist.gov/pml/nanoscale-device-characterization-division/standard-reference-materials-nanoscale-device 에서 별도 확인해야 한다. 이 보고서에서는 현재 구매 가능한 50/100 nm 표준의 인증서·재고 not found로 둔다. 실제 인증서의 물질·일련번호·유효성 확인 전 계수를 고정하지 않는다.

D07. Lin Li, George W. Mulholland, Laura Windmuller, Miles C. Owen, Shigeru Kimoto, David Y. H. Pui (2014), *On the Feasibility of a Number Concentration Calibration Using a Wafer Surface Scanner*, Aerosol Science and Technology, https://doi.org/10.1080/02786826.2014.922162 ; https://www.tandfonline.com/doi/full/10.1080/02786826.2014.922162 . 접근한 UNCERTAINTY 절에 반복 측정·클러스터·오분류의 불확도 계산이 있다. 3 µm PSL의 공기 중 입자 부착을 이용한 방법이며, N=100/200/800일 때 보고된 상대 표준 개수 불확도는 각각 0.106/0.078/0.048. 약 200개에 대해 10회 반복 스캔의 최대 개수 변화는 2로 보고되었다. 저자들이 지적하듯 연구 전체가 SI 추적 가능한 WSS 개수 교정에 해당하지 않는다. 이 조건의 수치를 50 nm Surfscan SP3로 전용하지 않는다. 원시 스캔/라이선스/별도 파일 크기 not found. 계수 uncertainty 모델의 구조 검증에만 쓴다.

D08. Younsun Cho, Seokjun Hong, Seungjae Lee, Jichul Yang, Seung Ki Chae, Taesung Kim (2019), ECS JSS 8(12), P768–P774, *Investigation of a standard particle deposition system on wafer surface and its application to wafer cleaning*, https://doi.org/10.1149/2.0081912jss ; https://pure.skku.edu/en/publications/investigation-of-a-standard-particle-deposition-system-onwafer-su/ . 300 mm 웨이퍼에 SiO2 및 PSL을 위치별로 의도적으로 부착하는 방법; 전기장 조절 입력 2–11.2 kV(원문은 전압), 스폿 직경 20–50 mm. 연구가 보고한 4.2% 평균 오차는 부착 시 궤적/스폿 예측 비교이지 세정 PRE 정확도가 아니다. 7쪽 논문, ECS 저작권; 실험 원시 좌표·크기별 개수 표·코드·재배포 허가는 not found. 반경별 재부착 실험용 챌린지 웨이퍼의 설계 후보로 쓴다.

## 3. 수치 방정식과 계수: 공개 증거로 어디까지 좁힐 수 있는가

### 3.1 두 상태를 보존하는 축약식(본 보고서 제안, 표준 리니스 공식 아님)

물질수지에 근거한 희석 입자·균일 혼합 액막 모델. i는 실제 직경 또는 일관된 검출 등가 직경 구간, j는 선택적 반경 구획. 먼저 j를 생략한다.

$$
\begin{aligned}
\dot S_i&=-k_{det,i}S_i+k_{dep,i}L_i,\\
\dot L_i&=k_{det,i}S_i-k_{dep,i}L_i-\lambda_i L_i+Q_{in}c_{in,i}+g_i,\\
\dot E_i&=\lambda_i L_i,\qquad
\dot W=Q_{in}.
\end{aligned}
$$

| 기호 | 의미 | 단위 |
|---|---|---|
| S_i | 표면 부착 입자 | #/wafer |
| L_i | 액막 내 부유 입자 수(물 부피가 아님) | #/wafer |
| E_i | 누적 배출 입자 | #/wafer |
| W | 누적 공급수 | L/wafer |
| k_det,i | 표면→액막 유효 탈착률 | s⁻¹ |
| k_dep,i | 액막→표면 유효 재부착률 | s⁻¹ |
| lambda_i | 액막→배출 유효 이탈률 | s⁻¹ |
| Q_in, Q_out | 액체 유입/유출 유량 | L/s |
| c_in,i | 유입수 입자 농도 | #/L |
| g_i | 별도 외부 생성/교차 오염 유입 | #/s |
| V_f | 액막 부피 | L |
| A | 유효 접촉면적 | m² |

균일 혼합, 희석 입자 가정이면 lambda=Q_out/V_f. 면적당 재부착 flux를 J_dep=v_dep C_i로 정의하면 k_dep=A v_dep/(10⁻³ V_f)이며 C_i=L_i/(10⁻³ V_f) [#/m³], v_dep [m/s]. Q_out/V_f에서는 두 항 모두 L 기반 단위이므로 별도 환산 불필요. 증발로 물만 줄어드는 항은 입자 배출로 계산하지 않는다. 물의 수지는 dV_f/dt=Q_in−Q_out−Q_evap이며 건조 전환 시 V_f→0 특이점을 직접 적분하지 않는다.

유량, 회전수, 온도, 표면/입경 조건과 시간 이력이 계수 함수의 입력이다. 단일 상수의 유효성은 실험으로 판정한다. D02의 부착/배출 분리와 경계층 모델, D01의 시간 및 회전수 효과를 근거로 한 본 보고서의 구조적 제안이며, 논문이 이 정확한 ODE를 검증했다는 뜻이 아니다. https://doi.org/10.1149/2162-8777/ab9fe9 ; https://www.jstage.jst.go.jp/article/pscjspe/2017A/0/2017A_7/_pdf/-char/ja .

보존 검증(화학적 입자 생성/용해·응집·입경 이동 없음이라는 가정):

$$S_i(t)+L_i(t)+E_i(t)=S_i(0)+L_i(0)+\int_0^t(Q_{in}c_{in,i}+g_i)d\tau.$$

초기조건에는 부착 S_i와 잔여액의 L_i를 모두 기록해야 한다. 반경 구획 확장 시 인접 구획 입자 flux가 한쪽 출구와 다른 쪽 입구에 동일하게 들어가게 한다. 입경 간 응집·파쇄가 있으면 개수 보존식은 더 이상 성립하지 않아 다른 보존량과 전이식이 필요하다. 건조 시 액막 잔류 입자는 별도 배출/표면 포획 분율로 회계 처리하고 분율은 실험에서 결정한다. 후속 Handa 연구의 건조 효과 근거 https://doi.org/10.1149/2162-8777/abf16a .

리니스 종점 전후 맵만 있을 때 k_det와 k_dep, lambda의 동시 식별은 불가한 경우가 있다. 예를 들어 S(0)=N0, L(0)=0, c_in=g=0인 조건에서 한 개의 S(t_end)만 주어지면 세 독립 미지수에 대한 한 개의 식만 제공한다. 이는 수학적 식별성 설명이며 추가 관측 필요의 근거이다.

### 3.2 공통 물리 모델 참조식과 검증 코드 연결

물속 농도장에 대한 보존형 대류-확산식:

$$\partial_t C_i+\nabla\cdot(\mathbf u C_i-D_i\nabla C_i)=0.$$

C_i [#/m³], u [m/s], D_i [m²/s]. 웨이퍼를 향하는 법선 방향의 유효 경계 flux를 J_i=v_dep,i C_i−k_det,i sigma_i [#/m²/s]로 두고 유체 영역 바깥 법선으로의 순 flux와 부호를 맞춘다. 이 flux를 적분하면 표면 입자 수지와 연결된다. 정의한 무차원 수:

$$Pe=U\ell/D_i,\qquad Sh=k_m\ell/D_i,\qquad v_{dep,i}=\alpha_i k_m.$$

U [m/s], ell [m] 특성 길이, k_m [m/s] 물질전달계수, alpha [0,1] 포획확률이라는 모델 가정. Pe, Sh 무차원. Sh 또는 alpha의 상관식을 웨이퍼 조건에 독립적으로 결정할 근거는 not found. D02의 Sherwood 기반 해석과 NIST FiPy 대류-확산 검증 예제에 연결하는 제안이다. https://doi.org/10.1149/2162-8777/ab9fe9 ; https://pages.nist.gov/fipy/en/stable/generated/examples.convection.robin.html

독립 확산 계수 후보:

$$D_i=k_B T/(3\pi\mu d_{h,i}).$$

k_B [J/K], T [K], mu [Pa·s], d_h [m] 수력학 직경. IUPAC Gold Book의 Stokes–Einstein 식(반경 형태를 직경으로 변환) https://doi.org/10.1351/goldbook.12260 . 계측 절차의 참고: NIST-NCL Joint Assay Protocol PCC-1, *Measuring the Size of Nanoparticles in Aqueous Media Using Batch-Mode Dynamic Light Scattering*, https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1200-6.pdf . 희석된 고립 구형 입자 및 연속체 유체의 bulk 관계를 사용하되 벽면 인접 확산과 부착률로 직접 동일시하지 않는다. DLS로 측정한 확산계수/수력학 직경의 실제 입력 데이터는 해당 시료별로 확보해야 한다.

예시 계산(문헌 측정치가 아닌 민감도 테스트): T=298 K, mu=0.001 Pa·s를 가정하고 k_B=1.380649×10⁻²³ J/K를 사용하면 50 nm에 약 8.7×10⁻¹² m²/s, 100 nm에 약 4.4×10⁻¹² m²/s. 이는 위 식의 계산값이며 실제 오염물의 독립 측정 범위가 아니다. k_B 정의 https://www.bipm.org/en/measurement-units/si-defining-constants ; IUPAC 식 위 URL.

### 3.3 계수 장부: 실제 확보된 범위와 미확보를 분리

| 항목 | 숫자·범위 / 단위 | 획득 방식·조건 | 판정 / 출처 |
|---|---|---|---|
| k_det | not found [s⁻¹] | 순수 리니스의 독립 부착 입자 탈착 실험 필요 | D01·D02는 주입 현탁액 실험 https://doi.org/10.1149/2162-8777/ab9fe9 |
| k_dep 또는 alpha | not found [s⁻¹ 또는 무차원] | 세정 전 깨끗한 표면, 독립 c_in, 부착량 및 액막/배출 이력 필요 | D02·후속 모델은 후보, 수치 독립 계수 not found https://doi.org/10.1149/2162-8777/abf16a |
| lambda(Q,omega) | not found [s⁻¹] | tracer 액막 부피/체류시간 및 액중 입자 배출 계측 | D01 고정 Q; 유량 변화 실험용 별도 자료 https://www.jstage.jst.go.jp/article/jsmekanto/2018.24/0/2018.24_OS0103/_pdf |
| D_bulk | 위 가정의 4.4–8.7×10⁻¹² m²/s, 100–50 nm | 계산 예, 독립 실측 아님 | https://doi.org/10.1351/goldbook.12260 |
| 입자수 표준 제조 확장 불확도 | ±9.6% | 0.81 µm PSL, SEM 계수 | D05 https://doi.org/10.11203/jar.31.266 |
| 입경 확장 불확도 | 1.7 nm (95% 수준) | 99.7 nm PSL, 레이저 산란 | D06 https://doi.org/10.1117/12.451747 |
| 개수 상대 표준 불확도 | 0.106/0.078/0.048 | 3 µm PSL, 각각 N=100/200/800 | D07 https://doi.org/10.1080/02786826.2014.922162 |
| 리니스 시간·회전수·입경 경험 범위 | 10–30 s, 100–500 rpm, 50/100 nm, Q=1 L/min | D01의 조건; 모든 조합 검증 아님 | https://www.jstage.jst.go.jp/article/pscjspe/2017A/0/2017A_7/_pdf/-char/ja |

참고: 관측 PRE만으로 재부착을 무시한 k_eff=−ln(N_after/N_before)/t [s⁻¹] 또는 k_volume=−ln(N_after/N_before)/W [L⁻¹]을 계산할 수 있지만, 이것은 특정 레시피의 순효과 적합치이다. N_after>N_before이면 음수가 되며 물리 탈착률로 쓸 수 없다. 재부착과 건조가 있으면 k_eff를 k_det로 부르는 것은 차원과 식별성 양쪽에서 오류이다. D01의 a.u.에는 이 식을 직접 대입하지 않는다.

### 3.4 적용 영역 및 경계 위반

- 처음의 검증 대상은 D01의 300 mm bare Si, 50/100 nm 실리카, 중심 수직 3 mm 노즐, 1 L/min와 시간·회전수 조건이다. 실험 사이의 보간도 검증 전에는 가설이다. 50 nm 이하, 100 nm 초과, 다른 표면·재질·이온농도·노즐·유량 변화에 대한 허용 범위는 not found. 출처 D01 위 URL.
- D02의 4 mm 노즐 및 현탁액 공급·건조 절차는 별도 프로파일이다. 2021년 연구의 제타전위 모델은 화학 조건을 추가할 근거일 뿐 범용 k_dep 값이 아니다. https://doi.org/10.1149/2162-8777/ab9fe9 ; https://doi.org/10.1149/2162-8777/abf16a
- 분무, megasonic, patterned wafer, 브러시, 스핀 건조의 기구는 별도 처리한다. 분무의 속도·시간 효과(D03)나 기능수 megasonic 결과(D04)를 순수 스핀 리니스의 레시피 계수로 전용하지 않는다. https://doi.org/10.1080/02786826.2025.2449666 ; https://doi.org/10.4028/www.scientific.net/SSP.195.185
- 단일 부유 상태 가정은 중심·외주 잔류가 달라지는 현상을 직접 표현하지 못한다. D02 반경별 데이터와 비교한 뒤 필요하면 annular cell을 도입한다. 공간 구획이 많아진다고 정확도가 자동 개선되지는 않는다. https://doi.org/10.1149/2162-8777/ab9fe9

논쟁/미확정: 높은 회전수 또는 공급수 증가가 항상 순 제거율을 개선하는 보편 법칙은 확인되지 않았다. D01에서 높은 회전수의 영향이 관측되었지만, D02에서는 현탁액 공급과 배출 단계의 효과를 분리하며, D03의 분무는 액막 형성이라는 별도 기구를 포함한다. 서로 조건이 다른 결과를 하나의 보편 회귀식에 합치지 않는다. https://www.jstage.jst.go.jp/article/pscjspe/2017A/0/2017A_7/_pdf/-char/ja ; https://doi.org/10.1149/2162-8777/ab9fe9 ; https://doi.org/10.1080/02786826.2025.2449666

## 4. 오픈소스와 공개 벤치마크: 재사용 범위

### T01. NIST FiPy — 오프라인 수치 기준해

Guyer, Wheeler, Warren (2009), *FiPy: Partial Differential Equations with Python*, Computing in Science & Engineering 11(3), 6–15. https://doi.org/10.1109/MCSE.2009.52 . 소스 https://github.com/usnistgov/fipy ; 문서 https://pages.nist.gov/fipy/en/stable/EXAMPLES.html ; 릴리스 https://github.com/usnistgov/fipy/releases ; LICENSE https://github.com/usnistgov/fipy/blob/master/LICENSE.rst .

입수: pip install fipy 또는 릴리스 소스 아카이브; 재현에는 버전 고정. 예제:
- examples.convection.robin: https://pages.nist.gov/fipy/en/stable/generated/examples.convection.robin.html . 1D 무차원 정상 대류·확산·반응, Robin 입구 flux와 출구 gradient 조건, 닫힌 형태 기준해; 문서 예제 100셀, P=3, D=2(여기 D는 무차원 반응 계수이므로 본 보고서 D_i와 다르다).
- examples.convection.exponential1DSource.mesh1D: https://pages.nist.gov/fipy/en/latest/generated/examples.convection.exponential1DSource.mesh1D.html . 일정 source 포함 정상 해석해와 비교.
- examples.convection.peclet: https://pages.nist.gov/fipy/en/master/generated/examples.convection.html . Pe 변화 수치시험.

라이선스: NIST 자체 Terms of Use(미국 정부 저작물 및 외국 권리 범위에서 무상 사용/수정/배포 허가, 고지와 면책 유지). 정확한 릴리스 설치 파일 MB 및 현행 의존성별 전체 라이선스는 not found. 이 조사에서는 실행하지 않았다. 가능: PDE 이산화, Robin flux, 격자 및 시간 간격 수렴, 기준해 회귀 테스트. 불가능: 실제 웨이퍼 모델 정확도·물리계수 추정. 알려진 한계: 예제는 이상화된 경계·기하로 실제 유막·건조·입자 부착의 검증이 아니다. 릴리스 4.0은 Python 2.7 및 Pysparse 지원 제거를 명시하므로 환경 고정이 필요하다(릴리스 URL). 추천: 운영 엔진에는 축약 ODE만 넣고 FiPy를 독립 참조 테스트 러너로 활용.

### T02. OpenFOAM — 유동장/액막의 참조 후보

Yoshinori Jinbo, Toshiyuki Sanada (2025), *Three-dimensional numerical simulation of the single-wafer spin rinsing process using OpenFOAM*, Japanese Journal of Applied Physics 64(1). https://doi.org/10.35848/1347-4065/ada780 ; 공개 초록 https://www.researchgate.net/publication/387840261_Three-dimensional_numerical_simulation_of_the_single-wafer_spin_rinsing_process_using_OpenFOAM . 회전판의 용액 치환을 2상 CFD 및 액상 화학종 대류·확산으로 계산하고 노즐 위치를 비교했다. 독립 입자 부착이 아니라 용액 치환에 대한 연구이다.

공식 설치 https://openfoam.org/download/ ; GPL 라이선스 https://openfoam.org/licence/ . 공식 소프트웨어의 재사용은 가능하나 논문의 수정 solver, mesh, boundary files, 실험/시뮬레이션 원자료, 사용 버전 및 패키지 크기는 접근한 초록에서 not found. 논문 저작권 기록 https://crossmark.crossref.org/dialog-content?doi=10.35848%2F1347-4065%2Fada780&domain=pdf . 따라서 '즉시 재현 가능한 리니스 OpenFOAM 케이스'로 등록하지 않는다. GPL 배포 의무 검토가 필요하며 본 프로젝트에 코드 복사·통합하지 않는다.

참고 유막 실험: Ryota Koshino, Kenji Amagai, Ayako Yano, Hirokuni Hiyama, Masayoshi Imai, Satomi Hamada, Naoyuki Handa (2018), JSME 관동지부 학술대회 OS0103, *Characteristics of liquid replacing on a rotating wafer at rinsing-process*, https://www.jstage.jst.go.jp/article/jsmekanto/2018.24/0/2018.24_OS0103/_pdf . 초록에는 UV 형광과 고속 촬영을 이용한 유량·회전수별 액 치환 측정이 설명된다. 원시 시계열, 보충파일, 재사용 허가, 정확한 데이터 크기 not found. 입자 부착 대신 유체 교환 검증에 대한 후속 자료 후보.

### T03. ImageJ — 실제 논문에서 사용한 계측 처리 도구

Schneider, Rasband, Eliceiri (2012), *NIH Image to ImageJ: 25 years of image analysis*, Nature Methods, https://doi.org/10.1038/nmeth.2089 . https://imagej.github.io/software/imagej/ ; https://imagej.net/ij/disclaimer.html ; https://imagej.github.io/licensing/ . ImageJ 1.x의 다운로드/소스 경로는 공식 페이지를 이용한다. NIH의 public-domain 설명과 제3자 코드 및 미국 외 권리 관련 주의사항을 함께 확인한다. 배포 용량·플러그인별 라이선스 not found. D03 연구가 실제 사용한 영상 입자 계측 도구다(https://doi.org/10.1080/02786826.2025.2449666).

검증: pixel scale·분할 기준·면적 bin·마스크의 재현성, 수동 라벨 대조. 불가: FE-SEM 원영상 없이 논문 Figure 이미지만으로 절대 수를 복원하거나 광산란 검출률을 검증하는 것. 결함: 중첩 입자, 배경, threshold 선택 및 ROI가 결과를 바꿀 수 있어 positive control과 수동 확인을 동결한 분석 계약에 포함한다. 아래 T04가 구체적 반례를 제공한다.

### T04. 실제 전후 이미지·코드·실행 결과의 재현 패키지(인접 분야)

Robin Lenz, Kristina Enders, Franziska Fischer, Josef Brandt, Dieter Fischer, Matthias Labrenz (2021), *Measuring impacts of microplastic treatments via image recognition on immobilised particles below 100 μm*, Microplastics and Nanoplastics 1, 12. https://doi.org/10.1186/s43591-021-00012-0 .

원 논문의 Availability of data and materials 및 원저자 코드:
- https://github.com/robna/ImmobileParticles_MatchAndAnalyse (GPL v3.0, 논문에 명시)
- 코드 고정 아카이브 https://doi.org/10.5281/zenodo.4592319
- DIC 이미지 https://doi.org/10.5281/zenodo.4568488 (논문이 제공한 DOI), 버전 링크 https://doi.org/10.5281/zenodo.4568489 (코드 README)
- 인터랙티브 결과 https://zenodo.org/records/4568525 (HTML 약 131.0 MB + 가이드 146.5 kB, 총 131.2 MB)
- 분광 자료 https://doi.org/10.5281/zenodo.4568683

입수 방법: README대로 이미지 자료와 wafer-polymer-keyfile.csv를 마련한 뒤 compareDigestImages.py로 매칭/측정 CSV를 만들고 data_analysis/analyse_data.py를 실행한다. 본문 라이선스 CC BY 4.0(예외 표기 자료 제외), 코드 GPL v3.0. Zenodo 이미지/분광 자료의 개별 라이선스와 내려받을 압축 파일 크기는 이번 DOI 접근 실패로 not found. 원논문은 원시 영상이 1 TB 초과라 공개 패키지에는 수동 처리 및 축소 영상만 포함한다고 명시하며 원본은 합리적 요청에 따라 제공된다고 설명한다. 파일을 실제 다운로드하거나 코드를 실행하지 않았다.

검증 가능: 동일 영역의 전후 정합·입자 매칭·크기 변화 검출·오검출 감사. 논문에서 다루는 입경은 약 10–70 µm, 에폭시로 고정된 입자를 화학 처리한 것으로, 광학 DIC 0.72 µm/pixel이다. 이는 실제 나노입자 DIW 리니스와 재질·길이척도·기구 모두 다르다. 나노입자 계수의 물리 정답으로 사용 금지. 논문 Fig.3 및 positive control 설명에 잔류 흔적과 광학 아티팩트의 오검출 문제가 명시되어 있다. 원시 영상이 아닌 처리된 영상의 벤치마크인 점, 제한적인 재료 대비 및 수동 전처리를 결함으로 기록한다. 순수 리니스에서 같은 수준의 자료 공개가 없으므로 계측 파이프라인 테스트에만 유용하다.

### T05. 데이터세트 및 대회에서 흔히 생기는 오인

WM-811K 계열의 wafer map 데이터는 제품 die의 fail/pass 공간 패턴 분류를 위한 자료이지 세정 입자 좌표가 아니다. 공개 커뮤니티 대회 사례 https://www.kaggle.com/competitions/wm811k-wafer-ok-ng-training-2026 는 WM-811K에서 파생된 OK/NG 예측 대회이며 라벨이 가려진 시험셋을 제공한다고 설명한다. 대회 자료의 크기 및 데이터 라이선스, 원본 데이터 권리는 이번 조사에서 not found. 검증 가능 범위: 분류 알고리즘/데이터 분할 방식 참고. 검증 불가: PRE, #/wafer, 물 사용량, k_det 및 k_dep, 같은 웨이퍼 전후 매칭. 대회 성적은 물리 검증으로 전환하지 않는다. 이 과제와 직접 일치하는 공개 리니스 경쟁 과제, 표준 입자 제거 리더보드 및 평가 스크립트: not found. 관련 검색에서 독립 원시 자료를 확인하지 못한 것이지 부재의 증명은 아니다.

## 5. 이산 시간 적분과 자체 제작할 기준 문제

다음은 구현 명세이며 공개 실험으로 검증됐다는 의미가 아니다. FiPy의 해석해 비교 관행을 참고하되 ODE의 기준해를 직접 만든다. https://pages.nist.gov/fipy/en/stable/generated/examples.convection.robin.html

$$x=[S_i,L_i]^T,\quad M=\begin{bmatrix}-k_{det}&k_{dep}\\k_{det}&-(k_{dep}+\lambda)\end{bmatrix},\quad b=[0,Q_{in}c_{in,i}+g_i]^T.$$

한 구간 내 입력·계수 고정 시

$$x_{n+1}=e^{M\Delta t}x_n+\int_0^{\Delta t}e^{M(\Delta t-s)}b\,ds.$$

M [s⁻¹], b [#/s]. 물리 틱과 시뮬레이션 이벤트 시간을 분리하며 레시피 변경에서 반드시 적분 구간을 나눈다. 행렬이 특이한 경우에도 블록 지수 또는 정확한 적분으로 계산하고 M 역행렬을 강제하지 않는다. E_i는 동시에 적분하거나 보존식으로 갱신한다. 단순 전진 Euler를 쓰려면 양의 계수 조건에서 Δt k_det≤1, Δt(k_dep+lambda)≤1이면 각 상태 업데이트가 음수가 되지 않는 충분 조건이다. 이것은 정확도 조건이 아니라 비음수 충분 조건이다. Δt/2 수렴도 시험한다. 정수 입자 수가 필요하면 상태 전이 확률과 난수 상태를 동결하고 기대값 경로와 관측 count 모델을 분리한다.

| 제안한 테스트 ID | 인공 입력 | 기준 출력 및 단위 | 무엇을 검증하는가 |
|---|---|---|---|
| V0 | S0=100, L0=0, 모든 계수·입력 0 | S=100, L=E=0 # | 무작동 및 상태 보존 |
| V1 | S0=100, L0=0, k_det=0.1 s⁻¹, k_dep=lambda=0, 10 s | S=100 exp(−1), L=100−S, E=0 # | 탈착은 배출과 다름 |
| V2 | L0=100, S0=0, k_det=k_dep=0, lambda=0.2 s⁻¹, 10 s | L=100 exp(−2), E=100−L # | 배출 |
| V3 | S0=0,L0=100, k_dep=0.1 s⁻¹, lambda=k_det=0, 10 s | S=100(1−exp(−1)), L=100 exp(−1) # | 재부착·비음수 |
| V4 | Q_in=0.01 L/s (10 s), 이어 0.02 L/s (20 s) | W=0.5 L/wafer | 가변 유량 적산, 구간 분할 |
| V5 | 모든 계수 양수, 중간에 유량 변경, 외부 유입 알려짐 | 매 시점 보존 오차 0(이론) #; 복원 전후 동일 이력 | 결합/저장·복원 |

모든 숫자는 본 보고서가 선택한 인공 입력이며 실험 조건·공인 허용오차가 아니다. V0–V5에 대한 허용치는 테스트 구현 언어 및 부동소수점 오차 예산에 따라 사전 고정한다(예: 64-bit 계산에서 절대 10⁻⁹ # 또는 10⁻¹⁰ × 규모 중 큰 값이라는 제안; 실제 수치 안정성을 이 값으로 확인하지는 않았다). 외부 실험 합격과 코드 검증 합격을 분리한다.

## 6. Held-out 검증 계약: 무엇을 동결하고 어떻게 판정할 것인가

### 6.1 공개 자료로 가능한 제한적 재현 시험 H-PUB

D01 Fig.2의 100 nm, 300 rpm, 10 s 조건을 withheld condition으로 지정한다(새 실험이 아닌 이미 공개된 자료에서의 재현 시험). 이 보고서 작성자가 그림 설명을 본 상태이므로 진정한 블라인드라고 부르지 않는다. 실제 검증자는 결과값에 접근하지 않은 별도 실행자/스크립트와 데이터를 분리한다.

| 계약 항목 | 사전 지정 |
|---|---|
| 재질·기하 | bare Si 300 mm, 구형 SiO2 100 nm, 중심 수직 3 mm 노즐 |
| 입력 이력 | t=0~10 s 순수 물 Q=1 L/min, omega=300 rpm; W=1/6 L/wafer(계산) |
| 초기 현탁액 농도, 정확한 부착량 및 건조 이력 | not found; 원 저자 자료로 확보 전 절대 입자수 예측 금지 |
| 학습 범위 | Fig.3의 100/500 rpm, 10/20/30 s를 후보로 하고 300 rpm 행은 학습·모델 선택·잔차 기반 허용치 결정에서 제외; Fig.2의 중복 조건은 중복 표본으로 계산하지 않음 |
| 출력 | 동일 논문 Particle Count [a.u.]; 절대 # 및 PRE는 아님 |
| 비교 | Fig.2의 300 rpm 실험 점들을 별도 보관; 점 수와 추출 오차, 원문 표시 분모를 기록 |
| 합격 기준 | 보정군 반복 변동 + 디지타이징 불확도와 사용 목적의 허용 오차를 근거로 사전 동결; 실제 수치 tolerance not found |
| 상태 | 후보 등록만 가능, 아직 판정 불가(정규화·원시 입력 불완전) |

근거: D01 pp.7–8, https://www.jstage.jst.go.jp/article/pscjspe/2017A/0/2017A_7/_pdf/-char/ja . 데이터가 충분하지 않다면 경향/순위 일치만 판정하고 물리 계수 검증 점수에는 넣지 않는다. 300 rpm의 공개 결과는 설계 확정 뒤 분석자에게 공개하는 방식으로 누수를 줄일 수 있지만 이미 공개된 논문을 쓴 이상 독립 재현 시험이다.

D03 Fig.9의 한 속도·시간 조합을 별도 분무 모델 holdout 후보로 쓸 수 있다. 동일 논문의 MC 결과가 포함되어 있으므로 실험 점과 모델선을 구분해 추출한다. 동일 논문이 제공한 모델 예측을 다시 맞춘 결과를 외부 실험 검증으로 세지 않는다. https://doi.org/10.1080/02786826.2025.2449666 .

### 6.2 진정한 독립 검증 H-NEW (본 보고서가 정한 제안 실험; 아직 실행되지 않음)

초기 wet state가 다른 두 팔을 운영한다. 보정용 팔 A는 표면 부착 챌린지와 깨끗한 표면/알려진 현탁액 주입을 분리하고, 표면과 배출 농도를 동시에 측정한다. 블라인드 팔 B는 레시피 전체를 holdout으로 한다. 동일 웨이퍼의 before/after가 한 쌍이며 독립 반복 단위는 웨이퍼(필요 시 lot)이다. D02의 공급·배출 분리와 D08의 위치별 표준 입자 개념이 설계 근거이다. https://doi.org/10.1149/2162-8777/ab9fe9 ; https://doi.org/10.1149/2.0081912jss .

| 항목 | 사전 지정한 예시 설계(측정 데이터 아님) |
|---|---|
| 재질·표면·입자 | 300 mm bare Si, SiO2 50 nm 및 100 nm(두 독립 오염군 또는 구분 가능한 bin) |
| 노즐 | 중심 수직 3 mm, 설치 높이 및 각도는 실측 고정 |
| 입력 이력 B | 0–10 s Q=0.5 L/min, 100 rpm; 10–30 s Q=1.0 L/min, 500 rpm; 이후 공급 중지 및 정해진 건조 시퀀스 |
| 물 사용 | 명목 W=0.5×10/60+1×20/60=5/12 L/wafer; 실제값은 교정 유량 적산 |
| 건조 예시 | 1000 rpm 30 s, 실제 ramp 및 온도 기록; B의 값은 본 보고서 제안이며 D02가 30 s 건조를 보고한 것이 아님 |
| 초기조건 | before 스캔으로 S0 추정, 초기 액막 V_f와 c_i 측정으로 L0=V_f c_i; 입자 재질/aging, blank, UPW, pH/제타전위/온도 기록 |
| 예측 관측량 | 최종 #/wafer(크기·반경별), PRE(pp), 누적 배출 #, 물 L/wafer; 가능하면 중간 배출 농도 #/L |
| 불확도 | 실제 scanner capture/FCR, 반복 스캔, size-bin migration, 유량계, blank, 반복 웨이퍼 표준편차 및 적합 계수 공분산 |
| 표본 수 | 파일럿 보정군의 분산과 요구 정밀도로 사전 산정, 임의 개수 강제하지 않음 |
| 판정 | 검증 담당자가 after 맵/카운트를 숨기고 모델 hash·파라미터·분모·오차·허용치 동결 후 한 번 공개; 수정하면 새 holdout 필요 |

0.5 L/min과 동적 유량/회전 전환은 D01의 고정유량 검증 영역 밖의 **검증 목적 시험 입력**이다. 논문이 그 구간에서 모델 정확도를 보증했다는 뜻이 아니며 실제 장비 안전/운전 범위는 별도 확인 필요. B를 수행하기 전에 보정군에서 해당 유량별 독립 계수를 얻고, 조합된 시간 이력 전체만 holdout한다. 실패해도 사후 계수 수정 결과를 동일 holdout의 독립 합격으로 바꾸지 않는다.

### 6.3 측정 오차와 합격 한계

일반 관측 모델(제안): Y_i는 검출 개수, N_i는 실제 개수, p_i는 검출확률, B_i는 false count. E[Y_i|N_i]=p_i N_i+b_i, b_i=E[B_i]. 독립 binomial 검출 및 Poisson false count라는 초기 가정이면 Var(Y_i|N_i)=N_i p_i(1−p_i)+b_i. 실제 스캐너에서 독립성, Poisson 및 bin migration은 별도 시험한다. SEMI M50과 D07이 교정 방법과 오류원에 대한 근거다. https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; https://doi.org/10.1080/02786826.2014.922162 .

전후 위치 정합의 제안 지표: 사전 지정된 허용거리 r_match [µm] 내의 일대일 매칭 M_i. apparent disappearance=(N_before,i−M_i)/N_before,i, apparent appearance=N_after,i−M_i [#]. 동일 입경 bin 내에서의 식이며 크기 이동은 별도 매칭 규칙으로 처리. 일치 좌표가 실제 같은 입자라는 보장은 없으므로 포획률/오검출을 함께 평가한다. T04의 실측 영상 매칭과 오류 사례 근거 https://doi.org/10.1186/s43591-021-00012-0 .

PRE 분율 f=1−A/B (A=after, B=before, B>0)에서 1차 불확도 전파:

$$u_f^2=\frac{u_A^2}{B^2}+\frac{A^2u_B^2}{B^4}-\frac{2A}{B^3}\mathrm{Cov}(A,B).$$

u_A,u_B [#], Cov [#²], u_f 무차원, 100u_f는 percentage point(pp). 공통 calibration 오차 때문에 공분산을 무조건 0으로 놓지 않는다. 작은 개수/0 분모/비선형성이 크면 확률 모델의 Monte Carlo 또는 적절한 구간법을 별도로 지정한다. 방법 참조: JCGM 100:2008 GUM https://doi.org/10.59161/JCGM100-2008E ; JCGM 101:2008 https://doi.org/10.59161/JCGM101-2008 ; BIPM 안내 https://www.bipm.org/en/committees/jc/jcgm/publications/ . D06의 nm 불확도와 D07의 개수 불확도를 그대로 합하거나 5% 일괄 적용하지 않는다.

$$e_{w,i}=\hat N_{after,w,i}-N_{after,w,i}^{obs},\qquad MAE_i=\frac1m\sum_{w=1}^m |e_{w,i}|,$$
$$RMSE_i=\sqrt{\frac1m\sum_{w=1}^m e_{w,i}^2},\qquad e^{PRE}_{w,i}=\widehat{PRE}_{w,i}-PRE_{w,i}^{obs}.$$

m은 독립 held-out 웨이퍼 수, w는 웨이퍼, i는 bin. MAE/RMSE의 단위는 #/wafer, PRE 오차는 pp, W 오차는 L/wafer, 반경 밀도 오차는 #/mm². 각 검증 지표의 표본 수 및 제외 이유를 공개한다. 오차 분모가 낮은 입경 bin에는 상대 오차 대신 절대 오차를 기본으로 한다.

**사전 허용치 결정 규칙(제안):**
1. 사용 목적에서 감내할 최대 입자수 오차 δ_use,i [#/wafer] 및 물량 오차 δ_W [L/wafer]를 실험 공개 전 설비/품질 담당자가 승인한다. 실제 사내 요구 한계는 not found.
2. 보정군에서 계측·입력·모델 예측 불확도와 공분산을 평가한다. 예를 들어 잔차의 표준 불확도 u_e를 적절히 합성하고 사전에 지정한 확장 계수 k로 U_e=k u_e를 정한다. 이는 검증 데이터에 맞추는 모델 튜닝이 아니다.
3. 보수적인 개별 오차 합격 조건을 |e|+U_e≤δ_use로 설정하는 선택지가 있다. |e|−U_e>δ_use이면 불합격, 그 사이면 판정 보류. 불확도가 지나치게 크면 무조건 합격시키지 않는다. 여러 bin/wafer를 평가하는 경우 주 지표 및 다중 판정 규칙도 사전 동결한다.
4. 예시 δ_use=20 #, U_e=5 #라면 관측 절대오차 15 # 이내일 때만 이 규칙으로 합격한다. 예시 숫자일 뿐 공인/실측 공정 허용치가 아니다.
5. 보존 및 코드 검증, 독립 실험 오차, 계측 불확도를 각각 판정한다. 실제 허용치를 확정할 독립 반복 데이터 확보 전 H-NEW는 설계 단계이며 합격 결과는 not found.

## 7. 연구 라이브러리에서 바로 쓸 재현성 관리 명세

이하 스키마와 절차는 본 프로젝트에 대한 제안으로, 외부 자료의 고유 스키마가 아니다. 파일별 출처 및 라이선스는 본 보고서 각 항목의 URL을 참조한다. 각 증거 엔트리는 evidence_id, process_profile, source_url, bibliographic_ref, original_locator, acquisition_date, license_status, size, instrument, measurement_unit, denominator, uncertainty, raw_or_digitized, provenance_hash, known_defect, allowed_validation, forbidden_validation, split_id, model_hash를 가진다.

| 산출물(제안) | 최소 내용 |
|---|---|
| evidence_manifest | 원문 URL, DOI, 날짜, 자료 유형, 권리, 실제 확보된 파일의 SHA256(미확보는 not found) |
| inputs | wafer/recipe/시각별 Q, rpm, T, chemistry, film, C_in, 입경과 단위 |
| observations | before/after raw export, 액중 농도, mask 및 장비 메타데이터, 반복 스캔 ID |
| calibration | D, k_det, k_dep, lambda와 값의 독립성·조건·단위·공분산·실패 영역 |
| split_manifest | wafer/lot/recipe별 학습/검증 분리; 같은 표본의 여러 그림 또는 반복 스캔 누수 방지 |
| prediction | 동결 코드 버전·설정·예측 파일 hash, 계수 사전 동결 |
| judging_contract | 출력별 허용치 및 불확도, 실패/보류 규칙, 적용영역 벗어남 표기 |
| report | 관측과 예측 원 단위, n, 오차, 모형 실패, 외삽 경고, 수치 수렴 |

공개 그림을 쓰는 경우: 원문 내 그림·패널·페이지·축 단위·눈금·마커를 지정하고 권리를 확인한다. 2인이 독립적으로 점을 추출하고 픽셀 판독 불확도를 기록한다. 출판된 적합 곡선과 실험점을 분리하고 원시 데이터로 표시하지 않는다. 재현 파일은 허가받은 숫자/독자적 계산만 배포한다. 본 보고서에서는 원본 파일 다운로드 및 프로그램 실행, CSV 생성, 데이터 hash 계산, 실제 검증을 수행하지 않았다.

증거 승격: D01/D02의 원시 계측표와 레시피 확보, D05/M50에 기반한 실제 스캐너 시험, 물 수지/배출 시계열 계측, 모델 동결, H-NEW 결과 공개가 모두 충족되면 비로소 물리 검증 상태를 재판정한다. 현재는 구조 타당성 및 공개 그림 수준의 근거와 수치 검증 계획이며 독립 정확도 합격은 미판정이다.

## 8. not found 감사 및 출처 편향

검색 경로: J-STAGE, ECS/IOP DOI 및 출판사 미리보기, Ebara/JAXA/JST, 부산대 논문 PDF·Koreascience, ACM Research 공개 PDF, NIST/SEMI/BIPM/IUPAC, GitHub, Zenodo 및 Kaggle. 주요 질의: spin rinse particle removal / readhesion / wafer rotation silica / before after wafer map / particle number calibration / wafer rinse open data benchmark / OpenFOAM spin rinsing / supplementary data / image pair particle matching. 영어·일본어 및 한국어 논문을 포함했다. 기존 S101에 사용된 주요 레퍼런스는 새 데이터 목록에서 반복하지 않았다.

| 요청한 핵심 증거 | 이번 조사 판정 |
|---|---|
| 순수 DIW 리니스에서 동일 wafer의 전후 개별 나노입자 좌표·size bin 원시 파일 | not found |
| 완전한 유량·회전수·온도·화학·배출 농도 이력을 가진 공개 실험 | not found |
| 독립 측정한 k_det 및 k_dep의 일반화 가능한 수치 범위 | not found |
| D01/D02의 scanner별 size-resolved uncertainty | not found |
| D01/D02/D03의 전체 재현 원시 코드 및 데이터의 명시적 자유 라이선스 | not found |
| 독립 실험 결과 공개 전 고정한 공정 합격 허용치 | not found |
| 리니스 입자 제거 물리 모델 전용 공개 대회·리더보드 | not found |

제한 사항: 출판사 본문/보충자료의 접근 제약, 오래된 발행처 링크 오류, 일부 PDF 스크린샷 실패, Zenodo 이미지 아카이브 직접 접근 실패가 있었다. 조회된 논문 초록/본문 발췌와 직접 읽은 공개 PDF 텍스트를 구분했다. 원문 그림에 있는 점을 실제 디지타이징하거나 저장소 코드를 실행해 재현하지 않았다. 따라서 원시 데이터가 존재하지 않는다고 단정하지 않는다. 자료의 규모는 확인된 페이지 수·실험 조건·그림 쌍 또는 공개 파일 크기로 표시했고 미확인 파일 크기/라이선스는 not found로 남겼다. 설계의 계수, 분할, 인공 테스트 숫자, 동적 레시피 및 판정 규칙은 내가 제안한 선택이며 프로젝트 확정값이 아니다.

## 9. 이 시각이 우리 프로젝트에 바꾸는 것 → 출처

| 프로젝트에 반영할 변화 | 근거 URL |
|---|---|
| 단일 PRE 대신 크기별 표면/액막/배출 상태; 공급·리니스·건조 분리 | https://doi.org/10.1149/2162-8777/ab9fe9 ; https://doi.org/10.1149/2162-8777/abf16a |
| 첫 공정 검증 후보를 300 mm bare Si·50/100 nm 실리카로 제한; D01의 a.u.는 별도 결과형 | https://www.jstage.jst.go.jp/article/pscjspe/2017A/0/2017A_7/_pdf/-char/ja |
| 전후 입자맵·카운트 API는 D04의 3쌍으로 계약 시험; 분무/기능수 물리 계수 전용 금지 | https://www.acmr.com/wp-content/uploads/Remove-fine-particles.pdf ; https://doi.org/10.1080/02786826.2025.2449666 |
| 웨이퍼 LSE 크기·포획률·false count·반복 불확도 및 추적성 등록 | https://store-us.semi.org/products/m05300-semi-m53-practice-for-calibrating-scanning-surface-inspection-systems-using-certified-depositions-of-monodispere-reference-spheres-on-unpatterned-semiconductor-wafer-surfaces ; https://store-us.semi.org/products/m05000-semi-m50-test-method-for-determining-capture-rate-and-false-count-rate-for-surface-scanning-inspection-systems-by-the-overlay-method ; https://doi.org/10.11203/jar.31.266 ; https://doi.org/10.1080/02786826.2014.922162 |
| 독립 계수 확보 전 미판정 상태 유지; bulk D와 k_det/k_dep 분리 | https://doi.org/10.1351/goldbook.12260 ; https://doi.org/10.1149/2162-8777/ab9fe9 |
| FiPy 기준해 회귀시험 및 OpenFOAM 별도 유동장 참고(논문 case 미확보) | https://pages.nist.gov/fipy/en/stable/generated/examples.convection.robin.html ; https://github.com/usnistgov/fipy/blob/master/LICENSE.rst ; https://doi.org/10.35848/1347-4065/ada780 ; https://openfoam.org/licence/ |
| 실제 전후 영상 정합/매칭 테스트를 독립 계측 패키지로 분리 | https://github.com/robna/ImmobileParticles_MatchAndAnalyse ; https://doi.org/10.1186/s43591-021-00012-0 ; https://zenodo.org/records/4568525 |
| 유사 wafer map 분류 대회를 물리 모델 합격 근거에서 제외 | https://www.kaggle.com/competitions/wm811k-wafer-ok-ng-training-2026 |
| held-out 레시피, 물리 관측·계측 불확도, 합격 한계를 공개 전 동결 | https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM101-2008 ; https://www.jstage.jst.go.jp/article/pscjspe/2017A/0/2017A_7/_pdf/-char/ja |
