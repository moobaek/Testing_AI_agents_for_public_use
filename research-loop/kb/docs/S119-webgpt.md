---
id: S119-webgpt
question_id: S119
domain: semiconductor-processes
source: webgpt
title: 웨이퍼 프로빙의 접촉 불량과 재검 판정
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_PROBE 행의 공정 모델·실측 연결 한계
---
# S119 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S119 연구 보고서 — 간헐적 프로브 접촉에 의한 웨이퍼 검사 가성 불량의 축약 모델

- 조사일: 2026-11-28
- 범위: wafer sort / wafer probe의 일시적인 전기 접촉 불량과 지속적인 다이 자체의 전기적 결함을 구분하고, 이산시간 제조 시뮬레이터에서 검사 결과, 재검, 검사 시간 및 양품 손실을 예측하는 모델.
- 조사 방식: 일반 웹 검색, 출판사·공공기관·표준기관·학회 원문·기업 실험 발표 자료 열람. Deep Research 미사용.
- 근거 구분: **[확립]** 물리·계측·확률 이론 또는 정의, **[실측]** 특정 실험에서 보고된 관측, **[관행]** 산업 현장에서 사용하는 방법 또는 사례, **[논쟁/미확정]** 보편화하기 어렵거나 원인·계수 식별이 불충분한 사항, **[제안]** 이번 연구에서 구성한 모델·실험 설계. **not found**는 이번 검색과 공개 접근 범위에서 요청한 근거를 확인하지 못했다는 뜻이며 존재하지 않는다는 주장은 아니다.

## 0. 결론 및 채택 판정

**추천 모델은 '다이의 고정된 전기적 진실 상태 + 프로브의 동적 접촉 상태 + 저항 및 검사 결과 관측 모델'의 결합이다.** 접촉 상태는 양호(G)와 불량(B)의 2상태 마르코프 모형으로 두고, 심한 경우 open/compliance를 별도 관측 범주로 둔다. 오버트래블(OD), 실제 척/웨이퍼 온도, 프로브 핀·사이트, 청소 이후 접촉 횟수, 전류 조건을 입력한다. 접촉 저항의 양호 상태는 Holm 계열의 물리식 또는 독립 측정한 힘-저항 곡선으로, 불량 상태의 발생과 회복은 별도의 조건부 확률로 모델링한다. 이는 본 보고서의 **제안**이며 웨이퍼 접촉 불량에 대한 검증된 단일 국제표준 확률식은 아니다. 근거: Ragnar Holm, 1967, Electric Contacts: Theory and Application, Springer, https://link.springer.com/book/10.1007/978-3-662-06688-1 ; Scott Stalnaker 외, 2003, Southwest Test Workshop, https://www.swtest.org/swtw_library/2003proc/PDF/S06_02_Stalnaker.pdf ; Lawrence R. Rabiner, 1989, Proceedings of the IEEE, https://doi.org/10.1109/5.18626 .

**왜 상태를 분리하는가?** D.S. Liu, M.K. Shih, W.H. Huang(2007, Microelectronics Reliability)은 반복 접촉에서 팁 오염과 접촉 저항의 변화를 보고했다. Sung-In Jang, Jee-Hyong Lee(2011, WCECS)는 다이/웨이퍼 자체의 문제와 검사 설비 기인 오류를 분리하는 재검 의사결정을 연구했다. Mark Banke(2010, Silicon Valley Test Conference)는 재검 회복 원인에 검사 하드웨어뿐 아니라 검사 프로그램과 오염 등도 포함했다. 따라서 재검에서 합격했다고 곧바로 접촉이 원인이었다고 확정해서는 안 된다. https://doi.org/10.1016/j.microrel.2006.07.091 ; https://www.iaeng.org/publication/WCECS2011/WCECS2011_pp1058-1063.pdf ; https://www.svtest.com/docs/TM-5A%20Comparison%20of%20Wafer%20Retest%20Methods-SVTC.pdf

| 채택 항목 | 판정 | 이유 |
|---|---|---|
| 공정 경계, 물리량, 계측 인터페이스 | 채택 | 공개 접촉 저항 및 계측 사례가 있음 |
| Holm 기반 저항 하한 및 OD-힘 관계 | 조건부 채택 | 접촉 형상과 재료별 계측이 필요함 |
| 양호/불량 접촉 마르코프 상태 + 고정 다이 결함 | 후보 채택 | 수학적 구성 가능, 웨이퍼별 전이계수의 독립 공개 검증은 not found |
| 재검 횟수와 검사 결과의 원장 | 채택 | 결과 이력과 실제 기계적 접촉 횟수를 별도 계측 |
| 보편적인 가성 불량률, 전이확률, 청소 주기 | 채택 금지 | 제품·프로브·환경에 종속; 보편 계수 not found |
| 제품 실측 정확도 검증 완료 선언 | 보류 | 다이별 반복 접촉·독립 최종 라벨·장비 불확도를 모두 포함한 공개 데이터 not found |

표는 아래 각 절의 근거에 따른 연구자 판정이다. 핵심은 '검사 결과의 변동'과 '실제 재료/전기 상태의 변동'을 혼동하지 않는 것이다. 물리적으로 손상을 입힌 경우에는 별도 손상 모델로 다이 상태가 바뀌어야 하며, 단순한 검사 레버로 양품의 진실 상태를 바꾸지 않는다.

## 1. 가정 및 (a) 공정 경계

### 1.1 단위 공정 및 재료 상태

[제안] 공정 입구는 패드 또는 범프를 갖춘 웨이퍼, 지정된 제품의 전기 시험 규격, 다이 좌표와 원래의 전기적 특성, 사용 중인 probe card, ATE(automatic test equipment), prober 및 thermal chuck이다. 출구는 다이별 관측 검사 결과와 판정, 재검 여부, 누적 접촉 횟수, 검사에 소요된 자원·시간, 필요 시 패드 손상 플래그다. 일반적인 wafer probe가 웨이퍼 단계에서 개별 다이와 검사기의 임시 전기 경로를 형성한다는 설명은 Horng & Tsou(2010, ICIEA)와 Jang & Lee(2011, WCECS)에 근거한다. https://ir.lib.cyut.edu.tw/bitstream/310901800/12391/1/P0119.pdf ; https://www.iaeng.org/publication/WCECS2011/WCECS2011_pp1058-1063.pdf

시뮬레이터에서는 wafer probe를 dicing 및 조립 전의 별도 검사 공정으로 배치하고, 조립 이후 패키지 최종 전기 검사와 구별한다. 이는 본 프로젝트 적용을 위한 경계 선택이다. 패키지 검사 결과는 독립 참조에 도움이 될 수 있지만 조립으로 인한 결함이나 검사 규격 차이가 개입할 수 있으므로, wafer probe 시점의 진실 라벨과 동일하다고 가정하지 않는다.

범위 내: 고정된 제품 검사 규격과 충분한 시험 커버리지에서, 저항성 접촉 또는 단선성 접촉 오류로 발생한 가성 FAIL, 접촉 회복, 반복 접촉의 이력 효과, 청소 및 카드 교체 효과.

범위 밖 또는 추가 모듈 필요: 실제 다이 결함의 시간에 따른 변화, 고주파 반사/크로스토크/인덕턴스, 절연 파괴, 고전류 가열, 척 전체의 열기계 변형, 실제 패드·범프 손상, 시험 프로그램 오류, 메모리 쓰기 상태의 변화, 조립 후 결함. Broz & Rincon의 온도 실험 및 Liu 외의 스크럽 손상 논의는 단순 접촉 모델을 무제한 확장해서는 안 됨을 보여준다. https://www.swtest.org/swtw_library/1998proc/PDF/S02_broz.PDF ; https://doi.org/10.1016/j.microrel.2006.07.091

### 1.2 반드시 계측할 입력과 출력

다음은 **권장 데이터 계약**이다. 접촉 저항 계측은 Brophy 외의 실제 PCM 회로, NI의 STDF 구현 문서, MPI의 척 검교정 사양, SEMI E142 지도 규격을 근거로 설계했다. 각 필드를 STDF 자체가 모두 제공한다고 주장하지 않는다.

| 항목 | 기호·단위 | 계측 방법 / 데이터 원천 | 근거 URL |
|---|---|---|---|
| 다이·패드 식별 | lot, wafer, x/y, die, pin, site; ID/좌표 | 웨이퍼 지도와 ATE/프로버 로그 연결; 좌표계 방향 및 원점 기록 | https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping |
| 실제 접촉 저항 | $R_c$ [Ω], 핀당 또는 측정 경로당 | Kelvin 구조, 전용 short/check track; sense 경계·trace 보정 명시 | https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf |
| 전류·전압 | $I$ [A], $V$ [V] | source 실제값, sense 전압, compliance, 극성, 적분 시간, range 기록 | https://www.tek.com/ko/documents/product-article/keithley-low-level-measurements-handbook---7th-edition |
| 오버트래블/오버드라이브 | $o$ [µm] | 첫 접촉 높이와 테스트 위치의 차이; 명령값/encoder 실측값 별도 | https://patents.google.com/patent/US9347979B2/en ; https://www.swtest.org/swtw_library/1998proc/PDF/S02_broz.PDF |
| 접촉력 | $F$ [N] 또는 [mN] | 교정된 micro-force 센서로 핀별 force-versus-OD 곡선; gf 사용 시 SI 변환 | https://doi.org/10.1016/j.mejo.2006.03.001 |
| 척과 실제 웨이퍼 온도 | $T_{\rm set},T_{\rm chuck},T_w$ [°C 또는 K] | 설정값, 척 센서, 독립 온도 교정 웨이퍼; 위치별 온도·안정화 시간 기록 | https://www.mpi-corporation.com/wp-content/uploads/ASTPDF/MPI-Temperature-Calibration-Wafer-Data-Sheet.pdf |
| 접촉 횟수 | $n_{\rm card},n_{\rm sinceclean},n_{\rm die},n_{\rm pin}$ [TD] | Z축 접촉 이벤트, die 좌표, 병렬 site/pin 매핑; 접촉을 하지 않은 전기 재실행은 별도 | https://patents.google.com/patent/US9347979B2/en |
| 재검 횟수 | $r_i$ [회/die] | ATE 시도 ID, PIR/PRR, PTR/FTR 등과 기계적 TD ID를 연결 | https://www.ni.com/docs/my-MM/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html |
| 청소 | $c_k$ [이벤트], 세정 OD [µm], 시간 [s] | 청소 매체, stroke 수, 카드 교환/정비 및 청소 뒤 첫 검사의 이력 | https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf |
| 전기 시험 결과 | 연속 측정값, test number, hard/soft bin, pass/fail/open/abort | 동일 die의 시도별 원본 보존; 시험 규격·프로그램 버전 포함 | https://www.ni.com/docs/my-MM/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html |
| 스크럽 및 손상 | 길이 [µm], 면적 [µm²], pad/bump 대비 비율 | 현미경/프로파일러, 독립 패드 검사; 길이·직경·면적 비율 구별 | https://doi.org/10.1016/j.mejo.2006.03.001 ; https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf |
| 참조 판정 | $D_i^*$ ∈ {good,bad,unknown} | 독립 검증 경로, 참조 시험 버전, 불확도, 확인 시각 | https://www.bipm.org/en/doi/10.59161/JCGM106-2012 |
| 장비 시간 | $t$ [s] | Z 이동, 접촉, 안정화, 검사, 청소, 재검, 대기 이벤트 타임스탬프 | https://www.svtest.com/docs/TM-5A%20Comparison%20of%20Wafer%20Retest%20Methods-SVTC.pdf |

[제안] 필수 조인 키는 (lot_id, wafer_id, die_x, die_y, test_program_version, attempt_id)와 (card_id, site_id, pin_id, touchdown_id)다. 하나의 기계적 TD가 여러 다이를 검사하는 경우 각각의 die-attempt와 연결한다. 한 다이의 여러 test number를 여러 다이로 세거나, 동일 TD 중 전기적 재실행을 실제 재접촉으로 세지 않는다. 청소 횟수와 wafer TD는 서로 다른 카운터다. 실제 접촉 횟수 관측 설계의 선행 사례: US9347979B2, Touchdown monitoring for individual dies of a semiconductor wafer, 2016, https://patents.google.com/patent/US9347979B2/en . 특허는 구현 사례이지 표준이나 성능 검증의 대체물은 아니다.

### 1.3 접촉 저항의 측정 경계와 절차

[확립] 저항성 경로에서 $R=V/I$이며, 4선식에서는 전류 경로와 전압 감지 경로를 분리하여 sense 지점 바깥의 리드 전압강하를 제거한다. 따라서 DUT의 고유 저항을 측정하려고 접촉 전압강하를 제거한 4선 측정값은 그 자체로 프로브 접촉 저항이 아니다. 접촉면을 측정 구간 안에 넣어야 한다. Keithley/Tektronix, Low Level Measurements Handbook, 7th ed., 3.3.5 및 4선 저항 측정 절: https://www.tek.com/ko/documents/product-article/keithley-low-level-measurements-handbook---7th-edition ; https://download.tek.com/document/LowLevelHandbook_7Ed.pdf

[제안] 순서: 표준 저항 또는 short/open reference로 zero/trace 교정 → 명시된 접촉 구간을 포함하는 PCM coupon에 접촉 → 설정된 힘/전류·전압 제한에서 저항 측정 → 같은 landing에서 반복 전기 측정 → lift/recontact 반복 → 청소 및 카드 교환 전후 비교. 같은 landing 반복은 계측 잡음과 단기 전기 변화에, 물리적 재접촉은 landing 재현성 추정에 사용한다. 두 효과는 혼동하지 않는다.

$$
R_{\rm path}=\frac{V_+-V_-}{2I},\qquad
R_{c,\rm est}=R_{\rm path}-R_{\rm fixture}-R_{\rm coupon}
$$

여기서 $V_+,V_-$ [V]는 각각 $+I,-I$ [A]에서 동일 sense 구간의 전압, $R_{\rm fixture}$ [Ω]는 구간 내 fixture/배선, $R_{\rm coupon}$ [Ω]는 구간 내 기준 coupon 저항이다. 전류 반전에 의해 일정한 기전력 오프셋을 제거할 수 있다는 가정이며, 반전 사이 접촉이 변하면 식은 유효하지 않다. 두 접촉이 직렬인 구조에서 얻은 값은 두 접촉의 합이다. 각 핀 저항을 식별할 구조나 대칭성을 독립 확인하지 않은 채 2로 나누어 핀별 측정값으로 보고하지 않는다. 근거: Keithley 위 핸드북; Martin J. Brophy, Phil Marsh, Anthony Martinkus, Judy Huggenberger, 2013, CS MANTECH Conference, Fig.2 및 Fig.6, https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf .

[관행] ESD diode 경로에서 두 전류의 전압 차로 접촉 진단을 하기도 한다. 다만 실제 다이의 다이오드/회로의 비선형 저항도 포함될 수 있다. 두 전류 $I_1,I_2$에서

$$
R_{\rm diff}=\frac{V(I_2)-V(I_1)}{I_2-I_1}
$$

을 기록하되 이를 직접 $R_c$로 사용하려면 해당 전압 구간에서 DUT의 차동 저항과 fixture 기여를 보정해야 한다. 근거: 산업 인터뷰 자료 Managing Wafer Retest, Semiconductor Engineering(2021), https://semiengineering.com/managing-wafer-retest/ ; 실제 check track 실험, https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf .

[계측 관행] 저전압 진단으로 산화막의 상태를 보존하려는 경우 Keithley가 설명하는 dry-circuit 조건의 예는 개방 전압 20 mV 이하, 단락 전류 100 mA 이하이다. 이것은 정적 접점 진단의 범위이며 모든 wafer test의 허용 전압/전류가 아니다. 실제 wafer probe의 전류, 전압, 동작 모드를 별도로 기록한다. 산화막을 깨뜨리는 고전류/고전압 측정 뒤에 얻은 저항을 최초 접촉 상태로 되돌려 사용할 수 없다. https://download.tek.com/document/LowLevelHandbook_7Ed.pdf (3.3.5 및 4-55).

open 또는 compliance에 도달한 값은 측정 불능 또는 검열(censored) 값으로 저장한다. 예를 들어 전압 제한 $V_{\rm lim}$에서 실제 전류가 작아졌다면 set current로 계산한 가짜 저항은 버린다. 저항 측정 불가를 0 Ω으로 치환하지 않는다. 정밀 진단 중 접촉이 변하거나 계측기가 보호 동작한 경우 별도 플래그를 둔다. 이는 위 계측 원리에 따른 본 보고서의 구현 권고다.

### 1.4 OD, 척 온도, 재검 계수의 정의

[제안] $z$ 좌표는 척이 프로브 쪽으로 접근하는 방향을 양(+)으로 정의한다.

$$
o_{\rm cmd}=z_{\rm test,cmd}-z_{\rm first,cmd},\quad
o_{p,k}=\max(0,z_{\rm test,meas}-z_{{\rm first},p}(T_w,x_i,y_i)).
$$

$o_{p,k}$ [µm]는 핀 $p$의 유효 압축 방향 변위, $z_{{\rm first},p}$는 핀별 최초 접촉 높이다. 기계적 OD는 pad 위의 수평 스크럽 길이와 동일하지 않다. 단일 핀 W-Al 실험에서 OD, 힘 및 스크럽을 별개로 계측한 사례: D.S. Liu 외, Experimental method and FE simulation model for evaluation of wafer probing parameters, 2006, Microelectronics Journal 37(9), 871–883, https://doi.org/10.1016/j.mejo.2006.03.001 . 출판사 공개 초록 범위 확인, 세부 원문 계측 표 not found.

[제안] $T_w(x,y,t)=T_{\rm chuck,meas}(t)+\Delta T_{\rm cal}(x,y,T,t)$로 기록한다. $\Delta T_{\rm cal}$ [K]는 독립 측정된 보정이며 설정값과 실제 웨이퍼 표면 온도의 차이를 별도로 보존한다. 온도 변화 시 $z_{{\rm first},p}$를 재측정한다. MPI의 2022년 교정용 웨이퍼 사양서는 실제 측정에 다점 4선 PT100 구조를 제공하는 예다. https://www.mpi-corporation.com/wp-content/uploads/ASTPDF/MPI-Temperature-Calibration-Wafer-Data-Sheet.pdf

$r_i=\max(0,A_i-1)$ [회/die], $A_i$는 최초 완료 검사 포함 실제 완료된 시험 시도 수로 정의한다. 시작 후 abort된 시도도 물리적 TD가 발생했다면 $n_{\rm die}$에는 증가시키되, 완료된 전기 시험 분모에서는 제외하고 abort 카운터에 저장한다. 다시 닿지 않고 시험만 재실행하면 $A_i$는 증가할 수 있지만 $n_{\rm die}$는 변하지 않는다. 병렬 사이트와 abort 처리에 대한 위 설계는 기계적 TD 기록 특허 및 STDF 구현 문서와 일치하도록 만든 것이다. https://patents.google.com/patent/US9347979B2/en ; https://www.ni.com/docs/my-MM/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html

## 2. (b) 표준·권위 자료와 지배식

### 2.1 표준 및 참고 문헌의 역할

| 문헌 / 기관 | 적용 | 한계 / 접근 |
|---|---|---|
| ASTM B539, Standard Test Methods for Measuring Resistance of Electrical Connections (Static Contacts) | 정적 접촉 저항, 측정 경계 및 안정성 시험의 참고 | 공개 범위/초록 확인; wafer sort의 CRES 허용값이나 TD 전이율 표준이 아님. 전문 미확인 | 
| SEMI E142, Specification for Substrate Mapping | 웨이퍼·기판 지도 식별과 결과 교환 | 접촉 물리 계수 표준 아님; 공개 설명만 확인 |
| Keithley Low Level Measurements Handbook, 7th ed. | 4선식, offset, dry circuit, 저전류 측정 | 제조사 계측 가이드; 생산 ATE의 측정 불확도는 별도 검교정 |
| NIST/SEMATECH E-Handbook, C.M. Croarkin, 2003, Chapter 2 | Gauge R&R, 반복성/재현성, 안정성, 편향, 불확도 | 실제 시험기를 대상으로 한 gauge study가 필요 |
| JCGM 100:2008 (GUM) 및 JCGM 106:2012 | 측정 불확도 전파, 규격 적합 판정 위험 | 본 연구 모델의 허용 오차를 자동으로 부여하지 않음 |
| STDF, NI TestStand Semiconductor Module 구현 설명 | 각 시도의 전기 결과 보존과 요약 집계 구분 | 구현마다 로그 정책 확인. 원 발행 STDF 전문은 이번 조사에서 not found |
| Ragnar Holm, 1967, Springer, Electric Contacts | 금속 접촉의 수축 저항, 막 저항, 힘과 접촉 면적 | 정적·이상화된 국부 접촉 물리; 불규칙 접촉 확률식 자체는 아님 |
| L.R. Rabiner, 1989, Proceedings of the IEEE 77(2), 257–286 | HMM의 likelihood, forward-backward 계산 | 웨이퍼 전이계수 출처가 아닌 수학적 도구 |

원문 URL: ASTM https://store.astm.org/standards/b539 ; SEMI https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping ; Keithley https://download.tek.com/document/LowLevelHandbook_7Ed.pdf ; NIST https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; GUM https://doi.org/10.59161/JCGM100-2008E ; 적합성 https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; STDF https://www.ni.com/docs/my-MM/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html ; Holm https://link.springer.com/book/10.1007/978-3-662-06688-1 ; Rabiner https://doi.org/10.1109/5.18626 ; 공개 저자 논문 사본 https://www.cs.cmu.edu/~durand/03-711/Readings/Rabiner89.pdf .

[미확정] 웨이퍼 프로브 전용으로 모든 카드/제품에 적용되는 CRES 임계값, OD 범위, 가성 불량률, 재검 최대 횟수, 상태 전이 확률을 동시에 제시하는 공개 표준: not found. ASTM B539의 적용 분야를 wafer probe 합격 인증과 동일시하지 않는다.

### 2.2 물리 하위모델: 힘 → 접촉 면적 → 저항

[확립/이상화] 단일 원형 접촉 반경 $a$ [m], 두 금속 반무한체, 확산 전도(ohmic bulk), 깨끗한 접촉을 가정하면 수축 저항은 다음과 같이 쓸 수 있다.

$$
R_{\rm constr}=\frac{\rho_p+\rho_w}{4a}.
$$

완전 소성 접촉의 단순 근사에서는

$$
A_{\rm real}=\frac{F}{H},\quad a=\sqrt{\frac{F}{\pi H}}.
$$

따라서 막 면적저항 $r_f=\rho_f d_f$를 추가한 식은

$$
R_{\rm path} =
R_{\rm trace}+\frac{\rho_p+\rho_w}{4}\sqrt{\frac{\pi H}{F}}+
\frac{r_f H}{F}.
$$

| 기호 | 정의 | SI 단위 |
|---|---|---|
| $\rho_p,\rho_w$ | 각각 probe와 pad의 체적 비저항 | Ω·m |
| $F$ | 단일 팁에 작용하는 정상력 | N |
| $H$ | 연질 접촉체의 유효 경도(소성 모델) | Pa=N/m² |
| $A_{\rm real}$ | 유효 실접촉 면적 | m² |
| $a$ | 등가 원형 실접촉 반경 | m |
| $\rho_f,d_f$ | 저항성 막의 체적 비저항, 유효 막 두께 | Ω·m, m |
| $r_f$ | 막의 면적비저항(비저항×두께) | Ω·m² |
| $R_{\rm trace}$ | 측정 경계 내 배선, 회로, 기타 직렬 저항 | Ω |

유도 및 출처: Holm(1967), stationary contacts의 접촉 저항·접촉면적·하중 관계, https://link.springer.com/book/10.1007/978-3-662-06688-1 ; Stalnaker, Churchill, McBride, Burnside, Broz, Humphrey(2003), Southwest Test Workshop, slide 8의 wafer probe 1차 근사식, https://www.swtest.org/swtw_library/2003proc/PDF/S06_02_Stalnaker.pdf . 원 발표의 막 계수 표기 단위는 위 식에서 요구되는 Ω·m²와 일치하지 않으므로 이번 보고서에서는 원 발표의 수치를 그대로 SI 계수로 채택하지 않았다.

[제안] OD에 따른 힘은 직접 교정된 함수 $F_p=f_p(o_{p,k},T_w,n_{\rm card})$ [N]를 사용한다. 좁은 탄성 범위의 초기 축약은

$$
F_{p,k}=F_{0,p}+K_p o_{p,k}\quad (o_{p,k}>0),
$$

여기서 $F_{0,p}$ [N]은 실제 접촉 이후 정의한 preload/절편, $K_p$ [N/m]는 실측 기울기다. OD를 µm로 저장하면 SI로 변환한다. 비접촉 구간은 $F=0$으로 두고 저항 발산을 수치적으로 계산하지 말고 open을 발생시킨다. 스프링 전체의 기구학이 복잡하면 선형식을 강제하지 않고 실제 곡선을 보간한다. 힘과 스크럽의 계측 및 유한요소 비교 사례: https://doi.org/10.1016/j.mejo.2006.03.001 . 실제 MEMS probe card 사양의 힘 예: https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf (slide 19).

[제안] 수치 안정성과 독립 보정이 더 중요할 때에는 위 식을 묶어 다음 축약을 사용해도 된다.

$$
R_{G,k}=R_0+A_F F_k^{-1/2}+B_F F_k^{-1},
$$

$R_0$ [Ω], $A_F$ [Ω·N$^{1/2}$], $B_F$ [Ω·N]. 위 Holm 소성 가정이면 $A_F=(\rho_p+\rho_w)\sqrt{\pi H}/4$, $B_F=r_f H$다. $R_0,A_F,B_F$는 제품, 패드, 팁 재료별로 독립 측정하거나 적합한다. 실제 곡선이 가정에서 벗어나면 실측 보간 테이블로 교체한다. 이 물리식은 불량 접촉의 발생률이 아니며, $R_{G,k}$는 정상 접촉 기준을 제공할 뿐이다.

[미확정] 표면막이 언제 깨지는지, 여러 asperity가 어떻게 분포하는지, 반복 후 금속 부착이 실제 유효 면적을 어떻게 바꾸는지는 하나의 정적 식으로 확정할 수 없다. Stalnaker 외(2003)는 blanket Al과 실제 공정 Test Die에서 매우 다른 접촉 거동을 관측했다. Broz의 1999 ITC 연구는 척 온도뿐 아니라 미세 접촉부의 Joule 가열에 따른 산화 생성도 설명한다. https://www.swtest.org/swtw_library/2003proc/PDF/S06_02_Stalnaker.pdf ; https://ieeexplore.ieee.org/abstract/document/805761 . 후자는 출판사 공개 초록 확인, 전체 실험 데이터 not found.

### 2.3 추천 확률 하위모델: 지속 결함과 접촉 상태 분리

[제안] 각 다이 $i$에 고정 상태 $D_i\in\{0,1\}$를 배정한다. $D_i=0$은 선언된 전기 규격의 참조 양품, $D_i=1$은 해당 규격에서 지속 결함을 의미한다. $D_i$는 제조 이력에서 생성하며 접촉 재검으로 변경하지 않는다. 이는 독립 참조 시험을 통해 확인해야 하는 잠재 상태이다. 필요할 때는 실제 손상에 의한 새로운 결함을 별도 상태로 추가한다.

프로브 카드의 각 중요 핀 또는 검증된 site 그룹에 $C_{p,k}\in\{G,B\}$를 둔다. $k$는 달력 시간이 아니라 해당 핀이 경험한 실제 wafer TD 순번이다. 단, 동일 접촉 중 빠른 변화는 §2.5 참조. 이 모형을 HMM으로 쓰는 이유는 저항과 합격 여부를 관측하더라도 실제 접촉 상태 자체는 완전히 직접 관측되지 않을 수 있기 때문이다. 수학적 근거는 Rabiner(1989)이며 이 웨이퍼별 확률 모형은 본 연구의 제안이다. https://doi.org/10.1109/5.18626

$$
P_k=\begin{pmatrix}
1-p_k&p_k\\
q_k&1-q_k
\end{pmatrix}
$$

$p_k=P(C_{p,k}=B\mid C_{p,k-1}=G,u_k)$, $q_k=P(C_{p,k}=G\mid C_{p,k-1}=B,u_k)$이며 둘 다 무차원/TD당 전이확률, $u_k$는 입력 이력이다. 초기 $P(C_{p,0}=B)=b_0$, 카드 교환이나 청소는 별도의 초기화 또는 전이 연산으로 표현한다.

입력을 무차원으로 정규화한 다음 다음 중 하나를 사용한다.

$$
p_k=\operatorname{logistic}(\beta_0+\beta_o x_o+\beta_T x_T+
\beta_n x_n+\beta_I x_I+\beta_s x_s),
$$

$$
q_k=\operatorname{logistic}(\gamma_0+\gamma_o x_o+\gamma_T x_T+
\gamma_n x_n+\gamma_I x_I+\gamma_s x_s),\qquad
\operatorname{logistic}(z)=\frac{1}{1+e^{-z}}.
$$

예: $x_o=(o-o_{\rm ref})/o_{\rm scale}$, $x_T=(T_w-T_{\rm ref})/T_{\rm scale}$, $x_n=n_{\rm sinceclean}/n_{\rm scale}$, $x_I=(I-I_{\rm ref})/I_{\rm scale}$, $x_s$는 site/재료/청소 직후를 표시하는 벡터이며 계수 $\beta,\gamma$는 무차원이다. 모든 scale은 양수, 각각 분자의 단위와 동일하다. OD와 온도에 대한 계수 부호나 선형 로짓 모형의 성립 여부는 제품별 시험으로 확인하며 강제하지 않는다. 데이터가 부족하면 고정 조건별 $p,q$만 사용한다. 전이계수의 웨이퍼별 독립 측정 범위와 공통 회귀계수는 not found.

청소 이벤트의 예:

$$
P(C^+=B\mid C^-=B,{\rm clean})=1-e_{\rm clean},\quad
P(C^+=B\mid C^-=G,{\rm clean})=h_{\rm clean}.
$$

$e_{\rm clean}$은 불량 접촉이 회복되는 확률, $h_{\rm clean}$은 청소가 양호 접촉을 오히려 불량화하는 확률(둘 다 무차원/청소 이벤트). 청소 이후 오염 카운터를 0으로 하되 누적 wear 카운터는 보존한다. 청소 직후에도 문제가 생길 수 있다는 실험 발표의 관측을 반영한 설계다. https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf (slide 25). $e_{\rm clean},h_{\rm clean}$의 일반 실측값은 not found.

### 2.4 저항 및 실제 전기 시험 결과의 관측

[제안] 하나의 간결한 저항 관측 모델은 다음이다.

$$
R^*_{p,k}=R_{G,p,k}\exp(\mu_{C_{p,k}}+\sigma_{C_{p,k}} Z_{p,k}),
\quad Z_{p,k}\sim N(0,1),
$$

$$
R_{p,k}^{\rm obs}=R^*_{p,k}+b_{\rm inst}+\epsilon_{\rm inst},\quad
\epsilon_{\rm inst}\sim N(0,s_{\rm inst}^2).
$$

$\mu_G=0$, $\sigma_G,\mu_B,\sigma_B$는 무차원; $b_{\rm inst},s_{\rm inst}$ [Ω]는 측정 편향과 기기 잡음; $R^*$는 물리 경로의 저항 [Ω]. 이 식의 $R_G$는 lognormal 기준 중앙값이고 평균은 다르다. $R_G$에 이미 계측 잡음을 포함했다면 $\epsilon$을 중복 추가하지 않는다. open을 큰 유한 저항값으로 대체하지 말고 상태별 별도 확률 또는 compliance censoring으로 둔다. lognormal은 양의 저항과 긴 꼬리를 표현하기 위한 가정이며, 실제 분포가 다봉형/비정상/검열된 경우 경험적 CDF 또는 구간 확률로 대체한다. 참고 실측 분포: Brophy 외(2013), Fig.3 및 Table 1, https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf ; Stalnaker 외(2003), slides 13, 17–18, https://www.swtest.org/swtw_library/2003proc/PDF/S06_02_Stalnaker.pdf .

전원 경로에 접촉저항이 직렬이고 전류가 알려진 단순 모델에서는

$$
V_{\rm DUT,k}=V_{\rm ATE,k}-I_k R_{\rm series,k}.
$$

$V_{\rm DUT},V_{\rm ATE}$ [V], $I$ [A], $R_{\rm series}$ [Ω]는 해당 전원·귀환 경로의 접촉 및 보정되지 않은 직렬저항 합이다. 이는 Ohm 법칙의 적용이며 신호 지연, 비선형 diode, Kelvin feedback, 병렬 경로를 포함하는 일반식이 아니다. 테스트 규격과 회로에 민감도 정보가 있으면 위 전압강하를 전기 시험 모델로 전달한다. 단순 전류원 및 저항 측정 회로 참고: https://www.tek.com/ko/documents/product-article/keithley-low-level-measurements-handbook---7th-edition

전기적 결과 $Y_{i,k}$는 PASS(0), FAIL(1), OPEN/INVALID(2)로 저장한다. 이진 식에서는 사전에 정의한 정책대로 OPEN을 fail 또는 별도 무효로 처리하되 아래 이진 확률의 분모와 일치시킨다. 참조 양품의 false-fail 확률 $f_{c,k}=P(Y=1\mid D=0,C=c,u_k)$ 및 참조 불량의 false-pass 확률 $e_{c,k}=P(Y=0\mid D=1,C=c,u_k)$를 분리한다. 실제 결함이 언제나 검출된다고 가정하는 초기 toy model은 $e_{c,k}=0$으로 놓을 수 있지만 제품 유효성 검증 전에는 escape 안전성을 주장하지 않는다.

$$
\begin{aligned}
P(Y=1\mid D=0,C=c)&=f_{c,k},\\
P(Y=1\mid D=1,C=c)&=1-e_{c,k}.
\end{aligned}
$$

측정 경계에서 $R_{\rm obs}>R_{\rm lim}$이면 무조건 제품 FAIL이라는 가정은 채택하지 않는다. continuity/전원/아날로그/기능 시험마다 민감도가 다를 수 있어, 독립 시험으로 $f_{c,k}$ 및 $e_{c,k}$를 정하거나 회로 기반 판정을 적용한다. $R_{\rm lim}$ 자체도 product/test-specific 값이다. 접촉 회복과 가성 실패 감소의 관계에 대한 연구 사례: https://www.iaeng.org/publication/WCECS2011/WCECS2011_pp1058-1063.pdf ; https://ieeexplore.ieee.org/document/9093672/ . 제품별 emission 확률의 공개 독립 계수 범위: not found.

[제안] 여러 핀 중 어느 하나라도 전기 시험을 실패시키는 특수한 조건에서, 핀 불량이 조건부 독립이면 $f_{\rm any}=1-\prod_p(1-f_p)$이다. 같은 prober misalignment, 카드 뒤틀림, 온도 변화 등에 따른 공유 상태가 존재하면 단순 곱은 부적절할 수 있다. 초기 모델은 site-level 공통 상태를 우선하고 데이터가 충분할 때 핀별 상태로 세분화한다. 병렬 site와 planarity의 산업적 고려 근거: https://semiengineering.com/managing-wafer-retest/ .

### 2.5 시간 스케일과 재검 회복식

마르코프 상태는 각 기계적 touchdown마다 한 번 갱신한다. 정상 idle tick에서 물리적 접촉이 없으면 접촉 횟수 기반 상태는 그대로 두고, 시간 기반 열변화 또는 산화율이 독립 측정되면 별도 항을 사용한다. 일정 조건에서 $b_k=P(C_k=B)$라 하면

$$
b_{k+1}=p+(1-p-q)b_k,\qquad
b_\infty=\frac{p}{p+q}\quad(p+q>0).
$$

이는 전이행렬의 대수적 결과이다. $m$회의 동일 조건 접촉을 하나의 공장 tick에 묶어 최종 상태만 필요하면 $P^m$을 사용할 수 있으나 중간 불량 횟수·재검·청소가 필요하면 각 TD를 순서대로 처리해야 한다. 임의로 tick당 확률과 TD당 확률을 동일시하지 않는다.

[제안] 동일 landing 안에서 간헐적 open이 반복되는 고속 시험을 다룬다면, 별도 양호↔불량 전이율 $\lambda_{GB},\lambda_{BG}$ [s$^{-1}$]를 측정해 연속시간 마르코프 근사를 둔다.

$$
Q=\begin{pmatrix}-\lambda_{GB}&\lambda_{GB}\\
\lambda_{BG}&-\lambda_{BG}\end{pmatrix},
\quad P(\Delta t)=\exp(Q\Delta t).
$$

여기서 $\Delta t$ [s]. 고속 waveform과 측정 대역폭 없이 이 전이율을 TD 단위 데이터에서 역산하지 않는다. wafer probe 동일 landing 내의 독립 실측 전이율: not found.

가장 단순한 sanity check로 $D=0$, $Y=\mathrm{FAIL}$ iff $C=B$, 모든 재검은 동일 조건에서 독립적인 새 TD, $q$ 일정, 최초 상태가 $B$라는 가정이면 최대 $r$번 재검 후에도 가성 불량인 조건부 확률은

$$
P(\text{모두 FAIL}\mid D=0,Y_1=1)=(1-q)^r.
$$

따라서 초기 양품 중의 전체 잔류 false-reject 확률은 $b_1(1-q)^r$. 지속 불량 $D=1$이 언제나 FAIL이라면 재검으로 변화하지 않는다. 일반 모형에서는 상태 전이를 고려한 $P_k$와 emission 행렬 $E_{d,k}$ (대각원소 $P(Y_k=\mathrm{FAIL}\mid D=d,C=c)$)를 사용한다.

$$
L_d(F^m)=\pi_{d,1}E_{d,1}P_2E_{d,2}\cdots P_mE_{d,m}\mathbf{1}.
$$

$\pi_{d,1}$은 최초 TD의 두 상태 분포 행벡터, $\mathbf{1}$은 모든 원소가 1인 열벡터; $m$은 최초 검사 포함 횟수, $L_d$는 무차원 확률이다. $D$의 사전 결함률 $\theta=P(D=1)$가 독립 참조에서 알려졌다면

$$
P(D=1\mid y_{1:m})=\frac{\theta L_1(y_{1:m})}{\theta L_1(y_{1:m})+(1-\theta)L_0(y_{1:m})}.
$$

이는 베이즈 공식 및 HMM forward recursion의 적용이다. 전체 관측(저항, 시험 bin, censored open)을 함께 쓰는 경우 emission을 해당 결합 분포로 대체한다. 출처: Rabiner, 1989, Proceedings of the IEEE, Eq.18–21, https://www.cs.cmu.edu/~durand/03-711/Readings/Rabiner89.pdf . **재검 횟수만으로 $\theta,p,q,f,e$를 모두 독립 식별할 수 있다는 주장은 채택하지 않는다.**

### 2.6 반복성·재현성 및 불확도

[확립] C.M. Croarkin, 2003, NIST/SEMATECH Engineering Statistics Handbook, Chapter 2는 반복성, 재현성, 안정성 및 편향 평가를 분리한다. https://www.nist.gov/publications/nistsematech-engineering-statistics-handbook-chapter-2-measurement-process ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm

[제안/정의] $J$번 측정한 동일 조건의 저항 $R_{ij}$에 대해

$$
\bar R_i=\frac1J\sum_{j=1}^{J}R_{ij},\quad
s_i=\sqrt{\frac{\sum_{j=1}^J(R_{ij}-\bar R_i)^2}{J-1}},
$$

$$
s_{\rm pooled}^2=\frac{\sum_i(J_i-1)s_i^2}{\sum_i(J_i-1)}.
$$

각 단위는 저항 평균 Ω, 표준편차 Ω, 분산 Ω²; 분모는 표본 자유도이다. 동일 조건·동일 분산이 타당한 그룹만 pooling한다. 첫 단계는 고정 landing, 둘째는 재접촉, 셋째는 다른 카드·날짜·작업자·장비로 분리한다. 참고: NIST handbook 2.4.4.1, https://itl.nist.gov/div898/handbook/mpc/section4/mpc441.htm .

측정의 단순 예산식(입력들이 독립, $I\ne0$):

$$
u_R^2\simeq\frac{u_V^2}{I^2}+\frac{V^2 u_I^2}{I^4}
+u_{\rm fixture}^2+u_{\rm coupon}^2+u_{\rm repeat}^2.
$$

$u_R,u_{\rm fixture},u_{\rm coupon},u_{\rm repeat}$ [Ω], $u_V$ [V], $u_I$ [A]. 공통 교정, 동일 전류원, 전압 반전 측정 간 공분산이 있으면 $u_R^2=\nabla g^\top\Sigma\nabla g$를 사용한다. $U=k_{\rm cov}u_R$ [Ω]에서 coverage factor $k_{\rm cov}$의 선택 및 coverage 수준을 명시한다. $k_{\rm cov}=2$는 충분한 분포/자유도 조건에서 사용하는 설계 예이며 모든 경우의 보장 수준은 아니다. 기기 잡음과 실제 접촉 변동을 동일한 오류 예산에 중복 계산하지 않는다. 출처: JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E ; NIST gauge uncertainty https://itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm ; 실제 on-wafer 저항 예는 §3.3.

참조 판정 규격이 상한 $L$인 연속 물리량 $x$에 대해서는 사전에 승인한 위험 기준이 있을 경우 $x+U\le L$을 합격, $x-U>L$을 불합격, 나머지를 unknown으로 처리하는 보수적 guard-band 예를 사용할 수 있다. 이는 본 보고서의 제안이고 JCGM 106의 측정 불확도와 적합성 판단 원칙에 기반한다. https://www.bipm.org/en/doi/10.59161/JCGM106-2012

### 2.7 KPI, 분모, 진실 라벨

$N$은 최초 유효 검사 완료한 고유 다이 수, $N_{F1}$은 그 중 최초 FAIL 다이 수, $N_{FR}$은 최초 FAIL 중 실제 재검을 받은 고유 다이 수, $N_{FP}$는 최초 FAIL 중 재검 정책으로 PASS가 된 고유 다이 수이다. 중간 abort, 미검사, 참조 unknown은 별도 보고한다. 다음 식은 본 보고서의 명시적 정의다. 재검 합격을 고유 다이 수에 더하되 재검 시도 수를 최초 검사 분모에 더하지 않는 실무 근거: Banke, 2010, slides 8–9, https://www.svtest.com/docs/TM-5A%20Comparison%20of%20Wafer%20Retest%20Methods-SVTC.pdf .

| KPI | 정의 | 단위/분모 |
|---|---|---|
| 최초 수율 FPY | $100(N-N_{F1})/N$ (모든 유효 결과가 P/F인 경우) | %, 최초 고유 die |
| 재검 수검률 | $100N_{FR}/N_{F1}$ | %, 최초 실패 die |
| 재검 회복률 | $100N_{FP}/N_{FR}$ | %, 최초 실패 후 재검한 die |
| 전체 회복 기여 | $100N_{FP}/N$ | percentage points(pp), 최초 고유 die |
| 최종 관측 수율 | $100N_{\rm released-pass}/N$ | %, 최초 고유 die |
| 평균 재검 횟수 | $\sum_i r_i/N$ | 회/최초 고유 die |
| 실제 물리적 TD 횟수 | $\sum_i n_{{\rm die},i}$와 카드 TD 수 각각 | die-TD 또는 card-TD |
| 최초 false-reject rate | $100\#(Y_1=F,D^*=0)/\#(D^*=0)$ | %, 참조 양품 중 최초 실패 |
| 최종 false-reject rate | $100\#(Y_{\rm final}=F,D^*=0)/\#(D^*=0)$ | %, 참조 양품 중 최종 실패 |
| 전체 overkill | $10^6\#(Y_{\rm final}=F,D^*=0)/N_{\rm labeled}$ | ppm, 참조 라벨 있는 고유 die |
| false-pass rate | $100\#(Y_{\rm final}=P,D^*=1)/\#(D^*=1)$ | %, 참조 불량 중 출하 판정 PASS |
| 출하 불량률 | $10^6\#(Y_{\rm final}=P,D^*=1)/\#(Y_{\rm final}=P,D^*\text{ known})$ | ppm, 참조 확인된 PASS die |
| contact-linked false fail | $\#(D^*=0,Y_1=F,\text{독립 접촉 이상 근거})$ | 개; 또는 위에 명시한 분모의 % |
| 검사시간 | $\sum$ (TD, 안정화, 전기시험, 청소, 재검 등 비중복 시간) | s/wafer, s/die, 또는 장비 점유 s |

위에서 $D^*$는 독립 참조 판정으로 unknown 제외. 참조 라벨이 전체 웨이퍼를 대표하지 않으면 labeled subset의 조건부 추정치일 뿐 전체 ppm이 아니다. FPY에서 open/invalid를 별도 범주로 처리하는 경우 PASS count를 직접 분자로 사용하고 전체 시작 및 유효/무효 분모를 모두 명시한다. 분모가 0이면 not applicable로 저장한다.

[논쟁/미확정] 일부 문헌은 최초 FAIL→재검 PASS를 운영상 false failure 또는 overkill 회복으로 정의한다. 예: Banke(2010); Horng & Tsou(2010)는 두 번 중 한 번이라도 양호 판정이면 양호로 처리하는 운영 정책을 사용한다. Ben Tan의 2006년 공개 특허 US20060149505A1에서는 회복 수를 최종 검사 양품 수로 나누고 민감 bin을 제외하는 방법을 제시한다. 이는 본 보고서의 양품 기준 false-reject와 다른 분모다. 2% 경보 예도 특허의 예시이지 일반적인 수율 허용치가 아니다. https://www.svtest.com/docs/TM-5A%20Comparison%20of%20Wafer%20Retest%20Methods-SVTC.pdf ; https://ir.lib.cyut.edu.tw/bitstream/310901800/12391/1/P0119.pdf ; https://patents.google.com/patent/US20060149505A1/en .

**핵심 식별 문제의 예(본 보고서의 대수적 유도):** 참조 라벨이 없고 $e=0$을 가정한 첫 검사 실패율 $m_F=\theta+(1-\theta)f$만 관측했다면 $\theta$와 $f$의 여러 조합이 같은 $m_F$를 만든다. 반복 PASS로 회복하더라도 독립 참조 없이는 '본래 양품'과 '불량의 검사 누락'을 완전히 구분할 수 없다. 따라서 합격률 개선만으로 접촉 모델이 맞다고 판정하지 않는다.

## 3. (c) 공개된 실측 범위, 계수 및 운전 영역

### 3.1 실측 사례: 재료와 조건을 분리한 문헌 앵커

아래 수치는 서로 다른 장비 및 물리 경계의 결과이다. 실험 조건을 제외하고 하나의 통합 최소–최대 범위로 묶지 않는다. 표에 명시한 저항 값의 평균/표준편차는 전이계수나 기기 정확도가 아니다.

| 논문·발표, 위치 | 조건 | 측정·보고값 | 사용 가능 범위 및 한계 | URL |
|---|---|---|---|---|
| Liu, Shih, Huang, 2007, Microelectronics Reliability 47(7), 1086–1094 | W tip; Al/Au/Cu 시편; 반복 오염 실험은 Al 접촉 후 Cu 저항 측정 | 청정 W–Cu 약 0.100 Ω, OD 45 µm에서 안정; 10k/30k/50k 접촉 후 오염 관찰; 1 Ω 미만을 위한 30k 접촉 청소 권고 | 해당 장치의 재료·오염 조건용; 공개 초록·서론만 확인, 온도·원자료·장비 불확도 not found | https://doi.org/10.1016/j.microrel.2006.07.091 ; https://www.sciencedirect.com/science/article/pii/S0026271406003015 |
| Jerry J. Broz, Reynaldo M. Rincon, 1998, SWTW, slides 4–8, 20–26 | W/WRe, Al, 3 mil=76.2 µm OD, 30°C/85°C, forcing 50 mA; epoxy ring | 명목 2 gf/mil; 고온에서 CRES 변동 증가; 85°C, 7 mil 직경 그래프 일부 값은 약 40 Ω 축 상단까지 도달 | 특정 cantilever와 stepping pattern; 40 Ω은 그래프 상단이지 실제 최댓값/규격 아님 | https://www.swtest.org/swtw_library/1998proc/PDF/S02_broz.PDF |
| Stalnaker 외, 2003, SWTW, slides 4, 7–9, 13, 21 | 60 µm pitch WRe flat/radius tip, 2 mil=50.8 µm OD; 8000 Å blanket Al vs shorted test die | 명목 힘 약 2.25–3.25 gf; blanket과 실제 가공 pad 저항 분포가 다름; 0–500 TD 그래프 | blanket으로 product contact state 계수를 직접 보정 금지; raw pin-by-pin 수치 및 계측 불확도 not found | https://www.swtest.org/swtw_library/2003proc/PDF/S06_02_Stalnaker.pdf |
| Martin J. Brophy 외, 2013, CS MANTECH, Table 1, Fig.7 | GaAs PCM, Au pad, BeCu cantilever; 기존 2×10 및 개선 2×6 PPC tracks | 기존 평균 0.243/0.250 Ω, SD 0.045/0.086 Ω; 개선 평균 0.138/0.132/0.123 Ω, SD 0.012/0.005/0.004 Ω | PCM track의 합성 저항 및 조건; 일반 Si wafer sort의 false reject로 환산 금지 | https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf |
| Jerry Broz, Darren Aaberge, Shota Hetsugi, Gwen Gerard, Jean-Pierre Gibaux, 2017, SW Test Workshop, slides 18–25 | Cu pillar bump, MEMS spring flat plunger, 30°C, 1×4 DUT/2140 pins; cleaning OD 100 µm, 200 wafer TD마다 청소 | 제품 사양 3 gf @ 150 µm, 온도 사양 −40~90°C; OD sweep 25–200 µm, 저항 안정 경계 약 50 µm, yield 안정 경계 약 75 µm | 특정 카드·제품 qualification, 다른 온도에 대한 동일 모델 검증 아님. 반복 실험 OD 150 µm, TD 1–6 | https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf |
| 위 2017 발표 slide 29 | MSP/Cobra 비교, 제조사 발표의 resistance trend 측정 경로 | MSP 중앙값 20.8629 Ω, SD 0.327531 Ω; Cobra 중앙값 18.321 Ω, SD 1.16891 Ω | 20 Ω대 경로 측정과 slide 24의 1 Ω 이하 중심 CRES를 같은 측정량이라고 가정 금지 | https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf |

보충: 1998의 2 gf/mil은 1 gf=9.80665 mN, 1 mil=25.4 µm 변환으로 약 0.772 mN/µm에 해당한다. 이는 **명목 설계 기울기**다. 2017의 3 gf @ 150 µm는 29.42 mN/150 µm≈0.196 mN/µm의 원점 기준 secant이다. preload가 있는 실제 spring constant와 동일하지 않다. 2003 힘 2.25–3.25 gf는 약 22.1–31.9 mN으로 환산된다. 원 수치의 출처는 위 표의 각 슬라이드이다. 이 서로 다른 기구 값을 범용 $K_p$ 범위로 채택하지 않는다.

### 3.2 파라미터 등록표: 무엇이 독립 측정인가?

| 파라미터 | 단위 | 공개 근거 상태 | 독립 측정/보정 방법 |
|---|---|---|---|
| $F(o)$, $K_p$ | N, N/m | 특정 카드 명목값 위 표에 존재; 독립 실측 곡선의 범용 계수 not found | micro-force 센서로 OD sweep, 상승/하강 반복 |
| $\rho_p,\rho_w$ | Ω·m | Stalnaker 2003 slide 8의 재료 근사 제시; 실제 사용 alloy/온도별 인증 범위 not found | 같은 재료의 독립 resistivity 측정 또는 인증서 |
| $H$ | Pa | 접촉물리 필요; 특정 pad film의 유효 경도 독립 범위 not found | 실제 metallization stack의 경도/미소 압입 |
| $r_f$ | Ω·m² | 2003 슬라이드의 표기 차원 문제; 사용 가능한 독립 막 계수 범위 not found | 별도 막 두께, 면적비저항, 표면 상태·힘 측정 |
| $R_0,A_F,B_F$ | Ω, Ω·N$^{1/2}$, Ω·N | Holm 형식은 확립; 생산 카드별 수치 not found | 정상 coupon의 다점 힘–저항 curve, trace 별도 계측 |
| $R_G,\sigma_G$ 등 | Ω 또는 무차원 | 사례별 평균·SD 존재(§3.1); 양호 상태만 라벨링한 lognormal 계수 범위 not found | 기준 coupon의 정상 접촉 데이터; 계측 noise 별도 |
| $p,q,b_0$ 및 $\beta,\gamma$ | 무차원/TD 확률 또는 무차원 회귀계수 | 독립 공개 전이계수 not found | 고정 조건의 시간 순서가 보존된 반복 접촉과 독립 상태 확인 |
| $e_{\rm clean},h_{\rm clean}$ | 무차원/청소 | 청소 주기 사례 존재; 효과 확률 not found | 무작위 clean/no-clean matched experiment |
| $f_c,e_c,\theta$ | 무차원 | 보편적인 참조 라벨 포함 수치 not found | 독립 양품·불량 die set에 대한 제품별 시험 |
| $s_{\rm inst}$ | Ω | NIST 별도 저항 실험의 측정 불확도 참고 가능; 해당 카드 ATE는 not found | 표준 저항, 고정 landing 반복, calibration before/after |
| $u_o,u_F,u_T$ | µm, N, K | 온도 계측 장비의 제조사 사양 아래 참조; 실제 조사 카드 전체 불확도 not found | Z encoder/힘 센서/온도 wafer 독립 검교정 |
| $\lambda_{GB},\lambda_{BG}$ | s$^{-1}$ | 동일 landing 내 fast intermittent contact rates not found | 대역폭을 명시한 연속 전압·저항 waveform |
| $t_{\rm test},t_{\rm clean},t_{\rm retest}$ | s | 제품·검사 프로그램별 범용 계수 not found | ATE, prober event clock |

근거 URL: Holm https://link.springer.com/book/10.1007/978-3-662-06688-1 ; Stalnaker https://www.swtest.org/swtw_library/2003proc/PDF/S06_02_Stalnaker.pdf ; Broz 1998 https://www.swtest.org/swtw_library/1998proc/PDF/S02_broz.PDF ; Broz 외 2017 https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf ; Brophy 외 2013 https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf ; NIST https://itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm ; 재검 비교 https://www.svtest.com/docs/TM-5A%20Comparison%20of%20Wafer%20Retest%20Methods-SVTC.pdf . 위의 독립 측정 절차는 권고이며 실제 실측을 완료했다는 뜻이 아니다.

### 3.3 실제 계측 불확도에 대한 공개 앵커

1. **저항 측정**: Jasper A. Drisko, Richard A. Chamberlin, James C. Booth, Nathan D. Orloff, Christian J. Long, 2019 online / IEEE Transactions on Microwave Theory and Techniques 68(1), 196–210, Optimal Series Resistors for On-Wafer Calibrations. 저자 원문 Appendix A, Eq.(A.15)–(A.16)에서는 pristine Au CPW의 첫 landing을 대상으로 DMM 자체 불확도 0.04 Ω, 접촉 landing 불확도 추정 0.02 Ω를 제시한다. series resistor 구조와 thru 구조의 차분에 대해 분산 0.004 Ω², 표준 불확도 약 0.06 Ω을 계산한다. 이는 해당 DC series resistor 계측 모델의 예이며 실제 production ATE의 CRES uncertainty로 전용해서는 안 된다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=925767 ; https://doi.org/10.1109/TMTT.2019.2944600 ; https://www.nist.gov/publications/optimal-series-resistors-wafer-calibrations

2. **온도 교정**: MPI Corporation, 2022, Temperature Calibration Wafer datasheet QMS-C-AS-188-01, pp.1–2. 200/300 mm용, −40~200°C, sensor accuracy <0.05 K, system accuracy <0.10 K, 200 mm 8 sensors / 300 mm 12 sensors, PT100 4선 구성, logger 온도 분해능 0.01°C. 제조사 사양이지 측정된 생산 웨이퍼의 총 불확도는 아니다. 캘리브레이션 웨이퍼의 접촉 조건과 생산 웨이퍼 실제 편차를 확인해야 한다. https://www.mpi-corporation.com/wp-content/uploads/ASTPDF/MPI-Temperature-Calibration-Wafer-Data-Sheet.pdf

3. **접촉 저항 자체의 분산과 기기 분산 구별**: Brophy 외(2013) Fig.7의 막대는 웨이퍼당 12 PCM 위치 사이의 표준편차이며 DMM/ATE 교정 불확도가 아니다. Table 1의 전체 저항 SD 역시 상태·위치·측정의 합성 산포다. 따라서 0.004–0.086 Ω을 기기 표준불확도로 채택하지 않는다. https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf

### 3.4 모델이 실패하거나 검증 범위를 벗어나는 조건

| 조건 | 왜 제한되는가 / 대응 | 근거 URL |
|---|---|---|
| 접촉력 0 또는 잘못 정렬된 핀 | Holm 식의 분모가 0; open/invalid를 별도 상태/관측으로 처리 | https://link.springer.com/book/10.1007/978-3-662-06688-1 |
| 실제 가공 pad의 막·부착물·두께가 coupon과 다름 | 동일 재료명이라도 blanket에서 보정한 식이 가공 pad 산포를 재현하지 않을 수 있음 | https://www.swtest.org/swtw_library/2003proc/PDF/S06_02_Stalnaker.pdf |
| 온도 또는 전류가 다른 조건 | 미세 접촉에서 가열과 산화가 일어나 CRES 특성 변화; 단순 척 온도 보정으로 충분하지 않을 수 있음 | https://ieeexplore.ieee.org/abstract/document/805761 ; https://www.swtest.org/swtw_library/1998proc/PDF/S02_broz.PDF |
| OD나 재접촉 횟수가 승인 조건을 넘음 | 접촉 손상이 별도 실제 재료 상태 변화를 일으킬 가능성; 2017 실험의 범위를 타 제품으로 확장 금지 | https://doi.org/10.1016/j.mejo.2006.03.001 ; https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf |
| probe card 교체, material, pad stack, site, test path가 바뀜 | 동일 계수 유지가 보장되지 않음; 다시 qualification | https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf ; https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf |
| 서로 다른 종류의 electrical test 혼합 | CRES만으로 기능 시험 성공을 정의할 수 없음; 별도 emission 및 참조 규격 | https://ieeexplore.ieee.org/document/9093672/ ; https://semiengineering.com/managing-wafer-retest/ |
| 지속적인 contact fail이 실제 die fail처럼 반복됨 | pass/fail 시퀀스만으로 두 원인 분리가 불가능할 수 있음; 독립 참조 필요 | https://www.iaeng.org/publication/WCECS2011/WCECS2011_pp1058-1063.pdf ; https://doi.org/10.1109/5.18626 |
| retest가 실패 die에만 선택됨 | 양품의 false pass와 전체 결과의 재현성 추정에 편향; 무작위 PASS audit 포함 | https://www.svtest.com/docs/TM-5A%20Comparison%20of%20Wafer%20Retest%20Methods-SVTC.pdf |
| Weibull/단일 Markov 가정이 장시간 기억을 설명 못함 | 체류시간 분포, 잔차의 자기상관을 확인해 semi-Markov 또는 wear state로 확대 | https://www.cs.cmu.edu/~durand/03-711/Readings/Rabiner89.pdf |

[판정] 최초 보정 envelope는 제품 ID, 카드 모델/팁재료, pad stack, 온도, 실제 OD, 힘, 진단전류, 시험 규격, 청소 매체 및 접촉횟수 범위를 포함하는 다차원 영역이다. 한 변수만 문헌 범위에 들어오더라도 전체 조합이 동일하지 않으면 검증 영역 내라고 주장하지 않는다. 범위를 벗어나면 OOD(out-of-domain) 플래그를 출력하고 수율·개선률의 보증을 보류한다. 이 판정은 본 연구의 설계 제안이다.

## 4. (d) 공개 반복 touchdown 데이터와 독립 최종 판정의 존재 여부

### 4.1 데이터 합격 기준

이번 질문의 완전 충족 데이터는 (i) 동일 die/pin의 시간 순서가 보존된 반복 touchdown 또는 반복 검사, (ii) OD·T·전류·카드·청소 이력, (iii) 연속 CRES와 각 시도의 전기 판정, (iv) 최초·재검과 독립적인 참조 최종 분류, (v) 실제 저항/온도/OD 계측 불확도, (vi) 공개 raw table/file 또는 충분한 개별 point/label 제공이 동시에 필요하다고 해석했다. 'independent'는 같은 프로브를 한 번 더 찍어 PASS한 결과를 그대로 양품으로 정의하지 않는다는 뜻이다.

**최종 조사 결과: 위 여섯 조건을 동시에 만족하는 공개 자료는 not found.** 다음 원문은 일부 조건을 충족하며 연구 라이브러리의 하위모델 검증에 사용할 수 있다.

### 4.2 데이터 A — Cu-pillar 제품 qualification의 반복 TD

Jerry Broz, Darren Aaberge, Shota Hetsugi, Gwen Gerard, Jean-Pierre Gibaux, 2017, Advanced Vertical Technologies for Low Damage Probing of Bumps, Pillars, and Pads, SW Test Workshop, June 4–7. PDF slides 18–30. https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf

- slide 18–19: 장비, 시험 조건, card 사양.
- slide 21–22: OD sweep, CRES 분포 및 수율의 OD 의존성.
- slide 24: 반복 TD 1–6의 CRES boxplot과 표. 10 critical pins에 대한 전기 시험이며 1차는 functional test, 2–6차는 CRES test로 기술된다.
- slide 25: Pass/Fail/Open wafer map 6개와 회복 집계.
- slide 26: 반복 후 bump scrub diameter/ratio 표.
- slide 27: 다른 source와 bin 비율의 상관 비교. $R^2=0.999$, bin 비율 차이 0.3% 이내라는 보고. 개별 die의 독립적인 전기적 진실 라벨은 아니다.

원문의 slide 24 전기 검사 수(원문 표를 수치로 옮김; 단위는 발표의 Electrical Tests Performed):

| TD 순번 | 전기 검사 수 |
|---:|---:|
| 1 | 2442 |
| 2 | 2013 |
| 3 | 1583 |
| 4 | 1150 |
| 5 | 714 |
| 6 | 281 |

출처: https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf#page=24 . 실제 페이지 이미지로 확인했다.

slide 25 요약: 최초 PASS 91.5%, 최초 FAIL 8.5%, 최초 OPEN 0.7%, 재검에서 회복 13 chips. 발표는 이후 TD 2–6에서 추가 회복을 보고하지 않았다. OPEN이 FAIL에 포함되는지 정확한 분모가 명시된 원자료가 없어 세 값을 상호배타적 분포로 재계산하지 않는다. 2442를 최초 die 수로 가정하여 13/2442를 계산하지 않는다. 반복 구간의 표본 수가 감소하고 전기 검사 종류도 달라지므로 동일 집단의 pass/fail 생존곡선으로 취급하지 않는다. https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf#page=25 (실제 페이지 이미지 확인).

독립 final classification: **not found**. Source 1 vs MSP의 bin 집계 상관은 좋은 비교 근거지만 die-level cross-tab이 아니며 참조 검사 정확도도 미제공. CRES raw CSV/각 핀별 시간순 저항·전류·전압: **not found**. OD·CRES 측정기의 계측 불확도 및 실제 청소 이벤트 시각: **not found**. 그림을 통한 대략적 중앙값·사분위 비교는 가능하나 raw table을 대체하지 않는다.

추가 검증 제약: slide 26의 개별 TD 5에서 scrub ratio 46.1%가 표에 나타나는데 slide 30 요약에는 40% 이하라고 적혀 있다. 이 수치 차이를 해결할 원자료 not found; 보수적으로 원 표를 그대로 보존하고 요약의 40%를 일반 기준으로 채택하지 않는다. https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf#page=26 ; https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf#page=30

### 4.3 데이터 B — 카드 변경을 통한 GaAs PCM 접촉 저항 비교

Martin J. Brophy, Phil Marsh, Anthony Martinkus, Judy Huggenberger, 2013, Real-time Validation of Probe Contact Quality in GaAs PCM Testing, CS MANTECH Conference, New Orleans. Fig.2–3, Fig.6–7 및 Table 1. https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf

원문 Table 1의 집계:

| 항목 | Old run 1 | Old run 2 | New run 1 | New run 2 | New run 3 |
|---|---:|---:|---:|---:|---:|
| 측정된 probe R 개수 | 1440 | 3960 | 3312 | 4320 | 3456 |
| 평균 [Ω] | 0.243 | 0.250 | 0.138 | 0.132 | 0.123 |
| SD [Ω] | 0.045 | 0.086 | 0.012 | 0.005 | 0.004 |

이는 PPC track geometry 변경 전후의 집계이며 실제 contact state G/B를 참조 라벨로 나눈 표가 아니다. Fig.7은 두 번의 run에서 청소 없는 반복 측정에 따른 worst-of-12 probe 저항을 추적한다. 두 번째 run의 24 wafers 중 6 wafers를 다음날 같은 tester의 새 probe card로 재측정했다. 카드에 의한 변동을 가르는 좋은 개입 사례지만 모든 다이의 실제 제품 분류를 제공하지 않는다. 또한 Fig.7 설명의 0.2 Ω drift 문구는 그림의 축·표시 범위와 일치하지 않는 것으로 보이므로 이 증가량을 정량 계수로 채택하지 않는다. 확인용 원 그래프는 PDF Fig.7; 이미지 재취득 시 캐시 실패가 있었고 텍스트·그래프 설명만 확인했다. https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf

독립 CRES 재측정: **부분 있음**(다른 card, 동일 tester). 독립 final die classification: **not found**. 실제 개별 측정 raw CSV와 교정 불확도: **not found**. 웨이퍼당 위치 간 표준편차를 계측 불확도로 사용하지 않는다.

### 4.4 데이터 C — shorted test die 및 blanket Al에서의 반복 CRES

Scott Stalnaker, Clint Churchill, Vail McBride, Kelly Burnside, Jerry Broz, Gene Humphrey, 2003, Controlling Contact Resistance with Probe Tip Shape and Cleaning Recipe Optimization, Southwest Test Workshop. https://www.swtest.org/swtw_library/2003proc/PDF/S06_02_Stalnaker.pdf

- Slide 7: blanket Al, 2 mil OD, 청소 없이 flat/radius tip 반복 CRES scatter.
- Slide 8–9: Holm 기반 모델과 힘에 따른 CRES comparison.
- Slide 13: 전기적으로 shorted pad를 갖는 Test Die A, 535 test die/wafer, 청소하지 않음. 표시 범위 약 0–500 TD, 저항축 0–16 Ω; 두 tip 형상 비교.
- Slides 17–18, 21: CRES 누적 분포 및 두 가지 shorted test die 비교.

원문은 blanket Al에서는 막 저항 기여가 작았던 반면 가공된 test die에서는 막의 기여가 크게 달라졌다고 보고한다. 실제 쇼트 구조라는 설계상 참조는 접촉 측정에 강점이 있으나, 각각의 구조가 독립 측정에서 모두 양품으로 확인되었다는 die-level 라벨을 제공하지 않는다. 개별 핀 식별이 연결된 raw table, tester uncertainty, 독립 최종 분류: **not found**. 일부 PDF 페이지 screenshot은 cache miss였으므로 공개 원문 텍스트 및 표/그림 설명을 사용했다.

### 4.5 데이터 D — 생산 재검 집계 및 예측 연구

| 출처, 저자/연도/venue | 공개된 결과 또는 데이터 위치 | 한계 |
|---|---|---|
| Mark Banke, 2010, Silicon Valley Test Conference, A Comparison of Wafer Retest Methods: In-Situ vs. Post-sort Selective, slides 12,16 | 9,428 unique wafers, 6백만 초과 dice. in-situ 회복 우세 5,439 wafers, selective 우세 1,091, 동일 2,898. 각각 추가 회복 다이 집계 50,014와 21,199. | 원 자료의 개별 die 이력·독립 라벨·CRES/OD/T/불확도 not found; winning subset을 전역 rate로 전용하지 않음. slides 8–9의 숫자는 소프트웨어 설명 예시와 구분. https://www.svtest.com/docs/TM-5A%20Comparison%20of%20Wafer%20Retest%20Methods-SVTC.pdf |
| Sung-In Jang, Jee-Hyong Lee, 2011, WCECS II, pp.1058–1063, An Automated Retesting Approach for Wafer Probing Test Systems Using Neural Networks, Table 1 | 12 제품의 생산 auto-retest 825 wafers, 표의 TRUE FAIL 800/FALSE FAIL 25, accuracy 96.97%. | wafer 수준 재검 판단의 운영 라벨. 다이 접촉 true state가 아님. 본문의 수율/시간 개선율 표현에 차이가 있어 독립 물리계수로 사용하지 않음; raw data not found. https://www.iaeng.org/publication/WCECS2011/WCECS2011_pp1058-1063.pdf |
| H. Selg, M. Jenihhin, P. Ellervee, 2020, IEEE LATS, Wafer-Level Die Re-Test Success Prediction Using Machine Learning | 상용 제품의 first/retest 데이터를 학습한 재검 성공 예측 accuracy 78% 보고(공개 초록). | 접촉 저항 모형의 error나 독립 제품 라벨 정확도가 아님; 원문 페이지 접근 제한, raw table/uncertainty not found. https://ieeexplore.ieee.org/document/9093672/ ; https://doi.org/10.1109/LATS49555.2020.9093672 |
| Hua Li, Deguang Zheng, 2021, IEEE CSTIC, pp.1–4, Study on Retest Reduction by Minimizing Probe Card Contact Resistance at Wafer Test | J-GLOBAL 공개 서지 및 번역 요약에서 접촉저항과 청소 DOE/재검 최적화를 직접 연구한 것으로 확인. | 가장 직접적인 후속 문헌 후보이나 전체 1차 원문·계수 표·실측 데이터·불확도 not found; 요약 이상의 결과 인용하지 않음. https://jglobal.jst.go.jp/detail?JGLOBAL_ID=202102266203335293 |
| Shih-Cheng Horng, Feng Yi Yang, Shieh Shing Lin, 2012, IEEE Transactions on Semiconductor Manufacturing 25(3), 531–540 | overkill과 re-probe 사이의 다목적 최적화 연구. | 공개 서지/초록 확인. 독립 참조와 TD별 실측 테이블 not found. https://doi.org/10.1109/TSM.2012.2200266 ; https://scholar.nycu.edu.tw/en/publications/applying-pso-and-ocba-to-minimize-the-overkills-and-re-probes-in-/ |
| Shih-Cheng Horng, Han-Tang Tsou, 2010, IEEE ICIEA, Apply Genetic Algorithm to Minimize the Overkills in Wafer Probe Testing | 두 번의 자동 검사 및 추가 재검 정책의 제약 확률 최적화; 공개 원문. | 운용상 PASS 회복을 참조 양품으로 보는 가정이 포함되어 독립 진실 분류와 구분. https://ir.lib.cyut.edu.tw/bitstream/310901800/12391/1/P0119.pdf |

### 4.6 공개 데이터별 검증 가능성 요약

| 데이터 | 실제 TD 이력 | CRES | 독립 참조 비교 | 독립 최종 die 분류 | 실제 계측 불확도 | 사용 판정 |
|---|---|---|---|---|---|---|
| A / Broz 2017 | 부분(1–6, 수 감소) | boxplots | 다른 source bin 상관 | not found | not found | 반복 TD/OD에 따른 집계 응답 확인 |
| B / Brophy 2013 | 부분(wafer order/접촉수) | 그림/집계 | 새 카드 재측정 | not found | not found | 저항·카드 교체 응답 확인 |
| C / Stalnaker 2003 | 부분(TD 그래프) | scatter | shorted test die 설계 | not found | not found | 힘/재료/막 효과 확인 |
| D / Banke 2010 | 재검 집계 | not found | 비교 재검 정책 | not found | not found | 정책별 회복 수 및 시간 원장 구조 확인 |
| Drisko 2019 | 첫 landing 중심 | 저항 보정 | 표준/구조 비교 | not found | 0.04/0.02/0.06 Ω 해당 실험 | 계측 불확도 예제만 |

각 데이터의 출처는 §4.2–4.5 및 §3.3의 전체 URL에 연결된다. 별도 공개 파일로 이들을 합성해 마치 한 다이에서 모두 측정된 것처럼 사용하지 않는다.

## 5. (e) 사전 고정된 held-out 검증 계약

### 5.1 기존 공개 데이터로 가능한 것과 불가능한 것

[제안] 공개 benchmark P1: Broz 외(2017) slide 21–22의 OD sweep 및 slide 18–19 조건을 calibration 또는 구조 확인 자료로 사용하고, 모델을 고정한 후 slide 24–25의 OD 150 µm, TD 1–6 결과를 비교하는 절차를 설계할 수 있다. 출처: https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf .

관측 목표는 각 TD에서 CRES 중앙값/사분위 [Ω], 최초→재검의 회복 개수 [die], 관측된 CRES 분포 [무차원 CDF]이다. 다만 해당 그림을 본 보고서에서 이미 열람했고, 반복 시험이 functional→CRES로 바뀌며 표본도 감소한다. 완전히 숨겨진 진정한 사전등록 검증을 이미 실행했다고 주장하지 않는다. 원 데이터 및 모델 독립 보정값이 없으므로 수치 예측·오차·판정: **not found / not executed**.

[제안] 공개 benchmark P2: Brophy 외(2013) Fig.7의 첫 run에서 적합하고, 둘째 run의 wafer order와 새 카드로 바뀐 이벤트를 입력해 worst-of-12 probe 저항의 웨이퍼별 평균 및 SD를 예측하는 절차. 각 wafer의 PCM site 12개에서 max probe 값의 평균을 만들고, 잔차 단위는 Ω이다. 다른 run 전체를 hold out하는 구조는 적합하나 실제 OD, 온도, per-touch 시각, 카드 초기 상태와 참조 라벨이 not found라 정확한 replay 및 사전 판정은 불가능하다. 이미 공개 그림을 검토한 연구자가 결과를 가린 독립 분석자와 동일하지 않다는 점도 명시한다. https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf .

### 5.2 권장 신규 blind held-out H1 — 입력 이력, 독립 참조 및 데이터 분리

아래는 **아직 실행되지 않은 사전등록 후보 실험**이다. 숫자는 문헌의 특정 장치 조건을 참고해 선택한 설계값이며 실제 허용 조건을 의미하지 않는다. 제품에 이미 승인된 recipe의 범위가 더 좁으면 승인 조건을 먼저 적용한다.

참조 설계: Broz 외(2017)의 Cu pillar/MEMS 30°C 및 OD 150 µm 반복 실험과 청소 조건, NIST gauge R&R, Brophy 외(2013)의 독립 접촉 확인 구조. https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf ; https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf

| 구간 | 모델에 제공하는 고정 입력 이력 | 모델의 예측 출력 | 계측/참조 |
|---|---|---|---|
| H1-A 초기 | 독립 검교정 wafer, 승인 OD/온도, 새로 점검한 카드의 상태/힘·저항, test version | $R$ 분포, $b_0$에 따른 접촉 이상율 | 기준 short/known resistor; blind 라벨 관리자 |
| H1-B 정상 | 예시 Cu-pillar 동등 조건 30°C, OD 150 µm, 승인 전류/전압, 최초 full wafer scan, site 순서 고정 | 최초 PASS/FAIL/Open, $R$ 중앙값/p95, card/pin별 contact flag | 매 TD별 raw trace와 전기 결과 |
| H1-C 재접촉 | 동일 die 최대 2회 추가 TD, 각 TD 전 완전 lift/recontact; 순서는 랜덤 블록, 제품 승인 최대 접촉수 이내 | $P\to P,P\to F,F\to P,F\to F$ 및 OPEN 전이, 잔류 false-reject, 재검 횟수 | 독립적인 contact check, 최초 PASS의 무작위 audit 포함 |
| H1-D 개입 | 승인 조건에서 예시 200 wafer TD 후 clean; 승인 cleaning OD가 100 µm인 경우만 적용; 별도 랜덤화 no-clean/clean matched blocks, 위험 한계에서 중단 | 청소 전후 $R$ 및 상태 회복, false-fail 차이, 추가 점유시간 | 실제 clean strokes, 장비 이벤트, TD count |
| H1-E 참조 | 시험 셀과 독립된 검증 경로; 초기/중간/최종 검증 시각과 온도·규격 일치 여부 기록 | 모델 입력에는 참조 결과를 주지 않고 잠재 $D_i$ 및 최종 판정 확률을 예측 | 독립 reference good/bad/unknown, failure analysis 및 기준 불확도 |

청소 때문에 진짜 불량이 되거나 재접촉으로 제품이 손상될 수 있는지 별도 확인한다. 따라서 재검 최대 횟수는 시뮬레이터의 수율 최적화가 정하는 값이 아니라 해당 제품의 승인된 보호 조건을 먼저 따른다. 최초 pass audit과 재검 대상 fail의 배분은 사전 무작위화한다. 목표는 contact state와 persistent die state를 별개로 관측할 수 있는 자료를 생산하는 것이다. 독립 라벨을 만드는 구체적 방법은 §5.3.

추가 lever 검증 H2: 카드 동일 조건에서 승인된 두 OD 수준(예: 75와 150 µm; 둘 다 사용 제품에서 승인된 경우에 한함)과 승인 온도 조건을 교차하고, 서로 다른 held-out wafer/card blocks를 사용한다. 진단용 coupon에서는 더 넓은 sweep을 허용할 수 있으나 실제 제품에는 qualification 한계를 넘기지 않는다. 2017 발표의 OD/온도 범위는 타 카드에 대한 승인이 아니다. https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf

### 5.3 독립 분류와 계수 적합 절차

[제안] 다이 참조 라벨을 생성하는 독립 팀이 아래를 수행한다.

- 검교정된 별도의 contact interface/ATE 또는 독립 전기 검증 구조에서 같은 시험 규격을 측정한다. 단지 동일 불량 카드를 다시 접촉한 마지막 결과로 참조를 정의하지 않는다.
- 양품과 결함을 독립적으로 확인할 수 있는 known-good/known-bad test vehicles와 표준 coupon을 포함한다. 제품 내부 결함의 종류는 필요한 경우 별도의 전기/물리 failure analysis를 통해 분리한다. reference disagreement 또는 guard-band 경계는 unknown으로 보존한다.
- 제품 전체를 대표할 수 있도록 최초 PASS도 일부 무작위 재검하고, 최초 FAIL만 선택적으로 참조하는 경우 추출 확률을 기록한다. 독립 라벨이 있는 샘플에서만 직접적인 false-reject/false-pass를 계산한다.
- 패키지 최종 검사와 연결할 때에는 동일 die-to-package ID를 보존하고 조립 후 발생한 결함과 검사 coverage 차이를 분리한다. 이를 분리할 수 없으면 wafer 상태의 참조 라벨로 강제하지 않는다.
- calibration은 전체 lot/card 단위로 분리한다. 동일 die나 같은 wear 이력의 인접 행을 무작위로 양쪽에 섞는 split을 금지한다. 마지막 평가 세트는 참조 팀이 숨긴다. 모형의 version, parameter hash, 입력 이력, acceptance contract를 먼저 봉인하고 관측치 공개 후 한 번 비교한다.

이 설계의 근거는 측정 과정 독립 평가를 강조하는 NIST의 gauge study 및 JCGM 106의 규격 적합성 평가이며, 특정 공장의 이미 검증된 절차라는 주장은 아니다. https://itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012

$p,q$의 조건부 독립 측정 예: 직접 분류된 접촉 상태 쌍이 존재하는 고정 입력 구간에서

$$
\hat p=\frac{N_{GB}}{N_{GG}+N_{GB}},\qquad
\hat q=\frac{N_{BG}}{N_{BB}+N_{BG}}.
$$

$N_{xy}$는 인접 TD에서 $x\to y$로 바뀐 상태 쌍 수, 분모는 이전 상태별 전체 관측 쌍 수이며 clean/card change와 abort/censoring은 해당 구간에 포함하지 않는다. HMM으로 추정할 때는 상태 분류가 불확실하므로 forward-backward likelihood와 독립 상태 앵커를 사용한다. 직접 라벨링 없이 PASS/FAIL만으로 $\hat p,\hat q$를 '독립 측정값'으로 기록하지 않는다. HMM 계산의 출처: https://doi.org/10.1109/5.18626 .

최소 데이터는 동일 landing에서 여러 전기 측정, 동일 조건의 lift/recontact, 여러 온도/OD 구간, clean/no-clean 개입, 독립 다이 참조를 포함해야 한다. $F(o)$와 $R_{\rm trace}$, 기기 잡음은 $Y$의 재검율과 독립된 별도 장비/참조 구조에서 먼저 추정하고, 나머지 관측 모형을 fit한다. $p,q$가 시간/TD 순서에 따라 변화하는지 잔차의 체류시간 및 자동상관을 확인한다. 식별성이 부족하면 고정값 가정 및 민감도 분석으로 제한하고 데이터가 없는 계수를 '검증됨'으로 승격하지 않는다.

### 5.4 예측 관측량과 오차 단위

[제안] 사전에 선언한 조건 $j$별로 아래 지표를 산출한다.

| 예측 대상 | 계산 오차 | 단위 | 분모/주의 |
|---|---|---|---|
| 저항 시계열 | $RMSE_R=\sqrt{\sum_{k=1}^{M}(\hat R_k-R_k)^2/M}$ | Ω | 동일 경로의 유효 paired observations $M$; open은 따로 |
| 저항 분포 | $\max_j|\widehat{Q}_{0.95,j}-Q_{0.95,j}|$ | Ω | 조건별 CRES 95분위수; 검열 처리 사전 선언 |
| 최초/최종 false reject | $100(\hat f-f)$ | pp | independent true-good group |
| false pass | $10^6(\hat e-e)$ | ppm | independent true-bad group, 출하 불량률과 구분 |
| 재검 회복률 | $100(\hat r-r)$ | pp | 동일 사전 정의의 retested fail denominator |
| 전이 확률 | $\hat p-p,\hat q-q$ 또는 각 TD 전이 행의 오차 | 무차원 | reference-labeled TD pairs |
| 재검 횟수 | $|\hat N_{\rm retest}-N_{\rm retest}|$ 또는 per-die 평균 | 회 또는 회/die | 실제 시험 재실행과 기계 TD를 구분 |
| 분류 확률 | $BS=M^{-1}\sum_i(\hat P_i-y_i)^2$ | 무차원 | Brier score; $y_i$는 명시된 이진 관측, 참조 라벨은 별도 |
| 장비 점유시간 | $\hat t-t$ 또는 MAE | s/wafer | 검사 및 청소의 비중복 구간 |
| 안전 조건 | 실제 scrub/손상, TD 한계 초과 여부 | µm, 비율, 건수 | 승인 보호 한계와 비교 |

모델이 확률적이므로 실제 한 번의 불량 순번을 정확히 맞추는 것보다 사전에 선언한 조건별 분포/전이/율의 예측이 목적일 수 있다. 이때 점별 RMSE 대신 같은 분포 요약의 차이를 우선하고, Monte Carlo 표준오차와 관측 불확도를 각각 제시한다. 어떤 metric을 primary로 할지 결과를 보기 전에 결정한다. 물리 계측과 probability prediction을 분리하는 근거: https://itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm ; https://doi.org/10.1109/5.18626 .

### 5.5 허용오차 선택 — 결과를 보기 전에 고정

[제안] 제품의 의사결정에 필요한 허용오차를 먼저 정한다. 저항 오차는 제품 회로의 전원 강하 마진, false-reject는 양품 손실 비용, escape는 품질 위험 한도, 시간은 생산능력 계획에서 정한다. 측정 불확도가 크다는 이유로 제품 허용오차를 결과에 맞춰 확대하지 않는다.

저항 허용오차의 예:

$$
\tau_R=\frac{\Delta V_{\rm budget}}{I_{\rm worst}},
$$

단순 직렬 경로에서 $\Delta V_{\rm budget}$ [V]는 모델 오차에 할당된 전압 허용폭, $I_{\rm worst}$ [A]는 승인된 평가 조건의 대표 worst-case current, $\tau_R$ [Ω]다. 병렬 및 feedback 회로에서는 실제 민감도 $\partial y/\partial R$로 대체한다. 예를 들어 **가상의** 2 mV, 20 mA를 의사결정 허용값으로 정하면 $\tau_R=0.10$ Ω이 된다. 이것은 실제 제품 승인값이나 문헌 실측값이 아닌 식을 설명하는 예다. 저항-전압 계측 원리: https://www.tek.com/ko/documents/product-article/keithley-low-level-measurements-handbook---7th-edition .

독립적인 두 값의 표준 불확도를 합성한 오차의 표준불확도 $u_\Delta$ [Ω]에 대해 사전 계약의 한 예는

$$
|\widehat{R}-R_{\rm obs}|+k_{\rm cov}u_\Delta\le \tau_R.
$$

조건별 평균 또는 분위수에는 해당 추정량의 sampling uncertainty와 model Monte Carlo error를 포함한다. 공분산이 있으면 보정한다. 이 식은 보수적인 적합 판정의 제안이며 JCGM 106의 위험 기반 적합성 평가 취지를 따른다. https://www.bipm.org/en/doi/10.59161/JCGM106-2012 .

가성 불량률 차이 허용치 $\tau_F$ [pp]는 사전에 승인한 양품 손실 예산에서 역산한다. 예를 들어 $\tau_F=0.5$ pp를 **가정**하면 이는 1,000개 참조 양품당 5개 차이를 허용한다는 의미다. 실제 필요한 허용치 및 비용: not found. 여러 비교의 가족 오류를 통제하는 방법, 신뢰구간 수준, 처리할 결측과 open의 정의를 함께 사전 등록한다. 독립 참조의 상한/하한까지 포함해 false-pass의 위험 한도를 별도 판정한다.

표본 수 설계의 예(독립 Bernoulli, 정규 근사, 설계 가정): 목표 반폭 $h$가 비율 단위일 때

$$
n\simeq z_{1-\alpha/2}^2 p(1-p)/h^2.
$$

$p$는 사전 예상 비율, $\alpha$는 양측 신뢰수준의 보수, $z$는 표준정규 분위수, $n$은 독립 관측 단위 수다. 실제 wafer/card 내 상관이 있으면 이를 단순 die 수로 해석하지 않고 lot/card 단위의 bootstrap 또는 설계 효과를 사용한다. 독립 참조 불량 $n$개에서 false-pass가 0회인 경우에도 위험이 0은 아니다. 독립 이항 가정에서 단측 신뢰수준 $1-\alpha$의 exact zero-event upper bound는 $1-\alpha^{1/n}$이다(이항식 $(1-p)^n=\alpha$의 해). 드문 escape를 평가하려면 필요한 true-bad 표본 수와 reference coverage를 먼저 검토한다. 이는 본 보고서의 확률적 유도이며 wafer별 실측 오차 범위가 아니다.

[판정 계약 제안] (1) primary 물리 지표 $R$의 오차가 허용폭 안, (2) 독립 양품 false-reject 및 재검 회복률 오차가 승인 폭 안, (3) 독립 불량 false-pass의 상한이 품질 위험 허용한계 아래, (4) 실제 접촉수 및 손상 한계 위반 없음, (5) 파라미터 재적합 없이 held-out lot 결과 재현. 불확도 또는 참조 자료가 부족하면 '통과'가 아니라 '판정 불가'다. 예측을 보기 전 tolerance를 고정할 수 있는 담당자의 승인 및 원자료: not found. 위에서 실제 수행하지 않은 검증을 완료로 기록하지 않는다.

## 6. 이산시간 제조 시뮬레이터 구현 명세

### 6.1 상태, 이벤트, 연결점

[제안] 공통 물리 엔진에는 contact force/저항을 계산하는 결정론적 블록을 두고, wafer-probe adapter가 product-specific test program과 확률 상태를 관리한다. 공장 엔진은 물리적 공정 시간과 함께 이벤트 및 양품·불량 수량 원장을 관리한다. 다른 공정과의 연결은 다이의 참조 전기 상태와 관측 disposition을 서로 분리하여 넘긴다.

| 종류 | 저장할 정보 |
|---|---|
| 정적 제품 상태 | die ID/좌표, 실제 전기적 특성 또는 $D_i$, pad stack, test spec version, 독립 참조 라벨(평가 시만) |
| 동적 설비 상태 | 카드 ID, 핀/site 상태 $C$, 누적 TD, 청소 이후 TD, 누적 wear, 온도/OD/힘, calibration envelope |
| 동적 다이 상태 | die별 물리 TD 수, 전기 시도 수, 손상 상태, 현재 시험 결과 및 disposition |
| 사건 | load/align/thermal settle/touchdown/continuity/function/invalid/lift/recontact/clean/replace/release/hold |
| 상태 재현 | 시간, 이벤트 순번, 난수 상태/키, 파라미터 버전, 미완료 재검 대기열, 원장 |
| 계측 출력 | CRES per pin/path, open/abort flags, yield, retest, false-reject/false-pass in simulation truth, 장비 시간, 손상/범위 이탈 |

동작 순서(의사코드):

    step_tick(t, dt):
        process scheduled physical events in stable order
        for each actual touchdown:
            increment card, affected pin and die TD counters
            resolve measured or modeled actual wafer temperature and OD
            if outside calibrated envelope: mark OOD
            evaluate pin force, contact transition, resistance/OPEN
            evaluate each applicable electrical test against immutable true die state
            append an attempt record (including measurement boundary and outcome)
            if invalid or fail: consult approved retest/hold policy
            if retry would exceed touch or damage limit: hold and flag
            if cleanup due: schedule clean, update contact via clean transition
        if card replacement: initialize card-specific state and preserve historical ledger
        if actual pad damage: update separate physical damage state
        release or quarantine per approved policy
        persist event, all counters, time and RNG state for exact replay

결정론적 force/저항 블록과 별개로 확률적 상태 전이를 둔 근거는 Holm의 접촉 물리와 Rabiner의 마르코프 계산이다. 위 의사코드는 본 보고서의 구현 설계이며 실제 엔진 구현 완료 상태를 의미하지 않는다. https://link.springer.com/book/10.1007/978-3-662-06688-1 ; https://doi.org/10.1109/5.18626 .

### 6.2 시뮬레이션 정책 비교와 단위 테스트

기준 정책과 후보 정책은 동일한 입력 die truth, 동일한 upstream history 및 가능한 경우 동일한 공통 난수 stream으로 비교한다. 재검 정책에 따라 이벤트 수와 난수 호출 수가 달라질 수 있으므로 난수 키를 카드·다이·실제 TD·측정 종류로 분리하고 공유 가능한 입력 외생변수를 유지한다. 이 방법은 본 보고서의 실험 재현성 권고다.

단위 테스트(아래 숫자는 합성 test fixture, 문헌값 아님):

- 양품 $D=0$와 양호 접촉 $C=G$, false-fail 확률 0에서 PASS가 유지되는지.
- 참조 불량 $D=1$, false-pass 확률 0에서 청소·OD·재검이 달라져도 FAIL이 유지되는지.
- $b_1=0.2$, $q=0.5$인 단순 상태 모델에서 2회 재검을 모두 실패할 양품의 비율이 $0.2(1-0.5)^2=0.05$, 즉 5%인지(정확한 기대값).
- $p=q=0$이면 상태가 유지되는지, 청소 후 $e_{\rm clean}=1,h_{\rm clean}=0$이면 양호화되는지.
- 하나의 TD에 여러 die가 접촉할 때 card TD와 die-TD의 카운터가 분리되는지.
- 같은 상태에서 중간 저장/복구한 결과가 전 이벤트 연속 실행과 일치하는지.
- $o=0$, compliance, abort, 참조 unknown, 온도/OD 범위 이탈, 허용 TD 초과의 처리.
- real electrical damage event가 없는 검사 레버는 진실 상태 $D_i$를 수정하지 않는지.
- 모든 die에 대해 입력 수량과 released/pass, reject, hold, unknown 등의 상호배타적 최종 수량 합계가 일치하는지.

통과해도 구현 산술의 검증일 뿐 실험실 물리 모델의 검증이 아니다.

### 6.3 활용 우선순위

1차: 고정 OD/온도/card 조건에서 contact two-state + defect truth + retest ledger. 제품 계측이 없으면 합성 fault injection 모드로만 사용하고 화면에 미보정 표시.

2차: OD/온도/청소/TD별 force와 CRES 관측 데이터, 최소 $p,q,b_0$ 보정. 독립 계측 불확도 및 참조 라벨 확보.

3차: 카드/lot 단위 held-out validation 및 false-pass 상한, physical damage 조건 포함. 이후에야 레버 최적화(OD/cleaning/retest limit)를 승인 영역 내에서 수행.

재검 비용 최적화의 연구 근거: Horng, Yang, Lin, 2012, IEEE Transactions on Semiconductor Manufacturing, https://doi.org/10.1109/TSM.2012.2200266 . 위 우선순위는 본 프로젝트 적용 제안이다.

## 7. 검색 범위, 남은 증거 공백과 연구 판정

검색은 wafer probe / wafer sort / contact resistance / overdrive / overtravel / contact repeatability / repeated touchdowns / retest recovery / false reject / overkill / reference good die / final test correlation / probe temperature / STDF / Holm / gauge R&R 등의 키워드 조합으로 진행했다. 학술 검색, IEEE·ScienceDirect·대학 기관 저장소, SW Test Workshop과 CS MANTECH 원문, NIST/BIPM/ASTM/SEMI 공식 페이지, 특허 및 계측기 제조사 문서를 우선 확인했다.

접근 제한: Liu(2007)의 출판사 전문, Broz(1999)의 ITC 전문, Selg(2020)의 IEEE 전문, Li & Zheng(2021)의 원문/계수 표는 확보하지 못했다. 일부 PDF 페이지의 이미지 재열람은 cache miss/timeout이 발생해 원문 텍스트와 도표 설명을 사용했다. Broz 2017의 slide 24/25 및 Broz 1998의 고온 그래프, MPI 교정 웨이퍼 사양 페이지는 이미지로도 확인했다. 일부 상업 표준은 공개 범위와 서지에만 근거하였다. 미열람 자료의 표·계측 사양을 추정해서 채우지 않았다.

**증거 공백 목록**

| 요청한 증거 | 판정 | 영향 |
|---|---|---|
| wafer별 반복 raw TD/pin table + 독립 final die label + 측정 uncertainty | not found | 전체 모델의 검증을 보류 |
| 동일 landing 내 간헐 접촉의 시간 전이율 및 대역폭 | not found | sub-TD fast failure 모델 보류 |
| product/card별 $p,q,\beta,\gamma$ 독립 추정 범위 | not found | 수치 확률의 production default 금지 |
| 독립적으로 측정한 pad film $r_f,H$와 결합 저항 계수 | not found | 제품별 힘-저항 보정 필요 |
| 접촉으로 발생한 false-fail과 intrinsic intermittent die defect 구분 자료 | not found | 확률 상태 확대/독립 failure analysis 필요 |
| actual instrument uncertainty on the public A/B/C data | not found | tolerance-based 수치 판정 보류 |
| 결과 미열람 상태의 완전한 public held-out 검증 실행 | not found / not executed | 본 보고서는 모델·판정 계약 후보만 제시 |

**종합 판정:** 접촉 물리와 확률적 검사 상태를 분리한 축약 모델은 구현 후보로 충분한 근거가 있다. 다만 웨이퍼별 실제 물리 정확도 및 가성 불량 분류 정확도는 아직 검증되지 않았다. 공개 실험은 저항 변화와 재검 운영의 하위 현상을 검증하는 용도로 쓰고, 제품 고유의 양품/불량 진실을 확인하는 독립 라벨을 확보한 뒤 수치 계수를 승격한다. 이 판정의 직접 근거는 위의 Holm, Stalnaker, Broz, Brophy, Jang, NIST 및 재검 연구 원문이다.

## 8. 최종 권고–근거 URL 매핑표

| ID | 권고 | 근거 유형 및 저자/연도/위치 | 근거 URL | 채택 조건 |
|---|---|---|---|---|
| S119-R01 | wafer probe를 dicing 전 검사 공정으로 정의, 다이 truth/observed disposition 분리 | Jang & Lee, WCECS 2011; Horng & Tsou, ICIEA 2010 | https://www.iaeng.org/publication/WCECS2011/WCECS2011_pp1058-1063.pdf ; https://ir.lib.cyut.edu.tw/bitstream/310901800/12391/1/P0119.pdf | 검사 규격 고정 |
| S119-R02 | Kelvin/short track으로 경로가 명시된 핀 접촉 저항 측정 | Brophy 외, CS MANTECH 2013 Fig.2,6; Keithley handbook | https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf ; https://download.tek.com/document/LowLevelHandbook_7Ed.pdf | sense 경계 및 trace 보정 |
| S119-R03 | OD·힘·온도 분리 및 Z 실제값 계측 | Liu 외, Microelectronics Journal 2006; MPI 2022 | https://doi.org/10.1016/j.mejo.2006.03.001 ; https://www.mpi-corporation.com/wp-content/uploads/ASTPDF/MPI-Temperature-Calibration-Wafer-Data-Sheet.pdf | 실제 contact zero, temperature calibration |
| S119-R04 | Holm 수축·막 저항 + 실측 force curve | Holm 1967 Springer; Stalnaker 외 SWTW 2003 slides 8–9 | https://link.springer.com/book/10.1007/978-3-662-06688-1 ; https://www.swtest.org/swtw_library/2003proc/PDF/S06_02_Stalnaker.pdf | $F>0$, 재료·막·경로 조건 일치 |
| S119-R05 | TD 기반 G/B Markov 상태와 독립 die 결함 상태 | Rabiner, Proceedings of IEEE 1989; Jang & Lee 2011 | https://doi.org/10.1109/5.18626 ; https://www.iaeng.org/publication/WCECS2011/WCECS2011_pp1058-1063.pdf | 공정별 독립 전이계수 not found, 신규 보정 |
| S119-R06 | 고온·재료·청소 조건별 모델 분리 | Broz & Rincon SWTW 1998; Liu 외 Microelectronics Reliability 2007 | https://www.swtest.org/swtw_library/1998proc/PDF/S02_broz.PDF ; https://doi.org/10.1016/j.microrel.2006.07.091 | 동일 조건에서만 수치 재사용 |
| S119-R07 | CRES threshold, retest fail/pass, open, escape를 별도 모델링 | Brophy 2013; Banke SVTC 2010; Selg 외 IEEE LATS 2020 | https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf ; https://www.svtest.com/docs/TM-5A%20Comparison%20of%20Wafer%20Retest%20Methods-SVTC.pdf ; https://doi.org/10.1109/LATS49555.2020.9093672 | 독립 참조 양품/불량 및 제품별 test sensitivity |
| S119-R08 | 기계 TD와 전기 시험 시도 및 고유 die 수를 따로 기록 | US9347979B2 2016; NI STDF; SEMI E142 | https://patents.google.com/patent/US9347979B2/en ; https://www.ni.com/docs/my-MM/bundle/teststand-semiconductor-module/page/standard-test-data-format-log.html ; https://store-us.semi.org/products/e14200-semi-e142-specification-for-substrate-mapping | 병렬 site와 abort 포함 매핑 |
| S119-R09 | 반복성·재현성·불확도를 분리하고 guard-band 선언 | Croarkin NIST/SEMATECH 2003; JCGM 100/106; Drisko 외 2019 | https://www.itl.nist.gov/div898/handbook/mpc/section4/mpc4.htm ; https://doi.org/10.59161/JCGM100-2008E ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=925767 | 실사용 장비 gauge study |
| S119-R10 | 공개 반복 TD 벤치마크 A의 저항 분포/회복 및 손상 표 보존 | Broz 외 SW Test Workshop 2017 slides 24–27 | https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf#page=24 ; https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf#page=25 | 검사 종류/분모 차이와 그림의 한계 표시 |
| S119-R11 | 공개 비교 B를 독립 카드 개입 하위 검증으로 사용 | Brophy 외 CS MANTECH 2013 Fig.7, Table 1 | https://csmantech.org/wp-content/acfrcwduploads/field_5e8cddf5ddd10/post_2556/047.pdf | 제품 독립 final label 및 instrument uncertainty not found |
| S119-R12 | shorted die와 blanket wafer의 CRES 모델을 별도 보정 | Stalnaker 외 SWTW 2003 slides 7,13,18,21 | https://www.swtest.org/swtw_library/2003proc/PDF/S06_02_Stalnaker.pdf | 실제 pad stack 포함 |
| S119-R13 | 청소와 재검 최적화는 안전/escape 조건과 함께 | Horng, Yang, Lin IEEE TSM 2012; Li & Zheng CSTIC 2021 서지; Broz 외 2017 | https://doi.org/10.1109/TSM.2012.2200266 ; https://jglobal.jst.go.jp/detail?JGLOBAL_ID=202102266203335293 ; https://www.swtest.org/swtw_library/2017proc/PDF/S07_01_Broz_SWTW2017R2.pdf | 공개 계수 not found; 제품 승인 조건 |
| S119-R14 | 모델·파라미터·오차 단위·tolerance를 잠근 신규 lot/card 단위 blind H1/H2 검증 | 본 연구 제안, NIST gauge study 및 JCGM 적합성 원칙 | https://itl.nist.gov/div898/handbook/mpc/section4/mpc46.htm ; https://www.bipm.org/en/doi/10.59161/JCGM106-2012 | 아직 미실행; 독립 참조 및 허용오차 승인 필요 |
