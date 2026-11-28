---
id: S121-webgpt-critic
question_id: S121
domain: semiconductor-processes
source: webgpt-critic
title: 패키지 마킹 가독률과 트레이 추적 누락
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_MARK_PACK 행의 공정 모델·실측 연결 한계
---
# S121 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S121 비판적 연구 보고서 — 판독이 잘되는 마크가 잘못된 품목을 보증할 때: Mark & Pack 축약 모델의 실패 조건

- 조사 기준일: 2026-11-29 (KST).
- 조사 방법: 일반 채팅, 웹 검색, 공개 논문 본문/표·초록, 정부 조사 보고서, 표준 발행기관 문서 확인. Deep Research 미사용.
- 선행 보고서: GitHub master의 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S121/webgpt.md 를 GitHub 플러그인으로 읽었다(읽을 당시 blob SHA 33e4bd54e870674c61952de62c869c880c495347). 이미 제시된 ISO 등급 정의, 광학 조건별 로짓, 물리/장부 맵의 분리, Axicon 예시 성적서, Karrach·Pivarčiová, Sales-Contini 등의 사례를 재조사 목록의 중심으로 삼지 않았다. 이번에는 반증·음성 결과·재현성·오류 은폐·실제 검증 경계에 집중한다.
- 가정: TAKT의 마지막 공정 Mark & Pack을 대상으로 최종 검사에서 확정된 개별 package identity가 직접 마킹(Data Matrix ECC 200), 판독, 트레이 적재, 재작업, 대조, 출하 판단을 거친다고 가정한다. 실제 공정의 순서는 다를 수 있다. OCR이나 lot 공통 마크만 있는 제품, 멀티다이 genealogy는 별도 모드가 필요하다. 적재 후에도 실제 품목을 독립적으로 식별할 수 있는 실험 장치 또는 참조 표식이 존재해야 한다(제안, 실제 사내 가용 여부 not found).
- 증거 분류: **확립(규격/수학)**, **관측(특정 시험/사건)**, **실무(기관·공급자 운영 설명)**, **제안(이 연구의 반증용 설계)**, **미확립/논쟁(일반화 또는 인과 증거 부족)**을 구별한다. 인접 산업은 실패 경로의 존재 가능성을 보여주는 자료이며 반도체 계수의 근거가 아니다. **not found**는 이번 공개 조사에서 찾지 못했다는 뜻이다.
- 핵심 표준의 역할만 유지한다: ISO/IEC 16022:2024(심벌과 복호화), ISO/IEC 15415:2024(2D 품질 측정), ISO/IEC 29158:2025(DPM 품질), ISO/IEC 15426-2:2023(검증기 적합성), SEMI T19/T23/E142(마킹·개별 추적성·맵). https://www.iso.org/standard/80926.html ; https://www.iso.org/standard/76876.html ; https://www.iso.org/standard/87123.html ; https://www.iso.org/standard/82440.html ; https://store-us.semi.org/products/t01900-semi-t19-specification-for-device-marking ; https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping . 이들 규격의 준수와 실제 품목-슬롯 연속성의 확률적 보증은 다른 명제다.

## 0. 결론: 기존 모델을 버리지 말고 관측·동일성·시간에 대한 가정을 깨뜨려라

**채택 판정(제안): 기존 광학 관측 + 물리/기록 맵 구조는 유지하되, 검증기 측정 오류, detector/decoder/전송/대상 결합의 실패 분리, 시간 초과와 우회, 트레이 공통원인, 장부 갱신의 시간적 불일치, 독립 감사의 미검출을 추가한다. 독립 실측계수 없이 실제 수율·출하 오류율을 검증 완료로 표시하지 않는다.**

| 기각할 명제 | 반대 증거 또는 논리적 반례 | 판정 |
|---|---|---|
| 검증기 등급은 변하지 않는 물리 상수다 | 동일 표식·동일 모델의 두 검증기에서 A 등급 조명 수의 분포가 달랐다. NSWC Corona, 2011, Appendix 5 Fig. 2. https://camcode.com/wp-content/uploads/2018/09/iuid_environmental_survivability_testing_report_camcode.pdf | 측정 계층 추가 |
| 오류정정이 있으니 잘못된 데이터는 나오지 않는다 | 통제 시험에서 오류정정 자체에 귀속된 치환은 0건이었지만 전송 및 펌웨어 오류가 있었다. Berisso, 2018, §4. https://doi.org/10.12691/jbms-6-3-1 | 코드 자체와 시스템 출력 분리 |
| 읽기 알고리즘을 강하게 만들면 항상 더 좋다 | 손상 코드에 강한 방법이 비교 라이브러리보다 훨씬 느린 실험. Hu et al., 2025, §5 Table 3. https://doi.org/10.3390/electronics14122395 | 시간 초과·재시도·처리량 동시 평가 |
| 공개 데이터의 정답은 독립된 실물 truth다 | BarBeR 데이터의 상당수 정답 속성은 특정 판독 소프트웨어가 생성했고, 복호화하지 못한 코드는 수동 주석으로 보완되었다. Vezzali et al., ICPR 2024, §3. https://iris.unimore.it/retrieve/handle/11380/1350766/889841/2024icpr_barber.pdf | 검출 정답과 내용 정답 분리 |
| 올바른 내용의 마크가 있으면 실제 품목의 출처도 맞다 | 전자부품에 실제와 불일치하는 날짜·제조사 표식이 사용된 정부 조사. GAO, 2012, GAO-12-375. https://www.gao.gov/products/gao-12-375 | 독립 실물 identity 필수 |
| 스캔 기록이 남으면 실제 대상과 결합했다 | 인접 분야의 사전 스캔, 복제 바코드, 경고 무시 등이 실측 관찰되었다. Koppel et al., 2008. https://pmc.ncbi.nlm.nih.gov/articles/PMC2442264/ | 대상 결합 및 우회 로그 |
| 맵을 고치면 과거의 식별 실패도 없어졌다 | 일반 추적 이벤트 규격이 잘못된 사건의 정정 이력을 별도로 둔다. GS1 EPCIS/CBV 2.0. https://epcisworkbench.gs1.org/ui/faq | 실제 사건 시각·기록 시각·정정 시각 분리 |

반대로, 조명·모듈 크기·검사 시간을 고정하고 대상이 한 개로 격리되어 있으며, 마크와 품목의 관계를 독립 확인하고, 단일 직렬 이동이 완전히 감사되는 좁은 운전영역에서는 단순한 빈도표 + 결정론적 맵이 오히려 적절할 수 있다(제안). 아래 연구들은 복잡한 모델이 언제나 더 우수함을 입증하지 않는다.

---

## 1. (a) 경계 및 계측: 실제 물리 상태와 관측 상태를 혼동하는 실패

### 1.1 광학 측정 자체가 바뀌는 반례

Naval Surface Warfare Center, Corona Division, IUID Center, 2011년 8월, 정부 기술보고서 *Item Unique Identification (IUID) Environmental Survivability Testing Report: Independent Assessment of Vendor-Supplied Materials*, v1.0. Appendix 5, 인쇄 p.24–25, Figure 2 및 Appendix 6, p.26. https://camcode.com/wp-content/uploads/2018/09/iuid_environmental_survivability_testing_report_camcode.pdf

**관측:** 동일한 A/B 수준의 라벨을 움직이지 않고 65회, 꺼냈다가 다시 넣는 조건에서 55회 측정하고 다른 동일 모델 검증기에서도 반복했다. Fig. 2에서 열 가지 조명 각각 모두 A가 나온 경우는 고정 시편에서 검증기 1은 0/65, 검증기 2는 14/65였다(후자는 보고서 본문 명시, 전자는 그래프 읽기). 이 연구는 직접 마킹 시편을 포함하지 않았다(인쇄 p.3). 따라서 현대 반도체 DPM 계수를 의미하지 않지만, 같은 시편에 대해 계측 조건과 장비가 등급 분포에 영향을 준다는 반증이다. 보고서는 장비 변동을 독립 분리해 정량화할 방법을 확보하지 못했음을 명시한다.

| 조건 | 시도 수 | 10개 조명 모두 A인 횟수 | 관측 비율(계산) |
|---|---:|---:|---:|
| Verifier 1, 시편 고정 | 65 | 0 | 0% |
| Verifier 2, 시편 고정 | 65 | 14 | 21.54% |

분모는 조명의 수가 아니라 반복 verification session 수다. 이 차이를 현대 검증기의 교정 불확도 또는 일반적인 A 합격률로 전용하지 않는다. 원시 위치: Fig. 2와 Appendix 5 설명; 개별 650개 조명별 원 측정값, 반사율 교정 불확도, 시편별 기록 CSV: not found. PDF 스크린샷 요청은 캐시 오류로 실패하여 공개 추출 본문과 그래프 설명을 사용했다. 이 보고서에는 표준 시험을 통과한 라벨이 실제 환경에서 실패했다는 사례도 기술된다(p.3). 시험 자극이 실제 환경과 같지 않으면 합격이라는 결론의 범위가 좁아진다.

**제안: 측정 모형을 공정 변화와 별개로 보정.**

$$
z_{ivor}=\mu_i+b_v+c_o+d_{iv}+\epsilon_{ivor}.
$$

- $z$는 연속 계측량(예: CC percentage point, 또는 X µm/module), $\mu_i$는 시편 i의 지정된 측정 설정에서의 참조값(같은 단위), $b_v$는 verifier v 효과, $c_o$는 operator/fixture o 효과, $d_{iv}$는 시편×장비 효과, $\epsilon$은 반복 오차. 첨자 r은 반복 session. 모든 가산항은 해당 계측량과 같은 단위다.
- 교차 설계(시편×검증기×operator×재장착 반복)를 수행하여 bias와 분산성분을 추정하되, 독립 교정 기준이 없으면 $\mu$와 장비의 절대 bias는 분리할 수 없다. 고정된 시편을 같은 장비에서 반복하는 것만으로는 재현성 전체를 평가할 수 없다.
- grade는 적용 판본의 함수 $G=g_{\mathrm{edition}}(z_1,\ldots,z_m)$로 계산한다. 등급 경계 부근에서 서로 다른 장비의 합격/불합격 불일치를 별도 보고한다. 평균 grade만 보지 않는다.
- 물리 상태가 변하지 않는 대조 시편에서 grade가 변할 수 있다. 따라서 마크 열화율을 연속 grade의 감소량에 직접 회귀하는 것은 측정오차를 물리 손상으로 오인할 위험이 있다(위 반례에 기반한 제안).
- 대상 반도체 패키지의 분산성분·독립 교정 bias·열화계수: not found.

불확도의 계측 일반 원리: JCGM 100:2008, https://doi.org/10.59161/JCGM100-2008E ; 적합성 판정: JCGM 106:2012, https://doi.org/10.59161/JCGM106-2012 . 측정 재현성 반례: 위 NSWC 보고서.

### 1.2 관측량별 숨은 변수와 독립 참조

아래는 제안하는 추가 계측 계약이다. 기본 CC·모듈·각도·맵 정의는 선행 보고서에서 가져오되 실패를 식별하기 위한 관측 필드만 추가한다.

| 입력·출력 | 단위 및 독립 측정법(제안) | 실패 조건 / 왜 필요한가 | 근거 |
|---|---|---|---|
| 마크 대비 | $SC=R_H-R_L$, $CC=(\bar R_L^{bright}-\bar R_D^{dark})/\bar R_L^{bright}$, 반사율 분율; 결과 100배는 % | raw 영상 grayscale의 대비를 보정 반사율로 오인하면 안 됨. aperture/조명/판본/포화/교정 기준 기록. 밝은 평균 0이면 invalid | ISO/IEC 29158:2025 https://www.iso.org/standard/87123.html ; NSWC p.24–26 https://camcode.com/wp-content/uploads/2018/09/iuid_environmental_survivability_testing_report_camcode.pdf |
| 물리 모듈 및 영상 모듈 | $X=a\,d$, $a$=교정된 물체면 µm/px, $d$=grid pitch px/module, $X$=µm/module; 생산 영상에서는 실제 투영된 최소 pitch $r_{\min}$ px/module | 평균 pitch 하나로 최악 구역의 흐림/원근/샘플링 손실을 설명 못함. 검출된 코드에만 pitch 측정값이 생기는 선택편향 방지: 독립 길이계와 원영상 보존 | Hu et al., 2025, Fig.14–19 https://doi.org/10.3390/electronics14122395 ; BarBeR §3 https://iris.unimore.it/retrieve/handle/11380/1350766/889841/2024icpr_barber.pdf |
| 판독 자세 | 표면 법선-광축 $\theta$=deg(정면 0°), 방위각 $\phi$=deg, 면내 회전 $\psi$=deg, 조명 방향 별도; fixture 자세 및 camera calibration으로 측정 | 조명 입사 방향과 카메라 관측 방향은 별개; 평면 투영만으로 specular reflection과 손실을 예측 불가 | ISO/IEC 29158:2025 https://www.iso.org/standard/87123.html ; BarBeR Fig.1 및 §3 https://iris.unimore.it/retrieve/handle/11380/1350766/889841/2024icpr_barber.pdf |
| 트레이 위치 | $(T,L,c,r)$ = tray ID, layout revision, 열/행 index(무차원); $(x,y)$ mm; corner/fiducial·실물 슬롯과 가이드 도면을 독립 측정 | 전체 슬롯 원점/축 오류는 위치 반복 정밀도가 좋아도 발생 가능. 적재 명령을 실제 위치의 정답으로 복사하면 검증 불가 | SEMI E142 https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; SEMI 좌표 정렬 개정 기사 https://www.semi.org/en/standards-watch-2026-apr/major-revision-underway-for-semi-e142 |
| 실제 문자열과 신원 | $I_i$ immutable truth, $M_i$ 실제 마크 payload, $Y_e$ decoder 출력, $Z_e$ MES 수신, $J_e$ 실제 읽은 대상의 truth ID | 같은 코드가 잘 읽혀도 품목 자체/판독 대상/전송에서 오류 발생. 참조 ID는 생산 마크에 독립적인 ECID 또는 검증된 custody chain | GAO-12-375 https://www.gao.gov/products/gao-12-375 ; Berisso §4 https://doi.org/10.12691/jbms-6-3-1 |
| 시간/관측 누락 | $t_p,t_e,t_r,t_c$ 각각 계획·발생·수신·정정 시각(s, 단조 시계/UTC), retry·timeout·미시도 이유 | 장부에서 성공으로 끝난 작업만 집계하면 느린 방법의 실패와 우회를 누락. 현재 맵으로 과거를 재구성하면 당시 잘못된 판단을 삭제 | GS1 EPCIS eventTime/recordTime https://ref.gs1.org/epcis/ObjectEvent ; Hu et al. Table 3 https://doi.org/10.3390/electronics14122395 |

SC의 $R_H,R_L$은 지정 측정법의 밝고 어두운 극값을 뜻한다. CC의 두 평균은 해당 판본에서 지정한 밝은/어두운 셀 집단의 반사 신호이며, 위 표는 선행 보고서의 기호를 간략화한 것이다. 최신 표준 전문의 조항별 적합성 검증은 이번 연구 대상이 아니며 공개 설명만으로 인증하지 않는다.

---

## 2. (b) 지배식: 오류정정이 성공해도 시스템이 실패하는 이유

### 2.1 통제된 대규모 음성 결과와 그 이면

Kevin Berisso, 2018, *Reed-Solomon Based Bar Code Character Substitution Rates*, Journal of Business and Management Sciences 6(3), 70–75. DOI https://doi.org/10.12691/jbms-6-3-1 ; 공개 본문 https://pubs.sciepub.com/jbms/6/3/1/index.html (연구 목표 §1, Table 2 및 §4.1–4.4).

**관측:** 손상되지 않고 올바르게 인쇄된 네 종류의 Reed–Solomon 심벌을 다섯 판독기로 시험했다. 55개 심벌에 대해 약 2,386만 scans와 23.9억 characters를 수집했다. 심벌 오류정정에 귀속된 문자 치환은 0건으로 분류했다. 그러나 §4에서는 전송 오류 약 0.0033%, 특정 펌웨어의 삽입 오류, 다른 판독기의 QR Code 특정 조건에서 발생한 83건의 문자열 오염을 보고했다. 삽입 문제는 펌웨어 교체 후 사라졌다고 보고된다. 이 연구는 손상된 반도체 직접 마킹이나 Data Matrix만의 결과가 아니며, 83건 역시 Data Matrix 자체의 오복호화가 아니다. 문자 단위 오류정정 성능의 음성 결과를 시스템 전체의 무오류 보장으로 해석하는 것이 오용이다.

| 관측/분모 | 해당 실험 결과 |
|---|---|
| 심벌 종류 | Data Matrix, QR, PDF417, Aztec (4종) |
| 수집 scans | 23,869,258 |
| 수집 characters | 2,391,925,961 |
| 심벌에 귀속한 치환 | 0건 |
| 전송 오류 분율(논문 집계) | 0.0033% |
| QR 특정 펌웨어 출력 이상 | 83건 |

출처: 위 논문 §4 및 Table 2. Table 2는 전송 오류로 분류된 스캔을 제외한 good scans의 breakdown임을 명시한다. 총수와 good-scan 분모를 임의로 혼합해 정확한 Data Matrix 단독 오류율을 산출하지 않는다. 저자의 character 기준 95% 상한(약 1/797 million)은 분류 및 표본 가정에 제한된다. 손상 DPM의 scan/품목/slot 수준 상한, 실험별 raw stream 공개 파일, 펌웨어별 정확한 독립 시행 분모와 물리 검증기 불확도: not found.

**반대 방향의 관측:** Marion L. Snyder, Alexis Carter, Karen Jenkins, Corinne R. Fantz, 2010, *Clinical Chemistry* 56(10), 1554–1560. https://doi.org/10.1373/clinchem.2010.150094 ; https://pubmed.ncbi.nlm.nih.gov/20702784/ . 선형 환자 바코드의 오류 사례를 서로 다른 다섯 판독기로 시험했고 단일 바코드에서 최대 세 종류의 잘못된 식별번호가 생성되었으며 내부 데이터 점검이 이를 잡지 못했다. 이는 ECC200을 반증하는 실험이 아니다. 심벌·해상도·방향·판독기 조합이 다른 경우 신원 오류의 가능성을 단순 check 통과로 배제할 수 없다는 인접 사례다. 공개 초록에 한정; 개별 원시 표 및 세부 불확도 not found.

### 2.2 코드 단위 오류정정 한계와 조건부 확률

**수학적 설명(확립, 적용은 제안):** Reed–Solomon 부호의 한 블록에 대해 오류정정 codeword가 $h=n-k$개라면 일반적인 bounded-distance errors-and-erasures 정정의 충분 조건은

$$
2e+s\le h.
$$

$n,k$는 전체와 정보 codeword 수, $e$는 오류 위치를 모르는 잘못된 codeword 개수, $s$는 위치가 알려진 erasure 개수, 모두 무차원 개수다. 이 식은 올바른 grid 및 codeword 형성, 해당 정정 모델을 전제로 한 부호 이론 관계다. 경계를 넘으면 반드시 오판독된다는 의미가 아니라 정정 보장이 사라진다는 의미이다. Finder·quiet zone의 훼손, 로컬라이저 실패, 촬영 대상 오류, 펌웨어·전송 오류는 이 경계의 보호 대상이 아니다. Data Matrix의 실제 block 배치와 codeword 수는 규격에 의존한다. 출처: ISO/IEC 16022:2024 https://www.iso.org/standard/80926.html ; Berisso 2018 §2, https://pubs.sciepub.com/jbms/6/3/1/index.html ; Hu et al. 2025의 단계 분리와 finder 손상 사례 https://doi.org/10.3390/electronics14122395 . 해당 심벌별 손상 위치와 $e,s$를 연결하는 반도체 독립 실측 분포: not found.

**제안:** 선행 보고서의 판독 확률 $q_U$ 하나를 최소한 네 관측 단계로 분리한다. 기하학적으로 올바른 대상을 잡는 사건 $L$, 해당 실제 마크를 복호화하는 사건 $D$, 무결하게 수신하는 사건 $T$, 제한 시간 내 올바른 대상/슬롯과 결합하는 사건 $B$.

$$
P(L\cap D\cap T\cap B\mid x)
=P(L\mid x)P(D\mid L,x)P(T\mid L,D,x)P(B\mid L,D,T,x).
$$

$x$는 장비·광학·작업·이력 조건, 각 확률의 분모는 해당 선행 조건의 판독/작업 기회이며 무차원이다. 첫 번째 실패로 분류할 때만 위 단계의 여집합을 합산한다. 복호화 여부와 정답 여부를 더 세분화하여 no-read, wrong-read, late-read, wrong-target, transport corruption, wrong-commit을 각각 별도 집계한다. 실제 ID와 다른 내용이 새겨졌으면 네 단계가 모두 성공해도 신원은 잘못될 수 있다.

$$
U=1\{Y_e=\bot\},\quad W=1\{Y_e\ne\bot,Y_e\ne M_{J_e}\},
\quad V=1\{Z_e\ne Y_e,\ Y_e\ne\bot\},
$$

$$
C_{\rm identity}=1\{J_e=i,\ Z_e=I_i,\ Z_e\ne\bot\}.
$$

여기서 $i$는 의도한 개별 품목, $J_e$는 실제 관측 대상, $I_i$는 참조 ID, $M_{J_e}$는 그 실제 마크 문자열, $Y_e$는 decoder 원출력, $Z_e$는 수신 문자열, $\bot$은 무응답. 위 indicator는 0/1이고 $C_{\rm identity}$는 올바른 대상과 수신 ID가 모두 맞는지의 판정이다. 정답 입력은 독립 참조로 확인한다. 유효성 검사는 길이·형식 일치와 실제 신원 일치를 구분한다. $M_{J_e}\ne I_{J_e}$인 mis-mark 및 $J_e\ne i$인 mis-target을 decoder 오류에 귀속하지 않는다.

**식별 불능의 반례(수학적 구성):** 품목 두 개 A, B의 실제 마크가 서로 바뀌었다고 가정한다. 모든 코드가 정확히 읽히고 모든 ID가 한 번씩만 등장하며 전체 수량도 보존된다. 생산 스캐너의 문자열과 그 문자열로 만든 MES 맵을 비교하면 mismatch 0일 수 있다. 독립 실물 truth와 비교하면 identity mismatch 2/2=100%다. 출하 신원 오류는 $M$과 $I$의 독립 관계 없이는 식별할 수 없다. 이 구성은 실제 사고율이 아니다. 전자부품에 잘못된 출처 마킹이 붙을 수 있다는 근거는 GAO-12-375 https://www.gao.gov/products/gao-12-375 이다.

### 2.3 개선된 알고리즘의 역설: 판독 정확도가 올라가도 유효 판독률은 내려갈 수 있다

Lingyue Hu, Guanbin Zhong, Zhiwei Chen, Zhong Chen, 2025, *DataMatrix Code Recognition Method Based on Coarse Positioning of Images*, Electronics 14(12), 2395. https://doi.org/10.3390/electronics14122395 ; https://www.mdpi.com/2079-9292/14/12/2395 (Fig.14, Fig.17–19, Table 3, Data Availability).

**관측 및 한계:** finder 손상과 흐린 이미지 등을 처리하는 적응 grid 방식의 제안 연구다. Fig.14g는 작은 chip의 식각 코드 이미지다. 정량 비교에는 12×12 DM 20개와 나비 표본 라벨 10개를 사용하며 일부는 crop했다. 해상도/노이즈 시험에는 다시 구성한 이미지도 사용한다. Table 3의 평균 실행시간은 제안 방식 14.971 s, libdmtx 0.004 s, zxing 0.356 s로 보고되었다. 이 값은 해당 연구 조건이지 생산 line의 실제 latency가 아니다. 미리 위치를 알고 crop한 recognition은 전체 트레이의 탐색·잘못된 대상 결합을 포함하지 않는다. 표준 검증 등급 및 각도·조명별 독립 실측: not found. 본문 공개 인덱스를 확인했으며 직접 재열람은 429로 제한되었다. 저자가 공개한 코드/데이터 위치는 https://github.com/LingyHu/DataMatrix 이며 본 조사에서 재실행하지 않았다.

$$
p_{\rm usable}(x,\tau)=P(Y_e=M_i,\ L,\ T_{\rm elapsed}\le\tau\mid x)
$$

$T_{\rm elapsed}$는 trigger부터 필요한 결과가 도착하기까지의 시간(s), $\tau$는 사전에 고정한 cycle deadline(s)이다. 확률은 시도당 무차원. $\tau$를 넘기면 late 또는 timeout이며, offline에서 결국 읽혔다고 production pass로 집계하지 않는다. 강한 알고리즘 B가 A보다 무제한 시간에서 판독성이 높더라도 $p_{\rm usable,B}<p_{\rm usable,A}$이면 실제 정책의 순위가 역전된다. 예시: 모든 코드가 2초 내 도착해야 한다는 가상의 조건에서 15초 후 정확한 결과는 실패다. 평균값만으로 기한 초과 분포를 산출하지 않으며, 해당 장비의 $P(T_{\rm elapsed}\le \tau)$ 실측: not found.

---

## 3. 트레이 식별 연속성: 개별 슬롯의 독립 오류 모델이 놓치는 실패

### 3.1 실제 전자부품의 표면 표식과 identity가 다른 관측

U.S. Government Accountability Office, 2012-02-21 발행/2012-03-26 공개, GAO-12-375, *DOD Supply Chain: Suspect Counterfeit Electronic Parts Can Be Found on Internet Purchasing Platforms*. https://www.gao.gov/products/gao-12-375 (Highlights, What GAO Found 및 연구 범위).

**관측:** 의도적으로 선택한 희귀 또는 생산 종료 이후 날짜 부품 12건은 독립 인증시험에서 위조 의심으로 판단되었고, 허구의 부품번호로 추가 주문한 4건도 구매되었다. 실제와 맞지 않는 로고·부품번호·날짜 표식은 현미경·X선 및 제조사 확인 등 별도 방법으로 조사했다. 이는 특수 조달 경로의 비대표 표본으로, GAO 역시 일반 위조율 추정을 금지한다. 12/12를 반도체 양산 오마킹률로 쓰면 명백한 분모 오용이다. Data Matrix grade, 트레이 슬롯별 reconciliation, 생산 오류의 원인별 비율: not found.

**미해결 실제 보고:** Infineon 공식 커뮤니티, 2021-11-21~26, FM24CL64B-G의 top-mark와 데이터시트/포장 표기 불일치 문의. 담당 답변은 불일치로 판단해 FA를 요청했으나 사용자는 당시 후속 FA가 필요 없다고 했다. https://community.infineon.com/t5/Non-Volatile-RAM-F-RAM-NVSRAM/Wrong-marking/td-p/325137 . 또한 ST 커뮤니티, 2025년 11~12월, STM32WB55VGY6TR 관련 reel 표기와 package marking, flash 용량의 불일치 제보. 담당자가 두 제품의 사양 차이를 설명했으나 마킹 오류 여부를 확정하지 못했다. https://community.st.com/stm32-mcus-wireless-35/stm32wb55vgy6tr-device-marking-error-159703 . 검색 인덱스에서 게시물 내용을 확인했으며 ST 원페이지 직접 열람은 403이었다. 양쪽 모두 최종 독립 FA 보고서 not found. 사건이 존재한다는 제보와 원인 규명은 구분해야 한다. 특히 정상 작동/읽기 가능이 출처 확인을 대체하지 못하는 유형으로만 분류한다.

### 3.2 우회·사전 스캔·잘못된 대상 결합: 비반도체의 실제 관측 및 음성 결과

Ross Koppel, Tosha Wetterneck, Joel Leon Telles, Ben-Tzion Karsh, 2008, *JAMIA* 15(4), 408–423, https://doi.org/10.1197/jamia.M2616 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC2442264/ . 5개 병원 연구에서 15개 우회 유형과 31개 원인 유형을 파악했다. 환자 대신 카트에 붙인 복제 코드, 미리 스캔한 약품, 경고 무시 등이 있었다. 기록된 환자의 4.2%, 기록된 약품의 10.3%에 대해 경고를 override했다고 보고했다. 이를 반도체 공장의 오류율로 사용하지 않는다.

Willem van der Veen, Katja Taxis, Hans Wouters, Hester Vermeulen, David W. Bates, Patricia M. L. A. van den Bemt 및 BCMA Study Group, 2020, *Journal of Clinical Nursing* 29(13–14), 2239–2250. https://doi.org/10.1111/jocn.15217 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC7328795/ (Results, Table 3). 5,793건의 포함된 투약 중 3,633건(62.7%)에 우회가 관측됐다. 다변량 분석에서 바코드 부착 약품의 비율은 우회와 유의하게 관련되지 않았다. 이는 바코드가 없을 때와 비교한 인과실험이 아니며 유의하지 않음이 효과 0을 증명하지도 않는다. 태스크 시간대 및 workload에 대한 관측 연구의 연관성 역시 공장 계수로 이전할 수 없다.

반대로 Susan R. Snyder et al., 2012, *Clinical Biochemistry* 45(13–14), 988–998, 체계적 문헌고찰·메타분석, https://doi.org/10.1016/j.clinbiochem.2012.06.019 ; https://pubmed.ncbi.nlm.nih.gov/22750145/ 에서 포함된 17개 관찰연구 모두 바코드 시스템에 유리한 결과를 보고했다. 즉 우회 사례가 자동 식별의 평균적 편익을 부정하는 것은 아니다. 반도체 DPM/슬롯에 대한 메타분석이나 동일 효과크기: not found. 위 연구들은 병원 업무를 대상으로 하며 공장에 적용할 것은 실패 경로의 구조와 독립 확인 요구뿐이다.

**제안: 운영 정책의 선택편향을 모형에 포함.** $N_{\rm due}$는 독립 생산 계획상 확인해야 하는 품목 수; $N_{\rm attempted}$는 실제 확인을 시도한 서로 다른 품목 수. $N_{\rm correct}$는 의도한 품목에 대한 독립적으로 검증된 정답 판독 수(첫 시도 기준).

$$
r_{\rm coverage}=\frac{N_{\rm attempted}}{N_{\rm due}},
\quad
r_{\rm correct|attempt}=\frac{N_{\rm correct}}{N_{\rm attempted}},
\quad
r_{\rm verified}=\frac{N_{\rm correct}}{N_{\rm due}}.
$$

각 값은 분율, % 표시는 100을 곱한다. 분모 0이면 NA. 동일 품목/첫 시도 단위를 일관되게 적용한다. 숫자 예(가상): 정책 A가 100개 모두 시도하여 90개를 확인하면 90/100=90%; 정책 B가 80개만 시도하고 모두 성공하면 시도 기준 100%이나 확인 요구 기준 80%다. 더 높은 스캔 성공률이 더 적은 신원 확인이라는 결론을 은폐한다. 미시도, 수동 override, timeout, 보류를 별도로 공개한다.

### 3.3 좌표 공통원인 및 완벽한 수량 대조의 실패

실제 위치 맵 $A_t(s)$와 기록 맵 $B_t(s)$, 계획 위치 $P_t(s)$를 분리하는 구조는 기존 보고서를 유지한다. 추가할 것은 트레이 단위 잠재 오류 모드 $F_T$와 실제 장부 감사의 감도이다. 아래 수식은 제안이며 산업 발생률 추정치가 아니다.

가상 2×3 트레이의 열 $c=0,1,2$, 행 $r=0,1$에서 180° 회전 좌표 오류는

$$
\pi(c,r)=(2-c,1-r).
$$

모든 슬롯이 채워지고 ID가 고유하면, $A(s)=B(\pi(s))$인 잘못된 맵에서 ID 집합·수량·중복 검사는 모두 통과하지만 제 위치 검사 오류는 6/6이다. 비대칭 fixture나 fiducial이 회전을 사전에 차단할 수 있다면 이 모드를 제거하되 해당 실제 차단 성능을 측정한다. E142 좌표계 정렬 문제의 표준화 배경: https://www.semi.org/en/standards-watch-2026-apr/major-revision-underway-for-semi-e142 .

$$
F_T\sim\mathrm{Bernoulli}(p_F),\quad
E_s=1\{A(s)\ne B(s)\}.
$$

$F_T$는 예컨대 전체 회전/트레이 교환을 대표하는 공통 모드이며 트레이/취급 사건당 확률 $p_F$를 가진다. 일반적으로

$$
\mathrm{Var}\left(\sum_{s=1}^{m}E_s\right)
=\sum_s\mathrm{Var}(E_s)+2\sum_{s<j}\mathrm{Cov}(E_s,E_j).
$$

$m$은 실제 감사 대상 슬롯 수. 각 $E_s$는 0/1, 분산은 count². 가상 비교: 트레이당 100개 슬롯, 각 슬롯의 주변 오배정확률 0.01. 독립 모형이면 오류수 평균 1, 분산 0.99, 오류 트레이 확률 $1-0.99^{100}\approx63.40\%$. 전부 동시에 틀리는 공통 모드(트레이당 확률 0.01)이면 평균 역시 1이지만 분산 99, 오류 트레이 확률 1%, 발생 시 한 번에 100개 오류다. 같은 평균 DPMO로도 격리·재작업 정책에 완전히 다른 결과를 만든다. 이는 계산 반례이지 트레이의 관측값이 아니다.

### 3.4 기록 사건은 실물 사건과 동일하지 않다

GS1, EPCIS/CBV Implementation Guideline Release 2.0 (2023년 3월), 오류 정정 절차: https://ref.gs1.org/guidelines/epcis-cbv/2.0.0/ ; 공식 Workbench FAQ https://epcisworkbench.gs1.org/ui/faq ; eventTime/recordTime 의미 https://ref.gs1.org/epcis/ObjectEvent . **규격/실무:** 추적 이벤트의 잘못된 assertion은 후속 사건 또는 error declaration으로 정정할 수 있으며, eventTime과 기록 시각은 다른 의미이다. E142를 EPCIS로 교체하라는 것이 아니다. 오류 정정과 사건 시간이 별도로 존재해야 함을 보여주는 인접 표준이다.

**제안:** 실제 시각 $t$와 알고 있는 정보의 cut-off $k$를 사용한다.

$$
B(t\mid k)=\operatorname{fold}\{e:\ t_e\le t,\ t_{\rm record}(e)\le k,\ e\text{는 }k\text{까지 유효한 assertion}\}.
$$

$t_e,t_{\rm record},t,k$는 초 또는 동일한 UTC timestamp. $\operatorname{fold}$는 사전 정의한 idempotency key, revision, 충돌 규칙, correction reference를 적용하는 기록 전이. 실제 오류는 당시 판단 $B(t\mid t)$와 사후 정정 $B(t\mid k)$ ($k>t$)에서 다르게 나타난다. $B(t\mid k)$를 미래 정보를 사용하는 당시 모델의 정답으로 주면 look-ahead bias다. 물리 이동과 장부 commit 사이의 미완료 구간도 상태다.

공개 형식 예시: GS1 EPCIS 저장소의 https://github.com/gs1/EPCIS/blob/master/JSON-simple-context/WithErrorDeclaration/ErrorDeclarationAndCorrectiveEvent.jsonld 는 오류 선언과 정정 이벤트의 예시다. 실제 반도체 트레이 감사가 아니며 실제 오배정률·시간 지연 분포는 not found. DoD IUID registry FAQ는 중복 등록 거부와 상태 변경을 설명한다(실무, 공개 인덱스 확인): https://toolbox-piee.eb.mil/faqs/iuid-faqs/iuid-registry . DB의 uniqueness constraint가 실제 부품에 복제된 ID가 없다는 증거가 되는 것은 아니다.

### 3.5 대조 자체의 검증: 틀린 원장과 틀린 스캐너가 함께 일치하면?

$E$를 실제 신원/슬롯 오류, $H$를 대조 시스템의 hold 판정으로 둔다. 독립 감사에 의해 $E$가 확인된 조건에서

$$
p=P(E),\quad s=P(H\mid E),\quad f=P(H\mid\neg E).
$$

$p$는 평가 대상 품목(또는 tray, 혼합 금지)당 실제 오류율, $s$는 오류 검출 감도, $f$는 정상 대상의 false hold rate. 대조 후 전체 대상 대비 escape와 출하 승인 대상 대비 위험은 다르다.

$$
P(E\cap\neg H)=p(1-s),\qquad
P(E\mid\neg H)=\frac{p(1-s)}{p(1-s)+(1-p)(1-f)}.
$$

분모가 0이면 NA. 독립성 가정 없이 조건부 확률의 정의에서 유도한다. 단, hold가 해제되는 추가 재작업과 출하 정책은 별도 전이로 표현해야 한다. $H$가 관측되었다고 $E$가 확인되는 것이 아니다. 같은 reader/MES를 통해 만든 reference를 쓰면 $s$를 독립 보정할 수 없다. 무작위 독립 감사 또는 의도적인 알려진 오류 주입으로 $s,f$를 측정한다. 주입된 오류 종류와 실제 오류 분포의 차이를 표시한다.

**가상 반례:** 대조 장비가 모든 불량을 놓친다면 $s=0$으로 hold가 0건일 수 있다. 또는 모든 품목을 무조건 보류하면 출하 escape는 0건이지만 출하율 역시 0이다. 따라서 error escape 0, hold 감소 등 단일 KPI로 정책 개선을 주장하지 않는다. 실제 반도체 $p,s,f$ 및 독립 audit의 측정 불확도: not found. 문제 유형의 실증 근거: https://www.gao.gov/products/gao-12-375 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC2442264/ ; 데이터 정정의 근거 https://epcisworkbench.gs1.org/ui/faq .

---

## 4. (c) 공개 범위 및 실패 영역: 계수를 이식하지 말아야 하는 이유

| 공개 수치(측정 결과 또는 설계 범위) | 조건, 분모, 관측 위치 | 우리 모델의 사용 허용 범위 | 출처 |
|---|---|---|---|
| 동일 라벨 반복 65회/재장착 55회, 고정 시 10조명 모두 A: 0/65 대 14/65 | NSWC 2011, 같은 모델의 서로 다른 검증기, Appendix 5 Fig.2; 라벨이며 DPM 제외 | 계측 변동의 존재에 대한 반증. 양산 grade 오차 분포로 전용 금지 | https://camcode.com/wp-content/uploads/2018/09/iuid_environmental_survivability_testing_report_camcode.pdf |
| 문자 치환 0, 23,869,258 scans, 2,391,925,961 characters; 전송 오류 0.0033% | Berisso 2018, 손상되지 않은 55개 심벌·4종·5 scanners; §4, Table 2의 good-only 분모 주의 | 오류정정 자체에 한정된 음성 결과; DPM·품목별 확률 not found | https://pubs.sciepub.com/jbms/6/3/1/index.html |
| 14.971 / 0.004 / 0.356 s | Hu et al. 2025, 제안 방식/libdmtx/zxing 평균, Table 3; 비교 데이터 20개 standard 및 10개 butterfly codes | 상대적 시간 비용과 조건부 decoder 시험; production latency 또는 speed coefficient not found | https://doi.org/10.3390/electronics14122395 |
| 2D PPE 1.21~71.1 px/element | BarBeR 웹 데이터 설명, 모든 2D 종류를 합친 주석 범위 | 도전 이미지 선정용, Data Matrix의 최소 허용 module size가 아님 | https://ditto.ing.unimore.it/barber/ |
| 9,818 annotations 중 1,722개 수동 주석 | Vezzali et al. 2024 §3, 특정 판독 프로그램으로 해독 못한 코드 포함 | 정답 생성과 검증의 순환성 시험; 모든 반도체 마크 실패율 not found | https://iris.unimore.it/retrieve/handle/11380/1350766/889841/2024icpr_barber.pdf |
| GAO의 선택 표본 12건 위조 의심, 4건 허구 부품번호 주문 | 비대표적 특수 조달 조사 | mis-mark/authenticity 경로의 존재; 양산 확률 추정 금지 | https://www.gao.gov/products/gao-12-375 |

### 4.1 필요한 독립 계수의 발견 여부

| 계수 | 단위/조건 | 공개 독립값 |
|---|---|---|
| verifier 반복/재현성 분산 $\sigma_{\rm rep}^2,\sigma_{\rm repro}^2$ | CC pp², module µm² 또는 별도 순서형 분포, 실제 DPM 장비 | not found |
| $\beta$ (대비, module pitch, angle, 상호작용의 로짓계수) | log-odds per 명시적 무차원화 특성, 생산 소재/장비 | not found |
| $p_L,p_D,p_T,p_B$ | 위 각 단계의 조건부 확률/시도 | not found |
| $p_{\rm timeout}$ 및 $P(T_{\rm elapsed}\le t)$ | 시도당 확률, t 초, 특정 제품/reader/config | not found |
| $p_{\rm mis-mark},p_{\rm wrong-target},p_{\rm stale}$ | 품목/관측/commit 사건당 확률 | not found |
| $p_F$ 및 $\operatorname{Cov}(E_s,E_j)$ | 트레이 취급당 공통원인 확률, 슬롯 지표 공분산 | not found |
| 실제 pick/place의 2D 오차 $\Sigma$ 및 systematic bias | mm² 및 mm, tray/layout/handler별 | not found |
| $s,f$ | 독립 감사 기준 감도와 false hold 분율 | not found |
| $\lambda_{\rm damage}$ | s⁻¹ 또는 실물 노출량별 열화 계수 | not found |
| $u_C,u_X,u_\theta,u_{\rm slot}$ | 계측 표준불확도 pp, µm, deg, mm | not found |

관련 공개 근거: ISO 검증기 https://www.iso.org/standard/82440.html ; SEMI E142 https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; 위 NSWC/Berisso/Hu/BarBeR 자료. 계수의 범위를 얻지 못한 경우에는 null로 남긴다. 임의 [0,1]을 확률 모형의 수학적 정의역으로 사용하는 것은 가능하나 그 전체가 물리적 운영 범위 또는 사전분포라는 주장과 다르다.

### 4.2 특히 모델이 실패하는 운영 영역

1. **광학 축:** 포화, specular reflection, 잘못된 조명·aperture, detector에서 finder 자체를 못 찾는 경우, 여러 코드가 같은 FOV 안에 있는 경우. 각도에 대한 단조 효과를 강제하지 않는다. Hu 2025 및 BarBeR 근거: https://doi.org/10.3390/electronics14122395 ; https://iris.unimore.it/retrieve/handle/11380/1350766/889841/2024icpr_barber.pdf .
2. **소프트웨어 축:** reader/firmware/version 변경, 데이터 프레이밍/파싱 변경, late response의 다음 품목 귀속. 광학 특성이 동일해도 파이프라인을 새 설정으로 판정한다. Berisso 2018 https://doi.org/10.12691/jbms-6-3-1 .
3. **공정/좌표 축:** rework, 부분 적재, tray 교환, 뒤집힘, 원점 변경, 뒤늦은 기록, stale scan. 물리/기록 상태를 갈라놓고 공통 모드 및 작업자 우회를 계측한다. SEMI https://www.semi.org/en/standards-watch-2026-apr/major-revision-underway-for-semi-e142 ; GS1 https://epcisworkbench.gs1.org/ui/faq ; Koppel et al. https://pmc.ncbi.nlm.nih.gov/articles/PMC2442264/ .
4. **신원 축:** 유일한 item ID가 없거나 독립 참조가 불가능한 경우. 위치 연속성이나 lot 단위 custody만 검증하고 개별 genealogy의 정답을 주장하지 않는다. GAO https://www.gao.gov/products/gao-12-375 ; SEMI T23 https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain .

운전영역은 calibration 조건의 조합으로 정의하고 실측하지 않은 조합은 OOD로 반환한다. 소재·장비·조명의 연속 min/max 박스를 만들었다고 그 내부의 모든 조합을 검증한 것은 아니다. 반도체 양산에서의 보증 각도, module 최소 크기, 대비–no-read 변곡점, tray offset 허용 공차의 독립 측정 범위는 not found. 위 문헌의 수치를 초기 실험점 선정에 참고할 수 있지만 제품 요구값으로 채택하지 않는다.

---

## 5. (d) 원자료 공개성과 재현성 실패: 공개 benchmark가 충분하지 않은 이유

Enrico Vezzali, Federico Bolelli, Stefano Santi, Costantino Grana, 2024, 27th International Conference on Pattern Recognition (ICPR), *BarBeR: A Barcode Benchmarking Repository*. https://iris.unimore.it/handle/11380/1350766 ; 공개 저자 manuscript https://iris.unimore.it/retrieve/handle/11380/1350766/889841/2024icpr_barber.pdf ; 데이터 설명 https://ditto.ing.unimore.it/barber/ .

**관측 및 연구계의 한계:** 논문의 §1은 공개 데이터/구현의 부족, 평가 지표 차이를 문제로 명시한다. §3 Table 1의 8,748 이미지에는 9,818 코드 주석이 포함되며, 1,756개는 2D다. 상용 Datalogic 프로그램으로 8,096개 코드를 주석했고 1,722개는 판독이 되지 않아 수동으로 표시했으며 일부 PPE 등의 속성이 없다. 이 수동 주석 비율은 17.54%이다(1,722/9,818 계산). 따라서 완전한 PPE/payload가 있는 행만 골라 시험하면 어려운 사례가 빠질 수 있다. 이것은 모든 2D 코드의 실제 no-read율도, Data Matrix의 오류율도 아니다. 이 benchmark는 localization 중심이다. 공개 dataset download는 계정 등록이 필요하다고 표시된다. 원본 이미지/JSON을 실제로 내려받거나 재실행하지 않았다. PDF의 §3 스크린샷 요청은 캐시 오류로 실패했으나 공개 텍스트에서 표와 주석 방법을 확인했다.

**제안: missing-not-at-random 가능성에 대한 민감도.** 독립 정답이 확인된 수 $n$ 중 성공 $a$, 미확인 수 $m$이 있을 때 확인 가능한 최악/최선 전체 성공분율은

$$
\frac{a}{n+m}\le p_{\rm empirical}\le\frac{a+m}{n+m}.
$$

단위는 분율, 표본 내 범위이며 확률 신뢰구간이 아니다. 미확인 행을 성공으로 대체하거나 제거하지 않는다. $m=0$일 때만 두 경계가 일치한다. 바코드 객체 localization 성능은 polygon IoU 기반 precision/recall과, 전체 문자열이 참조와 일치하는지의 exact match를 나눠 평가한다. 픽셀 검출 성능을 tray reconciliation 정확도로 환산하지 않는다.

### 5.1 데이터 및 원자료 위치, 독립 불확도 판정표

| 공개 자료/원시 표·그림 위치 | 실제 확보/검증 내용 | 부족한 부분 및 사용 판정 |
|---|---|---|
| NSWC 2011 Appendix 5 Fig.2(p.24), Appendix 6(p.26) https://camcode.com/wp-content/uploads/2018/09/iuid_environmental_survivability_testing_report_camcode.pdf | 정부 독립 시험의 실제 반복 등급 분포와 검증기 설정 | DPM 미포함; 연속 grade의 개별 원시값/불확도 not found. 측정 변동 확인용 |
| Berisso 2018 Table 2, §4.1–4.4 https://pubs.sciepub.com/jbms/6/3/1/index.html | 실험의 집계 scans/characters 및 오류 분류 | raw stream·개별 DPM grade·불확도 not found. 오류정정 대 시스템 경계 반증용 |
| Hu 2025 Fig.14g(chip), Fig.17–19, Table 3 및 공개 repository https://doi.org/10.3390/electronics14122395 ; https://github.com/LingyHu/DataMatrix | 예시 실물 이미지 및 변형 이미지 비교, 계산시간. 공개 코드/데이터 위치 | 동일 chip의 독립 ISO grade·lot history·각도 µm·교정 불확도 not found. 복호화 stress fixture 후보 |
| BarBeR 2024 §3 Table 1, Fig.1 및 JSON/JPG 위치 https://iris.unimore.it/retrieve/handle/11380/1350766/889841/2024icpr_barber.pdf ; https://ditto.ing.unimore.it/barber/ | 서로 다른 공개 데이터의 주석, 일부 decode 불가 수동 주석 | 독립 payload truth 전수 확인 불가, 실물 DPM grade·각도·불확도 not found. localization 재현용 |
| GAO-12-375, Highlights/What GAO Found https://www.gao.gov/products/gao-12-375 | 독립 시험기관과 제조사 확인을 이용한 출처 불일치 조사 | 출하 tray의 before/after slot ID·코드 grade는 not found. 신원 반증용 |
| GS1 EPCIS 정정 JSON https://github.com/gs1/EPCIS/blob/master/JSON-simple-context/WithErrorDeclaration/ErrorDeclarationAndCorrectiveEvent.jsonld | 오류 선언/정정 event의 예제 | 예제이지 물리 대조 기록이 아님. 사건 적용/정정 순서 fixture |
| 실제 package DPM verifier grade와 개별 raw frames·실제 ID·조명/각도 history·독립 계측 uncertainty 연결 자료 | not found | 광학 계수 검증 보류 |
| 실제 반도체 tray의 모든 slot별 before/after physical audit, intended map, MES map, timestamp, independent identity, uncertainty를 갖춘 공개 자료 | not found | identity 확률 계수 검증 보류 |

### 5.2 재현 실패를 주장할 수 있는 범위

BarBeR 저자들은 문헌의 재현성 제약을 보고한다. NSWC는 동일 시편의 반복 등급 변동을 관측한다. Hu의 결과는 비교 알고리즘이 동일한 처리시간을 사용하지 않았고 recognition 과제가 전체 tray detection/assignment와 다르다. 이 증거를 '반도체용 특정 로짓 회귀가 외부 재현시험에서 실패했다'는 주장으로 확대할 수 없다. 특정 양산 DPM 로짓/트레이 오류 모델의 독립적인 정식 replication failure, 해당 계수의 독립 외부 검증, 비교 정책의 무효 효과에 대한 반도체 RCT: **not found**. 본 조사에서 어떤 논문 코드도 실제로 재실행하지 않았다.

---

## 6. (e) 반증용 홀드아웃: 성능 평균보다 실패 경로를 먼저 드러내는 계약

### 6.1 H-CRITIC-MARK-TRAY-01 (제안; 실행하지 않은 시험 계획)

기존 보고서의 통합 생산형 홀드아웃과 달리 의도적으로 오류 경로를 분리하는 factorial stress test다. 수치·시간표·목표 허용치는 시험 설계용 가정이며 공장 측정값이 아니다. 비출하 실험품과 독립 감사자를 사용한다. 원자료 존재 여부: not found.

**사전 준비:** 보정에 사용하지 않은 lot/날짜/트레이를 선택하고 품목별 immutable truth 및 마크의 실제 내용, 트레이·슬롯 좌표 원점을 독립 감사자가 봉인한다. 예시로 2×3 트레이를 사용하되 본 시험은 다수 독립 트레이에서 반복한다. 기존 모델 파라미터·코드 버전·seed·광학 calibration·time budget·우회/격리 정책·불확도·acceptance contract의 해시를 동결한다. optical 요인(정상/낮은 대비·기울기·고정 손상), identity 요인(정상/물리 교환/오마킹), 기록 요인(정상/지연·중복·정정)을 교차한다. 실제 각도 및 module 크기 범위는 별도 교정 실험에서 결과를 보기 전에 고정한다.

| 상대 시간 s (예시) | 공개 입력/제어 이력 | 봉인된 정답/관측 |
|---|---|---|
| 0 | layout, 계획 ID 6개, 정상 좌표계, reader/firmware 및 verifier 교정 참조 | 독립 실제 품목 ID, 실제 슬롯 truth |
| 10~20 | 지정된 마크 recipe; 광학 조건, 독립 측정 CC/X/angle, 측정 instrument ID | 독립 grade 반복 및 실제 mark content |
| 20~30 | 판독 trigger·timeout·대상 slot, 촬영 원본; 정면 및 사전 선택한 각도/조명에서 반복 | decoder raw output, 수신 data, 실제 판독 대상, 성공·no-read·late·wrong |
| 30~40 | 적재 명령과 tray pose; 일부 조건에서 rotation/교환 또는 mis-mark 시험을 배정 | 독립 실제 좌표 및 before/after ID 배열, 의도와 실제 결과 |
| 40~50 | delayed ACK, duplicate event, 늦게 도착한 판독, 정정/retry 제어 입력 | 해당 시각 장부 revision, pending 상태, raw event receipt order |
| 50~60 | 대조, 격리/재작업, release 명령 | 숨겨진 독립 전체 슬롯 감사, 당시/사후 mismatch 및 escape |

이 표의 알려진 주입 조건은 **조건부 상태 검증**에서는 입력으로 제공할 수 있다. 반면 자연 발생 확률 예측에서는 실제 fault label이나 실제 최종 map을 절대로 입력으로 사용하지 않는다. 광학 특징을 실측하여 reader 모형 입력으로 쓰는 경우에는 grade/CC/X의 생성 정확도를 검증한 것이 아니다. 해당 마크 생성 모형은 별도의 실험 팔에서 검증한다.

### 6.2 먼저 통과해야 할 반증 fixture (결정론적, 가상)

| Fixture | 조작 | 예상 관측/불변식(실물 데이터 아님) |
|---|---|---|
| F1 | 동일 실제 마크, verifier A와 B의 상이한 grade 입력 | 물리 마크 identity 불변; grade 관측값은 각각 저장 |
| F2 | A의 코드 읽기 성공, host 수신 문자열만 B로 변경 | decode error 0, transport corruption 1, identity 확인 불가 |
| F3 | A와 B의 실제 mark payload 교환, 모두 정상 decode, 맵도 읽은 payload로 생성 | read error 0, 독립 identity mismatch 2, 수량과 유일성 모두 통과 |
| F4 | 2×3 tray 전체 180° 좌표 뒤집힘, 물리 ID는 고정 | set/count match, 실제 slot mismatch 6, common-mode event 1 |
| F5 | 첫 판독 timeout 이후 다음 품목 트리거; 이전 결과가 늦게 도착 | late event는 이전 trigger에 귀속, 다음 품목 ID 덮어쓰기 0 |
| F6 | 실제 이동 1회, ACK 재전송 2회, out-of-order correction | 실물 이동 1회, 중복 commit으로 인한 물리 생성/복제 0; as-of map 보존 |
| F7 | 재작업 후 map을 원래대로 정정 | 현재 mismatch 0일 수 있으나 과거 승인 시점 mismatch 이력 유지 |
| F8 | 6개 중 2개 미시도, 4개 정확히 판독 | 성공률/시도 100%, 독립 확인 coverage 4/6, 미시도 2개 |
| F9 | 동일한 count/map이지만 독립 audit에서 실제 오류 확인 | 운영 맵과 감사 결과가 다른 사실을 보존, release policy가 감사에 반응 |

F1·F2 근거 유형: https://camcode.com/wp-content/uploads/2018/09/iuid_environmental_survivability_testing_report_camcode.pdf ; https://doi.org/10.12691/jbms-6-3-1 . F3·F9: https://www.gao.gov/products/gao-12-375 . F4: https://www.semi.org/en/standards-watch-2026-apr/major-revision-underway-for-semi-e142 . F5: https://doi.org/10.3390/electronics14122395 . F6·F7: https://epcisworkbench.gs1.org/ui/faq . F8: https://pmc.ncbi.nlm.nih.gov/articles/PMC2442264/ . 사례에서 직접 계산한 계수가 아니라 오류 경로를 반영한 합성 테스트다.

### 6.3 독립 예측값, 단위, 허용오차의 사전 동결

| 검증 대상 | 예측/실측 오차 | 사전 합격 기준의 결정 방법 |
|---|---|---|
| 검증기 grade/CC/X/angle | grade point, CC pp, µm/module, deg | 허용 grade 경계와 측정법 판본; independent R&R 및 장비·제품 spec을 근거로 $\delta$ 선택 |
| first-pass coverage 및 no-read | 전체 계획 품목당 pp, 별도 시도당 pp | 생산 처리량/재작업 용량을 바꾸는 최소 차이 $\delta_U$로 정함 |
| wrong-read/transport/wrong-target | 건, 품목 또는 시도당 ppm(분모 명시) | 고객 traceability 위험 한계; 각 오류 class 별 상한 |
| late-read | 초 단위 latency, 기한 초과 건수 및 pp | 사전 계약한 takt/deadline, trigger-to-commit |
| tray actual/record mismatch | 슬롯 개수, 독립 감사 점유 슬롯당 pp, 트레이 단위 완전 일치율 | 제품·배치 요구와 고객 위험; 조건별 및 common mode 별 한계 |
| 정정 전/후 mismatch exposure | 슬롯·초 | 허용되는 미확정 custody 지속시간을 먼저 정함 |
| escape/false hold | 승인 품목당 ppm 및 정상 품목당 pp, release coverage | 서로 다른 위험과 비용을 동시에 충족; 분모 0이면 NA |
| 보존식·idempotency·미확정 출하 금지 | 불변식 위반 count | 결정론적 fixture는 0건만 합격(제안) |

예: mismatch exposure(오류 슬롯·초)는

$$
D_A=\sum_{k=0}^{K-1}\Delta t_k\sum_{s\in\mathcal S}1\{A_{t_k}(s)\ne B(t_k\mid t_k)(s)\}.
$$

$\Delta t_k$는 초, $K$는 관측 구간의 수, $\mathcal S$는 사전에 정한 모든 슬롯(빈 슬롯 포함 여부 고정). $D_A$는 count·s이다. 마지막 대조에서 오류가 0이더라도 이전에 오래 지속된 오류를 보존한다. 필요시 $D_A/(\sum_k \Delta t_k|\mathcal S|)$를 slot-time 기준 분율로 표현하며 과거의 정정이 분자를 소급 변경하지 못하게 한다.

**허용오차 설정:** 실제 고객 및 사내 수치 not found. 임의 수치 채택 대신 목적별 제품 허용치와 독립 측정능력에서 $\delta$를 먼저 고정한다. 예를 들어 연속량 예측 오차 $d=\hat y-y$의 확장불확도가 $U_d=k_c u_d$일 때, 보수적 계약(제안)은 $|d|+U_d\le\delta$인 경우만 합격; 반대로 $|d|-U_d>\delta$이면 실패; 그 사이는 inconclusive. $\hat y,y,d,U_d,\delta$는 같은 단위, $k_c$는 coverage factor(무차원), $u_d$는 결합 표준불확도. 보정과 시험 측정이 공통 참조를 가지면 공분산을 반영한다. 근거: https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 .

정책 비교는 사전에 정한 동일 사례/조건의 짝을 비교하고 lot/tray를 독립 군집으로 둔다. 군집 수를 개별 image나 slot 수로 부풀리지 않는다. 차이 신뢰구간 전체가 사전 등가 한계 안에 있을 때만 동등으로 인정한다. 단순히 차이가 유의하지 않다는 결과는 동등성 증명이 아니다(수학적 판정 계약). 예를 들어 독립 Bernoulli 사건 $N$에서 실패 0일 때 단측 신뢰수준 $1-\alpha$의 상한은

$$
p_{\rm upper}=1-\alpha^{1/N}.
$$

$\alpha$는 사전 유의수준, $N$은 독립 단위 수. 95% 상한에서 100개의 독립 트레이와 그 안에 총 10,000 슬롯이 있다고 가정하면 트레이 단위 0건의 상한은 약 2.95%이다. 10,000 슬롯 독립이라고 잘못 가정하면 0.02995%를 보고하게 된다. 이는 동일 사건을 독립이라고 보는 경우와 트레이 공통원인으로 보는 경우의 계산 비교이며 실제 생산률이 아니다. 정확 이항 근거: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm .

**식별 연속성의 합격은 오류를 놓칠 기회를 숨기면 안 된다.** 감사하는 트레이의 선정은 결과나 reader 성공 여부와 독립적으로 계획한다. 미확인 대상은 UNKNOWN으로 기록하며 정책 비교 시 별도 지표로 포함한다. 의도적으로 높은 오류를 주입한 시험의 감도/특이도는 그 시험 분포에 대한 것이다. 정상 생산에서의 기초발생률 및 실제 출하 escape에 대한 독립 표본은 별도로 필요하다.

---

## 7. 공통 엔진/AMS에 대한 추가 변경과 검증 상태

아래는 제안이다. 기존 광학 모형과 tray state machine을 재작성할 필요는 없다. 공통 엔진의 state owner는 물리 identity, 마크, 관측 기록, 장부 assertion을 분리한다. mark readability는 물질 표면의 상태 및 광학 조건에 연결하지만 tray identity continuity는 이산 사건·정보 원장에 연결한다. 연속 물리 엔진만으로 후자를 계산하지 않는다.

~~~text
mark:
  itemTruthId stays immutable
  physicalMarkPayload and latent mark condition are separate

measure:
  retain raw measurement, verifier/operator/setup/edition and calibrationId
  emit grade as observation; missing is UNKNOWN

read:
  on planned trigger: log attempt, actual target truth (simulation oracle only)
  on decode: preserve raw payload or no-read
  on receive: record delivered payload, triggerId, timestamp, deadline
  late/unbound responses -> explicit exception; never assign to next item

transfer:
  distinguish actual move, command, observation, commit, pending ACK
  tray-level faults act on whole map once; no independent per-slot resampling
  preserve immutable item ID and layout revision

reconcile:
  compare independent audit vs physical/record/planned map
  issue explicit correction with event time, record time, revision, idempotency
  retain as-of map at every release decision
  unconfirmed identity -> HOLD under strict release policy

validate:
  keep operational success, reference truth, test coverage, OOD and uncertainty separate
  absent calibrated coefficients => null + unvalidated, not assumed zero
~~~

AMS에서는 no-read와 wrong-read, wrong-target, transport, map mismatch를 서로 다른 증상으로 올린다. 광학 개선 레버를 썼는데 mismatch만 바뀌면 동일한 원인으로 확정하지 않는다. 동일 영상 재판독, 변경 조명 재촬영, 독립 identity 검사, 좌표 교정, ACK/commit 처리 수정을 각각 다른 레버로 시험한다. 빠른 판독률 개선과 식별 오류/hold/처리량을 함께 비교한다. 출하 승인 시점에 알고 있었던 정보로만 결과를 재생한다. 광학 품질·데이터 무결성·실물 신원에 독립 신뢰 상태를 둔다.

### 7.1 연구 자체의 한계 및 최종 판단

- 기존 보고서에서 다룬 기초 표준 및 대표 실험은 중복을 피했고, 검증기 변동·오류정정/전송·알고리즘 비용·정답 라벨의 내생성·실물 출처 오류·우회·시각 정정에 신규 출처를 집중했다.
- 공개 PDF(NSWC, BarBeR)의 스크린샷 호출은 실패하여 텍스트/표 추출에 의존했다. 일부 출판사·기관·제조사 페이지는 429/403/캐시/재인증으로 직접 열람이 제한되었고 공개 인덱스·초록에서 지원하는 주장만 사용했다. 최신 ISO/SEMI 유료 전문의 조항별 적합성을 재검증하지 않았다.
- 공개 데이터 다운로드/코드 재실행/실제 검증기 R&R/트레이 독립 감사/홀드아웃 실행을 수행하지 않았다. 실제 반도체 tray reconciliation 원자료, 독립 계수·기기 불확도 및 실제 허용 운전영역은 not found. 의료·정부 조달·라벨 데이터는 구조적 반례이지 반도체 생산 비율이 아니다.
- 제안한 확률 분해, 공통원인 모드, as-of 원장, 시험 시나리오, 판정 한계 결정법은 본 연구자의 설계 결정이며 채택 승인이나 실측 결과가 아니다.
- 결론: **구조적 실패 시험과 계측·검증 계약은 채택 후보, 실제 발생률·정확도·보증 운전 영역은 독립 보정 및 봉인 시험 전까지 미검증.** 반대 증거는 바코드를 쓰지 말라는 결론이 아니라, 스캔 성공이 신원 연속성에 대한 충분조건이 아니라는 결론이다.

## 8. 최종 표 — 이 시각이 우리 사례에서 바꾸는 것 → 근거 URL

| 변경 | 근거 URL | 적용 범위 |
|---|---|---|
| 검증기를 관측 모형으로 분리, 장비×시편 R&R을 실시 | https://camcode.com/wp-content/uploads/2018/09/iuid_environmental_survivability_testing_report_camcode.pdf ; https://doi.org/10.59161/JCGM100-2008E | 계수 not found |
| RS 성공과 전송·펌웨어·대상 결합 오류 분리 | https://doi.org/10.12691/jbms-6-3-1 ; https://doi.org/10.1373/clinchem.2010.150094 | 2D 통제시험 및 선형 코드 인접 반례 |
| 무제한 판독률이 아닌 deadline 내 정답 판독을 최적화 | https://doi.org/10.3390/electronics14122395 | 실제 latency 분포 보정 필요 |
| 검출·복호화·독립 truth 및 누락 정답 분리; 어려운 영상 제외 금지 | https://iris.unimore.it/retrieve/handle/11380/1350766/889841/2024icpr_barber.pdf ; https://ditto.ing.unimore.it/barber/ | 공개 localization benchmark의 제한 |
| 표면 마크와 실물 identity를 독립 확인, 출하 대조의 감도 측정 | https://www.gao.gov/products/gao-12-375 ; https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain | 실제 반도체 audit 자료 not found |
| 미시도·우회·사전 판독 포함한 coverage와 안전성 지표 | https://pmc.ncbi.nlm.nih.gov/articles/PMC2442264/ ; https://doi.org/10.1111/jocn.15217 ; https://doi.org/10.1016/j.clinbiochem.2012.06.019 | 인접 분야 실패/편익 양쪽, 수치 이식 금지 |
| 전체 tray 오류 및 좌표 permutation을 사건으로 모델링 | https://www.semi.org/en/standards-watch-2026-apr/major-revision-underway-for-semi-e142 ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping | 논리적 stress fixture, $p_F$ not found |
| as-of 상태, 정정, 중복/지연 이벤트 및 당시 승인 이력 유지 | https://epcisworkbench.gs1.org/ui/faq ; https://ref.gs1.org/epcis/ObjectEvent ; https://github.com/gs1/EPCIS/blob/master/JSON-simple-context/WithErrorDeclaration/ErrorDeclarationAndCorrectiveEvent.jsonld | 정보 모형의 사례, E142 대체 아님 |
| 신규 독립 lot/tray의 봉인 홀드아웃·군집 분모·사전 tolerance | https://doi.org/10.59161/JCGM106-2012 ; https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; https://iris.unimore.it/retrieve/handle/11380/1350766/889841/2024icpr_barber.pdf | 계획만 수립, 실제 성능 미검증 |
