---
id: T104-webgpt-practice
question_id: T104
domain: quality-metrology-maintenance
source: webgpt-practice
title: 비접촉 외경 측정의 정렬·형상 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — LENGTH_LASER_INSPECTION 행의 공정 모델·실측 연결 한계
---
# T104 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# T104 실무 보완 보고서 — 이동 소재의 레이저 마이크로미터: 설치·교정·검사능력·정비와 독립 검증

조사일: 2026-11-29. 조사 범위: 연속 압출·인발·봉재 이송 라인의 외경 계측. 일반 웹 검색으로 표준 발행기관, 계량기관, 제조사 사양서와 현장 사례를 확인했다. Deep Research 미사용.

## 0. 기존 조사와 이번 보고서의 차이

선행 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/T104/webgpt.md 를 master에서 읽었다(읽은 blob SHA 0db95e1f68552a0f64bda51c9dcf49567785adc5). 선행 보고서의 타원 투영 기하, ISO 2971, EURAMET Guide 6, Mitutoyo/Keyence, Chursin 등의 정적 교정, 동적 검증 설계는 반복 조사 대상이 아니다. 그 기하를 실무에서 어떤 설치 조건, 장비 사양, 검사 계획, 측정능력 판정 및 재교정 정책과 연결해야 하는지가 이번 시각의 질문이다. 아래에는 질문 (a)–(e)를 완결하는 데 필요한 최소 기하와 새로운 근거를 함께 기록한다.

**결론:** 공통 엔진에 하나의 범용 레이저 직경 센서(오차가 일정한 정규분포)를 만들지 말고, 실제 소재 단면을 입력받는 공통 투영 연산자 위에 **장비 프로파일 + 설치 허용영역 + 축별 관측/집계 + 교정 이력 + 검사 판정 규칙 + 정비 상태**를 합성하는 모델을 채택한다.

새롭게 확인한 결정 근거는 다음과 같다.

- [M] Zumbach ODAC 100의 기술자료는 측정거리, 빔 폭, 중심/전체 측정영역의 허용오차, 평균시간이 명시된 3σ 반복성, 통신 출력률을 구별한다. 공통 모델에서 이를 하나의 accuracy 파라미터로 축약하면 안 된다. https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf
- [M] SIKORA의 3축 제품은 타원 방향 추정을 설명하지만 Nordson의 4축 제품은 실측 방향의 극값 포착 성능을 강조한다. 둘은 다른 알고리즘일 수 있다. 정확한 내부 구현과 독립 비교 수치: not found. https://sikora.net/en/products/laserseries2000/ ; https://www.nordson.com/en/products/measurement-and-control-products/accuscan-6000
- [E/P] AFRIMETS의 2024년 비교 보고서는 독립 계량기관들이 실제 핀을 교정한 값과 불확도, 운송 전후 확인값을 공개한다. 이는 기준물 추적성과 단위 변환에 유용하나 이동 레이저 관측자료가 아니다. https://www.bipm.org/documents/20126/45452078/AFRIMETS.L-S2.4.n01.pdf/5e8d0039-18dc-36bd-24da-f310c1da383e?t=1721299089855&version=1.1
- [E] ISO 22514-7은 2026년 9월 제3판이 발행되었다. 검사능력을 장비 사양이나 모델 RMSE와 혼용하지 말아야 한다. VDA 5와 그 실무 안내서의 공정능력·검사 계획 및 지속적 안정성 관리는 AMS에 직접 연결할 만하다. https://www.iso.org/standard/89276.html ; https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 ; https://webshop.vda.de/QMC/en/volume-05-practical-guide_042022_en
- [E/R] ILAC-G24/OIML D 10은 이력에 맞춰 교정 주기를 재검토하는 여러 방식을 제공한다. 따라서 청소·중간점검·교정·조정·수리를 개별 사건으로 모델링하고, 사용 불가 시간과 실제 라인 차단시간을 분리한다. https://www.oiml.org/en/files/pdf_d/d010-e22.pdf/%40%40download/file/D010-e22.pdf

표기: [E] 확립된 표준의 적용 범위, 공인기관의 지침 또는 확립된 기하; [P] 특정 조건에서 관측한 공개 계량기관 데이터; [M] 제조사 사양/매뉴얼/사례(독립 검증 아님); [C] 업계 실무의 선택이나 서로 다른 판정 방식, 일반화가 논쟁적인 주장; [R] 본 보고서의 구현·시험 제안 및 수학적 유도; [N] not found. 사양서 수치를 실제 개별 장비의 독립 측정값, 일반적 공정계수 또는 확률분포의 모수로 간주하지 않는다.

가정: 소재는 정상 운전 시 불투명하고 국소 단면이 볼록한 원형 또는 타원에 가까운 물체다. 이송 축, 계측기 축, 독립 참조 좌표를 지정할 수 있다. 실제 대상 장비, 생산 틱 길이, 공차, 소재, 이송속도 및 교정/정비 시간은 제공되지 않았으므로 본문의 특정 장비 및 시험 수치는 선택 가능한 예시다. 모든 길이 계산은 mm, 오차는 µm, 시간은 s, 속도는 mm/s, 각도는 rad(시험 지시에는 °도 병기)로 정한다. 적용할 제품 표준은 제품별로 선정한다.

검색 및 접근 한계: ISO/IEC/ASTM/VDA/AIAG 유료 표준은 공개 카탈로그, 범위, 공개 미리보기와 공식 실무 안내서 목차를 확인했다. 비공개 최신 전문의 세부 조항을 확인한 것으로 주장하지 않는다. 주요 PDF의 본문 및 표 텍스트는 확인했으나 웹 페이지 이미지 요청은 cache miss로 실패했다. 특히 AFRIMETS, ODAC 100, NBS, DAkkS 부속서의 행열·그림 판독은 원본 PDF 재확인이 필요하다. 데이터가 없는 곳은 not found(이번 조사에서 발견하지 못함)로 표시한다. 실물 시험과 시뮬레이터 실행은 하지 않았다.

## 1. (a) 공정 경계: 현장에서 먼저 정하는 것

### 1.1 제품 규격, 계측기, 설치, 검사 계획은 서로 다른 계약

| 자료(기관·연도·발행처) | 현장에서 확인할 항목 | 이번 모델에서의 적용/제한 | URL |
|---|---|---|---|
| IEC 60811-203:2012, TC 20, IEC | 전기·광섬유 케이블의 전체 치수 시험 | 원형 및 평형 케이블에 적용되는 별도 시험 방법. 외경 검사의 대상 정의에 사용하고 온라인 레이저의 성능을 인증하지는 않음 | https://webstore.iec.ch/en/publication/3536 |
| ISO 3126:2005, ISO/TC 138/SC 5 | 플라스틱 관·이음쇠의 직경, 길이, 벽 두께 등의 측정 | 관재의 제품 검사에 적용. 외경만으로 내경/두께를 추정하지 않음. 제3판 개발 작업이 2026년 10월 등록되었으나 발행본은 아님 | https://www.iso.org/standard/32202.html ; https://committee.iso.org/standard/95605.html |
| ASTM B258-18(2026), ASTM B01.02, Book of Standards 02.03 | AWG 원형 고체 도체의 공칭 외경·단면적 | 호칭과 기준 단면적 입력에 사용. 실제 비원형 도체의 단면적 실측을 대신하지 않음 | https://store.astm.org/standards/b258 |
| ISO 14253-1:2017, ISO/TC 213 | 치수의 적합/부적합을 측정불확도와 함께 판단 | 양측·단측 규격과 계측기 MPE(최대허용오차)의 적합성 검사, 구체적인 의사결정 규칙은 계약에 저장 | https://www.iso.org/standard/70137.html |
| ISO/IEC 17025:2017, ISO/CASCO | 교정·시험기관의 역량, 일관성, 공평성 | 기준물 교정기관의 실제 인정범위 및 불확도 확인. 센서 제조사 표기와 구분 | https://www.iso.org/standard/17025 |
| ISO 22514-7:2026, ISO/TC 69/SC 4, 제3판 | 측정 시스템/측정 프로세스의 작업 적합 능력 | 우선 개별 축의 선형 치수부터. 다축 타원도 추정은 별도 방법 불확도 검토 | https://www.iso.org/standard/89276.html |
| VDA QMC, VDA Volume 5, 제3판(2021.7), Practical Guide(2022.4) | 측정/검사 프로세스 능력, 계획과 관리; 실제 자동 측정기, 다점 계측, 온도 영향 등의 사례 | 검사 레버 변경을 별도의 검사 프로세스 버전으로 관리. 공개 사례 목차만 확인했으므로 사례 수치 인용 없음 | https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 ; https://webshop.vda.de/QMC/en/volume-05-practical-guide_042022_en |
| AIAG, MSA Reference Manual 제4판(2010) | 측정 시스템 변동 평가 | 반복성·재현성 분석의 자동차 업계 기준 문헌. 수치 해석은 §4 참고 | https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://www.aiag.org/international/korea |

[E/N] 제품 외경의 레이저 인라인 측정에 대해 모든 재질·제품·장비에 공통으로 적용되는 독립 SAE/SEMI/VDI/ASTM 규격과 단일 동적 정확도 한계: not found. 따라서 제품 분야 표준의 시험 조건과 벤더가 지정한 운영 조건을 함께 요구한다. 선행 보고서의 ISO 2971:2013은 담배/필터 봉을 중심으로 하는 광학 직경의 참고 표준이지 자동차용 도체·금속 봉·관의 제품 인증 규격이 아니다. https://www.iso.org/standard/54738.html

### 1.2 설치 인수시험(SAT) 및 운전 데이터 계약 [R]

| 무엇을 측정하는가 | 독립 입력/참조 방법 | 장비/기록에서 확인할 값 |
|---|---|---|
| 광학 기하 | 헤드 도면, 교정된 위치 스테이지, 허용된 광학 시험 포트. 빔 시험이 가능하면 방향별 강도 프로파일과 knife-edge 응답 | 측정거리 Lg [mm], 측정영역 크기 [mm], 빔 전파 방향, 주사방향, 빔 폭의 정의, 노출시간 [s] |
| 센서 설치와 소재 정렬 | 기준 핀의 두 축방향 위치에서 중심 측정, 각도 지그, 격자 위치 시험; 실제 소재의 흔들림·높이 기록 | 축 방향 기울기 [rad], 위치 p=(x,y) [mm], 장비 영점/정렬 버전, 물체 에지가 모두 허용영역 내에 있는지 |
| 독립 참조 외경 및 타원도 | 추적 가능한 핀 성적서; CMM 또는 접촉식 원형도 장비로 각도·축 위치가 알려진 단면 윤곽; 동일 측정량으로 투영 | 장축 A, 단축 B [mm], 방향 φ [rad], 온도, 참조 불확도 및 시리얼 |
| 이동과 회전 | 추적 가능한 이송 엔코더 및 회전 엔코더, 공통 트리거와 재료 위치 기준 마크 | v [mm/s], ω [rad/s], 물질좌표 s [mm], 축별 시각 오차 [s] |
| 측정 및 통신 시간 | 신호발생/공통 타임스탬프, 기준물의 알려진 변화 이벤트, 장비 로그와 PLC 로그 동시 비교 | 축별 측정률 fs [Hz], 유효 스캔률, 평균창 Tavg [s], 출력 메시지율 fo [Hz], 지연 및 지터 [s] |
| 청소/교정/정비 | 독립 핀 검사 전후, 점검·조정의 구분, 실제 작업·재가동 및 차단 이력 | as-found, as-left, 불확도, 알람, 중단 시간, 설정/펌웨어 버전 |
| 제품 판정 | 규격에서 요구하는 측정량·표본 단위 및 independent audit | 단면별/길이구간별/개별 부품별/로트별 검사 규칙, 누락·판정 보류 |

이 표는 공통 입력 계약의 제안이다. 근거가 되는 실제 기능은 Zumbach ODAC 100 기술자료의 측정거리·치수 그림·영역·오염 표시·통신 사양, ODAC 제품 FAQ의 기준 핀 검증 절차, SIKORA의 CCD와 통신 사양에서 확인된다. https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf ; https://zumbach.com/products/odac/ ; https://sikora.net/en/products/laserseries2000/

광원 파장, 빔 폭, 측정영역의 폭, 소재 외경, 기하학적 분해능, 표시 분해능은 서로 다른 필드로 둔다. 특정 장비에 접근해 내부 빔을 실측할 수 없으면 제조사 사양의 정의를 그대로 보존한다. ODAC의 빔 폭 표기 자체가 제조사 정의에서 주사 지터를 포함한 측정 평면의 폭이라는 점은 §3에 중요하다. https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf

[R] 빔 기하를 직접 확인할 수 있는 경우 강도분포 I(x)에서 중심 x̄=∫xI(x)dx/∫I(x)dx, 2차 모멘트 폭 D4σ=4√[∫(x−x̄)²I(x)dx/∫I(x)dx]를 계산할 수 있다. x 및 D4σ [mm]. 광축 방향 여러 평면에서 x̄의 변화와 빔 폭을 기록한다. 이 값은 위 제품 사양의 width of laser beam과 정의가 일치한다고 가정하지 않는다. 참고 표준 ISO 11146-1:2021(선행 보고서와 공통, 레이저 빔 자체의 특성): https://www.iso.org/standard/77769.html . 제조사가 허용하지 않는 광학 헤드 분해는 이 시험 범위에서 제외한다.

## 2. (b) 현장 관측 연산자: 실제 단면과 화면/PLC의 직경

### 2.1 공통 기하 — 필요한 만큼만 [E/R]

평행한 투영과 국소 타원 모델을 가정한다. 단면 K의 지지함수 hK(n)=max(r∈K) n·r [mm]를 쓰면 방향별 폭은

$$
W_K(\theta)=h_K(\mathbf n)+h_K(-\mathbf n),\qquad \mathbf n=(\cos\theta,\sin\theta).
$$

A≥B>0은 타원의 전체 장·단축 [mm], φ는 장축 방향, θ는 측정축의 방향 [rad]다. 기준 자세에서

$$
W_j(s,t)=\sqrt{A(s,t)^2\cos^2(\theta_j-\phi(s,t))+B(s,t)^2\sin^2(\theta_j-\phi(s,t))},\quad S=\pi AB/4,\quad D_A=\sqrt{AB}.
$$

S [mm²]는 채워진 타원 단면적, DA [mm]는 면적 등가 직경이다. 관재는 외측 단면적과 재료 단면적을 별도로 계산해야 한다. 센서가 관측하는 실루엣 폭은 이 둘을 식별하지 못한다. 기하식은 직접 유도한 모델이며 표준의 광학 원리와 다축 제품에 부합한다. https://www.iso.org/standard/54738.html ; https://sikora.net/en/products/laserseries2000/ ; 관재 치수 계약 https://www.iso.org/standard/32202.html

정렬 편차가 주사평면 내 축 기울기 α인 길고 곧은 원통의 단순한 국소 모델에서는 W=D/cosα가 된다. 여기서 α는 해당 투영평면에서 정상 축 방향과 투영된 소재 축의 각도다. 임의 3차원 기울기를 모두 이 식에 대입하지 않는다. 실제 헤드 좌표에서 축과 광선 방향을 정의해 투영하고, 유한 길이/끝단/테이퍼와 축 방향 풋프린트의 영향은 별도 invalid 또는 보정으로 처리한다. 설치 자세 조건의 근거: ISO 2971의 광학 측정 절차(기존 보고서 참조) https://www.iteh.eu/catalog/standards/sist/7a76c116-a219-4740-a20a-4cc46e0e8cbd/sist-iso-2971-2014 ; 실제 측정영역 사양 https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf

### 2.2 다축 장비의 실제 결과값을 하나로 가정하지 말 것 [M/C/R]

SIKORA LASER Series 2000 T는 3축(6개의 접선)을 이용한 타원도 및 방향 계산을 설명한다. Nordson AccuScan 6000은 4축의 실제 극값 포착을 강조하며 완전 정렬 상태에서 100% ovality accuracy라는 표현을 쓴다. Zumbach ODAC는 동기화한 2축/3축 스캔과 핀 검증을 설명한다. 이것들은 제조사의 기능 설명이며 서로 동일한 내부 수식의 공개 증거가 아니다. https://sikora.net/en/products/laserseries2000/ ; https://www.nordson.com/en/products/measurement-and-control-products/accuscan-6000 ; https://zumbach.com/products/odac/

모델에는 최소 두 종류의 계산 모드를 둔다.

1. sampled-extrema: 동시에 관측한 유효 폭 집합에서 최댓값과 최솟값의 차를 출력한다. Oobs=max(Wj)−min(Wj) [mm]; 상대값을 출력할 때는 분모가 명시된 Oobs,rel=100 Oobs/W̄ [%] 같은 별도 규칙을 둔다. W̄은 같은 축 집합/시간창의 평균 폭 [mm]이다.
2. ellipse-fit: 동시성이 보장된 세 개 이상 서로 독립인 축의 Wj²를 사용한다. Wj²=c0+cc cos2θj+cs sin2θj. R=√(cc²+cs²), Â=√(c0+R), B̂=√(c0−R), φ̂=atan2(cs,cc)/2. c0,cc,cs,R [mm²], 각도 [rad]. 양의 축 길이와 행렬 rank를 요구하며 타원 잔차를 기록한다. 3축에 미지수가 3개이면 형상 가정의 적합성을 자체 잔차만으로 검증하기 어렵다. 네 번째 축, 회전 시험 또는 독립 윤곽을 사용한다.

이들은 [R]로서 공개 벤더 알고리즘을 복제했다는 의미가 아니다. 형상이 실제 타원일 때에만 두 번째 모드가 진짜 장·단축을 복원할 수 있다. 2축 직교 폭은 독립 방정식이 두 개이므로 미지의 A,B,φ를 일반적으로 식별하지 못한다.

[R] 구체적 시험 반례: A=10.020 mm, B=9.980 mm, φ=45°, 두 축 θ=0°,90°이면 두 폭이 모두 √100.0004≈10.000020 mm다. Oobs=0인데 실제 타원도 A−B=0.040 mm=40 µm다. DA≈9.999980 mm이기도 하다. 동일 형상을 φ=0°로 회전시키면 두 축이 10.020 및 9.980 mm를 관측한다. 단면을 바꾸지 않고 검사 방향만 바꿔 불량 판정이 달라지는 결정적 테스트다. 출처는 위 투영식에서의 계산 및 SIKORA/Nordson의 다축 기능 설명이며 실물 관측 수치가 아니다. https://sikora.net/en/ovality-measurement/ ; https://www.nordson.com/en/products/measurement-and-control-products/accuscan-6000

[C] Nordson의 결함 감지 향상 주장(3축 대비 25% 등)은 물체 방향·결함 모양·판정 조건과 독립 검증 데이터 없이 일반적인 검출 확률 또는 시뮬레이션의 확률 상수로 사용하지 않는다. 제조사 페이지는 해당 주장을 설명하지만 조건부 독립 실측표는 not found. https://www.nordson.com/en/products/measurement-and-control-products/accuscan-6000

### 2.3 이동 소재와 데이터 획득을 분리한 시간 모델 [R]

$$
s(t)=s_0+\int_0^t v(u)du,\quad
\phi(t)=\phi_0+\int_0^t\omega(u)du,\quad
t_{j,k}=t_0+k/f_{s,j}+\delta t_j.
$$

s [mm]는 센서를 통과하는 재료 위치, v [mm/s]와 ω [rad/s]는 독립 측정한 이력, fs,j [Hz]는 축별 스캔률, δtj [s]는 측정축 간 시간차다. 소재의 축방향 형상은 A(s),B(s),φ(s,t)로 연결한다. 각 축의 시간이 다르면 단순 동시 타원 적합을 금지하거나 엔코더로 재정합한다. 일정 속도일 때 샘플의 소재 위치 간격은

$$
\Delta s=v/f_s,\qquad \Delta s_o=v/f_o,\qquad L_{\rm avg}=vT_{\rm avg}.
$$

모두 [mm]. Δs는 원시 관측 간격, Δso는 통신 보고 간격, Lavg는 평균이 포함하는 소재 길이이며 셋은 결함 검출의 동일한 공간 분해능이 아니다. 좁은 결함에 대한 실제 관측은 빔과 검출 알고리즘까지 고려해야 한다. 주사율/출력률이 실제로 다른 장비의 예: https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf

[R] 기준 위치 간격이 Δs인 점 샘플링, 길이 ℓ의 이상적인 직사각형 결함, 균일한 무작위 시작 위상, 임계값 검출이 완벽하다는 제한된 경우 P(hit)=min(1,ℓ/Δs)다. 이는 기하적 표본화 시험의 직접 계산이며 실제 장비 검출률이 아니다. 광학 응답이 결함 폭을 평활하고 펌웨어가 집계만 출력하면 검출률은 달라진다. ODAC의 스캔 간 결함 비교와 Nordson의 결함검출 기능은 별도 내부 모드로 남긴다. https://zumbach.com/products/odac/ ; https://www.nordson.com/en/products/measurement-and-control-products/accuscan-6000

시간 모델의 추천은 사건 기반 또는 tick 내부 소규모 substep이다. 생산 틱 ΔT가 수 초 이상이라고 해서 fs를 1/ΔT로 바꾸지 않는다. 예컨대 일정 구간의 min/max/평균/유효 표본 수만 필요한 경우 내부 집계 상태를 저장하고, 결함 탐지나 교정시험에서는 원시 샘플 모드를 사용한다. 저장/복구에는 다음 스캔 시각·출력 시각·필터 창·교정 버전·난수 상태가 포함되어야 한다. 이 부분은 공통 엔진용 R 제안이다.

### 2.4 실무형 compact model [R]

축 j에서 물리적 폭의 유효 광학 관측을 W*j,k로 두고 다음을 추천한다.

$$
\begin{aligned}
W^*_{j,k}&=\mathcal H_j[W_j](s(t_{j,k}),t_{j,k}),\\
z_{j,k}&=g_j W^*_{j,k}+b_j(t_{j,k})+
p_j(x,y,L_g)+\beta_j(T_g-T_{\rm cal})+\epsilon_{j,k},\\
y_{j,m}&=q_j\,\operatorname{round}\left(\frac{\mathcal F_j(\{z_{j,k},valid_{j,k}\}_{k\in I_m})}{q_j}\right).
\end{aligned}
$$

| 항목 | 단위 및 의미 | 식별 방법 |
|---|---|---|
| H | 입력 폭 [mm]를 유효 폭 [mm]로 변환하는 연산자 | 축방향 단차 참조물의 위치별 응답, 펄스/주사 시간, 설치. 균일 단면에서는 항등식으로 축약 가능 |
| g, b | g 무차원 gain, b [mm] 영점 | 독립 크기의 두 개 이상 핀; 추가 핀으로 선형성 확인 |
| p | [mm] 위치 오차, 중심에서 0으로 기준 지정 | 중심 및 영역 경계의 x,y 격자 측정; Lg는 헤드 설치의 측정거리 |
| β | [mm/K] 계측기 온도 민감도 | 동일 기준 핀에 대해 제품 자체의 열팽창 보정과 분리한 반복 온도 시험 |
| ε | [mm] 반복 오차 | 평균 모드·시간·위치별 잔차, 자기상관 및 동시 축 공분산 |
| F | 평균/최대/최소/중앙값/펌웨어 모드, 입력·출력 [mm] | 원시 스캔과 PLC 출력에 대한 알려진 계단·회전 입력 |
| q | [mm] 실제 해당 출력의 표시/통신 양자화 단위 | 출력 포맷 및 설정 실측 |
| valid | Boolean 및 이유 코드, Im은 보고창에 속한 샘플 집합 | 물체 없음, 에지 범위 이탈, 광로 이상, 준비·정비 중, 통신 누락 등 |

중심 기준 p(0,0,Lg)=0과 교정온도 Tcal을 명시하지 않으면 g,b,p,β가 서로 보상되어 식별이 불가능할 수 있다. 원형 기준물은 온도 T에서 D(T)=D(Tcal)[1+αp(T−Tcal)]로 선형 열팽창을 가정할 수 있으나 αp [1/K]는 해당 소재 자료 또는 독립 측정으로 제공해야 한다. 이는 제안한 보정 모델이지 실제 특정 장비의 검증된 β 값이 아니다.

두 점의 독립 참값 d1,d2와 동일 조건의 측정 평균 z1,z2가 있으면 g=(z2−z1)/(d2−d1), b=z1−gd1로 초기 식별한다. 보정된 폭은 (z−b)/g이고, 장비의 as-found 관측을 모사하는 forward 식과 혼용하지 않는다. 실제 장비별 위치/평균/온도/알람의 사양 근거: https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf ; 검사 프로세스 기준 https://www.iso.org/standard/89276.html ; 독립 기준 핀의 장비별 검증 https://zumbach.com/products/odac/

## 3. (c) 공개 산업 장비 수치와 작동 범위

### 3.1 새롭게 확인한 벤더 프로파일(각 모델의 조건부 사양)

[M] Zumbach Electronic AG, ODAC 100 기술자료, 공개 PDF(문서의 정확한 발행일은 not found). 제품 사양과 footnote, Technical Data 및 Interfaces/Connections가 근거다. 표에 적힌 수치를 해당 장비 버전에 한정한다.
https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf

| 프로파일 파라미터 | 표준 J/EN | narrow beam JN | 해석 |
|---|---:|---:|---|
| 측정 field M | 100 mm | 100 mm | 유효 물체 폭 범위와 동일하지 않음 |
| 최소 물체 외경 | 0.25 mm | 0.25 mm | 중심 정확도 조건은 최소보다 크고 field의 95% 미만 |
| 표준 주사율 | 1000/s | 1000/s | F 버전은 2000/s |
| 주사 속도 | 219 m/s | 219 m/s | F 버전 438 m/s; 이송 속도 아님 |
| 제조사 정의 빔 폭 | 5 mm | 0.6 mm | 측정평면 및 주사 지터 포함. 축방향 PSF나 D4σ와 동일시 금지 |
| 측정영역 | 50×95 mm | 30×95 mm | 측정 에지가 영역에 들어오는 조건 |
| 표시 분해능 | 0.1 µm | 0.1 µm | 조정 가능한 마지막 자릿수 |
| 광원 파장 | 630–680 nm | 630–680 nm | 외경 오차와 별개 |
| 운전 환경 | 0–45°C; 상대습도 최대 95%, 비응축 | 동일 문서 조건 | 소재의 허용 표면 온도와 별개 |

문서에서 profile 측정 JP의 측정영역은 100×95 mm이며 오차 영역 배율이 다르다. 중심 허용오차 및 3σ 반복성의 비교:

| Lg [mm] | 중심 오차 한계 [µm] | 일반 측정영역 오차 한계 [µm] (2배, 계산) | J/JP 반복성 3σ [µm], 0.1 s 평균 | JN 반복성 3σ [µm], 1 s 평균 |
|---:|---:|---:|---:|---:|
| 100 | ±2 | ±4 | 0.70 | 0.35 |
| 200 | ±3 | ±6 | 0.80 | 0.40 |
| 300 | ±4 | ±8 | 0.90 | 0.45 |
| 400 | ±5 | ±10 | 1.00 | 0.55 |

JP는 전체 영역 오차에 중심값의 4배를 적용한다고 명기되어 있다. 표의 반복성은 측정거리와 평균시간이 달라 동일 조건의 노이즈 비교가 아니다. 정확한 교정물, 원시 스캔 잔차, 실제 위치별 곡선 및 개별 장비의 확률분포: not found. 출처는 동일 PDF의 Technical Data의 repeatability, measurement accuracy and measuring zone 표 및 footnotes. https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf

[R] 이 자료에서 시뮬레이션 입력을 만드는 올바른 방식:

- DT100 J/EN 설치에서 중심의 절대 오차 사양 한계 2 µm와 영역의 4 µm를 저장하되 선형 위치 계수를 임의로 추정하지 않는다. 0.1 s 보고값의 사양상 3σ=0.70 µm라면 정의 그대로 σavg=0.70/3≈0.233 µm를 시나리오 파라미터로 둘 수 있다. 이것이 단일 스캔의 σ이거나 독립 표준 불확도라는 주장은 아니다.
- 동일 문서의 표준 통신 사양(인터페이스마다 최대 63, 125 또는 333 패키지/s 등)과 1000 scans/s를 분리한다. 예시로 v=1000 mm/s에서 원시 간격 1 mm, 최대 333/s인 출력 간격은 약 3.0 mm, 63/s이면 약 15.9 mm, 0.1 s 평균의 재료 길이는 100 mm다. 속도는 계산용 가정이며 정확도 보증 속도가 아니다. 평균창·보고 주기·패킷에 포함되는 데이터 수는 실제 구성에서 별도 측정한다.
- d=10 mm와 주사속도 219000 mm/s의 단순 기하에서 두 에지 사이 통과 시간은 약 45.7 µs다. 같은 속도로 1 m/s 이송 중이면 그 시간의 이동량은 약 0.0457 mm다. 두 에지의 시간차에 따른 오차를 평가할 동적 시험의 기준이며 실제 장비 오차가 이 값이라는 뜻이 아니다.
- 중심 허용오차 한계를 σ로 간주하거나, 0.1 s 평균 σ에서 √100을 곱해 원시 스캔 σ를 확정하지 않는다. 그 역산은 독립·동분산 스캔 및 정해진 평균 연산을 확인한 경우에만 가능하다.

출처: 위 사양을 입력으로 한 계산. https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf

### 3.2 대안 장비: 펄스 광원 CCD와 다축 주사형

| 제조사/장비(발행연도 미표기) | 축 | 제품 외경 범위 [mm] | Accuracy [µm] | Repeatability 원문 표기 | 시간 사양 | 근거 |
|---|---:|---:|---:|---|---|---|
| SIKORA LASER 2010 T | 3 | 0.2–10 | ±0.5 | ±0.1 µm | 500/s/축, 노출 0.2 µs | https://sikora.net/en/products/laserseries2000/ |
| SIKORA LASER 2050 T | 3 | 0.5–50 | ±2.5 | ±0.5 µm | 1000/s/축, 노출 0.2 µs | https://sikora.net/en/products/laserseries2000/ |
| SIKORA LASER 2005 XY | 2 | 0.05–5 | ±0.5 | ±0.1 µm | 1200/s/축, 노출 0.2 µs | https://sikora.net/en/products/laserseries2000/ |
| Nordson AccuScan 6012 | 4 | 0.1–12 | ±0.5 | ±1 µm ±0.025% | 2400/s/축, 전체 9600/s | https://www.nordson.com/en/products/measurement-and-control-products/accuscan-6000 |
| Nordson AccuScan 6050 | 4 | 0.5–50 | ±1 | ±2 µm ±0.025% | 2400/s/축, 전체 9600/s | https://www.nordson.com/en/products/measurement-and-control-products/accuscan-6000 |

[M] Nordson의 두 모델 표시 resolution은 0.00001 mm=0.01 µm다. Repeatability의 상수·비례 항 표기는 원문 그대로이며 결합법과 % 분모, 시험 조건을 이 페이지에서 확정하지 못했다. SIKORA 반복성 역시 ± 값의 통계적 coverage factor가 해당 공개 페이지에 명확하지 않으므로 표준편차로 변환하지 않는다. SIKORA의 펄스 CCD는 그림자의 회절 분석을 이용한다고 설명하며 단순 기하를 넘어선 에지 보정이 내부에 있을 수 있다. https://www.nordson.com/en/products/measurement-and-control-products/accuscan-6000 ; https://sikora.net/en/products/laserseries2000/

[R] 예를 들어 v=1000 mm/s에서 0.2 µs 노출 중 이동량은 0.0002 mm=0.2 µm, 500/s인 축별 관측 위치 간격은 2 mm, Nordson의 2400/s/축은 약 0.417 mm다. 전체 축 스캔 합계 9600/s를 같은 한 축의 시간 해상도에 적용하지 않는다. 장비의 실제 동시성, 물질 좌표 동기화와 지연은 별도 시험이 필요하다.

### 3.3 무엇을 수치로 채택할 수 없는가

| 파라미터/경계 | 확보한 근거 | 채택 방식 |
|---|---|---|
| 이송속도별 오차 함수, 회전속도별 오차 함수 | not found (대상 장비에 대한 독립 자료) | 이동·회전 시험에서 별도 식별 |
| 위치 map의 실제 부호·계수 | ODAC 중심/영역의 사양 한계는 확보; map 자체 not found | 위치별 교정표가 없으면 불확도/상하한으로만 표현 |
| β, 시간 드리프트율, 오염 증가율·청소 후 잔류 편향 | 수치 not found | 설치 장비의 점검·청소 전후 이력으로 추정 |
| 내부 에지 검출 threshold 및 실제 PSF | not found | 계단형/좁은 결함 표준으로 유효 응답 식별 |
| 표본 간/축 간 상관 및 packet 누락 분포 | not found | 실제 동일 조건 반복 로그와 PLC 시각으로 식별 |
| 장비의 일반적 최대 제품 회전속도, 최대 이송속도에서의 독립 MPE | not found | 광학 및 검사 모드 각각에 대해 한계 시험 |
| 정비/재교정 소요시간, 수리 성공률 | not found | 설비 이력 입력, 고정 상수로 외삽 금지 |

실무 사양을 지원하는 URL: https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf ; https://sikora.net/en/products/laserseries2000/ ; https://www.nordson.com/en/products/measurement-and-control-products/accuscan-6000

[R] 유효성 계약은 최소 직경·최대 직경, 두 에지의 위치, 해당 헤드의 온습도, 장비의 교정 버전, 광로 알람, 보고 모드와 시간 정합 여부를 포함한다. 조건 밖의 결과는 extrapolated/invalid로 구분하며 수치를 계속 생산하더라도 보증된 관측으로 취급하지 않는다. 투명 물체, 복잡한 비볼록 단면, 거친 표면, 고온 광학 경로, 액막, 심한 진동, 제품 교체/끝단, 축방향 급변을 동일한 타원 모델로 검증했다고 선언할 수 없다. 해당 조건에서 정량적으로 언제 깨지는지 공통 한계값: not found. ODAC 장비와 SIKORA가 다양한 응용을 지원한다는 기능 설명은 이 공백을 해결하지 않는다.

## 4. 현장 검사능력: R&R, 불확도 및 판정 규칙을 구분

### 4.1 MSA의 10%는 무엇의 10%인가?

[E/C] AIAG MSA 제4판(2010)은 자동차 산업의 측정 시스템 분석 참고 문헌이다. Minitab의 공식 실무 도움말은 변동 비율 10% 미만, 10–30%, 30% 초과의 판단과 분산 기여율 1%, 9% 경계를 구별한다. 중간 범위는 용도와 비용 등의 조건에 따라 판단한다. 구별 범주 수 ndc≥5도 안내한다. 이는 일괄적인 센서 정확도 또는 모델 오차 규격이 아니다. https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/

[R] 예시 모델은 서로 독립인 가산 변동 성분을 가정할 때 다음과 같다.

$$
y_{ijk}=\mu+P_i+R_j+(PR)_{ij}+\varepsilon_{ijk},\qquad
\sigma_{\rm GRR}^2=\sigma_R^2+\sigma_{PR}^2+\sigma_\varepsilon^2,\quad
\sigma_{\rm total}^2=\sigma_P^2+\sigma_{\rm GRR}^2.
$$

i는 독립 제품/참조물, j는 작업자 또는 실제로 재현성을 평가할 설치·측정 조건, k는 반복, 각각의 σ는 [µm] 단위다. 상호작용을 포함하는 교차 연구의 한 예다. 제품이 계속 이동하면서 다른 단면을 반복 측정하는 것이라면 동일 시료의 반복이 아니므로 σP가 ε로 잘못 귀속될 수 있다. 물질 좌표가 고정되거나 참값이 알려진 시험편부터 시작한다.

$$
\%StudyVar=100\sigma_{\rm GRR}/\sigma_{\rm total},\quad
\%Contribution=100\sigma_{\rm GRR}^2/\sigma_{\rm total}^2,\quad
\%Tolerance=100(6\sigma_{\rm GRR})/(USL-LSL).
$$

위 정의에서 StudyVar는 연구의 전체 변동, Contribution은 전체 분산, Tolerance는 제품 양측 공차폭 [µm]을 분모로 한다. 6σ는 해당 연구의 study variation 관례를 사용하는 경우의 값이다. 미리 주어진 historical process SD를 분모로 쓰는 별도 %Process와도 구분한다. 관례 비교의 근거: Minitab 공식 도움말 위 URL; Beckert & Paim(2017), International Journal of Metrology and Quality Engineering, Critical analysis of the acceptance criteria used in measurement systems evaluation, https://doi.org/10.1051/IJMQE/2017016 (표준의 실무 기준 비교를 위한 보조 문헌).

예시 계산(R): GRR=0.5 µm, 전체 SD=2 µm, 공차폭=40 µm이면 %StudyVar=25%, %Contribution=6.25%, %Tolerance=7.5%다. 같은 장비가 서로 다른 분모에서 다른 판정을 받는다. 공정 분산이 실제로 감소하면 장비가 그대로여도 StudyVar는 증가할 수 있다. AMS가 이를 센서 악화로 분류하지 않도록 분모와 연구 목적을 기록한다.

### 4.2 VDA 5, ISO 22514-7 및 측정 프로세스 불확도

[E] ISO 22514-7:2026 공개 범위는 측정 작업에 대한 능력지표 CMS/CMP 또는 능력비 QMS/QMP를 다루며 단순 1차원 측정 프로세스를 주된 대상으로 한다. 2021판과 2024 수정본은 발행기관의 이력에서 이전 판으로 표시된다. 최신판 수치 조항 전문: not found(유료). https://www.iso.org/standard/89276.html ; https://www.iso.org/standard/80624.html

[C] Beckert & Paim(2017, International Journal of Metrology and Quality Engineering)의 당시 VDA 5 실무기준 분석은 QMS≤15%, QMP≤30%, 초기 분해능이 공차폭의 5% 이하라는 권고를 설명하며 AIAG와 coverage의 차이를 지적한다. 이 수치를 2026 ISO 또는 2021 VDA 최신판의 모든 세부 적용에 무조건 동일하게 적용할 근거는 not found. 공식 최신판은 구매 가능한 문헌이며 고객별 요구를 확인한다. https://doi.org/10.1051/IJMQE/2017016 ; https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021

양측 공차폭 T=USL−LSL [µm], 확장불확도 UMS,UMP [µm]인 통상적 비교의 정의는 다음과 같다(위 2017 문헌의 구판 기준 비교를 따름).

$$
Q_{MS}=100\frac{2U_{MS}}{T},\qquad Q_{MP}=100\frac{2U_{MP}}{T}.
$$

Q [%]는 불확도에 해당하는 폭 2U와 제품 공차폭의 비율이다. 단측 규격, 미세 공차 특례, 복잡한 측정량은 같은 식을 강제 적용하지 않는다. 예로 T=40 µm, UMS=2 µm, UMP=5 µm라 가정하면 QMS=10%, QMP=25%다. 이 수치는 계산 예일 뿐 실측 계측기 능력이 아니다.

[R] 장비의 불확도와 작업 전체 불확도를 분리한다. 기준 핀 교정불확도, 위치·기울기·온도·반복·시간 동기화 및 모델 계수의 영향은 입력에 중복되지 않게 기록한다.

$$
u_c^2=J\Sigma J^\mathsf{T},\qquad U=k u_c .
$$

Σ는 입력 추정치의 공분산 행렬, J는 보고 폭에 대한 민감도 벡터, uc와 U는 보고 폭과 동일한 길이 단위다. k는 선택한 포함인자이며 명시한다. 실제 시험의 반복성/측정기 분해능/제조사 허용오차를 중복된 분산 항으로 넣지 않는다. 2021판 공개 미리보기의 측정 불확도와 입력량 정의, 최신판의 범위를 참조하되 구판을 현행판으로 인용하지 않는다. https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A22514%3A-7%3Aed-2%3Av1%3Aen ; https://www.iso.org/standard/89276.html

### 4.3 검사 합격과 보류: 세 번째 상태가 필요한 이유

[E] ISO 14253-1:2017의 공개 범위 및 ILAC G8:09/2019는 측정불확도를 고려한 적합성 판단을 다룬다. https://www.iso.org/standard/70137.html ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/

[R] 보수적인 예시 규칙을 다음처럼 구현할 수 있다(특정 표준의 모든 기본 규칙을 복제했다는 의미가 아니다).

- accept: y−U≥LSL 그리고 y+U≤USL.
- reject: y+U<LSL 또는 y−U>USL.
- 그 외: indeterminate(보류/재검사), 또는 미리 승인한 다른 위험 기반 규칙.
- invalid나 미검사는 indeterminate와도 구분한다.

y, U, LSL, USL은 모두 동일 측정량과 단위다. 제품의 면적 등가 직경 규격과 광학 측정축 폭을 바로 비교해서는 안 된다. 오판 비용과 고객 승인 조건으로 규칙을 결정한다. 예: 공차 9.980–10.020 mm, U=0.004 mm인 경우 위 규칙의 수용 영역은 9.984–10.016 mm다. 이는 가드밴드 계산 예이며 업체의 실측값이 아니다.

## 5. (d) 공개 기준 핀·회전 기준물·실무 교정 데이터

### 5.1 새로 확보한 실제 기준 핀의 독립 교정 데이터 [P]

Ahmed ElMelegy(2024), AFRIMETS Supplementary Comparison AFRIMETS.L-S2.4.n01 (2019–2022), Final report: Calibration of Pin Gauges, NIS Egypt/AFRIMETS, BIPM KCDB 공개 보고서.
https://www.bipm.org/documents/20126/45452078/AFRIMETS.L-S2.4.n01.pdf/5e8d0039-18dc-36bd-24da-f310c1da383e?t=1721299089855&version=1.1

문서 위치: §5–6 및 Table 3(인쇄 p.7–8, 물체와 교정방법), Table 4(p.9, 참가기관 값과 U), Table 5(p.9, 추적성), Table 6–7(p.10, 전후 안정성 및 조정된 표준불확도), Table 8(p.11, 비교기준값 CRV와 k=2 확장불확도), Figure 3(p.12–13, 비교 결과), Table 10(p.15, En).

Table 8 발췌(길이 mm, 확장불확도 µm로 변환). 동일 물체의 NIS 초기/최종 값 및 U도 Table 4에서 함께 표시한다.

| 공칭 핀 크기 [mm] | CRV [mm] | U(CRV), k=2 [µm] | NIS 초기 [mm] / U [µm] | NIS 최종 [mm] / U [µm] |
|---:|---:|---:|---|---|
| 0.50 | 0.49899 | 0.817 | 0.499 / 1.5 | 0.499 / 2.0 |
| 0.75 | 0.74861 | 0.864 | 0.748 / 1.5 | 0.749 / 2.0 |
| 1.00 | 0.99899 | 0.868 | 0.999 / 1.5 | 0.999 / 2.0 |
| 5.05(주의) | 5.04835 | 0.848 | 5.048 / 1.5 | 5.049 / 2.0 |
| 10.00 | 9.99969 | 0.874 | 9.999 / 1.5 | 10.000 / 2.8 |

주의: §5 및 Table 4는 네 번째 물체를 5.05 mm라고 적었으나 Table 8의 공칭 칸은 5.00 mm이다. CRV는 5.04835 mm로 제시된다. 이 불일치를 정정하지 않고 원문 메타데이터 두 값을 모두 기록하며, 물체 ID 확인 전 사용 보류한다. 위 수치는 웹 추출 표의 전사이며 페이지 이미지 재확인에 실패했다.

Table 3에 제시된 방법에는 비교기와 게이지 블록, 외측 마이크로미터, Trimos 등이 포함된다. Table 5에는 나이지리아 기관의 추적성이 명시되지 않았다고 기록되어 있으므로 모든 참가 데이터에 무조건 동일한 추적성 품질 라벨을 붙이지 않는다. 초록의 참가국 표현과 결과표의 6기관도 구분한다. 국가 계량 비교는 특정 물체를 사용한 결과다. 레이저 마이크로미터의 raw scan 데이터나 센서 불확도인 것은 아니다.

[R/P] nominal 0.5 mm를 참값으로 놓으면 CRV와 1.01 µm 차이가 나고, 0.75 mm의 경우 1.39 µm 차이다. 두 물체에 대한 단위 변환 및 calibration artifact reference 기능을 테스트할 수 있다. 명목값을 참값으로 넣는 단순 오류를 방지한다. NIS의 전후 표시값 차이는 여러 핀에서 1 µm이며(위 표시 자릿수 기준), 이는 운송/취급과 측정 변동을 합친 비교이지 장비 drift 실측 계수로 사용할 수 없다.

원문 §9.1의 방법은 Δins=|xafter−xbefore|, 추가 표준불확도 uad=Δins/(2√3)으로 표시되어 있다. 이 값은 기준물 안정성 처리법이며 시뮬레이터 센서 노이즈에 그대로 추가할 상수가 아니다. Table 10의 10 mm 핀에서 ZMA의 |En|=1.38로 기준을 초과한 사례가 있다. 원문이 설명하는 정규화 오차:

$$
E_n=\frac{x_i-x_{CRV}}{\sqrt{U_{ai}^2+U_{CRV}^2}}.
$$

xi,xCRV 및 확장불확도 Uai,UCRV는 동일 길이 단위, En은 무차원. 원문에서는 |En|≤1을 만족하는지 판단한다. CRV 산출에 참가값이 포함된 비교 데이터이므로 이를 완전히 독립인 레이저 홀드아웃이라고 부르지 않는다. 모델 검증에서 공분산을 무시하는 식을 일반화하지 않는다. 출처는 같은 AFRIMETS 보고서 §9–10, Table 10이다.

### 5.2 회전 기준물의 실측 사례 — 타원 표준에 가장 가까운 별도 증거 [P]

Charles P. Reeve(1979), The Calibration of a Roundness Standard, NBSIR 79-1758, National Bureau of Standards, June 1979. https://doi.org/10.6028/NBS.IR.79-1758 ; 공개 원문 https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir79-1758.pdf

§7 Example 및 Figure 7.1–7.3(인쇄 p.15–17; PDF 페이지 인덱스 20–22)에 glass hemisphere의 실제 회전 교정 예가 있다. 30°씩 자세를 바꾼 12 traces, 각 trace에서 30° 간격 12점이다. Figure 7.1은 12×12=144개 polar chart 읽기값, Figure 7.2는 분리한 workpiece와 spindle의 방향별 프로파일, Figure 7.3은 형상 그림이다. 입력에 사용한 scale은 5.56 microinch/chart unit이다(1 microinch=0.0254 µm).

| 원문의 Figure 7.2 항목 | 원문 단위 µin | µm 환산 |
|---|---:|---:|
| 잔차 표준편차 | 0.50 | 0.01270 |
| 프로파일 추정의 표준편차 | 0.13 | 0.003302 |
| 프로파일 추정의 3σ 수준 불확도(본문의 정의) | 0.38 | 0.009652 |

이 불확도는 해당 접촉식 기준물 프로파일의 분석에 해당한다. 레이저 측정기의 σ 또는 현대 ISO/IEC 17025 교정성적서의 완전한 불확도 예산이 아니다. PDF 추출상 §7의 물체 ID와 Figure 7.3 표기가 달라 보이므로 원본 이미지 확인 전 ID 일치를 단정하지 않는다.

NIST/SEMATECH e-Handbook §2.3.4.4.2도 회전 기준을 달리한 다중 trace 설계에서 스핀들과 물체의 오차를 분리하는 방법을 설명한다. https://itl.nist.gov/div898/handbook/mpc/section3/mpc3442.htm

[R] 이 공개 사례는 독립 원형도 측정기의 오류 분리와 데이터 구조 검증용이다. 고정된 좌표에서 발생하는 오차와 물체와 함께 회전하는 형상의 차이를 측정해야 한다는 점에 가치가 있다. 일반적인 구조는 uij=r(θi+φj)+e(θi)+cij로 표현할 수 있다. uij,r,e [길이]는 반경 편차, 스핀들 오차, cij는 중심 이동 및 잔차를 포함한다. 이는 설명을 위한 간략화이며 NBS의 정확한 부호·제약·최소제곱식은 원문 §4와 Figure 7을 사용한다. 절대 반경·타원의 A,B 및 레이저의 동적 외경 출력이 없는 이상 타원 투영 정확도 검증으로 승격할 수 없다.

### 5.3 실물 표준 확보 경로와 불확도 조건 [E/M/N]

DAkkS(2025.7.29), Mahr GmbH, 인정서 D-K-15074-01-01 부속서, CMC 표 p.7 of 9, DIN ISO 1101:2017 조건:
https://www.mahr.com/fileadmin/user_upload/_assets/3_Group/Zertifikate/Deutschland_ISO_17025/2025_Mahr_DAkkS_Akkreditierung_ISO_17025_Goettingen_EN.pdf

| 교정 대상 | 명시된 형상 범위 [µm] | 대상 지름 [mm] | 명시된 확장불확도 [µm] |
|---|---:|---:|---|
| roundness standard | 원형도 편차 ≤10 | 3–100 | 0.025 |
| flick(평탄부가 있는 원통) | 0.5–20 | 3–100 | 0.05+0.025 RONt |
| multi-wave standard | ≤20 | 50–150 | 0.1+0.025 RONt |

RONt는 해당 원형도 편차 [µm]다. 이 인정범위는 해당 기관의 교정능력 예시이며 특정 판매품의 인증 값 또는 각도별 실측 프로파일이 아니다. 현재 인정범위의 효력, 주문 시의 실제 교정방법, 원하는 작은 타원 기준물 크기 및 불확도 확보 여부는 별도 확인이 필요하다. 작은 원형도 편차를 가진 multi-wave/flick을 타원이라고 부르지 않는다.

Zumbach ODAC의 FAQ는 외경이 알려진 핀과 홀더를 이용한 검증 및 국가/지역 표준 추적성 확보 가능성을 설명한다. 또한 Zumbach QC 오프라인 계측 시스템은 회전 옵션과 축별 직경·타원도 측정 및 데이터 관리 기능을 제공한다. https://zumbach.com/products/odac/ ; https://zumbach.com/products/qc/

실무 교정 서비스의 공개 예로 Gauge Advisor는 정해진 외경 범위의 핀/축별 검증, as-found 및 조정 시 as-left 보고서, 기준물 성적서 제공 조건을 설명한다. 이는 서비스 설명이지 공인 인정범위를 독립 확인한 것이 아니다. https://gaugeadvisor.com/laser-micrometer-calibration/

NIST의 별도 고정밀 길이 계측 개발 자료: John R. Stoup(2016), An Ultra High Accuracy 1D Laser-Based Micrometer for Diameter Measurement, NIST 공개 발표 자료. 목표 확장불확도 k=2에서 20 nm 미만, 물체 직경 범위 0.02–55 mm라고 초록에서 설명한다. 목표값이며 인라인 그림자 계측의 보증값이 아니다. https://www.nist.gov/publications/ultra-high-accuracy-1d-laser-based-micrometer-diameter-measurement

**결손 정리:** 공공 웹에서 내려받을 수 있는 독립 교정 타원 표준의 A,B, 각도 원점 및 방향별 투영 폭 전체의 인증 데이터와 이동 중 레이저 측정 raw scan/불확도가 동시에 존재하는 세트: not found. 실제 표준물의 구매 가능성과 시계열 공개는 다른 문제다. AFRIMETS 핀, NBS 원형도 trace, Mahr 인정범위, Zumbach 장비 사양을 결합해 한 물체에서 얻은 paired dataset이라고 등록하면 안 된다. 필요한 타원 표준은 독립 CMM/원형도 교정 및 방향별 참조 폭을 요청하여 별도로 확보한다.

## 6. (e) 실무형 홀드아웃: 설치 인수에서 검사 정책 검증까지

### 6.1 검증 상태를 분리한다 [R]

| 테스트 | 입력과 예상 결과 | 근거/현 상태 |
|---|---|---|
| V0 기하 단위시험 | 원형, §2.2의 45° 타원 반례, 순수 이동, 필터 창 변화 | 계산 가능. 구현 실행은 미수행 |
| V1 참조 데이터 파서 | AFRIMETS Table 4/8의 명목/참값/U, NBS Figure 7.1–2의 회전 및 프로파일 데이터 | 공개 수치 있음. 파서/알고리즘 시험 미수행 |
| V2 정적 계측기 SAT | 학습 핀과 다른 시리얼의 독립 핀, 중심/경계 위치, 축별 보고 폭 | 실제 장비와 성적서 필요, not found |
| V3 동적 홀드아웃 | 독립 인증 타원 및 축방향 형상의 시간 이력, 실제 레이저 보고값 | 공개 완성 데이터 not found; 아래 실험 계획 |
| V4 정책 홀드아웃 | 사전 점검·청소·조정·검사 모드 변경 전후와 생산기록 | 해당 라인 자료 not found |

출처 및 설계 근거: https://www.bipm.org/documents/20126/45452078/AFRIMETS.L-S2.4.n01.pdf/5e8d0039-18dc-36bd-24da-f310c1da383e?t=1721299089855&version=1.1 ; https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir79-1758.pdf ; https://zumbach.com/products/odac/ ; https://www.iso.org/standard/89276.html

### 6.2 구체적인 V3 시험 계약(실험 전 작성하는 예시)

[R] 장비 선택 예: ODAC 100 J/EN 표준, DT100, 단축, 1000 scans/s, 제조사 0.1 s 평균 사양을 가진 구성. 목표 단면: 약 10 mm 원형 핀과 장축 10.020/단축 9.980 mm 부근의 타원 표준. 이는 제작 목표치이지 성적서 값이 아니다. 타원 기준물의 실제 축·윤곽·회전 방향 원점 및 해당 온도와 위치의 불확도가 확보되지 않으면 시험 미실시 상태로 둔다. raw scan 접근이 불가능하면 접근 가능한 출력 채널만 검증하고 V3-raw는 not found로 남긴다. 출처: 장비 조건 https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf ; 기준물 교정 설계 https://itl.nist.gov/div898/handbook/mpc/section3/mpc3442.htm

교정용 pin 세트와 홀드아웃 pin/타원 표준은 시리얼과 시험 일자로 분리한다. 평가용 레이저 출력은 보지 않고 독립 CMM/원형도 참조값 및 입력이력만 모델 개발자에게 제공한다. 광학·기하 추정 모델과 검증 계약 버전, 교정 버전, 시험 스크립트 해시를 먼저 봉인한다.

| 실험 구간 (유효 측정시간; 교체·정착 시간은 별도) | 사전 정의한 입력 이력 | 비교할 관측량 |
|---|---|---|
| S1 0–2 s | 원형 참조물, v=ω=0, 중심, 안정된 온도 | 평균 보고 폭, 반복성, 기준값 대비 bias |
| S2 2–4 s | 동일 핀, 중심에서 x=+5 mm 위치로 이동·정착. 실제 이동 이력 기록 | 위치오차와 valid 전환, 정착 후 평균 |
| S3 4–6 s | 동일 핀, 중심 복귀 및 정착 | 복귀 편향·재현성 |
| S4 6–8 s | 타원 참조물, 중심, v=0, θ−φ=0°,45°,90°,135° 순서, 각 자세 0.5 s의 유효 창 | 방향별 폭과 반례, 평균·최대·최소 |
| S5 8–10 s | 동일 타원, 고정된 축 위치, 목표 회전 5 rev/s=10π rad/s | 원시 폭의 10 Hz 주성분, 축/위상별 값 및 0.1 s 평균 응답 |
| S6 10–11 s | 별도 길이 100 mm 이상(빔·이송 여유 추가)의 인증 단면 구간, v=100 mm/s, 목표 5 rev/s, 시작 소재좌표 기록 | 시간·소재좌표별 raw/PLC 출력, 유효율과 지연 |
| S7 별도 paired arm | 제품 및 입력을 동일하게 재현하고 승인된 점검·청소/조정 또는 검사 집계만 한 가지 변경 | as-found/as-left의 기준 편향, 검사 판단, 정비 사용불가시간 |

여기서 S4의 자세 교환·안정화, S5의 회전 가속 등은 표의 유효시간에 억지로 포함시키지 않고 별도 타임스탬프로 기록한다. 5 rev/s 및 100 mm/s는 제안한 시험 목표일 뿐 허용 속도 사양이 아니다. 1000/s라면 한 바퀴당 이론 200샘플, 반회전당 100샘플이다. 0.1 s는 회전 타원의 폭의 기본 주기 한 개에 해당하므로 평균이 10 Hz 성분을 감쇠할 수 있다. 실제 펌웨어 창 길이/타입/시각 및 센서 출력률은 사전 SAT에서 확정한다. 한 축에서 이 시험을 수행한 뒤 실제 다축 프로파일은 별도 시험한다.

실험의 입력/결과 스키마(필수): experiment_id, arm_id, artifact_serial, reference_certificate_id, material_coordinate_mm, input_time_s, angle_rad, angular_velocity_rad_s, velocity_mm_s, center_mm, axis_id, axis_angle_rad, product_temperature_C, head_temperature_C, device_serial, calibration_version, firmware_version, scan_timestamp_s, window_start_s, window_end_s, output_timestamp_s, observed_width_mm, reference_width_mm, reference_u_mm, valid_flag, invalid_reason, inspection_rule_id, intervention_id, sensor_down_time_s, line_blocked_time_s. 동적 참조와 실제 보고값의 타임스탬프 매핑을 저장한다. 이 데이터 계약 자체는 R이다.

### 6.3 독립 참조와 예측 관측을 따로 비교

[R] 독립 윤곽의 각 방향 참조 폭을 wref,j(t) [mm]라 하고, 보고창에서 같은 측정량으로 집계한 값을 wref,window [mm]라 한다. 장비 출력 yobs와 모델 예측 ŷ는 [mm]다.

$$
e_{\rm inst}=1000(y_{\rm obs}-w_{\rm ref,window}),\qquad
r_{\rm model}=1000(\hat y-y_{\rm obs}).
$$

두 오차는 [µm]로서 목적이 다르다. 모델은 정확히 잘못 측정하는 센서를 모사할 수도 있고, 실제 센서가 참값에 가깝더라도 모델은 틀릴 수 있다. 성적서 U와 모델 불확도, 시간 불일치의 영향을 별도 계산한다.

$$
{\rm Bias}=\frac{\sum r_i}{n},\quad
{\rm RMSE}=\sqrt{\frac{\sum r_i^2}{n}},\quad
{\rm MaxAE}=\max_i|r_i|,\quad
R_{\rm valid}=\frac{n_{\rm valid}}{n_{\rm planned}}.
$$

오차 지표는 µm, 유효율은 0–1 비율이다. n은 시간·축·보고창을 정합한 유효 쌍 개수이며 planned는 예정된 출력 개수다. 이동 중 인접 스캔이 독립 반복이라고 가정하지 않는다. 반복 시험의 평균·분산·상관 및 시간지연(µs 또는 ms)도 따로 비교한다. 정합 실패나 오염 때문에 누락된 구간을 무시하고 합격을 선언하지 않는다. 광학 관측 검증과 적합성 평가의 분리를 지지하는 기준: https://www.iso.org/standard/89276.html ; https://www.iso.org/standard/70137.html

### 6.4 허용차를 사전에 결정하는 실제 예

[R] 제품 공차가 알려지지 않았으므로 가상의 10 mm±20 µm(T=40 µm) 규격과 중심에서 최대 오차 사양 2 µm인 위 프로파일을 예로 들겠다. 이 모델의 목적은 제어/검사 정책 비교이며 모델 잔차 최대 허용차를 5 µm, |Bias| 2 µm, RMSE 3 µm 이하로 *시험 전에* 가정할 수 있다. 참조 폭의 Uref 목표를 1 µm 이하로 먼저 협의하고, 확보하지 못하면 실험 재설계 또는 판정 보류로 처리한다. 이는 산업 표준이 정한 T104의 강제 숫자가 아니라 공차·사양·용도의 예산 배분 예다.

모델의 평균 응답 잔차 확장불확도 UΔ를 해당 µm 단위로 계산하고, 주요 조건별 보수적 점검에서 |rmean|+UΔ≤τ를 적용할 수 있다. τ [µm]는 사전 지정한 모델 허용오차다. UΔ에 참조·예측·계측의 상관이 있으면 포함하되 같은 참조에서 이미 전파된 성분을 중복 합산하지 않는다. 확률 모델의 무작위 잡음을 재현하는 데 개별 실제 잡음 샘플과 일치할 것을 강제하지 않고 반복 운전의 평균·표준편차·검출률과 비교한다. 표준의 적합성 규칙 참고: https://www.iso.org/standard/70137.html ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/

유효율 목표 및 허용 검출지연은 실제 라인이 검출해야 하는 최소 결함 길이, 소재 속도와 후속 격리 장치 거리로 결정한다. 분류 위험은 실제 제품 공차에 대해 허용 가능한 false accept/reject 위험을 품질 담당자가 정한다. 사전 승인 없이 임의의 100% 유효율·실험 반복 수·위험수준을 표준값으로 선언하지 않는다. V3의 실물 관측 결과·합격 여부: not found / 미실행.

## 7. 검사·정비 레버와 생산능력

### 7.1 현장 주기 관리: 달력시간만으로 교정을 예약하지 않는다

[E] ILAC/OIML 공동 지침 ILAC-G24:2022 / OIML D 10:2022, Guidelines for the determination of recalibration intervals of measuring equipment, §5–6 및 Table 1은 여러 주기 검토 방식을 비교한다. https://www.oiml.org/en/files/pdf_d/d010-e22.pdf/%40%40download/file/D010-e22.pdf

| 방식 | 시뮬레이터의 레버/이력(R) |
|---|---|
| staircase(달력시간) | 사전에 정한 기준 내외 여부와 주기 증감 규칙 |
| control chart | 독립 기준 핀 점검 residual의 장기 추세 |
| in-use time | 실제 가동·노출 시간 누적. 휴지 중 드리프트가 있는 장비에는 단독 사용 금지 |
| in-service/black-box check | 짧은 중간 확인에서 기준 초과 시 전체 교정/조정 |
| 기타 통계 접근 | 여러 장비의 수명, 드리프트, 이력에 맞는 추정 및 위험-비용 균형 |

지침 §6.5는 자주 수행하는 중간 확인(예를 들어 매일 또는 더 자주)을 설명하나 그것을 모든 레이저 센서의 필수 주기로 규정하지 않는다. 명시된 규범적 요구가 없다면 고정 주기를 영구적으로 유지하는 것보다 성능 이력을 검토한다. Table 1은 간단한 점검 방식의 높은 가용성을 정성적으로 평가한다. 레이저 장비의 권장 정비 시간, 점검 비용, 상태별 드리프트 확률: not found.

[C] SIKORA의 움직이는 부품이 없는 장비에 대한 calibration/maintenance-free 설명과 Zumbach의 자동 보정/지속 교정 설명은 정상 운전에서의 제조사 설계 주장이다. 이것이 독립 확인, 광학 창 청소, 설치 변동 점검, 품질시스템상 교정 관리가 전혀 필요 없음을 증명하지 않는다. 실제 ODAC의 기준 핀 검증 기능과 광학 창 오염 표시가 반례다. https://sikora.net/en/products/laserseries2000/ ; https://zumbach.com/products/odac/ ; https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf

### 7.2 개입 라벨을 데이터 구조로 고정 [R]

| 개입 | 상태의 변경 | 독립 확인 |
|---|---|---|
| inspection_plan_change | 축 사용, 판정 분모, raw/평균 모드, 샘플률, 가드밴드 | 동일 제품·구간의 별도 참값 라벨과 오판, 누락 |
| check_only | 기준 핀 점검 결과, 알람 및 다음 교정 예정 | 추적 가능한 핀; 이 사건 자체로 gain이나 offset을 리셋하지 않음 |
| alignment_adjust | 센서 좌표와 위치 map | 독립 위치/각도, 조정에 미사용한 핀 |
| optical_cleaning | 광학 오염 상태, valid/편향 모델 | 동일 독립 핀 및 제품의 전후 관측 |
| calibration_adjust | g,b 등 교정계수/버전 | as-found/as-left 및 별도 검증 핀 |
| sensor_replacement | 개별 장비·설치/교정/필터 버전, 준비시간 | SAT 및 검증 핀 |
| process_tool_maintenance | 가공의 A,B, 표면/공정 상태와 생산 가용성 | 센서와 독립인 제품의 실측 치수 및 양품량 |

실무 근거: ILAC-G24/OIML D 10 https://www.oiml.org/en/files/pdf_d/d010-e22.pdf/%40%40download/file/D010-e22.pdf ; 핀 및 오염 점검 https://zumbach.com/products/odac/ ; https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf ; as-found/as-left 서비스 예 https://gaugeadvisor.com/laser-micrometer-calibration/

[R] 계측 상태는 임의의 선형 drift나 random walk를 고정 채택하지 않는다. 예를 들어 b(t+Δt)=b(t)+μbΔt+ηt라는 후보에서 μb [mm/s]와 ηt [mm]는 점검 이력으로 식별할 때만 활성화한다. 정비 종류별 as-found와 as-left의 독립 residual을 쌍으로 보존하며 정비 효과를 무조건 b=0으로 두지 않는다. 기준물 자체의 운송/온도 변화도 계측기 drift와 분리한다. 계수의 실제 측정 범위는 not found.

### 7.3 장비 가용성·생산 손실·품질의 분모

[E] SEMI E10, Specification for Definition and Measurement of Equipment Reliability, Availability and Maintainability (RAM) and Utilization, SEMI 공개 설명 및 공식 카탈로그는 상호 배타적 장비 상태, MTBF, MTTR, 예방정비 소요시간, uptime과 utilization을 설명한다. 반도체/관련 장비 기준이므로 금속·압출 라인의 레이저 외경 시험 표준으로 사용하지 않는다. 이번에는 생산능력 상태 원장의 설계 근거다. https://www.semi.org/en/Standards/CTR_031244 ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization

[R] 공통 엔진의 측정기와 생산라인 상태 각각을 배타적으로 저장한다. planned maintenance, unplanned down, operating, standby 등 세부 상태를 매핑하되 아래 식은 프로젝트용 지표이며 SEMI E10의 모든 지표 정의를 재현한 것이 아니다.

$$
A_{\rm gauge}=1-\frac{T_{\rm gauge,unavailable}}{T_{\rm planned}},\qquad
A_{\rm line}=1-\frac{T_{\rm line,blocked}}{T_{\rm planned}}.
$$

시간 [s], 분모는 동일 계획 운전 구간이다. line blocked는 버퍼/우회 등을 고려해 실제 차단된 시간의 합집합으로 정의하고 센서 정비시간을 중복 차감하지 않는다. 센서 정비 중 이미 다른 고장으로 라인이 멈췄다면 중첩시간을 새 손실로 중복 계산하지 않는다.

$$
MTTR^*=\frac{\sum_{\rm completed\ repairs}T_{\rm repair}}{N_{\rm completed\ repairs}},\qquad
MTTPM^*=\frac{\sum_{\rm completed\ PM}T_{\rm PM}}{N_{\rm completed\ PM}}.
$$

단위는 s/건(평균 시간), 분모는 각 유형의 완료 건수다. 실제 E10에 맞추려면 상태 및 지표 정의의 적용판 전문을 확인한다. 시험 종료 시 미완료 작업은 별도 censored duration 및 건수로 보고하고 평균 계산에서 몰래 제외해 성능을 좋게 만들지 않는다.

$$
G_{\rm true}=\frac{N_{\rm independently\ good}}{T_{\rm planned}},\quad
FA=\frac{N_{\rm independently\ bad,\ accept}}{N_{\rm independently\ bad}},\quad
FR=\frac{N_{\rm independently\ good,\ reject}}{N_{\rm independently\ good}}.
$$

Gtrue [개/s], FA·FR [비율]. 연속재의 경우 부품 개수 대신 사전 지정된 길이 구간 또는 생산 길이 [m]를 사용하고 길이 기준과 개수 기준을 혼용하지 않는다. FA/FR의 분모는 동일 독립 감사 표본 중 각각 실제 불량/양품인 수이며, 미검사·invalid·보류도 별도 결과로 보고한다. 분모 0이면 N/A, 독립 참값 없으면 not found. 단위 시간당 실제 양품 처리량의 독립 판정 기준으로 제품 표준 및 불확도 규칙을 고정한다. https://www.iso.org/standard/70137.html ; https://webstore.iec.ch/en/publication/3536

[R] 기준판과 개입판에서 동일한 제품/외생 조건 및 시드를 사용한다. 센서 점검만 바꾼 경우 실제 형상 생성기를 동일하게 유지한 실험과, 센서 피드백으로 가공을 바꾸는 폐루프 실험을 분리한다. 정비 시간이 생산능력을 소비했는지 actual line state로 집계하며, 품질 개선과 경제성 개선을 각각 판정한다. 장비가 좋아 보이지만 검사만 덜 했거나 보류품이 늘어난 경우 진짜 개선으로 채택하지 않는다.

## 8. 현장 사례와 학술 방법의 간극

### 8.1 현장 사례 — 센서 단독이 아니라 공정 제어의 일부

[M] Zumbach Electronic AG, 2025-10-20, Intelligent Extrusion Systems (iES) Elevates PE-Xa Pipe Quality Production with Zumbach Electronic Integration, 회사 사례 보고; 산업 매체 Extrusion International 6/2025, p.52에도 같은 사례가 실렸다. 
https://zumbach.com/news/intelligent-extrusion-systems-elevates-pe-xa-pipe-quality-production/ ; https://www.extrusion-info.com/upload/magazines/extr_int_usa/6-2025/52/

iES의 압출라인 사례는 12–63 mm 및 63–140 mm의 관 응용을 설명하며 레이저 외경/타원도 장비, 초음파 및 별도 결함 감지기, USYS 제어를 조합한다. 전단·최종단에서 검사하는 구조도 언급된다. 이는 제품 외경만으로 벽 두께나 결함을 대신 측정하지 않는 실제 구성의 예다. 전체 제품 범위가 특정 레이저 헤드의 측정범위와 동일하다고 가정하지 않는다. 독립 전후 생산량·불량률·정비시간의 원시 비교표: not found. 회사의 품질 향상 설명은 인과 효과 크기로 입력하지 않는다.

[M] WIRE 산업지, Jörg Dambock, 2022-12-04로 표시된 Online measurement of diameter, eccentricity and ovality / Centerview 8000 automotive extrusion lines. (웹 표기 날짜 형식에 따라 월/일 해석 차이가 있을 수 있으므로 표기 그대로.) 자동차 케이블 생산에서 외경과 편심·타원도를 함께 측정하는 장비 사례를 설명한다. https://testing.umformtechnik.net/wire/Content/Reports/Online-measurement-of-diameter-eccentricity-and-ovality . 특정 생산라인의 독립 실측 검증자료: not found.

[R] 두 사례가 시사하는 구현 방향은 공통 외경 센서에 두께·편심·표면 결함 모델을 혼합해 하나의 오류 변수로 만들지 말고 독립 측정 연산자, 데이터 시각과 각각의 참조 측정으로 결합하는 것이다. 하나의 측정값으로 모든 품질 변동을 설명하거나 교정 개입을 공정개선으로 자동 연결하지 않는다.

### 8.2 학술적 이상 모델과 실무 계약의 차이

| 모델 중심 접근 | 현장에서 추가되는 요구 | 우리 시스템 결정 |
|---|---|---|
| 타원 폭의 정확한 수식 | 설치거리, 영역, 각도, 검출 모드별 사양 | geometry operator와 instrument profile 분리 |
| 무한한 시간/공간 샘플 | 축별 원시율·출력률·누락·평균창 | 동적 샘플 scheduler와 valid 사유 분리 |
| 센서 잡음을 σ 하나로 표현 | MPE, repeatability, resolution, expanded U, 위치오차의 정의가 다름 | 근거 유형과 조건이 없는 σ는 미식별로 등록 |
| 평균 오차가 작으면 좋은 모델 | 제품 규격 적합성, 검사능력, 검사 위험, 비용 | RMSE, MSA, QMP, FA/FR의 분모 별도 |
| 반복 실험을 무비용으로 실시 | 중간점검·정비의 가용성 및 생산 차단 | 개입 상태 원장, paired throughput |
| 한 장비의 관측으로 학습/검증 | 별도 추적 가능한 기준물, 승인된 판정, 보류 상태 | 독립 참조 및 홀드아웃 봉인 |

이는 연구자의 일반적 관행 전체를 평가한 통계가 아니라 선행 보고서의 기하 모델과 이번에 확인한 제조사·표준의 요구를 비교한 설계 정리다. 근거: https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf ; https://www.iso.org/standard/89276.html ; https://www.iso.org/standard/70137.html ; https://www.oiml.org/en/files/pdf_d/d010-e22.pdf/%40%40download/file/D010-e22.pdf ; https://www.semi.org/en/Standards/CTR_031244

## 9. 라이브러리 등록 및 채택 판정

[R] 현 단계는 proposed/industry-specification-mapped 및 public-reference-identified. 정적/동적 독립 검증 통과 아님. 다음처럼 등록한다.

- physics operator: projected_width(원형/타원/독립 윤곽); 실제 제품 형상과 분리.
- instrument profiles: ODAC100-J-DT100, SIKORA2010T 등 서로 독립된 프로파일. 사양 출처, 버전, 조건, MPE/accuracy/3σ/U/q 구분, 알려진 조건과 미식별 계수.
- inspection profile: raw-rate, output-rate, filter, axes, reference-temperature, measurand, product-spec-version, decision-rule, invalid policy, audit sampling.
- reference artifacts: 기준 핀 CRV/불확도 및 원형도 다중 trace를 서로 다른 데이터 유형으로 등록. 인증된 타원/이동 raw 데이터는 pending.
- intervention log: check_only, calibration_adjust, cleaning, alignment, process_maintenance, inspection_change와 비용/차단 이력을 구분.
- 판정 계약: 설치 정적 시험 → 동적 블라인드 홀드아웃 → paired 품질/생산 비교를 순차 실행하고, 근거가 없는 단계에서는 not found/pending 상태를 유지.

이 설계는 벤더의 운영 사양 및 표준의 범위를 적용할 뿐 특정 모델의 현장 정확도 또는 경제적 개선을 입증하지 않는다. 수식은 추적 가능한 구현 제안이며 실제 미확인 계수는 채우지 않았다. 타원 표준의 공개 교정 원시자료, 인라인 광학 장비의 독립 동적 검증, 현장 정비 생산능력 손실값 확보가 남은 핵심 작업이다.

## 10. 이 시각이 우리 사례에서 바꾸는 것 — 최종 권고/출처 대응표

| 변경 권고 | 근거 수준 | 직접 지원하는 원문 URL |
|---|---|---|
| 장비별 빔 폭·측정거리·유효영역·중심/영역 MPE·집계시간을 저장 | M/R | https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf |
| 축별 폭, 극값 방식, 타원 적합 방식을 구분하고 벤더 홍보 수치를 검출률로 사용하지 않음 | M/R/C | https://sikora.net/en/products/laserseries2000/ ; https://www.nordson.com/en/products/measurement-and-control-products/accuscan-6000 |
| 축별 주사율과 PLC 보고율, 소재 위치와 시간창을 별개 상태로 관리 | M/R | https://zumbach.cubegrafik.com/app/uploads/pr-odac-100-en-zumbach-electronic.pdf ; https://zumbach.com/products/odac/ |
| 제품별 실제 치수 측정량을 먼저 확정 | E | https://webstore.iec.ch/en/publication/3536 ; https://www.iso.org/standard/32202.html ; https://store.astm.org/standards/b258 |
| MSA/GRR, QMS/QMP 및 모델 RMSE를 별도 판정 | E/C/R | https://www.iso.org/standard/89276.html ; https://webshop.vda.de/QMC/de/volume-05-measurement-and-inspprocesses_072021 ; https://www.aiag.org/training-and-resources/manuals/details/MSA-4 ; https://support.minitab.com/en-us/minitab/help-and-how-to/quality-and-process-improvement/measurement-system-analysis/supporting-topics/gage-r-r-and-wheeler-s-emp-studies/is-my-measurement-system-acceptable/ |
| 보류/미검사/invalid와 합격을 구분하고 사전에 의사결정 규칙 승인 | E/R | https://www.iso.org/standard/70137.html ; https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ |
| AFRIMETS 핀의 실제 참값·U·전후 안정성 자료를 부분 검증에 등록 | P | https://www.bipm.org/documents/20126/45452078/AFRIMETS.L-S2.4.n01.pdf/5e8d0039-18dc-36bd-24da-f310c1da383e?t=1721299089855&version=1.1 |
| NBS 다중 회전 trace로 참조물과 계측 오차 분리; 독립 타원 기준은 별도 확보 | P/E/N | https://nvlpubs.nist.gov/nistpubs/Legacy/IR/nbsir79-1758.pdf ; https://itl.nist.gov/div898/handbook/mpc/section3/mpc3442.htm ; https://www.mahr.com/fileadmin/user_upload/_assets/3_Group/Zertifikate/Deutschland_ISO_17025/2025_Mahr_DAkkS_Akkreditierung_ISO_17025_Goettingen_EN.pdf ; 완성된 회전 타원+동적 레이저 공개 데이터: not found |
| 독립 교정성적서 및 장비·모드·입력 이력을 봉인하고 사전 허용차로 홀드아웃 | E/R | https://www.iso.org/standard/17025 ; https://www.iso.org/standard/70137.html ; https://zumbach.com/products/odac/ |
| 중간점검, 교정, 조정 및 정비 주기를 분리해 위험-비용에 맞춰 변경 | E/M/R | https://www.oiml.org/en/files/pdf_d/d010-e22.pdf/%40%40download/file/D010-e22.pdf ; https://gaugeadvisor.com/laser-micrometer-calibration/ |
| 센서 가용성과 실제 라인 가용성·양품 처리량을 나눠 평가 | E/R | https://www.semi.org/en/Standards/CTR_031244 ; https://store-us.semi.org/products/e01000-semi-e10-specification-for-definition-and-measurement-of-equipment-reliability-availability-and-maintainability-ram-and-utilization |
| 복합 관재 품질을 외경 하나로 판정하지 않고 별도 두께/결함 연산자와 결합 | M/R | https://zumbach.com/news/intelligent-extrusion-systems-elevates-pe-xa-pipe-quality-production/ ; https://www.extrusion-info.com/upload/magazines/extr_int_usa/6-2025/52/ |
