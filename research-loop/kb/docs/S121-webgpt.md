---
id: S121-webgpt
question_id: S121
domain: semiconductor-processes
source: webgpt
title: 패키지 마킹 가독률과 트레이 추적 누락
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — PACKAGE_MARK_PACK 행의 공정 모델·실측 연결 한계
---
# S121 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S121 연구 보고서 — 반도체 마킹 판독성 및 트레이 단위 식별 연속성의 축약 모델

- 조사 기준일: 2026-11-28.
- 조사 방식: 일반 웹 검색, 표준 발행기관의 공개 초록과 공개 미리보기, 논문 본문/표, 장비 제작사의 공개 측정 성적서, 반도체 산업의 매핑 표준과 실무 문서를 교차 확인. Deep Research 미사용.
- 적용 대상: 최종 전기검사와 Mark & Pack 공정 사이의 개별 반도체 패키지 식별, 마킹, 광학 판독, 트레이 이송·적재·대조. 공정 독립 엔진의 단위 상태 전이 모델로 연결하는 것을 목적으로 한다.
- 가정: 평면에 가까운 단일 패키지 표면의 Data Matrix ECC 200 직접 마킹(DPM), 단일 품목 ID, 한 슬롯당 최대 한 품목, 고정 트레이 레이아웃을 최초 범위로 택한다. OCR 문자, 로고, 일반 라벨, 멀티다이 내부 조립 관계, 테이프·릴의 동적 위치는 별도 프로파일로 다룬다. 이 범위와 모델 구조는 연구자의 제안이지 산업 전체의 의무 규격이 아니다.
- 증거 표기: **확립** = 표준/수학적 정의 또는 명확히 관측된 특정 실험 결과; **실무** = 장비·MES 공급자의 문서 또는 권장 운영 방법; **제안** = TAKT 구현·검증을 위한 설계와 계산; **미확립/논쟁** = 일반화할 근거가 부족하거나 서로 다른 정의를 혼동하면 결론이 달라지는 부분. **not found**는 이번 공개 검색에서 확인하지 못했다는 의미이며, 세상에 자료가 없다는 단정이 아니다.

## 0. 결론 및 채택 판정

**추천: (1) 광학 관측의 확률 모델과 (2) 개별 품목–물리 위치–기록 ID의 이산 상태 원장을 결합한다.** 광학층은 입력된 실제 마크의 품질 특성, 광학계 및 판독 설정에서 correct / no-read / wrong-read를 발생시킨다. 추적층은 품목의 실제 위치와 장부상의 위치를 분리하여 이동, 교환, 오적재, 누락, 중복, 잘못된 마킹 및 대조·격리를 처리한다. 품질 등급과 실제 판독률, 판독 성공과 신원 연속성은 각각 다른 관측량이다.

표준 근거: ISO/IEC 16022:2024는 Data Matrix의 심벌·부호화·오류정정·복호화를 규정하고, ISO/IEC 15415:2024 및 ISO/IEC 29158:2025는 품질 측정과 등급을 규정한다. SEMI T19는 반도체 개별 소자의 마킹, SEMI T23은 소자 수준 추적성, SEMI E142는 기판과 트레이 등의 위치 맵 데이터 교환을 다룬다. 이들 중 어느 것도 범용적인 패키지 판독 실패 확률 또는 트레이 오배정 확률을 지정하지 않는다.
출처: https://www.iso.org/standard/80926.html ; https://www.iso.org/standard/76876.html ; https://www.iso.org/standard/87123.html ; https://store-us.semi.org/products/t01900-semi-t19-specification-for-device-marking ; https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping

| 채택 항목 | 판정 | 이유 |
|---|---|---|
| 품질 관측량과 단위 정의 | 채택 | ISO 계열에 맞게 검증기 실측치를 수용할 수 있음 |
| 물리 위치/기록 위치/실제 ID 분리 | 채택 | E142/T23의 데이터 관계를 실제 오류 모델과 분리할 수 있음 |
| 조건별 판독 확률과 이동 오류 분포 | 구조 채택, 계수 미검증 | 공개 자료가 개별 재료·장비의 결과에 한정됨 |
| 범용 등급→판독 확률 변환 | 채택하지 않음 | 특정 연구에서는 F등급도 복호화 성공 |
| 공개 공장 트레이 대조 원자료를 통한 절대 정확도 | 보류 | not found |
| 실제 패키지 독립 보정과 홀드아웃 검증 | 필수 | 다른 소재·카메라의 실험값은 양산 패키지의 독립 검증을 대신할 수 없음 |

반례 출처: Sales-Contini et al., 2025(온라인 2024), Journal of Thermoplastic Composite Materials, Table 5 및 Results, https://doi.org/10.1177/08927057241251826

---

## 1. (a) 공정 경계와 물질·정보 변화

### 1.1 공정 경계

제안하는 시작 상태는 final test에서 실제 개별 품목의 정답 ID 및 검사 결과가 확정된 시점이다. 마커에 명령할 ID를 할당하고 실제 표면을 변경한 다음, 검증기·판독기로 관측하고 트레이에 적재하며 출하 대조에서 종료한다. 실제 라인의 마킹과 검사 순서가 반대인 경우 같은 전이들을 해당 레시피 순서로 배치한다.

| 단계 | 입력 | 물리 변화/정보 변화 | 출력 |
|---|---|---|---|
| 테스트 결과 인계 | 품목 ID, lot, wafer/die 좌표, bin, 제품형 | genealogy·검사 결과 연결 | 품목/검사 연결 |
| 마킹 | 품목, 목표 payload, 소재·레시피, 마크 좌표 | 표면에 마크 생성; 기록 내용과 실제 마크 내용이 다를 수 있음 | 실제 마크, 품질 상태, 마킹 이벤트 |
| 품질 검증 | 표면, 검증기 조명·광학계 | 이상적으로 비파괴 관측 | grade, CC, CM, FPD, ANU, GNU, UEC 등 |
| 생산 판독 | 실제 마크, 생산 카메라, 트리거 | 관측; no-read / correct-read / wrong-read | 문자열 또는 실패와 시간 |
| 이송·적재 | 품목, source/target tray 및 위치, 로봇·작업자 | 실제 위치 이동; 성공과 기록 성공을 별도로 처리 | 물리 맵, 장부 맵, 이벤트 |
| 대조 및 격리 | 두 맵, 독립 ID 확인 결과 | 승인·보류·재판독·재작업·폐기 | 출하 허용 목록 및 예외 |

확립된 근거: 반도체 마킹의 범위는 bare die부터 패키징/조립 소자까지이며, SEMI T19 자체가 특정 쓰기/읽기 기술을 지정하는 것은 아니다. T23은 제조·검사·조립부터 사용까지 개별 ID를 연결하기 위한 모델이다. E142는 해당 위치 맵을 교환하기 위한 표준이다. 출처: https://store-us.semi.org/products/t01900-semi-t19-specification-for-device-marking ; https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping

마킹 자체의 표면 변화는 ISO/IEC 29158:2025의 Introduction에서 설명하는 DPM의 개념과 정합한다. 이 표면 상태의 모델링은 광학 판독·트레이 추적과 구별한다. 출처: https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso-iec%3A29158%3Aed-2%3Av1%3Aen

### 1.2 최소 입력/출력 계측 사전

다음 표는 제안하는 측정 계약이다. 정답은 생산 판독기가 반환한 값을 복사하는 것이 아니라, 그 판독기와 독립된 참조에서 제공한다. 상대 휘도 이미지와 보정된 반사율, 검증용 조명과 생산 판독용 조명은 동일한 값으로 취급하지 않는다.

| 필드 | 기호와 단위 | 독립 계측 및 보관 |
|---|---|---|
| 개별 정답 ID / 실제 마크 내용 / 목표 마크 내용 | $I_i,M_i,M_i^*$, 문자열 | upstream genealogy, 독립 참조 ID 또는 ECID, 마킹 명령 원본과 별도 복호화/관찰 |
| 소재 및 레시피 | $m,P,f,v,o$, W, Hz, mm/s, 0~1 | 패키지 재료·lot, 마커 로그, 광출력과 스캔 속도·초점 검교정 기록 |
| 명암 반사율 | $R_{max},R_{min},M_D,M_{Ltarget}$, 무차원 또는 % | 반사율 교정 표준물과 검증기 원측정값 |
| 셀 대비, 조절도 | $C_C,C_{MOD}$, 무차원 | ISO 판본, aperture, 파장, 조명 방식과 검증기 설정 보존 |
| 심벌 품질 | $G$, 등급점 | 전체 및 개별 항목 grade, 참조 복호화 여부, 보정 이력 |
| 모듈 크기 | $X,Y$, µm/module | 교정된 광학 길이계, 수평·수직 모듈 중심 간격; 개별 인쇄/마크 폭과 구분 |
| 영상 해상도 | $r_x,r_y$, px/module | 생산 카메라 영상의 실제 grid 간격; raw 영상, ROI, binning, 확대 설정 보관 |
| 판독 방향 | $\theta,\phi,\psi$, degree | 카메라 법선 기울기, 방위각, 면내 회전; fixture/각도계/카메라 자세 보정 |
| 작업 거리 및 조명 | $z$, mm; $\alpha$, degree; $\lambda$, nm; 조도 lx 또는 측정된 복사량 | 카메라–대상 거리, 조사 방향, 파장, 노출 µs, gain, 포커스, 포화 비율 |
| 트레이 ID/레이아웃 | $T,L$, 문자열 | 물리 트레이의 고유 ID, 도면 및 revision |
| 슬롯 | $(c,r)$, 무차원 정수; $(x,y,z)$, mm | chamfer/fiducial, 원점, 좌표축, pitch, 실제 포켓 중심 |
| 판독 시도·이송 사건 | $t,e$, s, 사건 ID | 단조 timestamp, station/reader/handler ID, attempt index, pick/place/ack/commit 결과 |
| 실제 점유/장부/검사 | $A_t(s),B_t(s),O_t(s)$, ID/EMPTY/UNKNOWN 등 | 독립 촬영 또는 물리 참조 대조, MES map revision, 원본 판독 문자열 |
| 산출량 | $N_U,N_W,N_A,N_Q$, 개; 처리시간 s | 실패, 오판독, 오배정, 보류, 승인, 재시도 및 재작업을 별도 집계 |

근거: ISO/IEC 29158:2025의 조명·검증 측정 요건과 기호(§4~5), https://www.iso.org/standard/87123.html ; 공개 미리보기 https://cdn.standards.iteh.ai/samples/87123/95e7f4c6516b436685501fe759e0b8be/ISO-IEC-29158-2025.pdf ; Cognex DataMan 475V 교정 설명(반사율과 픽셀 크기 보정) https://docs.cognex.com/dmst_2520/web/EN/DM475V_Manual/Content/Topics/DM475V/Calibration.htm ; SEMI E142 및 T23 https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain

### 1.3 마크 크기, 영상 각도 및 슬롯 좌표의 계산

**제안(기하학적 정의).** 모듈의 물리 중심 간격 $X,Y$를 µm로, 영상 중심 간격 $d_x,d_y$를 px로 측정한다. 정면 교정에서 물체면 공간 해상도 $a_x,a_y$ (µm/px)를 알면

$$
r_x=X/a_x,\qquad r_y=Y/a_y.
$$

$r_x,r_y$의 단위는 px/module이다. 평면 근사에서 한 축만 $\theta$만큼 기울고 거리가 거의 일정하며 원근 변화가 작을 때 축 방향 투영의 1차 근사는 $r_{tilt}\simeq r_0|\cos\theta|$이다. $\theta=0$은 카메라 광축과 표면 법선이 평행한 정면 판독을 뜻한다. 조명 각 $\alpha$는 여기서는 표면 평면으로부터 정의한다. 기준을 명시하지 않은 각도는 변환하지 않는다. 큰 각도, 원근, 렌즈 왜곡에서는 카메라 교정 행렬 또는 이미지 grid에서 직접 측정한 $r_{min}$을 사용한다. 단순 투영식은 표면 광학 반사 변화를 예측하지 않는다. 표준 근거: https://www.iso.org/standard/87123.html ; https://www.iso.org/standard/80926.html ; https://docs.cognex.com/dmst_2520/web/EN/DM475V_Manual/Content/Topics/DM475V/Calibration.htm

트레이의 규칙적인 배열은 다음처럼 모델링한다.

$$
\mathbf x(c,r)=\mathbf b+Q(\psi_T)
\begin{bmatrix}c\,p_x\\r\,p_y\end{bmatrix},
\quad 0\le c<n_c,\quad 0\le r<n_r.
$$

$\mathbf b$는 첫 슬롯 중심의 물리 좌표(mm), $p_x,p_y$는 축별 피치(mm), $Q$는 2D 회전 행렬, $\psi_T$는 트레이 자세(degree), $n_c,n_r$는 열/행 수이다. 슬롯의 전역 키는 $(T,L,c,r)$이다. 실제 레이아웃이 불규칙하면 CAD/도면의 슬롯 중심 목록을 사용한다. 좌표축 부호, 원점 위치, 면 방향, 인덱스 시작값을 명시하고, fiducial로 좌표계를 맞춘다.

실물 예: Texas Instruments, Package Materials Information, 2026-09-04, Pack Materials-Page 3의 TPS6591104DA2NMA 행에 10 × 24 배열, SPQ 240, 외형 315 × 135.9 mm, P1 12.9 mm, CL 9.15 mm, CW 9 mm가 명목값으로 나온다. 같은 페이지의 그림은 일반적인 6 × 15 예시이므로 해당 부품 행의 10 × 24를 우선한다. P1 값 하나가 양축의 실제 피치를 보증한다고 간주하지 말고 생산 트레이 도면과 독립 실측으로 확인한다. 실물 포켓 공차/개별 슬롯 측정 불확도: not found. 출처: https://www.ti.com/ods/sysadd/pm/symlink/tps65911_pm.pdf (3쪽, TRAY 도면 및 표).

SEMI는 서로 다른 검사/조립 장비의 XY 좌표계 정렬이 중요하다고 설명하며, 2026년 4월 기사에서 비-E142 좌표를 E142 좌표로 매핑하는 하위 표준 제안(문서 7381)을 소개했다. 발행 완료로 해석하지 않는다. 출처: https://www.semi.org/en/standards-watch-2026-apr/major-revision-underway-for-semi-e142

---

## 2. (b) 관련 표준과 지배식

### 2.1 표준의 역할 및 판본

| 표준/자료 | 판본 및 범위 | 시뮬레이터 역할 | URL |
|---|---|---|---|
| ISO/IEC 16022 | 2024, 제3판; Data Matrix symbology | 실제 payload 및 참조 복호화 계약 | https://www.iso.org/standard/80926.html |
| ISO/IEC 15415 | 2024, 제3판; 2D 심벌 품질 | 기본 품질 특성 측정·등급 | https://www.iso.org/standard/76876.html |
| ISO/IEC 29158 | 2025, 제2판; 직접 마킹 품질 | DPM 조명·측정·등급 보고; 2020판 대체 | https://www.iso.org/standard/87123.html |
| ISO/IEC 15426-2 | 2023, 제3판; 2D 검증기 적합성 | 계측기 시험, 교정 참조, 최소 정확도 | https://www.iso.org/standard/82440.html |
| ISO/IEC 15423 | 2009, ISO 페이지에서 withdrawn | 과거 스캐너·디코더 성능 시험 설계 참고만; 현행 규범으로 사용 금지 | https://www.iso.org/standard/51646.html |
| SEMI T19 | T19-0311, 0623 재승인 | 개별 소자 ID 마킹 | https://store-us.semi.org/products/t01900-semi-t19-specification-for-device-marking |
| SEMI T23 | T23-0420 | 단일 소자 추적성, ECID/2D 패키지 마크 | https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain |
| SEMI E142 및 E142.1~.4 | E142-0225 및 포함 하위 표준 | 맵 데이터, XML/SECS-II/웹 서비스/Item Transfer | https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping |
| JCGM 100:2008, 106:2012 | GUM, 불확도 및 적합성 판단 | 계측 예산 및 판정 경계 | https://www.bipm.org/en/web/guest/publications/guides ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM106-2012 |

공개 초록과 일부 미리보기만 접근한 유료 규격은 전체 규범 조항을 모두 검토했다고 주장하지 않는다. 특히 SEMI T19의 정확한 패키지별 최소 모듈 치수와 T19/E142 최신 전문의 필드별 규범 요구사항은 이번 공개 조사에서 not found. 구현 승인 시 정식 판본으로 확인할 필요가 있다.

### 2.2 광학 품질의 정의(표준 기반)

반사율을 0~1의 분율로 표시할 때 일반 2D 심벌 대비(SC)의 정의는

$$
SC=R_{\max}-R_{\min}.
$$

DPM의 셀 대비(CC)와 셀별 모듈 조절도(CMOD)는 ISO/IEC 29158:2025 §8의 공개 인덱스에 나타난 정의에 따라 다음과 같다.

$$
C_C=\frac{M_{Ltarget}-M_D}{M_{Ltarget}},
$$

$$
C_{MOD}(R)=
\begin{cases}
\frac{T_2-R}{T_2-M_D},&R<T_2,\\
\frac{R-T_2}{M_{Ltarget}-T_2},&R\ge T_2.
\end{cases}
$$

- $M_{Ltarget}$: 시험 심벌 grid 중심의 최종 히스토그램에서 밝은 집단 평균 반사 신호.
- $M_D$: 어두운 집단 평균 반사 신호.
- $R$: 해당 셀 반사 신호.
- $T_2$: grid 중심 히스토그램에서 결정한 임계값.
- $SC,C_C,C_{MOD}$는 무차원이다. 백분율 표시 시 100을 곱한다. 밝은 평균 0 또는 분모 0이면 모델에서 invalid measurement로 기록한다.
- $R_{target}$: 교정 기준에 대한 시험 심벌 밝은 요소의 반사율(%; DPM의 minimum reflectance 항목). $C_C$와 달리 절대적 반사 신호가 부족한지 평가하는 데 필요하다.

출처: ISO/IEC 15415:2024 공개 표준 설명 https://www.iso.org/standard/76876.html ; 기호 및 등급 설명 미리보기 https://ecommerce.sist.si/catalog/standards/iso/3dc999f9-78a5-491b-abb2-4894d58907c5/iso-iec-15415-2024 ; ISO/IEC 29158:2025 §4.1, §5 및 §8 식 (1), (2) 공개 미리보기 https://cdn.standards.iteh.ai/samples/87123/95e7f4c6516b436685501fe759e0b8be/ISO-IEC-29158-2025.pdf ; https://www.standards.iteh.ai/catalog/standards/iso/c13642b8-21cd-495d-85b8-a155eb111424/iso-iec-29158-2025 (검색 인덱스로 §8 식 확인, 전체 페이지 직접 재열람은 실패).

참조 복호화, CM, FPD, ANU(축별 비균일도), GNU(grid 비균일도), UEC(남은 오류정정 여유), MR($R_{target}$)의 개별 등급을 저장한다. 일반적으로 단일 심벌의 종합 등급은 적용 항목 중 최저 등급에 제한된다. 다중 영상·조명에 대한 종합 보고 및 연속 등급의 세부 규칙은 판본에 따른 실제 검증기 구현에 위임한다. DPM 2025에서 print growth를 종합 등급에 포함하지 않으며, 2025판은 이전 판의 반올림 방식을 내림으로 바꾸었다. 출처: https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso-iec%3A29158%3Aed-2%3Av1%3Aen ; https://cdn.standards.iteh.ai/samples/87123/95e7f4c6516b436685501fe759e0b8be/ISO-IEC-29158-2025.pdf ; KEYENCE 기술 설명(판본 차이와 항목 비교) https://www.keyence.co.jp/ss/products/autoid/codereader/principles2d-standard.jsp

실제 공정은 생산 판독기와 독립 검증기의 측정 조건이 달라질 수 있다. 검증 등급은 생산 판독기의 확률 그 자체가 아니다. 표준의 목적과 이 구별의 실험 반례: https://www.iso.org/standard/76876.html ; https://doi.org/10.1177/08927057241251826

### 2.3 판독 실패와 오판독의 축약 확률 모델

**제안: 먼저 단순한 조건별 빈도표, 데이터가 충분해지면 이항 로짓 또는 계층 로짓.** 표준이 특정 로짓식을 규정하는 것이 아니다. 공정 제어에 필요한 변수가 바뀌면 실측 보정을 통해 모델을 갱신한다.

각 읽기 사건 $e$에서 실제로 부여된 마크 문자열 $M_i$에 대해 판독 결과 $Y_e$는 다음 세 값 중 하나이다.

- $Y_e=\bot$: 판독 실패(no-read, timeout 포함).
- $Y_e=M_i$: 실제 마크 내용의 정확한 복호화.
- $Y_e\notin\{\bot,M_i\}$: 실제 마크에 대한 잘못된 복호화.

마크 자체가 정답 품목 ID $I_i$와 다르면 올바른 복호화도 identity 오류를 낳는다. 따라서 $I_i$, $M_i$, $Y_e$를 분리한다. 독립 실측 없이 $M_i$를 알고 있다고 가정하지 않는다.

$$
q_U(\mathbf z)=P(Y_e=\bot\mid\mathbf z),\quad
q_W(\mathbf z)=P(Y_e\ne M_i\mid Y_e\ne\bot,\mathbf z).
$$

$$
P(U)=q_U,\quad
P(W)=(1-q_U)q_W,\quad
P(C)=(1-q_U)(1-q_W).
$$

$\mathbf z$는 관측 특성 벡터이며, 모든 확률은 시도당 무차원이다. 예시 축약식:

$$
\begin{aligned}
\operatorname{logit}(q_U)&=\beta_0+\beta_C(1-C_C)
+\beta_R(1-R_{target,f})\\
&\quad+\beta_X\log(r_*/r_{min})
+\beta_\theta (1-|\cos\theta|)
+\beta_B b+\beta_D d+\gamma_{\ell}+\gamma_m+u_i,\\
q_U&=\frac{1}{1+\exp(-\operatorname{logit}(q_U))}.
\end{aligned}
$$

| 기호 | 의미 / 단위 |
|---|---|
| $R_{target,f}$ | $R_{target}/100$; 밝은 셀의 보정 반사율 분율 |
| $r_{min}$ | 투영된 두 축 중 작은 모듈 해상도(px/module) |
| $r_*$ | 사전에 정한 기준 해상도(px/module), 비율의 무차원화를 위해 필요; 보정값 아님 |
| $\theta$ | 카메라 광축 기울기(degree, 삼각함수 계산 시 rad로 변환) |
| $b$ | blur 길이/module pitch 등 무차원 특성, 원영상에서 독립 측정 |
| $d$ | finder/quiet zone 손상 특성 또는 불량 모듈 분율(무차원, 표준 FPD grade와 혼동하지 않음) |
| $\gamma_{\ell},\gamma_m$ | 조명/재료/판독기 설정별 효과(무차원 log-odds) |
| $u_i$ | 품목·로트의 반복 관측 상관을 반영하는 효과(무차원 log-odds); 필요하면 lot 효과 추가 |
| $\beta_0,\ldots,\beta_D$ | 로그 오즈 계수; 위 변환을 쓰면 무차원 |
| $\mathbf z$ | 위 계측된 특성 및 스캐너/버전, recipe, 파장, 노출, aperture 등 |

$r_{min}\le 0$, FOV 밖, 초점/설정 오류, 참조 데이터 누락은 회귀식에 무리하게 넣지 말고 별도 불능·OOD 상태로 처리한다. 위 모델의 각도 항은 대칭적이고 단조적인 간단한 근사에 불과하다. 특정 DPM 조명에서는 반사 특성이 비단조적이므로 각도×조명 상호작용 또는 표 기반 모델로 대체할 수 있다. 관련 실험 근거: Matuszczyk & Weichert, 2023, Sensors, https://doi.org/10.3390/s23031619 ; Karrach & Pivarčiová, 2021, Journal of Imaging, https://doi.org/10.3390/jimaging7090163 ; ISO/IEC 29158:2025 Introduction https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso-iec%3A29158%3Aed-2%3Av1%3Aen

조건별 빈도 추정:

$$
\hat q_U=n_U/n_A,\qquad
\hat q_W=n_W/(n_A-n_U).
$$

$n_A$는 유효하게 계획·실행된 판독 시도 수, $n_U$는 no-read 수, $n_W$는 실제 마크와 다른 비공백 출력 수이다. 분모 0이면 null/not estimable로 기록한다. 판독기 자체의 오복호화를 보정할 때 품목·슬롯 대조의 오배정 사건을 분자에 넣지 않는다.

고정 조건에서 독립 Bernoulli라면 binomial 모형을 쓸 수 있으며, 희귀 오류의 구간은 정확 이항 신뢰구간을 사용한다. 출처: NIST/SEMATECH e-Handbook, https://itl.nist.gov/div898/handbook/prc/section2/prc241.htm ; NIST Dataplot, https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm

**재시도.** 시도 $j$의 실패가 이전 실패 이력과 공통 잠재 상태에 조건부로 주어질 때, 순차적으로 모두 실패할 확률은 조건부 확률의 곱이다.

$$
P(U_1,\ldots,U_k)=\prod_{j=1}^{k}P(U_j\mid U_1,\ldots,U_{j-1},\mathbf z_{1:j}).
$$

모든 시도가 동일한 독립 실패확률 $q$일 때만 $q^k$로 축약된다. 같은 표면 손상·같은 조명·같은 영상이면 독립이라고 단정하지 않는다. 시뮬레이터에서는 동일 품목의 품질 잠재값을 유지하고 실제 조명 변경 및 재촬영만 새로운 읽기 사건을 생성한다. 독립적인 조건별 재시도 계수: not found.

### 2.4 시간 이산화 및 마킹 상태 생성

틱 크기 $\Delta t$는 엔진 공통 시간 단위(s)이다. 한 번의 mark/read/place에 필요한 실제 duration(s)을 장비 로그로 측정해 사건 완료를 큐에 등록한다. 한 번의 읽기 명령을 여러 틱으로 잘게 나눴다고 독립 실패 사건을 여러 번 생성하면 안 된다.

실시간으로 발생하는 고장 모드에 일정 hazard $\lambda$ (s$^{-1}$)를 가정할 근거가 있을 때의 수학적 변환:

$$
P(\mathrm{event\ in}\ \Delta t)=1-e^{-\lambda\Delta t}.
$$

반면 pick/place와 read 실패는 시도당 확률로 유지한다. 단순한 표면 열입력 surrogate가 필요할 경우 레이저 평균출력 $P$ (W), 이동 속도 $v$ (mm/s), 펄스 빈도 $f$ (Hz), spot 지름 $d_L$ (mm)의 함수로 선에너지 $P/v$ (J/mm), 펄스 에너지 $P/f$ (J/pulse), 펄스 간 거리 $v/f$ (mm)를 사용할 수 있다. $P$가 해당 펄스열의 평균출력이라는 조건이 필요하다. 흡수율, 재료 변화, 초점 및 열이력 없이 이 변수들을 대비로 변환하는 것은 불가능하므로 생산 소재의 DOE에서 실제 대비·최소 반사율·손상·모듈 크기를 반응값으로 측정한다. 제안된 축약형이며 장비별 재료 상수는 not found. 관련 조건별 실험 근거: https://doi.org/10.1177/08927057241251826 ; https://doi.org/10.1109/EPTC.2018.8654347

### 2.5 트레이 identity continuity의 결정론적 핵심

**제안.** 실제 품목 집합 $\mathcal I$, 모든 위치 집합 $\mathcal S$ (tray slot, robot gripper, buffer, scrap, quarantine 등), 시간 $t$를 정의한다.

$$
A_t(s)\in\mathcal I\cup\{\varnothing\},\qquad
B_t(s)\in\mathcal I\cup\{\varnothing,?\}.
$$

- $A_t$: 시뮬레이터 내부 물리 정답(실제 위치).
- $B_t$: 운영 시스템이 주장하는 위치/식별 장부. '?'는 불명이다.
- $O_t$: 판독/점유 센서/독립 참조를 통한 관측. 관측이 없는 상태와 빈 슬롯을 구분한다.
- $I_i$: immutable 품목 identity. $M_i$: 실제 마크 문자열, 변경·재마킹에 따라 달라질 수 있다.
- 모든 상태에서 물리 품목은 하나의 실제 위치에만 존재해야 한다. source removal과 target insertion, 이동 중 gripper 상태를 사용해 수량과 ID를 보존한다.

정상 이동 $e=(s,d,i)$의 예:

$$
A_{t+}(s)=\varnothing,\quad A_{t+}(d)=i,
$$

$$
B_{t+}(s)=\varnothing,\quad B_{t+}(d)=i.
$$

이는 $A_t(s)=i$, $A_t(d)=\varnothing$이며 실제 이동과 장부 갱신이 모두 성공했을 때만 적용한다. 장부 기록은 독립적으로 성공/실패할 수 있다. 실제로는 $d'\ne d$에 들어갔으나 장부는 $d$라고 주장하거나, 실제 목적지는 맞지만 좌표 변환 또는 기록 오류로 $B$만 어긋날 수도 있다. 원장에는 의도한 이동, 실제 이동, 관측, 장부 commit을 별개 필드로 유지한다.

단일 패키지 흐름에 대한 제안된 보존 불변식:

$$
\sum_{s\in\mathcal S}{\bf1}\{A_t(s)=i\}=1
\quad(i\in\mathcal I_{\rm active}).
$$

생성·분할·결합·폐기는 lifecycle 사건으로 별도 처리한다. 멀티다이에서 위 등식은 die와 package의 부모-자식 관계까지 표현하지 못하므로 별도의 genealogy 그래프를 쓴다.

근거: E142가 TransferMap, DeviceIdMap, BinCodeMap 및 DeviceDataMap을 구분하는 맵 데이터 체계를 제공한다. SEMI, Dave Huntley의 2024-02-22 Backend Standards Webinar, 'SEMI E142: Single Device Traceability (SDT) in Assembly' 및 'SEMI E142: SPECIFICATION FOR SUBSTRATE MAPPING' 슬라이드; https://www.semi.org/sites/semi.org/files/2024-02/SEMI%20Backend%20Standards%20Webinar%202024Feb22_final.pdf ; E142 본문 판매 페이지 https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; Critical Manufacturing의 E142 기반 MES 문서 https://help.criticalmanufacturing.com/userguide/business-data/substrate-map/

**좌표 불확실성 기반 배정.** 독립 위치 측정 $\mathbf z_i$ (mm)와 후보 슬롯 $\mathbf x_s$ (mm)에 대해 단순한 최근접 배정은

$$
s^*=\arg\min_{s\in\mathcal S_{\rm tray}}
\|\mathbf z_i-\mathbf x_s\|_2.
$$

실제 구현은 검교정된 공분산 $\Sigma$ (mm$^2$) 및 배정 gate를 사용하여 $D_s^2=(\mathbf z_i-\mathbf x_s)^\top\Sigma^{-1}(\mathbf z_i-\mathbf x_s)$가 허용 범위인 후보만 인정할 수 있다. 다중 객체일 때는 1:1 제약과 미배정 상태를 두어 충돌하는 관측을 모두 하나의 슬롯에 매핑하지 않는다. 최근접 후보가 불확실하거나 다중 후보이면 UNKNOWN/보류 처리한다.

가우스 위치 오차를 추가로 가정하는 경우에만, 내부 직교 격자에서 축별 분산 $\sigma_x^2,\sigma_y^2$ (mm$^2$), 편향 0, 독립 정규 오차, 최근접 배정 및 정확한 기준 좌표일 때

$$
P(\mathrm{correct\ nearest\ slot})=
[2\Phi(p_x/(2\sigma_x))-1]\,
[2\Phi(p_y/(2\sigma_y))-1].
$$

$\Phi$는 표준 정규 누적분포, $p_x,p_y$는 피치(mm), $\sigma_x,\sigma_y$는 표준편차(mm)이다. 이 식은 카메라 위치 분류 오류의 기하학적 근사이지 로봇의 물리 오적재 확률이 아니다. 가장자리, 가림, systematic orientation 오류, 두 품목이 서로 뒤바뀐 경우에는 적용되지 않는다. 양산 트레이의 독립 실측 $\sigma_x,\sigma_y$ 및 bias: not found. 좌표계 변환의 실무 근거: https://www.semi.org/en/standards-watch-2026-apr/major-revision-underway-for-semi-e142 ; 불확도 전파의 근거: https://doi.org/10.59161/JCGM100-2008E

### 2.6 이동 오류와 대조 지표

이동 유형 $h$를 자동 handler, 수동, tray exchange, 재작업 등으로 분리하고, 실측할 사건 분류를 제안한다.

$$
p_{\mathrm{move}}(k\mid h,\mathbf w)
=\frac{n_{h,k}}{\sum_k n_{h,k}}
$$

$k$는 정상, 잘못된 슬롯 적재, 누락/drop, 장부만 오류, 물리·장부 동시 오류, 확인불능 등 상호 배타적인 이동 사건 범주로 정의한다. $\mathbf w$는 이동 장비·좌표계·트레이·작업자·시간대·정렬 정보이다. $n_{h,k}$는 분류된 사건의 수; 미분류/불능을 분모에서 몰래 버리지 않는다. 트레이가 통째로 회전하거나 바뀌는 사건은 한 번의 공통원인 전이로 처리한다. 슬롯별 독립 확률로 나누면 같은 원인의 집단 오류를 재현하지 못한다.

운영 KPI(제안 정의):

| 지표 | 식 | 단위/분모 |
|---|---|---|
| 첫 시도 no-read rate | $100n_{U,1}/N_{1}$ | %, 첫 판독을 요구한 실행된 품목 수 |
| 전체 시도 no-read rate | $100n_U/n_A$ | %, 유효 시도 수 |
| decoder wrong rate | $100n_W/n_A$ | %, 유효 시도 수; 비공백 조건부 값 별도 |
| mark identity mismatch | $100\sum_i{\bf1}(M_i\ne I_i)/N_{\rm mark,audit}$ | %, 실제 마크 내용을 독립 확인한 품목; 미확인 수 별도 |
| 실제 배치 오류율 | $100n_{\rm physical\ misplaced}/N_{\rm moves,audit}$ | %, 독립 감사한 물리 이동 사건 수 |
| 잘못된 슬롯 배정률 | $100n_{\rm wrong\ slot}/N_{\rm occupied}$ | %, 참조 실제 점유 슬롯 수 |
| 누락률 | $100n_{\rm missing}/N_{\rm occupied}$ | %, 실제 점유 슬롯 수 |
| 가짜 점유율 | $100n_{\rm phantom}/N_{\rm empty}$ | %, 실제 빈 슬롯 수 |
| 대조 완료율 | $100n_{\rm matched}/N_{\rm expected}$ | %, 대조 요구 품목 수 |
| identity escape | $100n_{\rm wrongly\ released}/N_{\rm released}$ | %, 출하 승인 품목 수; ppm이면 $10^6$ 곱 |
| tray all-correct | $100n_{\rm clean\ trays}/N_{\rm audited\ trays}$ | %, 전 슬롯 독립 대조가 끝난 트레이 수 |

슬롯 분류는 실제 점유 슬롯에서 $B=A$이면 match, $B=\varnothing$이면 missing, $B=?$이면 unknown, 다른 ID이면 wrong-slot; 실제 빈 슬롯에서 기록 ID가 존재하면 phantom으로 정의한다. unknown과 missing을 별개로 보관한다. 중복 ID는 장부에 동일 ID가 나타나는 추가 횟수로 별도 기록하며, 슬롯 오류 합계에 단순 중복 가산하지 않는다. 대조 감사 범위를 명시하며 실제 위치가 참조 계획 위치와 일치하는지, 장부가 실제 위치와 일치하는지 둘 다 따로 계산한다. 추적성 데이터 구조 근거: https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping

예: 실제 A,B가 슬롯 1,2에서 서로 바뀌고 장부가 원래 순서를 유지하면 코드 두 개를 모두 정확히 읽어도 기록 맵이 갱신되지 않는 한 슬롯 오류는 두 건이다. 반대로 품목 하나를 no-read 했더라도 물리 이력과 독립 참조로 identity가 보존될 수 있다. 이 예는 수학적 구성 사례이다.

---

## 3. (c) 공개 계수·수치 범위, 측정 조건과 유효 범위

### 3.1 수치의 종류를 구별할 것

규격의 grade 경계는 광학 지표에 대한 등급 함수의 기준이지 확률 회귀계수가 아니다. 연구 논문의 reader 성능은 그 시험 조건에서의 관측 분율이지 양산 장비의 범용 상수가 아니다. 설비 명목 사양은 측정 불확도를 포함한 실험적 운전 한계가 아니다.

| 구분 | 공개 수치 또는 결과 | 실험/계측 조건과 해석 | 출처 |
|---|---|---|---|
| 과거 DPM 대비 등급 | CC 30%, 25%, 20%, 15%가 각각 4,3,2,1 경계(2011 정수 등급 설명) | 구판의 기준점. 최신 연속 grade 및 내림 규칙과 혼동 금지 | KEYENCE https://www.keyence.co.jp/ss/products/autoid/codereader/principles2d-standard.jsp |
| DPM minimum reflectance 기준 예 | 2020 이후 제조사 설명의 기준점: 0%→0, 5%→1.5, 10%→2.5, 15%→3.5, 20% 이상→4 | 밝은 셀 반사율; 응용별 acceptance와 구별. 정확한 2025 전체 grading table은 정식 판본 확인 필요 | KEYENCE 동일 URL https://www.keyence.co.jp/ss/products/autoid/codereader/principles2d-standard.jsp |
| 시험용 Data Matrix module 크기 | 0.10~0.50 mm, 0.05 mm 간격 | ISO/IEC 15423:2009 과거 시험차트 7의 명목 크기, 현행 반도체 최소 규격 아님; ISO 공식 페이지 withdrawn | https://www.iteh.us/catalog/standards/cen/e0bf8f99-585b-4173-a6e0-dacd5a502169/en-iso-iec-15423-2010 ; https://www.iso.org/standard/51646.html |
| 폴리머 3D 프린팅 DPM 촬영 거리/각 | 30~100 mm, -30°~+30° | 흰색 SLS 부품, 연구에서 정의한 정면 0°, 다양한 조명; 카메라 CMOS BSI 3264×2448, 픽셀 약 1.409 µm. 반도체 DPM의 보증 각도가 아님 | Matuszczyk & Weichert 2023, Sensors §4 https://doi.org/10.3390/s23031619 |
| PBT/GF 레이저 DOE | 15~19 W, 15~30 kHz, 1000~3000 mm/s, overlap 0~30% | PBT-GF30 FR(17), 특정 마커, Table 2. 시험점 범위이며 연속구간의 허용 보증 아님 | Sales-Contini et al. 2025 https://doi.org/10.1177/08927057241251826 |
| Data Matrix 표면 코드 샘플 | 4.0(A), 0.0(F)도 해당 연구 검증기로 복호화 성공 | 위 소재의 시편, REA VeriCube, ISO/IEC 29158:2020, Table 5 / Results | https://doi.org/10.1177/08927057241251826 |
| 공개 DPM 성적서 예 | X=498 µm, Y=499 µm; CC=84.2%, grade=2.8 | Axicon Camera Verifier, 2026-03-05, 아래 §4.1 참조. 표본 1개 | https://axicon.com/assets/example/example-report-ACV-DPM-code.pdf |
| 금속 레이저 DPM 인식 | 35개 산업 시편 중 방법 M1~M4의 성공 19,18,34,33건 | 동일 연구 데이터셋에서 알고리즘 변경; 순수 양산 패키지 error rate 아님 | Karrach & Pivarčiová 2021, Journal of Imaging, Table 2 https://doi.org/10.3390/jimaging7090163 |
| 반도체 패키지 소재 실제 연구 | 마킹 깊이, FOV 대비 글자 크기, EMC wax stain, 몰드 표면 거칠기 등이 관련 요인으로 보고됨 | Lim Ming Siong & Chai Yuan Tat, 2018, IEEE 20th EPTC, pp. 652–656. 공개 초록만 확인; 숫자·실험 원자료 not found | https://doi.org/10.1109/EPTC.2018.8654347 ; https://hero.epa.gov/reference/8613863/ |

판본 차이 주의: KEYENCE의 2020/2025 설명에서는 CC=22.3% 예에 대해 2020년 판 2.5, 2025년 판 2.4의 차이를 제시한다. 따라서 과거 정수 등급 threshold를 그대로 최신 등급 함수로 쓰지 않는다. 출처: https://www.keyence.co.jp/ss/products/autoid/codereader/principles2d-standard.jsp ; ISO 발행기관의 2025 개정 공개 설명 https://www.iso.org/standard/87123.html

### 3.2 직접 필요한 독립 계수의 발견 여부

| 계수 | 의미와 단위 | 결과 |
|---|---|---|
| $\beta_0,\beta_C,\beta_R,\beta_X,\beta_\theta,\beta_B,\beta_D$ | 실제 반도체 DPM의 판독 실패 로짓계수(log-odds) | not found |
| $\gamma_\ell,\gamma_m,\mathrm{Var}(u_i)$ | 독립 조명/재료/lot/reader 효과 | not found |
| $q_W$ | 실제 마크의 잘못된 복호화 확률/비공백 시도 | not found (시도별 정답 비교와 명시적 no-read/false-decode 분해 필요) |
| $p_{\rm mark}$ | 실제 ID와 다른 내용을 새기는 확률/마킹 작업 | not found |
| $p_{\rm misplace},p_{\rm swap},p_{\rm missing}$ | 트레이 이동 오류 확률/실제 감사한 이동 사건 | not found |
| $p_{\rm record}$ | 장부 commit/좌표 매핑 오류 확률/기록 사건 | not found |
| $\sigma_x,\sigma_y,\Sigma$ | 실제 트레이 위치 오차 표준편차 mm 및 공분산 mm² | not found |
| $\lambda_{\rm damage}$ | 마크 열화율 s⁻¹ 또는 시간 기반 열화 계수 | not found |
| $p_{\rm retry\mid history}$ | 동일 품목 재시도 조건부 실패 확률 | not found |
| $u_{\rm grade},u_X,u_\theta$ | 개별 성적서의 등급점/µm/degree 표준불확도 | not found |

검색한 표준 및 독립 실험 출처: https://www.iso.org/standard/87123.html ; https://www.iso.org/standard/82440.html ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; https://doi.org/10.1109/EPTC.2018.8654347 ; https://doi.org/10.1177/08927057241251826 ; https://doi.org/10.3390/jimaging7090163 ; https://doi.org/10.3390/s23031619

위 표를 프로젝트의 데이터 결손 레지스트리로 삼는다. not found를 0으로 넣거나, 공개 실험에서 계산된 값에 '독립 검증됨'을 부여하지 않는다. 연구용 fault injection에서 임의 오류율을 설정할 수는 있지만 synthetic scenario 값이라고 표시하고 실제 장비 예측에는 사용하지 않는다.

### 3.3 운영 영역과 실패 영역

**제안하는 운전 영역 정의**는 수치 하나가 아니라 보정 실험 설계와 장비 설정의 조합이다.

$$
\Omega_{\rm cal}=\{(m,\text{reader},\text{firmware},\ell,
C_C,R_{target},r_x,r_y,\theta,\phi,z,\text{focus},\text{damage}) :
\text{검증된 조건 조합}\}.
$$

명시된 연속 구간의 모든 조합이 실험된 것은 아닐 수 있으므로 실험점/실험 그룹의 지원 영역 및 교호작용을 사용한다. 새 reader 또는 소재는 수치가 같아도 새 범주로 처리한다.

| 영역 경계 | 실패 또는 위험 | 모델 조치 |
|---|---|---|
| 모듈 영상 해상도 부족 / 초점·blur 변화 | 셀별 정보 손실 | 실측 경계 밖 OOD, 새 광학 보정 |
| 경면 반사 / 조명 조건 변경 | 대비 및 polarity 변화, 포화 | 조명별 모델; angle 단조 가정 해제 |
| finder/quiet zone 가림, 마크 훼손 | code detection 자체 실패 | 별도 detector 상태, 보정 데이터 수집 |
| 패키지 곡면, multiple DPM, 문자가 섞인 표면 | 평면 기하 및 ROI 가정 붕괴 | 별도 프로파일 또는 실제 영상 모델 |
| ID 중복·미마킹·다른 payload | 광학 복호화 성공도 identity 실패 | mark identity 대조, 격리 |
| 트레이 회전·mirror·다른 layout | 공통원인의 집단 오배정 | tray transform 검증, 한 사건으로 주입 |
| 수동 재배열·비원자적 MES 업데이트·전원 재시작 | 물리/장부 불일치 | event ID, idempotency, map revision, 재대조 |
| 멀티다이·split/merge | 1:1 품목 보존식 부적합 | 계층 genealogy·생성/소비 이벤트 |

경면 반사 및 조명 특성 근거: ISO/IEC 29158:2025 Introduction 및 §5 https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso-iec%3A29158%3Aed-2%3Av1%3Aen ; 실제 코드 검출 조건: Karrach & Pivarčiová 2021 §3~4 https://doi.org/10.3390/jimaging7090163 ; 좌표 및 데이터 표준 근거: https://www.semi.org/en/standards-watch-2026-apr/major-revision-underway-for-semi-e142 ; https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain

패키지별 보증 가능한 최소 대비, 최소 px/module, 최대 판독각, 허용 트레이 오차의 공통 범위: not found. 위 논문의 실험 범위는 다른 장비·다른 소재에 대한 유효 영역으로 확대하지 않는다.

---

## 4. (d) 공개 검증 성적서 및 트레이 대조 자료

### 4.1 실제 검증 성적서 — Axicon 2026

**실무 계측 증거(장비 공급자의 공개 예시).** Axicon Auto ID Limited, Verification Report, 2026-03-05. 문서 1쪽의 보고서 헤더와 ISO Parameter 표를 직접 열어 확인했다. 출처: https://axicon.com/assets/example/example-report-ACV-DPM-code.pdf

| 측정 항목 | 공개 보고서 값 |
|---|---:|
| 심벌 | Data Matrix ECC 200, 14×14 |
| 실제 보고 payload | ABCD1234 |
| 결과 | DPM 2.8/10/660/45Q (B), pass; 해당 예시 acceptance 1.5 이상 |
| X, Y 모듈 크기 | 498, 499 µm |
| 평균 dark / light | 12.1% / 76.4% |
| Cell contrast | 84.2%, grade 4.0 |
| Minimum reflectance Rtarget | 11.6%, grade 2.8 |
| Axial non-uniformity | 0.3%, grade 4.0 |
| Grid non-uniformity | 5.1%, grade 4.0 |
| Cell modulation, fixed pattern damage, decode | 각각 4.0 |
| UEC | 100.0%, grade 4.0 |
| Contrast uniformity | 62.6% |
| user calibration date | 2026-03-04 |
| 계측기 및 버전 | Axicon Camera Verifier, 소프트웨어 9.0.0, S/N 1559F |

여기서 $100(76.4-12.1)/76.4\approx84.16\%$로 CC의 보고값과 반올림 수준에서 일치한다(위 공개 성적서 수치로 계산). 그러나 minimum reflectance 11.6%는 밝은 평균 76.4%와 동일한 관측량이 아니며 임의 교환하지 않는다. Grade는 minimum reflectance 때문에 제한되었다. 기기 제조사가 발행한 예시이며 패키지 마킹의 독립 재현 실험은 아니다. 보고서의 구체적 ISO 판본, 소재, 독립 정답 시험, 반복 원영상, 교정성적서 및 표준불확도: not found. 공개 PDF에는 추출된 수치와 표가 있으나 스크린샷 재요청은 도구 오류로 실패했다.

이 성적서는 품질 API 입력 및 등급 결과 연결의 참조 fixture로 사용하고, 실제 반도체의 판독 확률 보정 데이터로 사용하지 않는다.

### 4.2 독립 논문의 verifier 등급 실험 — Sales-Contini et al.

Rita de Cássia Mendonça Sales-Contini, João Pedro Costa, Arnaldo MG Pinto, Francisco JG Silva, Isabel M Pinto, Vitor FC Sousa, 2025(온라인 2024-04-26), Journal of Thermoplastic Composite Materials 38(1), 'Quality improvement of Nd: YAG laser marked DMC and QR codes on the surface of PBT/glass fiber composites by DOE methodology'. 출처: https://journals.sagepub.com/doi/10.1177/08927057241251826

실험 소재는 motorcycle instrument cluster의 PBT/GF30이다. 반도체 epoxy mold compound가 아니다. 논문 Experimental procedure / Laser marking equipment, Table 2, Table 4, Table 5와 Results §3의 서술을 확인하였다. Rofin Coherent Power Line F20 레이저(기술 설명의 파장 1065±5 nm, nominal 20 W), REA VeriCube verifier, ISO/IEC 29158:2020 사용을 명시한다. 논문 표의 시험 펄스 빈도 최저 15 kHz와 장비 사양 설명의 20~80 kHz가 불일치하므로 재현 전에 원자료·장비 설정을 확인해야 한다.

| Table 5의 사례 | 전력 W | 빈도 kHz | 속도 mm/s | overlap % | 실제 등급/복호화 |
|---|---:|---:|---:|---:|---|
| sample 63 | 19 | 30 | 1000 | 30 | DMC 4.0, 모든 품질 특성 A |
| sample 37 | 17 | 25 | 3000 | 15 | DMC 0.0; reflectance 4%, CM 2.0, FPD 3.0; 복호화 성공 |

논문의 Results는 F 등급까지도 모두 복호화가 가능했다고 보고한다. 이는 **grade 0 = 언제나 no-read**라는 명제를 반박하지만, 산업용 생산 판독기의 failure rate를 알려 주지는 않는다. CC/CM/FPD의 효과는 Figures 6~9 및 통계 분석 표에 표시된다. Table 5는 이미지 표로 제시되고, 두 사례의 값은 본문에도 명시된다. 개별 전체 표본의 기계판독 가능한 XLS/CSV, raw frames, 각도별 반복 판독 confusion matrix, 계측기 독립 표준불확도 및 교정 기록: not found. 출처: https://doi.org/10.1177/08927057241251826

### 4.3 공개 판독 영상과 분모가 있는 성공 수 — Karrach & Pivarčiová

Ladislav Karrach, Elena Pivarčiová, 2021, Journal of Imaging 7(9), 163, 'Comparative Study of Data Matrix Codes Localization and Recognition Methods'. DOI https://doi.org/10.3390/jimaging7090163 ; 출판사 본문 https://www.mdpi.com/2313-433x/7/9/163 ; 공개 보충 데이터 ZIP 안내 https://www.mdpi.com/article/10.3390/jimaging7090163/s1

위 논문 §3 Results, Figure 19, Tables 2~4에는 동일한 111개 코드(합성 21, 인터넷 이미지 55, 산업용 금속 레이저 마크 35)에서의 recognition 결과가 실려 있다. 다음은 그중 산업 부분의 성공 수에서 산출한 미인식률이다. 산업용 35개 표본은 반도체 패키지와 동일한 재료·형상·공정이 아니다.

| 디코딩/검출 방법 | 산업 표본 성공/35 | 미인식률(계산, %) | 전체 성공/111 |
|---|---:|---:|---:|
| libdmtx | 28 | 20.00 | 96 |
| M1 | 19 | 45.71 | 88 |
| M2 | 18 | 48.57 | 82 |
| M3 | 34 | 2.86 | 110 |
| M4 | 33 | 5.71 | 109 |

이 표는 논문 Table 2의 수를 분모로 계산했다. 관측 방법 간 산업 부분의 미인식률은 2.86~48.57%이지만 이는 동일 시편을 여러 방법으로 판독한 결과의 범위이며 양산 불량률 분포나 회귀계수 범위가 아니다. Table 4는 영상 스케일을 바꾼 재판독 비교를 제공한다. 따라서 판독 방법/전처리 및 반복 시도에 따라 결과가 달라질 수 있다. 개별 이미지에 대응하는 검증기 grade, 물리 대비·모듈 µm·각도·불확도 및 slot reconciliation label: not found. 보충 ZIP 안내와 원문 표는 확인했으나 이번 조사에서 ZIP 실제 다운로드 및 전수 재판독은 수행하지 않았다.

### 4.4 조명·거리·각도 범위를 명시한 인접 연구

Daniel Matuszczyk, Frank Weichert, 2023, Sensors 23(3), 1619, 'Reading Direct-Part Marking Data Matrix Code in the Context of Polymer-Based Additive Manufacturing'. DOI https://doi.org/10.3390/s23031619 ; https://www.mdpi.com/1424-8220/23/3/1619 ; https://pubmed.ncbi.nlm.nih.gov/36772663/

흰색 SLS 프린팅 부품의 입체 DPM에 대해 204개 이미지/299개 코드, 카메라 거리 3~10 cm, 각도 -30°~30°, 직접광·주변광을 변화시켰다(§4 Results). Table 2의 논문 보고 precision 평균은 제안 인코더 85.99%, 비교 DBR 18.08%이며, 저자도 비교기가 해당 SLS 용도에 맞지 않아 비교가 공정하지 않음을 명시한다. precision은 논문 정의상 $TP/(TP+FP)$이며 시도당 no-read rate와 동일하지 않다. 논문의 초록·토론에는 서로 다른 집계값이 있으므로 Table 2의 값으로 한정한다. 공개 각도별 원시 confusion counts, 검증기 grade와 연결된 개별 영상 데이터, 계측 불확도: not found. 논문의 Data Availability Statement는 Not applicable이다. 웹 도구에서 출판사/PMC 직접 재열람에 일부 차단이 있었으나 출판사 인덱스 본문, 표 및 PubMed 서지에서 확인한 값으로 제한했다.

### 4.5 실제 반도체 패키지 직접 관련 연구

Lim Ming Siong, Chai Yuan Tat, 2018, 20th IEEE Electronics Packaging Technology Conference (EPTC), pp. 652–656, 'Effect of the laser parameters, epoxy mold compound properties and mold tool surface finishing on mark legibility of encapsulated IC package'. DOI https://doi.org/10.1109/EPTC.2018.8654347 ; EPA HERO 서지와 초록 https://hero.epa.gov/reference/8613863/

반도체 몰딩 패키지 자체의 가독성을 다루므로 소재 전이의 주된 근거 후보이다. 초록에서 마크 깊이와 FOV 대비 크기, EMC의 표면 얼룩 및 몰드 툴 표면 거칠기의 중요성을 확인했다. 다만 공개 원문 전체, Data Matrix 품질의 개별 실측치, 명암 반사율/각도별 표, 불확도, 양산 코드 판독률의 분자·분모는 not found. 그러므로 문헌의 제목/초록이 반도체에 직접 관련된다고 해서 계수를 가져올 수는 없다.

### 4.6 트레이 reconciliation의 공개 자료

| 자료 | 확인 위치와 내용 | 증거 수준 |
|---|---|---|
| Dave Huntley, 2005, SEMICON West STEP E142 proceedings, 'E142 Map and Process Examples' | 'Transfer Map' 슬라이드: Wafer1의 (20,12)→RS_Strip2의 (2,2) 같은 from/to 좌표 예제, 그리고 DeviceId Map 및 관련 프로세스 도해. https://dom.semi.org/web/wstandards.nsf/B9BD0BD318DA311388257081007718E4/%24file/STEPE142Proceedings.pdf | 교육용 맵 예제; 실제 트레이 독립 감사 아님 |
| Dave Huntley, 2024, SEMI Backend Standards Webinar | 'SEMI E142: Single Device Traceability (SDT) in Assembly', 'SEMI E142: SPECIFICATION FOR SUBSTRATE MAPPING' 슬라이드: device-level 전송 및 데이터 모델, wafer→waffle pack 등의 도해. https://www.semi.org/sites/semi.org/files/2024-02/SEMI%20Backend%20Standards%20Webinar%202024Feb22_final.pdf | 산업 기술 설명 및 시스템 예시; 독립 truth/오류 분모 없음 |
| Critical Manufacturing MES 튜토리얼 | Scenario와 Device traceability 부분; 520-die wafer 예시, TransferMap, DeviceIDMap. https://help.criticalmanufacturing.com/tutorials/modules/mapping/substratemapping/ | 데모/fixture 후보; 생산 트레이 원자료 아님 |
| Critical Manufacturing E142 XSD | Supported attributes / Overlay Types / Schemas, E142-0225에 맞춘 공급자 확장 schema. https://help.criticalmanufacturing.com/userguide/business-data/substrate-map/cm_semi_e142_schema/ | 스키마 검증 fixture; 공식 규격 원문과 동일하다고 가정 금지 |
| Texas Instruments, 2026 package materials | Pack Materials-Page 3, TRAY 도면·명목 사양. https://www.ti.com/ods/sysadd/pm/symlink/tps65911_pm.pdf | 기하 입력 자료; ID 기록 및 독립 대조 결과 없음 |
| 실제 반도체 트레이의 before/after 실물 슬롯 ID + MES map + 판독 이력 + 독립 audit | raw CSV/XML/table/figure, 누락·swap·중복 건수, 검사기 불확도 | **not found** |

이 자료들로는 E142 호환 구조의 import/export, 좌표 변환, 기록 관계 테스트까지 할 수 있다. 실제 공장의 오배정률 보정이나 reconciliation 정확도 판정에는 사용할 수 없다. 2005 proceedings의 버전과 현재 E142-0225가 다르므로 예제는 의미 검증용이지 최신 표준 적합성 인증이 아니다.

---

## 5. 계측 불확도와 독립 보정

### 5.1 표준이 제공하는 검증기 정확도 요구

ISO/IEC 15426-2:2023 §5 Table 1(인쇄 페이지 2)은 2D matrix verifier의 참조 심벌 반복 측정 평균에 대한 허용 편차를 제시한다. 공개 미리보기의 숫자를 사용한다.

| 항목 | 참조 대비 허용 편차 |
|---|---|
| 밝은 반사율 계열 $R_{\max}$ / $R_s$ | ±5% reflectance |
| 어두운 반사율 계열 $R_{\min}$ / $R_b$ | ±3% reflectance |
| GNU | ±0.06 |
| ANU | ±0.02 |
| 지정 test card contrast uniformity(modulation) | ±0.08 |
| UEC 및 FPD | UEC는 표의 ±0 조건 및 Annex A.3.3 참조; FPD는 교정 등급 범위 내 |

2D matrix는 다섯 번 측정한 개별 파라미터 평균의 적합성 평가이며, 위 허용 편차에 참조 심벌 공급자의 허용 편차가 추가될 수 있다. 이것은 해당 모델 기기·검사 조건의 실측 표준불확도나 모든 DPM 현장의 절대 정확도 보증이 아니다. 출처: https://www.iso.org/standard/82440.html ; https://cdn.standards.iteh.ai/samples/82440/0e1b5832cde040acb84497f61978502d/ISO-IEC-15426-2-2023.pdf (p.2, Table 1, §6.2; PDF 스크린샷 호출은 실패했지만 표의 텍스트 확인).

Cognex의 DataMan 475V 교정 문서는 추적 가능한 교정카드의 반사율 값과 픽셀 길이 교정을 사용하며 교정이 안 된 상태에서 일부 측정값을 보고하지 않는다고 설명한다. 이는 실제 운전의 교정 정책을 설계하는 데 유용한 실무 근거이다. 구판 DPM 전용 conformance card 문제는 제조사 FAQ에서 설명되지만 최신 2025판에 대한 독립 교정 카드의 가용 여부는 not found. 출처: https://docs.cognex.com/dmst_2520/web/EN/DM475V_Manual/Content/Topics/DM475V/Calibration.htm ; https://www.cognex.cn/en/tools-and-resources/resource-center/barcode-verifier-calibration-faqs

### 5.2 불확도 전파

확립된 방법: JCGM 100:2008 GUM §5의 불확도 전파 법칙. 출처 https://doi.org/10.59161/JCGM100-2008E ; https://www.bipm.org/en/web/guest/publications/guides

측정량 $f(\mathbf x)$의 1차 결합표준불확도:

$$
u_c^2(f)=\mathbf J\,\Sigma_x\,\mathbf J^\top,
\quad
\mathbf J=\nabla_{\mathbf x}f.
$$

$u_c$의 단위는 $f$의 단위, $\Sigma_x$는 입력 공분산 행렬이다.

$SC=R_{\max}-R_{\min}$의 경우

$$
u^2(SC)=u^2(R_{\max})+u^2(R_{\min})-2\operatorname{cov}(R_{\max},R_{\min}).
$$

$CC=1-M_D/M_L$의 경우($M_L=M_{Ltarget}$)

$$
u^2(CC)\simeq
\frac{u^2(M_D)}{M_L^2}+
\frac{M_D^2 u^2(M_L)}{M_L^4}-
\frac{2M_D}{M_L^3}\operatorname{cov}(M_D,M_L).
$$

모듈 실측이 교정 scale $a$ (µm/px)와 grid pitch $d$ (px/module)의 곱 $X=ad$이면

$$
u^2(X)=d^2u^2(a)+a^2u^2(d)+2ad\operatorname{cov}(a,d).
$$

각도, 초점, 조명, fixture 반복 장착, gain과 노출, 기기 교정, 참조값, 표면 위치 반복성 등 측정 모델에 포함되는 요인을 독립 측정한다. 측정 조건과 systematic bias가 공통이면 공분산을 고려한다. 비선형/등급 경계 부근은 Monte Carlo 불확도 전파를 사용할 수 있다. JCGM 101:2008 https://doi.org/10.59161/JCGM101-2008

실무 제안: grade에 대해 연속적인 단순 정규 노이즈를 직접 추가하기보다 가능한 경우 원래 반사율·기하 측정량의 불확도를 전파하고 그 값에 해당 판본의 등급 함수를 적용한다. 참값 기준의 acceptance 경계가 있다면 JCGM 106:2012의 적합성 판단 원리를 적용해 사전 guard band/판정 불능 영역을 둔다. 출처: https://doi.org/10.59161/JCGM106-2012

### 5.3 독립 보정 데이터 수집 계획

1. 마킹 전: genealogy 및 독립 참조 ID, 소재/lot, 표면 상태, 계획된 code payload를 동결.
2. 레이저 실험: 장비와 소재별 DOE를 작성하여 실제 출력, 속도, 펄스, focus 등을 기록. 마킹 직후 별도 검증기로 raw 품질 특성과 grade 측정. 광학 품질 반응과 마킹 내용 일치를 따로 라벨링.
3. 판독기 실험: 동일 코드에서 조건별 angle, light, z, px/module, blur 등을 독립 계측. 계획된 시도마다 시간/결과/실제 문자열/timeout 기록. 정상과 저대비·손상·오마킹을 구분. 검증기 grade 생성에 사용된 사진을 생산 읽기 검증의 독립 truth로 착각하지 않음.
4. 트레이 실험: before map을 독립 계측, 이동 명령/실물 결과/장부 결과를 수집. 이동 후 독립 참조를 이용하여 점유와 실제 ID를 다시 확인. 정렬을 벗어난 트레이 전체 회전, pick 실패, 잘못된 기록, 중복·교환·수동 개입을 별도 분류.
5. 보정/검증 분리: 개별 image random split 대신 품목·lot·tray·날짜·장비 그룹으로 분리. 동일 품목의 여러 각도/재시도 및 동일 tray의 공통 사건이 양쪽에 걸치지 않도록 한다. 모델 파라미터 및 불확도, 판본, 적용 영역을 저장.
6. 신뢰도: 실패가 적을수록 '0건 관측'을 확률 0으로 고정하지 않는다. 충분한 독립 표본이 필요하며, 반복/집단 사건은 독립 단위로 재계산한다.

관련 근거: DOE 계측 사례 https://doi.org/10.1177/08927057241251826 ; 생산 판독 비교 https://doi.org/10.3390/jimaging7090163 ; E142 데이터 구조 https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; 정확 이항 신뢰구간 https://itl.nist.gov/div898/handbook/prc/section2/prc241.htm

희귀 오류의 사전 표본 수 계산 예(제안): 독립적 동일 조건에서 오류 0건일 때, 단측 신뢰수준 $1-\alpha$의 정확 이항 상한은

$$
p_U=1-\alpha^{1/N}.
$$

목표 오류 상한 $p^*$를 만족시키기 위한 0건 관측 조건의 최소 표본 수는

$$
N_{\min}=\left\lceil\frac{\ln\alpha}{\ln(1-p^*)}\right\rceil.
$$

예를 들어 $\alpha=0.05$ 및 $p^*=0.001$이라는 가상의 계약을 선택하면 $N_{\min}=2995$ 독립 시도가 필요하다. 이는 NIST 정확 이항식을 0건에 적용한 계산이며 산업 허용치가 아니다. 트레이 1개 안의 240개가 공통 회전 오류에 함께 노출되면 240개의 독립 시행으로 계산할 수 없다. 출처: https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm

---

## 6. (e) 결과를 보기 전에 정의하는 홀드아웃 검증

### 6.1 3개 층의 검증을 분리

| 검증 | 입력 | 예측/기대 결과 | 판정 의미 |
|---|---|---|---|
| V0 표준 측정·데이터 연결 | 공개 성적서의 R/CC/grade/X/Y와 E142 예제 | 정의된 수치·맵 의미·보존식 | 구현 확인; 독립 공정 정확도 아님 |
| V1 공개 판독 영상 fixture | Karrach et al. 공개 이미지 ZIP에서 고정 decoder/version/전처리로 판독 | 시도별 decoded/no-read, 정답 payload 가능한 경우 정확 비교 | 영상 처리 모듈의 재현/외부 유사 데이터 시험 |
| V2 현장 독립 실험 | 신규 package lot 및 tray의 전체 입력 시간 이력 | 광학 품질, 읽기 실패, physical+record mapping mismatch, escape | 실제 물리·추적 성능의 독립 검증 |

V0 근거: https://axicon.com/assets/example/example-report-ACV-DPM-code.pdf ; https://dom.semi.org/web/wstandards.nsf/B9BD0BD318DA311388257081007718E4/%24file/STEPE142Proceedings.pdf
V1 근거: https://doi.org/10.3390/jimaging7090163 ; https://www.mdpi.com/article/10.3390/jimaging7090163/s1
V2 실험 원자료: not found.

V1의 전체 공개 Table 2를 이미 본 상태이므로 이 표를 지금 '처음 보는 봉인된 홀드아웃'이라고 선언해서는 안 된다. 새로운 외부 세트 또는 제3자가 숨긴 영상·정답 목록을 사용한다. 공개 ZIP의 일부를 미리 봉인하여 실제 결과를 보기 전 별도 엔진 prediction을 확정하는 프로토콜은 가능하나 이번 조사에서는 수행하지 않았다.

### 6.2 제안하는 단일 통합 홀드아웃 시나리오 H-MARK-TRAY-01

다음 조건의 수치와 사건 시각은 테스트 설계를 설명하기 위한 **제안값**이다. 실제 측정값이 아니며 프로젝트 요구에 따라 결과 열람 전에 변경·승인할 수 있다.

- 대상으로 선택할 최소 단위는 기존에 보정에 쓰지 않은 package lot, tray layout/ID, 실험일이다. 생산과 같은 mark recipe 및 reader를 사용하되 보정 유효 영역 안/밖 조건을 구분한다.
- 예시 트레이: 10×24, 240 슬롯. 실제 산업 도면의 가능한 형상 예시는 TI의 TPS6591104DA2NMA (https://www.ti.com/ods/sysadd/pm/symlink/tps65911_pm.pdf); 아래 fixture가 그 부품을 실제 시험했다는 뜻은 아니다.
- 시험품은 참조용 비출하품으로 한정한다. 실제 truth는 독립 감사자가 보관하고 시뮬레이터에는 정상 계획/계측 가능한 입력 이력만 전달한다. 고장 주입을 입력으로 받는 조건부 시험과 실제 오작동 자체를 예측하는 시험을 구분한다.

| 시간/사건(제안) | 사전 공개할 입력 | 봉인된 관측/정답 |
|---|---|---|
| t=0 s | 트레이 T1 초기 빈 map, 240개 품목의 계획 ID, final-test bin, layout revision | 초기 물리 참조 ID 목록과 상태 |
| t=0~240 s | 실제 marker 완료 timestamp, 레시피, 독립적으로 계측한 CC/MR/X/Y 또는 mark 생성 모델 입력 | grade/실제 마크 문자열, mismatch |
| t=240~480 s | reader A, 실제 초점/거리/각도/조명, 첫 판독 트리거 및 timeout | first-pass raw decode, true/no-read/wrong-read |
| t=480~720 s | handler 이동 명령 source/target, 장비 설정, tray alignment, commit/ack 입력 정책 | 실제 physical placement, 실제 장부 snapshot |
| t=720~840 s | 사전 설정한 alternate-light/angle 재시도, recipe 및 시간 이력 | retry 결과, 변경 전후 no-read |
| t=840~900 s | 대조/재작업/격리 명령, 추가 이동 이력 | 독립 전체 슬롯 감사와 출하 판정 |

시간표는 타임라인 예시이며 장비의 실제 처리 속도/생산 takt가 아니다. 현장 시험 시 실제 이벤트 timestamp로 대체한다. 물리 발생률 예측에서는 결과 자체인 handler fault label이나 실제 오배정 결과를 모델 입력으로 제공하지 않는다. 반대로 결정론적 상태 검증에서는 의도적으로 알려진 실제 이동 오류를 주입하고 맵 변화만 예측할 수 있다.

### 6.3 사전 고정하는 관측값·단위·오차

| 예측 산출값 | 정답 관측 | 오차 단위 및 식 |
|---|---|---|
| CC 및 MR | 별도 verifier(보정 이력 포함) | percentage points(pp); $e_C=100(\hat C-C)$ |
| X,Y | 교정된 광학 길이 측정 | µm; $e_X=\hat X-X$ |
| grade | 동일 판본과 설정의 독립 verifier | grade point; $e_G=\hat G-G$ |
| first-pass no-read count | 모든 계획된 실행 시도 원로그 및 timeout | 개; $\hat n_U-n_U$; 분율 오차 pp |
| wrong-read count | 실제 마크 내용과 raw string 비교 | 개/시도, ppm; mis-mark와 분리 |
| 슬롯 mismatch | 실제 independent slot audit vs MES map | 슬롯 개수, pp; $\hat n_A-n_A$ |
| 개별 슬롯 map | 참조 ID/EMPTY/UNKNOWN | Hamming count(개); 정확한 위치별 일치 |
| identity escape | 승인 목록과 실제 identity | 출하 품목 개수 및 ppm |
| 사건 처리 시간 | 실제 장비 timestamp | s; MAE/RMSE |
| 전체 tray pass/hold | independent reconciliation 결과 | tray 개수, confusion matrix |

연속량 RMSE 정의:

$$
RMSE=\sqrt{\frac1N\sum_{i=1}^N(\hat y_i-y_i)^2}.
$$

$N$은 paired measurement 수. pp, µm, grade point, s 등 원래 단위를 유지한다. 분모 및 제외 기준은 사전 등록한다. 품질 등급은 순서형 및 경계 민감도가 있으므로 grade RMSE만으로 합격 여부를 판정하지 않고 grade 경계 오판정도 함께 집계한다. 근거: https://www.iso.org/standard/87123.html ; https://doi.org/10.59161/JCGM106-2012

확률 예측을 위한 제안:

$$
\hat N_U=\sum_{i=1}^{N}q_{U,i},\quad
\hat r_U=100\,\hat N_U/N,
\qquad
r_U=100\,N_U/N.
$$

$$
BS=\frac1N\sum_i(q_{U,i}-{\bf1}\{U_i\})^2.
$$

$BS$는 무차원 평균 제곱 확률 오차로 이 보고서에서 채택하는 정의이다. 기대 건수의 오차는 단순히 특정 확률 샘플링 결과 한 번과 비교하지 않고 평균 예측 및 예측구간을 사용한다. 독립 Bernoulli 가정에 한정한 카운트 분산은 $\sum_i q_{U,i}(1-q_{U,i})$이고, 상관이 있으면 $2\sum_{i<j}\operatorname{cov}(U_i,U_j)$를 추가하거나 tray/lot 단위 resampling을 사용한다. 이항 불확도의 근거: https://itl.nist.gov/div898/handbook/prc/section2/prc241.htm

### 6.4 허용오차를 사전에 결정하는 방법

허용오차는 공개 결과 숫자를 보고 역산하지 않는다. 다음은 프로젝트용 판정 계약의 제안이다.

1. 고객/제품의 traceability 요구, 장비의 재작업 용량, 출하 보류 정책과 reader acceptance grade를 먼저 결정한다. 실제 사내 값은 제공되지 않아 not found.
2. 물리 측정 허용오차 $\delta_C$ (pp), $\delta_X$ (µm), $\delta_\theta$ (degree), grade acceptance $G_{\min}$을 제품 요구와 교정 능력에 맞춰 정한다. 품질 spec에서 요구하는 상한/하한 근처는 측정 불확도로 인한 오판정 위험을 사전에 반영한다.
3. 검증 예측 오차의 한계 $\delta_U,\delta_A$를 운영 의사결정에 필요한 최소 차이(pp)로 정한다. 이를 만족하도록 표본 수를 설계한다. 결과 확인 후 한계 상향은 새 검증 revision에만 허용.
4. 독립 측정과 모델 예측의 결합 불확도를 사용한다. 예를 들어 독립이라고 가정할 수 있는 측정/모델 오차에 대해 $u_e=\sqrt{u_{\rm obs}^2+u_{\rm pred}^2}$; 공통 보정 원인이 있으면 covariance를 포함한다. 사전 정한 coverage factor $k$를 적용한 보수적 판정 예시는 $|e|+k u_e\le\delta$일 때만 합격, 경계에서는 inconclusive로 두는 것이다. 모든 변수는 같은 단위여야 한다.
5. no-read나 오배정률의 검증은 사전에 지정한 독립 단위 및 신뢰구간을 사용한다. 예측-실측 차의 불확도 구간 전체가 $\pm\delta$ 안에 들어오도록 요구할 수 있다. 비독립 자료라면 tray/lot 단위 예측구간으로 대체.
6. 보존식과 identity escape 정책은 통계적 평균 오차와 다르다. 결정론적 fixture에서 중복/소실/무단 release가 한 건이라도 나오면 invariant 실패로 판정한다. 실제 실험에서 escape 0건을 관측했다고 확률 0이 입증되는 것은 아니다.

불확도 및 conformity 근거: JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E ; JCGM 106:2012 https://doi.org/10.59161/JCGM106-2012 ; NIST 정확 이항 신뢰구간 https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm

예시 판정 계약(수치는 모두 예시이며 사용자 승인/제품 규격이 아님): 물리 계측의 $\delta_C=5$ pp, $\delta_X=10$ µm, grade error 0.5점; first-pass 및 mapping rate 오차 각각 2 pp, 1 pp를 논의의 출발점으로 두고, 출하 오류의 희귀성 요구는 별도 상한으로 정한다. 이 수치들을 위 ISO verifier 적합성 수치와 동일시하지 않는다. 사용자 요구 및 독립 교정 능력이 확인되기 전에는 공식 채택하지 않는다.

### 6.5 실행 가능한 결정론적 fixture: 4 슬롯 단위 검증

이 예는 가상 사건이며 실제 공장 원자료나 모델 정확도 검증으로 취급하지 않는다. 목적은 판독 실패와 식별 연속성이 독립된 경로에서 변하는지를 확인하는 것이다. 트레이 T, 네 개 슬롯 s1~s4; 모든 초기 마크 $M_i=I_i$.

| 시점 | 사건 | 실제 A(s1,s2,s3,s4) | 장부 B(s1,s2,s3,s4) | 기대 |
|---|---|---|---|---|
| t0 | 정상 배치 | A,B,C,EMPTY | A,B,C,EMPTY | 3 match |
| t1 | A의 생산 판독 no-read, 위치 불변 | A,B,C,EMPTY | A,B,C,EMPTY | U=1, 기존 ID 관계는 유지; 해당 판독의 신뢰 상태 unknown |
| t2 | A/B 실제 물리 swap, 장부 갱신 없음 | B,A,C,EMPTY | A,B,C,EMPTY | wrong-slot 2, ID 수량 보존 |
| t3 | A,B,C의 코드 정확히 판독; 결과 수집만 | B,A,C,EMPTY | A,B,C,EMPTY | correct decode 3, wrong-slot 여전히 2 |
| t4 | 독립 판독 위치를 승인된 대조 사건으로 장부 수정 | B,A,C,EMPTY | B,A,C,EMPTY | wrong-slot 0, 3 match |
| t5 | 빈 s4에 ID C를 장부에 잘못 복제 | B,A,C,EMPTY | B,A,C,C | phantom 1, duplicate-extra 1 |
| t6 | reconciliation에서 s4 삭제, 출하 허용 정책 평가 | B,A,C,EMPTY | B,A,C,EMPTY | 3 match, 사전 조건 만족 시 release |

t1 이후 4개의 판독 시도(가상: t1 1회, t3 3회)에 대해서만 집계하면 no-read 1/4=25%, wrong-read 0/4=0%. t2~t3의 실제 점유 슬롯에 대한 wrong-slot 2/3=66.67%, t4에서 0/3=0%, t5의 실제 빈 슬롯 phantom 1/1=100%이다. 이 계산은 본 보고서의 분모 정의를 확인하기 위한 정답이다. 출하 금지 정책은 t1에서 신원 확인이 아직 완료되지 않았는지, t2의 잘못된 실제 위치가 허용되는지 등을 별도 확인하도록 구현한다.

---

## 7. 구현 계약 및 계측 인터페이스

### 7.1 공정 독립 엔진 어댑터(제안)

- OpticalMarkState: immutable itemId, requestedPayload, actualPayload, recipeId, materialId, markGeometry, qualityObservation, qualityLatentState, standardEdition, calibrationId.
- ReaderEvent: eventId, tStart/tEnd, itemTruthRef(시뮬레이터 내부 전용), stationId, readerVersion, lighting, measuredPose, pxPerModule, attempt, resultKind, rawPayload.
- TrayLayout: trayId, layoutRevision, coordinateSystem, fiducials, slots, expectedOccupancy.
- TransferEvent: idempotencyKey, source, intendedDestination, actualDestination(시뮬레이터 truth), commandedId, observedId, physicalStatus, recordStatus, timestamp, mapRevision.
- ReconciliationEvent: expectedMapRevision, observedMap, independentAuditRef, mismatches, duplicateIds, disposition, approvedChanges, finalRevision.
- ValidationEvidence: sourceUrl, rawLocation, publicationYear, measuredUnits, population/denominator, instrument, uncertainty, calibrationSetHash, heldoutSetHash, frozenParameterHash, acceptanceContract, verdict.

프로세스는 관측-판정과 제어를 분리한다. 보정이 없는 경우 probabilities=null, validationStatus=unvalidated, OOD 플래그를 외부로 반환한다. fault-injection 모드와 실측 예측 모드는 서로 다른 parameter provenance를 사용한다.

간결한 구현 예시(제안):

~~~text
on mark_complete:
  actualPayload = apply_marking_result(commandedPayload, mark_fault_event)
  qualityState = predict_or_ingest_measured_mark_quality(inputs)

on read_attempt_complete:
  use persistent item quality and current optical settings
  if outside calibrated domain: record OOD
  else draw categorical(U, W, C) from calibrated conditional probabilities
  store raw returned payload (including null)
  never replace physical item ID with decoded payload

on transfer_complete:
  apply physical event to A, with source/target guards
  independently apply allowed map event to B
  assert physical conservation and no duplicate physical occupancy
  retain event id + map revision

on reconcile:
  compare planned destination vs physical audit
  compare independent observations vs B
  quarantine unknown / inconsistent / duplicate items
  apply authorized and idempotent correction events
  evaluate release policy, log denied/allowed decisions
~~~

틱마다 품질을 무작위 재추출하지 않는다. 읽기 실패 재시도는 실제 새로운 시도에서만 발생한다. 품목 ID를 판독값으로 덮어쓰지 않는다. 상태 저장/복원에는 A, B, physical truth의 소유권, pending transfers, map revision, frozen calibrations, read retry history, RNG stream state를 모두 포함한다. 동일 snapshot과 동일 이벤트·seed에서는 같은 결과가 나오도록 검증한다.

관련 표준 데이터 체계: https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain ; https://www.iso.org/standard/87123.html

### 7.2 AMS 연결(제안)

광학 불량과 장부 불량을 단일 품질 점수로 합치지 않고 센서와 레버를 다음처럼 구성한다.

| 관측 증상 | 구분할 원인 후보 | 레버 후보 | 별도 결과 확인 |
|---|---|---|---|
| CC/MR 감소, no-read 증가 | 마킹 recipe/소재/초점/조명 | 전력·스캔·focus·조명·재시도 | 독립 verifier, first-pass no-read |
| grade 양호하나 decoder 실패 증가 | reader 설정, FOV, blur, 각도, decoder 변경 | 카메라 정렬·노출·조명·decoder | 동일 실제 마크 독립 판독 |
| read 성공하나 mismatch 증가 | 좌표계, 실제 오적재, 기록 누락, 오마킹 | tray fiducial, layout revision, handler recipe, map commit | 물리 위치 참조와 장부 비교 |
| 트레이 전체 이상 | 트레이 교환/회전/공통 transform | orientation 검증, tray identity interlock | 전체 map audit |
| unknown 또는 duplicate | 재시도 누락, 중복 명령, ID 중복 | 격리·멱등성·독립 참조 | 실제 출하 정합성 |

레버 효과는 동일 사례와 seed를 기준으로 한 비교와 독립 현장 검증이 필요하다. 이 표는 AMS의 실제 해결률을 입증하지 않는 구조적 제안이다.

---

## 8. 확립된 사항, 실무 및 논쟁/미해결 정리

| 상태 | 결론 | 근거 |
|---|---|---|
| 확립(규격) | 직접 마킹은 일반 2D 인쇄 품질 평가와 다른 조명·측정·등급 처리 요소가 필요하다 | https://www.iso.org/standard/87123.html |
| 확립(규격) | Data Matrix 부호화/복호화 규격과 반도체 ID/기판맵 교환 규격은 서로 다른 역할이다 | https://www.iso.org/standard/80926.html ; https://store-us.semi.org/products/t01900-semi-t19-specification-for-device-marking ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping |
| 확립(특정 실험) | F등급도 해당 실험에서는 복호화되었다 | https://doi.org/10.1177/08927057241251826 |
| 확립(특정 실험) | 금속 레이저 마크의 읽기 성능이 알고리즘에 따라 달랐다 | https://doi.org/10.3390/jimaging7090163 |
| 실무 | verifier 교정 및 grade와 측정 설정을 기록하고 맵 교환 시 coordinate convention을 관리한다 | https://docs.cognex.com/dmst_2520/web/EN/DM475V_Manual/Content/Topics/DM475V/Calibration.htm ; https://www.semi.org/en/standards-watch-2026-apr/major-revision-underway-for-semi-e142 |
| 미확립 | grade가 높으면 무조건 생산 판독에 성공한다 | 범용 관계 not found; 위 F등급 실험 및 ISO의 응용별 조명·품질 규칙 참조 |
| 미확립 | 코드가 읽히면 품목이 정확한 슬롯에 있다 | 논리적으로 성립하지 않음; T23/E142의 개별 ID·위치 맵을 별도 관리 |
| 미확립 | 인접 산업의 광학 수치와 트레이 도면만으로 반도체 오배정률을 계산할 수 있다 | 독립 계수와 paired tray audit not found |
| 미해결 | 동일 장비·소재에서의 시간 기반 열화계수, 조건부 재시도, false decode와 오마킹의 분리 측정 | not found |

### 조사 제약과 판단

웹 검색은 DPM 및 2D symbol standards, semiconductor package mark legibility, device-level traceability, E142 tray maps/records, laser DoE, barcode grading reports, uncertainty/calibration, decoder datasets 및 binomial methods를 대상으로 수행했다. 유료 표준 전문과 일부 출판사 페이지는 열람 제한이 있었고, 공개 PDF 중 일부는 스크린샷 조회가 실패했다. 성공한 ISO 29158 미리보기 이미지에서 §5를 확인했으며, 다른 자료는 공개 텍스트/표 및 출판사 인덱스에 의존한 부분을 위에서 표시했다. 직접 반도체 EPTC 논문은 초록까지만 검토했다. 공개 예시 성적서는 측정 결과를 제공하나 독립 재측정을 수행하지 않았고, 공개 판독 이미지 보충 파일의 재실행도 하지 않았다. 실제 반도체 트레이의 독립 paired reconciliation 원자료와 물리 오차율은 not found.

따라서 **구조·수식·계측 계획은 채택 가능, 독립 실측계수와 운전영역 검증 전에는 수치 정확도 채택 보류**가 본 보고서의 판단이다. 모델 구조, 초기 시험 범위, 예시 허용오차 및 synthetic fixture는 본 연구의 결정이며 사용자가 지정한 실측 규격이 아니다.

## 9. 권고–근거 URL 최종 매핑 표

| ID | 구체적 권고 | 근거 URL(직접 표기) | 증거 한계/판정 |
|---|---|---|---|
| R01 | Data Matrix ECC 200과 일반 OCR/라벨 프로파일 분리 | https://www.iso.org/standard/80926.html ; https://store-us.semi.org/products/t01900-semi-t19-specification-for-device-marking | 규격 기반 |
| R02 | DPM은 29158:2025와 15415:2024에 맞춰 판본·조명·aperture·파장·grade 저장 | https://www.iso.org/standard/87123.html ; https://www.iso.org/standard/76876.html ; https://cdn.standards.iteh.ai/samples/87123/95e7f4c6516b436685501fe759e0b8be/ISO-IEC-29158-2025.pdf | 전문 적합성은 별도 검증 |
| R03 | SC와 CC, CMOD, minimum reflectance를 서로 다른 특성으로 사용 | https://www.standards.iteh.ai/catalog/standards/iso/c13642b8-21cd-495d-85b8-a155eb111424/iso-iec-29158-2025 ; https://ecommerce.sist.si/catalog/standards/iso/3dc999f9-78a5-491b-abb2-4894d58907c5/iso-iec-15415-2024 ; https://axicon.com/assets/example/example-report-ACV-DPM-code.pdf | 공개 정의·성적서; 범용 확률 관계 아님 |
| R04 | 실제 grade와 판독 success/no-read/wrong-read를 분리 | https://doi.org/10.1177/08927057241251826 ; https://doi.org/10.3390/jimaging7090163 ; https://www.iso.org/standard/76876.html | 반례 및 독립 표본 |
| R05 | px/module, 모듈 µm, camera angle, light angle, exposure를 독립 측정 | https://docs.cognex.com/dmst_2520/web/EN/DM475V_Manual/Content/Topics/DM475V/Calibration.htm ; https://doi.org/10.3390/s23031619 ; https://www.iso.org/standard/87123.html | 대상 장비 계수 not found |
| R06 | 먼저 조건별 빈도 모델을 쓰고 신규 반도체 DOE로 로짓 계수 보정 | https://doi.org/10.1177/08927057241251826 ; https://doi.org/10.1109/EPTC.2018.8654347 ; https://itl.nist.gov/div898/handbook/prc/section2/prc241.htm | 제안, 독립 로짓 계수 not found |
| R07 | 실제 마크 내용과 참조 품목 ID 및 read payload를 별도 저장 | https://store-us.semi.org/products/t01900-semi-t19-specification-for-device-marking ; https://store-us.semi.org/products/t02300-semi-t23-specification-for-single-device-traceability-for-the-supply-chain | 제안, 표준 기반 |
| R08 | E142 map을 물리 truth/record/observation과 결합, transfer·ID·bin 구분 | https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; https://www.semi.org/sites/semi.org/files/2024-02/SEMI%20Backend%20Standards%20Webinar%202024Feb22_final.pdf | 데이터 구조; 현장 오류율 not found |
| R09 | tray ID, 원점, 방향, 피치, layout revision 및 fiducial 검증 | https://www.ti.com/ods/sysadd/pm/symlink/tps65911_pm.pdf ; https://www.semi.org/en/standards-watch-2026-apr/major-revision-underway-for-semi-e142 | 도면은 명목값 |
| R10 | import/export 및 transfer-map 테스트에 공개 예제 활용 | https://dom.semi.org/web/wstandards.nsf/B9BD0BD318DA311388257081007718E4/%24file/STEPE142Proceedings.pdf ; https://help.criticalmanufacturing.com/tutorials/modules/mapping/substratemapping/ ; https://help.criticalmanufacturing.com/userguide/business-data/substrate-map/cm_semi_e142_schema/ | 예제/데모, 최신 규범 인증이나 실측 대조 아님 |
| R11 | 독립 읽기 실험 및 별도 각도/소재 검증, 반복 시도 상관 고려 | https://doi.org/10.3390/jimaging7090163 ; https://www.mdpi.com/article/10.3390/jimaging7090163/s1 ; https://doi.org/10.3390/s23031619 | 공개 인접 분야 자료, 반도체 적용 미검증 |
| R12 | 15426-2 검증기 교정 및 uncertainty budget을 보고 | https://www.iso.org/standard/82440.html ; https://cdn.standards.iteh.ai/samples/82440/0e1b5832cde040acb84497f61978502d/ISO-IEC-15426-2-2023.pdf ; https://doi.org/10.59161/JCGM100-2008E | 적합성 허용 편차와 실측 불확도 구별 |
| R13 | 독립 계측·예측 오차 허용치 및 guard band를 결과 전에 동결 | https://doi.org/10.59161/JCGM106-2012 ; https://doi.org/10.59161/JCGM101-2008 ; https://www.bipm.org/en/web/guest/publications/guides | 제안, 제품 허용치 not found |
| R14 | rare-event exact interval과 사전 표본 수 설계 적용 | https://www.itl.nist.gov/div898/software/dataplot/refman2/auxillar/exacbici.htm ; https://itl.nist.gov/div898/handbook/prc/section2/prc241.htm | 독립 단위 가정 확인 |
| R15 | 실제 반도체 before/after tray audit 및 code-grade/read-history paired data 확보 전까지 수치 채택 보류 | https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; https://doi.org/10.1109/EPTC.2018.8654347 ; https://axicon.com/assets/example/example-report-ACV-DPM-code.pdf | 실제 요구 자료 not found, 구조만 채택 |
