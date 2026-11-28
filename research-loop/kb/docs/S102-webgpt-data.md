---
id: S102-webgpt-data
question_id: S102
domain: semiconductor-processes
source: webgpt-data
title: 회전 도포의 최종 막 두께와 감광액 손실
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — RESIST_COAT 행의 공정 모델·실측 연결 한계
---
# S102 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 스핀코팅 후 건조 레지스트 두께: 공개 검증 자산과 재현 가능한 벤치마크

조사 기준일: 2026-11-29 (한국 시간). 조사 방식: 일반 웹 검색, 원문·공개 표·저장소·라이선스·재현 코드 직접 확인. Deep Research 미사용.

## 0. 이 보고서의 범위와 결론

선행 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S102/webgpt.md (열람한 blob SHA 81ef760a76b7604066975eb454a031479cf33eec)는 이미 Emslie–Bonner–Peck, Meyerhofer, Flack, Bornside 및 Danglad-Flores의 물리식, AZ/ma-P 제조사 곡선, ma-P 1205와 SU-8 반경 그림, 검증 설계를 조사했다. 본 보고서는 그 내용을 다시 설명하는 총론이 아니다. **추가로 실제 내려받아 재사용하거나 독립적으로 검증할 수 있는 자산의 내용·권리·품질·한계를 조사**한다.

결론: 공통 물리 엔진의 기본 후보인 고형분·용매 2상태 모델을 바꿀 이유는 발견되지 않았다. 다만 그 후보의 검증 전략을 바꿔야 한다. 동일한 두께 수치를 가지고 유출식, 증발식, 계측기, 공간 분포, 공정 전체를 한꺼번에 검증했다고 처리하지 말고 아래 자산을 구분한다.

| 증거의 유형 | 이번에 추가로 찾은 자산 | 허용되는 주장 |
|---|---|---|
| 실제 수치 표 | SCME 교육기관 6회전수×9점 두께 표 | 공간 샘플·회전수 반응의 예비 벤치마크 |
| 실제 반복 측정 CSV와 모델 코드 | Wang 등 PS 데이터, 240개 두께 측정 | 고정 회전 레시피에서 농도·분자량 반응 |
| 실제 다중 회전수 공간 그림 | Amano 등 수용성 레지스트 Fig. 4–5 | 반경/직경 분포 및 베이크 포함 모델의 후보 시험 |
| 독립 물성 시험 | Chapman 등 PMMA 점도·TGA 데이터 | 점도 구성식의 조건부 검증, 증발 억제 가설 점검 |
| 수치해석 재현 패키지 | Samal Zenodo, COMSOL 예제 | 비증발 유출, CFD-축약 모델 수치 비교 |
| 제조사/큐레이션 자료 | NANYTE JSON | 제품별 경험식·입력 파이프라인, 초기 탐색 |
| 계측과 추출 소프트웨어 | pyElli, WebPlotDigitizer, Ha의 분사 계측 장치 | 계측/입력/데이터 가공의 재현성 |
| 완전한 공개 blind benchmark | not found | 양산 DUV 레지스트 독립 정확도 승인은 아직 불가 |

표의 근거 원문은 이하 각 절에 전체 URL로 명기한다. 이 조사의 판단 표기는 [확립: 가정 또는 측정 조건이 명시된 결과], [관행: 시설·제조사·연구자의 사용 방법], [제한/논쟁: 적용이나 해석이 조건부], [제안: 프로젝트가 채택할 설계], [not found: 이번 검색에서 확인하지 못함]이다. 공개 접근과 공개 라이선스는 별개이다. 논문 CC BY가 GitHub의 별도 소스 코드나 데이터 파일에 자동 적용된다고 간주하지 않았다. 데이터를 실제 다운로드하여 실행하지 못했거나 PDF 그림 렌더링이 실패한 경우 그 사실을 표시한다.

가정: TAKT의 공정 단위는 웨이퍼에 레지스트를 공급하고 펼친 뒤 회전·증발하고, 필요하다면 별도 소프트베이크를 거쳐 후속 공정으로 전달하는 재료 변화이다. 재사용 증거의 검증 대상은 막 두께와 물질수지이지 제품 수율이나 노광 결과 전체가 아니다. 모든 수치 모델의 기본 단위는 SI이고 결과 비교 두께는 nm로 통일한다. 논문 속 두께의 종료 시점을 확인할 수 없다면 다른 시점 자료와 합치지 않는다.

## 1. 자산 등록 계약: 공정 경계·입력 계측·검증 가능성

### 1.1 데이터 행의 최소 정의 (a)

[제안] 하나의 데이터 행은 웨이퍼 ID와 측정 좌표 및 시점에 귀속된다. 한 웨이퍼의 여러 점을 여러 독립 웨이퍼로 간주하지 않는다. 모델 시작과 종료를 명확히 분리한다. 모델 시작은 연속 액막이 형성된 시점, 공급 전후는 별도 도포 모델/실측 경계로 둔다. 종료는 spin-end, 대기 후, bake-end, 냉각 후 중 하나를 지정한다. 아래 계측 방법은 확인한 재사용 자료에 연결한다.

| 필드 | 물리 정의·단위 및 분모 | 공개 실험에서 확인할 수 있는 것 / 결손 | 출처 |
|---|---|---|---|
| N(t) | 실제 회전수 rpm; $\omega(t)=2\pi N(t)/60$ rad/s | SCME는 명목 회전수, Wang 등은 명목 가속/회전 시간. 엔코더 원시 시계열 not found. 실제 회전수를 별도 기록 | https://nanoscale.unl.edu/pdf/Photolithography_Participant_Guide.pdf ; https://doi.org/10.26434/chemrxiv-2023-jz9js-v2 |
| $\eta$ | 동적 점도 Pa·s; $\eta=\tau/\dot\gamma$ (Newtonian 가정), 전단응력 Pa / 전단률 s⁻¹ | Chapman의 회전형 점도계 독립 시험. 샘플의 온도·농도·전단률 함께 보존 | https://doi.org/10.3390/coatings11020198 |
| $\nu$ | 동점도 m²/s, $\nu=\eta/\rho$, 밀도 $\rho$ kg/m³; 1 cSt=10⁻⁶ m²/s | SCME p.8의 점도 등급은 동점도, Samal 수치해석 입력은 동적 점도. 혼용 금지 | https://nanoscale.unl.edu/pdf/Photolithography_Participant_Guide.pdf ; https://doi.org/10.3390/coatings15111271 |
| $w_v$ | 용매 질량 / 용액 전체 질량 [kg/kg]; 이성분이면 $w_v=1-w_s$ | Chapman TGA 질량 변화는 조성에 따른 증발을 보는 독립 실험. Wang의 mg/mL는 질량분율과 다른 양 | https://doi.org/10.3390/coatings11020198 ; https://doi.org/10.26434/chemrxiv-2023-jz9js-v2 |
| $C$ | 용질 질량/용액 부피, mg/mL 또는 g/dL | 농도 CSV의 단위 정의와 용액 밀도가 필요. $w_s=C/\rho$는 같은 질량/부피 단위 및 분모가 용액일 때만 성립 | https://github.com/EvX57/SpinCoating/blob/main/model.py ; https://doi.org/10.3390/coatings11020198 |
| $V_{\rm disp}$ | 분사량 m³ 또는 mL/wafer, $V_{\rm disp}=\Delta m/\rho(T)$ | Amano 1 mL 및 prewet 5 mL, Samal 500 µL는 공정 명목값. Ha의 중량법 분사 보정 자산은 별도 활용 후보 | https://doi.org/10.2494/photopolymer.33.445 ; https://doi.org/10.3390/coatings15111271 ; https://zenodo.org/records/21607587 |
| $h_0(r)$ | 펼침 종료 직후 실제 젖은 막 두께 m | 명목 분사량을 전체 웨이퍼 면적으로 나눈 값은 전량 잔류라는 가정의 상한. 실측 초기 막/잔류 분사량이 없으면 정확도 시험에 사용하지 않음 | https://doi.org/10.1063/1.325357 ; https://doi.org/10.3390/coatings15111271 |
| $h(r,\theta,t)$ | 위치별 막 두께 nm; 반경·방위각·시각 | SCME 9개 위치, Amano 직경 방향 그림, Wang 반복 두께. 원시 광학 스펙트럼·개별 교정 불확도 not found | https://nanoscale.unl.edu/pdf/Photolithography_Participant_Guide.pdf ; https://doi.org/10.2494/photopolymer.33.445 ; https://github.com/EvX57/SpinCoating/tree/main/Data |
| 기판·환경 | 기판 재질, 반경 m, 온도 K, RH %, 배기·기상 용매 농도 | Samal NiTi 및 명시 RH 조건은 생산 Si 웨이퍼 조건과 다름. 코터별 배기·용매 농도 원시 로그 not found | https://doi.org/10.3390/coatings15111271 ; https://doi.org/10.1002/eng2.12390 |

[제안] 데이터 등록 때 nominal(설정값), measured(독립 실측), inferred(다른 관측에서 추정), fitted(결과에 맞춘 계수), synthetic(합성), missing(누락)을 값마다 붙인다. 단위와 질량·체적 분모를 강제한다. 공급량과 잔류량, 점도와 동점도, 초기 용액과 경화 중 농도, 공간 산포와 계측 불확도를 분리하지 않으면 증거 등급을 내린다. 이는 위 실험들의 데이터 구조를 근거로 한 엔진 설계 결정이다.

### 1.2 검증할 최소 방정식 계약 (b)

선행 보고서의 방정식 자체를 중복 유도하지 않는다. 이번 자산들을 어떤 식에 연결하는지만 명시한다. Emslie, Bonner, Peck (1958), Journal of Applied Physics 29, 858–862, https://doi.org/10.1063/1.1723300 ; Meyerhofer (1978), Journal of Applied Physics 49, 3993–3997, https://doi.org/10.1063/1.325357 ; Danglad-Flores, Eickelmann, Riegler (2018), Chemical Engineering Science 179, 257–264, https://doi.org/10.1016/j.ces.2018.01.012 .

[확립: 평탄·축대칭·완전 펼침·층류·Newtonian·두께 방향 혼합 및 체적 가산 가정] 막의 고형분과 용매 등가 두께를 각각 $S,L$ [m], 총 두께 $h=S+L$ [m], 고형분 체적분율 $c=S/h$ [1]로 두면 아래처럼 구현할 수 있다.

$$
F=\frac{2\omega(t)^2 h^3}{3\nu(c,T)},\quad
\dot S=-cF,\quad
\dot L=-(1-c)F-E,\quad \dot h=-F-E.
$$

$F$는 원심 유출에 따른 두께 감소율 [m/s], $E$는 증발에 의한 용매 등가 두께 감소율 [m/s]이다. 수치해석 또는 실험 자산에서 동일 물리량을 관측했는지 먼저 확인한다. 고형분 무용매 등가 두께는 $S(t)$, 실제 스핀 막은 $h(t)$, 소프트베이크 후 두께는 별도 관측량이다. 유동 정지 이후에도 용매가 남을 수 있는 경우의 깊이 방향 확산 참고: Bornside, Macosko, Scriven (1989), Journal of Applied Physics 66, 5185–5193, https://doi.org/10.1063/1.343754 .

비증발 조건에서 일정 공간 점도 또는 시간에만 의존하는 알려진 점도를 사용하면 균일 막의 해석해는

$$
h(t)^{-2}=h_0^{-2}+\frac43\int_0^t\frac{\omega(s)^2}{\nu(s)}\,ds.
$$

이는 Emslie 식에서 본 보고서가 직접 적분한 형태이다. 일정 각속도일 때뿐 아니라 로그된 램프 입력의 수치 적분 검증에 유용하다. 단, $E=0$의 코드 검증이 실제 레지스트 건조 검증으로 승격되지는 않는다. 근거: https://doi.org/10.1063/1.1723300 .

[확립, 순수 용매/기상 경계 조건부] 대표적 증발률 표현은 $E=a\sqrt{\omega}$이며 $a$는 m·s⁻¹ᐟ² (rad 무차원). 독립 증발 시험에서 용액 유출이 없고, 면적 $A$ [m²], 용매 밀도 $\rho_v$ [kg/m³]를 알면

$$
E=-\frac{1}{\rho_v A}\frac{dm_v}{dt}
$$

로 중량 감소에서 계산한다. 광학 액막 기울기에서는 유출을 분리해야 한다. 선행 보고서의 순수 용매 증발표를 다시 전사하지 않는다. Danglad-Flores 등 (2021), Engineering Reports 3, e12390, Appendix B Table B1: https://doi.org/10.1002/eng2.12390 ; 원문 https://pure.mpg.de/pubman/item/item_3290789_7/component/file_3339639/Article.pdf . 정지 중 증발, 농후 용액의 활동도, 밀폐 기상 축적은 이 단순식의 보편 적용 대상이 아니다.

유출-증발 전이 두께의 빠른 근사(충분한 초기 액막, 희석 조건 등 가정)는

$$
h_{\rm tr}=\left(\frac{3\nu_0 E}{2\omega^2}\right)^{1/3},\qquad S_{\rm dry}\simeq c_0 h_{\rm tr}.
$$

출처: https://doi.org/10.1016/j.ces.2018.01.012 . 이때 $h_{\rm tr}$와 $S_{\rm dry}$는 m, $\nu_0$는 초기 동점도 [m²/s], $c_0$는 초기 체적분율이다. $E\propto\omega^{1/2}$, 나머지 입력 일정일 때 $S_{\rm dry}\propto\omega^{-1/2}$라는 가설을 얻는다. 아래 SCME 자료는 이 조건을 확인하지 않은 채 모든 레시피에 지수 -1/2를 강제하는 위험을 보여준다.

[제안] 엔진의 한 시간 틱에서 실제 공정의 초 단위를 별도 적분한다. 예를 들어 한 내부 substep $\delta t$에 $\omega,\nu$를 고정해 유출만 해석해로 갱신한 후 고형분과 용매를 같은 비율로 줄이고, 증발 단계는 $\min(E\delta t,L)$만 용매에서 제거한다. 각 단계의 제거량을 별도 장부에 기록한다. 상태 음수 금지와 고형분 질량 보존을 만족해야 하며, 농도·점도가 변하면 substep 수렴을 확인한다. 순서분할은 그 자체로 오차가 있으므로 시간 간격을 반으로 줄여 확인한다. 질량 잔차는 다음과 같이 독립 계산한다.

$$
\epsilon_s=M_{s,0}-M_{s,\rm remain}-M_{s,\rm out},\qquad
\epsilon_v=M_{v,0}-M_{v,\rm remain}-M_{v,\rm out}-M_{v,\rm evap}.
$$

단위 kg; 상대 잔차는 각각의 초기 질량으로 나눈 무차원값이다(초기 질량 0일 때 상대값 not applicable). 이 수치 계약은 보존식 기반 프로젝트 제안이며 출판사의 합격 규격은 아니다. 물리식 근거 https://doi.org/10.1063/1.325357 .

## 2. 우선순위 A: 직접 읽을 수 있는 다중 회전수 공간 측정 데이터 (d)

### 2.1 A1 — SCME 교육기관의 포토리소그래피 활동지: 54개 수치

자료: Southwest Center for Microsystems Education (SCME), University of New Mexico의 Photolithography Participant Guide, 파일 내부 활동지 식별자 Fab_PrLith_AC10_PG_071612 (2012 식별자; 별도 출판 연도 not found). 기관 공개 PDF: https://nanoscale.unl.edu/pdf/Photolithography_Participant_Guide.pdf .

**얻는 방법과 정확한 위치:** 위 PDF에서 Photoresist Thickness AC 활동지의 페이지 번호 p.3 of 9(측정 배치 안내), p.7 of 9(회전수별 TP1–TP9 수치표), p.8 of 9(점도 등급별 별도 표)를 찾아 내려받는다. 문서 전체 페이지 번호와 활동지 내부 페이지 번호를 혼동하지 않는다. p.6의 자동 측정 49점 그림은 별도 예제이다. p.7에 적힌 여섯 회전수와 각 아홉 위치의 표는 기계로 전사 가능한 수치이고, 원시 타원계 스펙트럼/장비 파일은 아니다.

[관행] 활동지는 중심 1점, 중간 반경 부근 4점, 외곽 부근 4점을 측정하는 공간 샘플링을 안내한다. 실제 각 좌표 및 TP 번호 대응은 텍스트만으로 완전 재구성할 수 없어 not found로 둔다. 원본 PDF의 수치 표는 열람했지만 배치 그림 렌더링 요청은 실패했다. 표의 수치 단위는 Å이다. 변환 $h_{\rm nm}=h_{\rm \mathring A}/10$.

| 명목 회전수 (rpm) | 점 수 | 점 평균 (nm, 계산) | 표본 공간 표준편차 (nm, 계산) |
|---:|---:|---:|---:|
| 1000 | 9 | 1109.067 | 0.752 |
| 2000 | 9 | 1049.111 | 0.916 |
| 3000 | 9 | 1016.422 | 0.806 |
| 4000 | 9 | 999.767 | 0.757 |
| 5000 | 9 | 990.500 | 1.103 |
| 6000 | 9 | 986.589 | 0.688 |

출처 및 계산 원본: https://nanoscale.unl.edu/pdf/Photolithography_Participant_Guide.pdf , Photoresist Thickness AC p.7 of 9. 이 표는 본 조사에서 원문 수치로부터 재계산한 요약이며 출처 원문 표 전체를 복제하지 않는다. 평균 $\overline h=(1/9)\sum_{j=1}^9 h_j$ [nm]; 표본 표준편차 $s=\sqrt{\sum_j(h_j-\overline h)^2/(9-1)}$ [nm]. 공간점 수 9가 분모이며 웨이퍼 반복 수를 뜻하지 않는다. 면적 평균도 아니다.

| 재사용 항목 | 확인 결과 |
|---|---|
| 취득 | 공개 기관 PDF; p.7 of 9에 직접 수치 |
| 크기 | 6회전수×9점=54개 두께, PDF 전체 파일 바이트 not found |
| 권리 | SCME/University of New Mexico Regents 저작권 표기; 공개 재배포 허용 데이터 라이선스 not found |
| 검증 가능 | 수치 단위 변환, 공간 샘플 집계, 회전수에 대한 관측 두께 반응, 지나치게 단순한 지수식의 탐색적 반례 |
| 검증 불가 | 정확한 반경 좌표별 물리 모델, 공정 전체 독립 정확도, 농도/증발/점도 계수의 독립 추정, 웨이퍼 간 반복성 |
| 결함 | 교육 목적 예제; 본문 지시의 웨이퍼 수 표현과 실제 여섯 속도 표가 일관되지 않는 부분; 실제 입력 로그·레지스트 종류/농도·분사량·베이크 기준 시점·장비 교정 불확도 not found |

출처: https://nanoscale.unl.edu/pdf/Photolithography_Participant_Guide.pdf . 따라서 읽기와 직접적인 사실 요약만 하고, 원본 PDF/전사 CSV의 제품 내 재배포 전에는 권리자 허락을 확인한다.

**공개 수치로 계산한 반례(사후 확인, blind 검증 아님).** 2000 rpm 평균을 기준으로 $h(N)=h_{2000}(N/2000)^{-1/2}$를 적용하면 6000 rpm 예측은 605.705 nm이다. 비교 표의 관측값은 986.589 nm, 예측−관측은 -380.884 nm, 상대오차 $100e/h_{\rm obs}$는 약 -38.6%이다. 여기서 경험식의 조건이 같다는 전제가 확인되지 않으므로 Meyerhofer의 이론 자체를 반증한다고 주장할 수 없다. 대신 레시피·재료·종료 시점·환경·계측 정보를 모르면서 보편적인 단일 지수 모델로 다른 속도까지 승인하는 것은 불가능하다는 예시이다. 관측 출처 https://nanoscale.unl.edu/pdf/Photolithography_Participant_Guide.pdf ; 지수 근사의 조건 https://doi.org/10.1016/j.ces.2018.01.012 .

p.8의 네 가지 점도 등급(2500, 290, 45, 18 cSt)은 별도 자료이다. 명목 등급이고 실제 측정 온도·전단률·레지스트 조성·p.7 웨이퍼와의 일대일 대응은 not found. 이를 p.7의 입력 물성으로 임의 조인하지 않는다. 출처: 같은 활동지 https://nanoscale.unl.edu/pdf/Photolithography_Participant_Guide.pdf .

### 2.2 A2 — Amano 등의 수용성 레지스트: 3회전수 직경 방향 분포

Amano 등 (2020), Journal of Photopolymer Science and Technology 33(4), 445–450. https://doi.org/10.2494/photopolymer.33.445 ; 논문 페이지 https://www.jstage.jst.go.jp/article/photopolymer/33/4/33_445/_article/-char/en ; PDF https://www.jstage.jst.go.jp/article/photopolymer/33/4/33_445/_pdf/-char/en .

[확립: 해당 실험] 덱스트린 기반 수용성 레지스트의 웨이퍼 도포 실험으로, prewet에 순수 물 5 mL, 2000 rpm 30 s, 이어 레지스트 1 mL, 명목 회전 1000/2000/3000 rpm 30 s, 120°C 60 s 베이크 조건을 기재한다. Fig. 3은 공정 절차, Fig. 4는 직경 방향 막 두께의 다중 회전수 비교, Fig. 5는 농도 비교이다. 위치: PDF의 논문 인쇄 쪽 446–447, §§2.3–2.4 및 Fig. 3–5. 장비는 F20-UV 비접촉 광학 두께 측정기이다. 출처: 위 원문 PDF.

| 그림 | 실험 조건 | 공개 그림에 표시된 두께 산포 수치 | 검증 시 주의 |
|---|---|---|---|
| Fig. 4 | 1000 / 2000 / 3000 rpm | 각각 ±18.4 / ±10.2 / ±10.8 nm | 직경 방향 표시 축 약 -60~60 mm; ±의 계산 정의/분모를 확정하지 못함 |
| Fig. 5 | 2000 rpm; 12.5 / 20 / 25 wt% | 각각 ±16.3 / ±44.5 / ±65 nm | wt%와 초기 체적분율을 구별; Fig.4의 농도를 Fig.5 값으로 임의 대입하지 않음 |

출처: https://www.jstage.jst.go.jp/article/photopolymer/33/4/33_445/_pdf/-char/en . 표시된 ± 수치는 공간 두께 변동에 대한 논문 표시값으로 취급하며 장비의 표준불확도나 확장불확도로 쓰지 않는다. 직접 PDF 텍스트·그림 위치 및 표시값을 확인했으나 PDF 렌더링 시도에 실패하여 이번 조사에서는 점 좌표를 전사하지 않았다.

| 자산 속성 | 내용 |
|---|---|
| 취득·크기 | J-STAGE 공개 PDF, 페이지 표기 1925K; Fig.4 3회전수, Fig.5 3농도; 정확한 측정점 수/기계판독 표 not found; 보충자료 0개 표기 |
| 권리 | 학회 저작권 표시, 열람 가능; 별도 원시 데이터 공개 라이선스 not found |
| 검증 가능 | 실제 레지스트의 직경 방향 불균일 경향, 농도 변화, 베이크 포함 공정 모델의 예비 비교 |
| 검증 불가 | 스핀 직후 두께와 베이크 수축의 독립 분리, 잔류 용매, 점도·증발 물성의 독립 검증, raw 좌표 및 완전 입력 이력 기반 blind 예측 |
| 결함 | 수계 덱스트린과 일반 유기용매 DUV 레지스트의 물성·공정 차이, 명목 속도만 알려짐, prewet 영향과 초기 액막 불명, 원시 파일·교정 성적서 not found |

출처: https://doi.org/10.2494/photopolymer.33.445 ; https://www.jstage.jst.go.jp/article/photopolymer/33/4/33_445/_article/-char/en .

**계측 불확도의 독립 감사.** F20-UV의 최신 공개 제품 사양표에는 재료 의존 조건에서 accuracy가 1 nm와 두께의 0.2% 중 큰 값, precision 0.02 nm(500 nm SiO₂/Si 표준 시료의 100회 측정 1σ를 여러 날 집계한 조건), stability 0.05 nm(일별 평균의 2σ)로 표시된다. 반면 과거 F20 매뉴얼 Rev. 6.1.0(2011)의 F20-UV 항목에는 통상 accuracy 0.4% 또는 2 nm 중 큰 값, precision 0.1 nm, stability 0.07 nm가 기재되어 있다. 최신 데이터시트 p.2는 렌더링해서 확인했고 구 매뉴얼은 텍스트 확인에 그쳤다. 출처: https://www.kla.com/wp-content/uploads/Filmetrics_Datasheet_-_F20_Q8n.pdf ; https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2020/03/F20_User_Manual.pdf .

[제한] 서로 다른 시기의 사양과 표준 시료에서의 반복 정밀도는 Amano 논문의 2020년 특정 웨이퍼 측정 불확도와 동일하지 않다. 실제 광학 모델·교정 이력·기기 편향·환경·웨이퍼 공간 변동이 필요하다. 예를 들어 1 µm의 0.2%는 2 nm이지만 이것을 Amano의 확장불확도 U=2 nm라고 단정해서는 안 된다. 실험 당시 U와 coverage factor k: not found. 일반 불확도 정의: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

### 2.3 기존 조사 그림과 신규 자료의 역할 비교

기존 S102에서 이미 확인한 Gómez-Méndez 등 (2020) ma-P 1205 다중 회전수 그림 https://doi.org/10.22201/icat.24486736e.2020.18.1.928 ; https://www.scielo.org.mx/pdf/jart/v18n1/2448-6736-jart-18-01-14.pdf (Fig.5–6) 및 Chen/Cheng SU-8 그림 https://ir.lib.nycu.edu.tw/bitstream/11536/18963/1/000175176400052.pdf 은 기존 증거로 유지한다. 이들의 상세 물리 설명은 반복하지 않는다. 신규 자산 SCME는 숫자 표라는 장점, Amano는 별도 재료/공정의 공간 비교라는 장점이 있다. 세 종류 모두에 동일한 레지스트 계수나 시간 경계를 공유한다는 증거는 not found.

[제안] 직경 데이터는 signed coordinate $x$ [mm]로 저장하고 $\theta$ 또는 좌우 방향을 제거하지 않는다. $r=|x|$로 축약하는 것은 대칭을 검정한 후에만 한다. 반경 프로파일은 단순 점 평균과 면적 평균을 구별한다. 축대칭 조건 및 평가 반경 $R_e$ [m]에서

$$
\overline h_A=\frac{\int_0^{R_e}2\pi r h(r)\,dr}{\pi R_e^2}
=\frac{2}{R_e^2}\int_0^{R_e}r h(r)\,dr .
$$

동일 거리 간격의 샘플은 동일 면적 가중이 아니다. 비축대칭, 불명 좌표, 불명 에지 제외폭이면 pointwise statistic으로 남긴다. 이 식은 기하학적 평균 정의이며 특정 논문에 사용된 산포 정의라고 주장하지 않는다.

## 3. 우선순위 B: 기계판독 반복 측정과 실제 재현 패키지

### 3.1 B1 — Wang 등의 폴리스티렌 박막 측정 CSV + 모델 코드

Wang, Chen, Xie, Chang, Zhu, Hansen, Jerome, Rafailovich (2024), MRS Communications 14(2), 230–236, Utilization of machine learning to model interdependency of bulk molecular weight, solution concentration and thickness of spin-coated polystyrene thin films (제목 표기 변형은 원문 참고). DOI https://doi.org/10.1557/s43579-024-00527-6 ; ChemRxiv 공개 사전논문 v2 https://doi.org/10.26434/chemrxiv-2023-jz9js-v2 ; https://client.prod.orp.cambridge.org/engage/chemrxiv/article-details/65937e1be9ebbb4db938f00e ; 코드 https://github.com/EvX57/SpinCoating .

이 자료는 선행 조사에 없던, 실제로 CSV 본문과 실행 코드를 읽을 수 있는 측정 자산이다. 단 폴리스티렌은 양산 DUV 포토레지스트와 동일한 재료가 아니다.

| 파일·자산 | 크기·내용(직접 확인) | 취득 URL |
|---|---|---|
| Data/raw_data_nm.csv | ASCII 내용 1618 문자, 헤더 제외 34행 중 빈 구분행 4개, 숫자 행 30개×8열=240개 두께 | https://github.com/EvX57/SpinCoating/blob/main/Data/raw_data_nm.csv |
| Data/averaged.csv | 5농도×8분자량=40 평균값, 각 Err 열; Err 정의를 코드에서 추가 확인 필요 | https://github.com/EvX57/SpinCoating/blob/main/Data/averaged.csv |
| Data/test_data_nm.csv | 별도 분자량/농도 자료, 헤더 포함 10행, 일부 공란·문자열·평균 행 | https://github.com/EvX57/SpinCoating/blob/main/Data/test_data_nm.csv |
| Data/test_evaluation.csv | 실제 코드가 평가한 4개 조건의 입력·역예측·오차 | https://github.com/EvX57/SpinCoating/blob/main/Data/test_evaluation.csv |
| model.py | 226행; SciPy 최소화로 농도 역예측 모델 보정·시험 | https://github.com/EvX57/SpinCoating/blob/main/model.py |
| 공개 사전논문 | CC BY 4.0 표기; 부록 파일 표시 약 0.68 MB | https://doi.org/10.26434/chemrxiv-2023-jz9js-v2 |

저장소에서 읽은 파일 blob SHA: raw_data_nm.csv 84ee4b8233f088de2942beec490496fb5e011c10, test_data_nm.csv 231efb742f531e24306c47e350bf39e3a0adf184, test_evaluation.csv 2433fdb619235f5d2a560c1005b6631b28380217, model.py 5797f0db0fa40bc9e962ecd821bfe3425ad0d002. 고정 버전을 참조하기 위한 기록이다. README·코드·CSV의 별도 라이선스 파일은 조사한 저장소 루트에서 not found. 논문 CC BY 4.0을 코드 라이선스로 대체하지 말고, 재배포/제품 통합 전에 권리 확인. https://github.com/EvX57/SpinCoating .

**실험 조건과 데이터 크기.** [확립: 해당 연구] 농도 10/15/20/25/30 mg/mL, 명목 분자량 30K/50K/123K/200K/311K/650K/1080K/2000K (코드의 단위 표기는 amu, 수치상 molar mass의 g/mol과 대응하는 통상 폴리머 분자량 표기임을 기록한다). 각 조건당 6개 두께 값. 사전논문의 레시피는 명목 2500 rpm, 가속 1000 rpm/s, 30 s, 피펫으로 기판을 덮고 5 s 이내 회전; 질소 건조 및 하루 경과 후 Rudolph Auto EL II 타원계 측정, 광학상수 n=1.58 가정. 실제 공급 mL, 초기 젖은 두께, 장비 교정 불확도, 정확한 반경 좌표, 가속/감속의 실제 로그, 30 s의 plateau/전체 시간 구분은 not found. 6개 점을 6개의 독립 웨이퍼로 간주하지 않는다. 출처: https://doi.org/10.26434/chemrxiv-2023-jz9js-v2 ; https://github.com/EvX57/SpinCoating/blob/main/Data/raw_data_nm.csv ; https://github.com/EvX57/SpinCoating/blob/main/model.py .

40 평균값의 양끝 예시: 10 mg/mL, 30K의 평균 52.183 nm; 30 mg/mL, 2000K의 평균 725.183 nm. 이는 표의 조건 조합에서 계산된 평균이며 전체 포토레지스트 공정 범위라는 뜻이 아니다. 원문 CSV: https://github.com/EvX57/SpinCoating/blob/main/Data/averaged.csv .

**중요한 코드 감사: 역방향 모델을 두께 예측으로 오인하지 말 것.** model.py의 equation_0와 error, model_evaluate를 확인했다. 실제 모델의 종속변수는 농도이며, 두께와 분자량이 입력이다.

$$
\widehat C=(a_0+a_1 h+a_2 h^2)a_3 M^{a_4},\qquad
J=\frac1n\sum_{j=1}^n(\widehat C_j-C_j)^2 .
$$

$h$ [nm], $M$은 코드에 전달된 수치 분자량, $C$ [mg/mL], $J$ [(mg/mL)²]. 계수의 단위는 위 입력 단위에 종속된다. 서로 다른 단위의 입력을 그대로 넣으면 안 된다. MSE의 분모는 보정점 개수이며, model_evaluate는 averaged.csv의 40점으로 학습하는 경로이다. https://github.com/EvX57/SpinCoating/blob/main/model.py .

공개된 시험 CSV의 결과는 다음과 같다. 이는 코드 저장소의 기존 계산 결과를 읽은 것이지 이번 조사에서 코드를 실행한 결과는 아니다.

| 분자량 | 실제 평균 두께 nm | 관측 농도 mg/mL | 예측 농도 mg/mL | 농도 절대 상대오차 % |
|---|---:|---:|---:|---:|
| 25K | 78.450 | 16.966 | 16.346 | 3.654 |
| 25K | 97.783 | 22.600 | 20.013 | 11.448 |
| 709K | 157.650 | 17.000 | 16.482 | 3.045 |
| 709K | 322.250 | 27.710 | 28.202 | 1.777 |

오차 정의 $100|\widehat C-C|/C$; 분모는 실제 농도이지 실제 막 두께가 아니다. 출처: https://github.com/EvX57/SpinCoating/blob/main/Data/test_evaluation.csv ; https://github.com/EvX57/SpinCoating/blob/main/model.py .

**결함과 선택 편향:** test_data_nm.csv에 900K 데이터가 있으나 비수치 셀과 공란이 있고, 280K PD 열 중 하나는 측정값 한 개만 있다. model.py의 create_test_datapoints는 MW 목록을 고정하고, 기본 평가에서 PD를 제외하며 900K를 평가하지 않는다. 네 조건에 대한 결과를 전체 시험 파일의 무조건적인 정확도로 해석해서는 안 된다. 원시 파일의 독립 웨이퍼 ID, 위치 ID, 결측 사유 및 추적 가능한 교정 정보 not found. https://github.com/EvX57/SpinCoating/blob/main/Data/test_data_nm.csv ; https://github.com/EvX57/SpinCoating/blob/main/model.py .

[제안] 본 프로젝트에는 두께를 종속변수로 하는 forward predictor를 별도로 적합한다. 역함수를 이용하면 복수 근·비단조 구간 여부를 확인해야 한다. 같은 원본에서 임의 행 분할을 하지 말고 분자량 그룹 전체 또는 새 재료/웨이퍼 조건을 hold out한다. 해당 자료로 검증할 수 있는 것은 고정 회전 이력에서의 농도·분자량 반응뿐이고, 회전수 스윕·증발 물성·공간 프로파일·고농도 DUV 레지스트 일반화는 검증 불가. 기존 공개 시험값을 이미 열람했으므로 이제 진정한 blind 값으로 쓸 수 없다.

### 3.2 B2 — Samal의 PMMA/NiTi 수치해석-실험 패키지 (Zenodo)

Samal (2025), Coatings 15(11), 1271. https://doi.org/10.3390/coatings15111271 ; 본문 https://www.mdpi.com/2079-6412/15/11/1271 ; 데이터 레코드 https://zenodo.org/records/16752070 ; DOI https://doi.org/10.5281/zenodo.16752070 .

| 항목 | 확인 |
|---|---|
| 배포 | Zenodo v1; Figs.zip 2.6 MB, readme 829 B |
| 체크섬 | Figs.zip MD5 95a29fda27c8be26f5499cb081a39b65; readme MD5 7f54586402949843e0c9a865ecea2c26 |
| 라이선스 | 레코드 CC BY 4.0 |
| 파일 내용 | 레코드 설명상 그림·CSV·표 및 readme; ZIP 내부 개별 파일과 행의 실제 확인은 다운로드/캐시 접근 문제로 미완료 |
| 연관 도구 | COMSOL Multiphysics 6.3을 이용한 해석; 완전한 실행 프로젝트, solver 환경과 동일 라이선스의 재현 코드 not found |

출처: https://zenodo.org/records/16752070 ; https://doi.org/10.3390/coatings15111271 . DOI가 있다는 사실과 실제 ZIP 무결성을 검사했다는 주장은 구별한다. 위 MD5는 레코드의 표시값이고 현지 다운로드 검증값이 아니다.

[확립: 논문에 정의된 조건] PMMA 기반 액막, NiTi 기판, 점도 입력 2/6/11 mPa·s와 회전수 100/500/2000/3200 rpm의 조합(12개), 500 µL, 30 s, 25°C 및 RH 99% 조건을 제시한다(Table 2). 수치해석에서 증발을 제외한다. Fig.9–10은 시간에 따른 두께, Fig.11은 실험과 계산 비교를 제공한다. 500 rpm·2 mPa·s 부근 약 150 µm라는 두께 비교는 그 특정 실험/해석 맥락의 값이다. 출처: https://www.mdpi.com/2079-6412/15/11/1271 .

[제한/논쟁] 기판의 레이저 가공 구조와 계산상의 매끈한 표면은 동일하지 않고, 실제 건조막을 증발 없는 젖은 막 해석과 비교하면 물리 관측량이 다르다. 논문에 제시되는 PMMA 농도 표현은 단위 주의가 필요하다. 예를 들어 1 g/12 mL는 약 0.0833 g/mL 또는 8.33 g/dL이지 8.3 g/mL나 몰%로 자동 변환되지 않는다. 명목 점도를 독립 계측한 전체 점도 곡선 및 불확도는 not found. 마이크로미터 정확도 표현의 단위/교정 추적성이 명료하지 않고, 통계 산포를 추적 가능한 계측 불확도로 사용하지 않는다. 모든 원시 측정의 시점과 입력 이력: not found. 출처: https://doi.org/10.3390/coatings15111271 .

[제안] 이 자산은 압력·회전·점도와 유출의 수치 반응, 매끈한 표면 가정의 실패 사례에 우선 적용한다. 향후 ZIP을 실제 다운로드하면 checksum 검증 후 CSV 파일별로 measurement와 simulation을 분리하고 표의 시간축 및 기판/점도/회전수 조합을 확인한다. 혼합 파일을 그대로 학습/시험 분할하면 수치해석 결과를 실험값으로 학습하는 누수가 생길 수 있다. 증발 계수나 양산 레지스트 건조막의 독립 정확도 승인에는 사용하지 않는다.

## 4. 우선순위 C: 독립 물성·계수·적용 범위 (c)

### 4.1 Chapman 등의 별도 점도 및 TGA 실험

Chapman, Chapman, Euler 등 저자진의 2021년 PMMA/toluene 스핀코팅 연구, Coatings 11(2), 198. 정확한 저자 표기 및 원문: https://doi.org/10.3390/coatings11020198 ; https://www.mdpi.com/2079-6412/11/2/198 ; 기관 저장소 https://digitalcommons.uri.edu/chm_facpubs/162/ ; Supplementary Figure S1 https://www.mdpi.com/2079-6412/11/2/198/s1 .

[확립: 독립 측정] 연구는 Brookfield DV2T 회전형 점도계로 20°C, 전단률 200 s⁻¹에서 PMMA/toluene 용액의 점도를 별도 측정한다. 공개된 농도 2.5–10 g/dL 및 동적 점도 약 1.13–8.31 mPa·s의 범위는 해당 조건에서의 실험 값이다. 원문의 점도 구성식 및 농도 의존성에 대한 자료로 채택할 수 있다. 논문 공개 라이선스 CC BY 4.0; Fig. S1과 본문 그림은 열람 가능하지만 원시 점도계 출력, 반복별 테이블 CSV, 장비 교정 자료·전체 농도 온도 매트릭스는 not found. 출처: https://doi.org/10.3390/coatings11020198 ; https://www.mdpi.com/2079-6412/11/2/198/s1 .

해당 연구의 농도 표현을 SI로 변환할 때 $1$ g/dL = $10$ kg/m³이다. Martin 형태의 reduced viscosity 모델을 사용한다.

$$
\eta_{\rm red}=\frac{\eta/\eta_{\rm sol}-1}{C},\qquad
\eta_{\rm red}=[\eta]\exp(K_H[\eta]C).
$$

$\eta$ 용액 동적 점도, $\eta_{\rm sol}$ 순수 용매 동적 점도 [Pa·s]; $C$ [g/dL], $\eta_{\rm red},[\eta]$ [dL/g], $K_H$ 무차원. 논문의 제약된 피팅에 대한 예시 $[\eta]=0.292\pm0.031$ dL/g, $K_H=0.500\pm0.101$. 제약 없는 피팅과의 차이가 보고되어 있어 하나의 계수 세트를 모든 농도·분자량에 적용하지 않는다. ±의 통계적 성격은 논문의 피팅 절차에 귀속되며 교정 불확도와 동일하지 않다. 원문 그림·식: https://www.mdpi.com/2079-6412/11/2/198 .

[확립: 별도 증발 실험] TGA를 이용한 질량 감소의 농도 의존 실험(Fig.3)은 농후화되면서 용매 제거가 억제되는 현상을 보여준다. 하지만 정지 TGA와 회전 코터 기상 물질전달이 동일한 경계조건이라는 증거는 not found. 논문에서 두께와 비교해 얻은 증발 관련 계수 약 140 nm·s⁻¹ᐟ²(논문 내 비교값 약 180 nm·s⁻¹ᐟ²)는 해당 모델의 역추정/문헌 비교값으로 분류한다. 즉 점도 독립 계측과 두께에 적합한 증발 계수를 동일한 independent coefficient 등급으로 등록하면 안 된다. 각속도 정의를 먼저 확인한다. 출처: https://doi.org/10.3390/coatings11020198 . Fig.6–8의 오차 막대는 실험 반복의 산포이며 장비의 추적 가능한 uncertainty budget과 동일하지 않다.

### 4.2 자료별 계수 등급과 적용 창

| 계수/관측 | 수치·조건(해당 자료 한정) | 증거 등급 | 범위를 넘으면 | 출처 |
|---|---|---|---|---|
| PMMA/toluene 점도 | 1.13–8.31 mPa·s; 2.5–10 g/dL, 20°C, 200 s⁻¹ | 독립 측정, 고농도/다른 온도·전단률 미확인 | 농도 점도 외삽 금지 | https://doi.org/10.3390/coatings11020198 |
| Martin 계수 | 위 제약 피팅의 $[\eta], K_H$ | 점도 실험에서 피팅, 두께 맞춤과 구별 | 분자량·용매·온도 달라지면 별도 시험 | https://www.mdpi.com/2079-6412/11/2/198 |
| Chapman 증발 모델 계수 | 약 140 nm·s⁻¹ᐟ², 원문 비교 약 180 | 두께/문헌 기반, 독립 회전 증발 계수 아님 | 다른 코터에 그대로 복제 금지 | https://doi.org/10.3390/coatings11020198 |
| Samal PMMA 계산 점도 | 2/6/11 mPa·s, 100–3200 rpm, 해당 조건 | 해석 입력 및 실험 비교, 전체 독립 물성 곡선 미확인 | 증발·기판 구조·표면 변화는 별도 | https://doi.org/10.3390/coatings15111271 |
| SCME 명목 등급 | 18/45/290/2500 cSt | 교육 예제, 측정 온도·물성 연결 not found | 독립 점도 자료로 승격 금지 | https://nanoscale.unl.edu/pdf/Photolithography_Participant_Guide.pdf |
| 실제 DUV 레지스트 $\nu(c,T,\dot\gamma)$, $E(c,T,\omega,\text{배기})$, 확산계수 $D(c,T)$ | 독립 측정 데이터와 완전 recipe 연결 not found | 미확인 | 해당 조건에서는 모델 예측 검증 보류 | https://doi.org/10.1063/1.343754 ; https://doi.org/10.1002/eng2.12390 |

**실패 감지의 제안:** 젖은 막 두께 $h$ [m], 용매 액상 확산계수 $D$ [m²/s]의 혼합 시간 $t_D=h^2/D$, 증발 시간 척도 $t_E=h/E$ [s]의 비

$$
Pe_E=\frac{t_D}{t_E}=\frac{Eh}{D}
$$

를 진단값으로 기록한다. 값이 커질수록 혼합 가정이 의심된다는 시간척도 비교이며 1을 생산 공정의 보편적인 인증 경계로 주장하지 않는다. 깊이 방향 농도 구배와 유동 정지의 근거: https://doi.org/10.1063/1.343754 . 실제 재료의 $D(c,T)$가 없으면 Pe_E도 not found. 데이터 영역 밖에는 extrapolated flag와 실패 사유를 반환한다. 별도 반경 유동/에지 비드/비Newtonian 또는 열·물질전달 모델 승격은 해당 관측 증거가 있을 때만 수행한다.

## 5. 우선순위 D: 레퍼런스 코드·공개 도구·레시피 자산

### 5.1 제조사 곡선의 기계판독화: NANYTE

https://nanyte.com/photoresists ; JSON https://nanyte.com/photoresists/recipes.json .

제품별 레시피 정보와 spinCurves 항목을 구조화한 웹 공개 자료이다. JSON에는 회전수와 두께의 점 배열 spinCurves[].points[] (rpm, um), provenance 및 humanVerified와 같은 필드가 있다. 웹 페이지는 57개 제품으로 표시되는 반면 열람한 JSON의 count는 56이었다. 갱신 또는 캐시 시점 차이일 수 있어 원인을 단정하지 않는다. 제품 수는 독립 측정 데이터 세트 개수, 회전수 조건 수 또는 웨이퍼 수가 아니다. 페이지 CC BY 4.0 표기; 원래 제조사 자료 및 별도 라이선스 제한도 각 provenance에서 확인해야 한다. JSON 파일의 전체 바이트, 안정적인 DOI, 고정 버전, 실제 측정 시점·반복·교정 불확도 not found. 출처: 위 두 URL.

[제안] 취득 시 응답 파일과 SHA-256, 날짜를 고정하고 제품명·재료군·spin/bake 시점·원 제조사 URL과 단위를 보존한다. 예를 들어 건식 필름 라미네이션 제품처럼 spinCurves가 비어 있는 항목은 스핀 모델 검증에서 제외한다. 인간 확인 필드는 독립 실험 보증이 아니다. 이 자료를 이용해 재료별 $\log h=\log K-n\log(N/N_{\rm ref})$의 경험 기준선을 만들 수 있다. $K$ [nm], $N_{\rm ref}$ [rpm], $n$ 무차원. 제조사 곡선의 보정과 그 곡선을 다시 재현하는 시험은 독립 검증이 아니다. 여러 제품의 값을 물성 차이를 무시하고 pooling하지 않는다. 출처: https://nanyte.com/photoresists/recipes.json ; 물리적 지수 조건 https://doi.org/10.1016/j.ces.2018.01.012 .

### 5.2 COMSOL 공식 예제: Photoresist Spin Coating Simulation

공식 Application Gallery ID 121451: https://www.comsol.com/model/photoresist-spin-coating-simulation-121451 .

공식 예제는 모델 파일 다운로드 항목을 제공한다. 초기 막 두께 10 µm, 점도 2 mPa·s, 8000 rpm, 120 s 조건의 2D 축대칭 swirl 및 자유표면 해석과 비증발 Emslie 기준 비교를 제공하는 예제이다. 증발·온도 변화·비Newtonian 거동은 이 예제의 범위 밖이다. 버전별 CFD 사용권과 모델 파일 재사용 조건은 COMSOL의 제품 라이선스 대상이며 OSS 라이선스가 아니다. 다운로드 파일의 실제 크기·메시 독립 수렴 로그·실행 결과 파일·실제 실험 raw 자료 not found. 원문: https://www.comsol.com/model/photoresist-spin-coating-simulation-121451 .

[제안] 수치 검증 케이스로 별도 저장한다. 예제와 같은 형상·비증발 조건의 축약해를 비교하되, 예제의 밀도값을 확인하지 않은 상태에서 특정 최종 두께를 출판 검증값으로 만들지 않는다. 전용 라이선스 없이는 실행했다고 주장하지 않는다. 공통 엔진의 외부 solver adapter와 단위·시각·저장 복원 기능 검증에 적합하며 실제 dry resist 검증에는 부적합.

### 5.3 One-Steel/spin-coating-simulator: 코드 감사용 반례

https://github.com/One-Steel/spin-coating-simulator ; https://github.com/One-Steel/spin-coating-simulator/blob/main/app.py .

공개 소스 app.py(확인한 161행, blob SHA 7228f2f18046cde835dbc57b92dafcf96bf0bd44)는 Streamlit UI와 간단한 Euler 계산, 해석해 비교, 인위적인 반경 분포를 제공한다. requirements와 README가 공개되어 있으나 코드 라이선스 not found. 따라서 엄밀한 OSS라고 부르거나 프로젝트로 그대로 복사하지 않는다. 연구 논문에 의한 검증, 원시 실험 데이터, 정식 benchmark suite, 동결된 실행 환경 not found. 출처: 위 저장소와 코드.

코드에서의 설정 범위(물리 측정 범위가 아님): RPM 500–8000, 초기 점도 0.001–0.200 Pa·s, 초기 두께 1–200 µm, 밀도 800–1400 kg/m³, 증발률 0–200 nm/s, 시간 5–120 s. 500 시간 격자점, 100 반경점. 점도 증가 $\eta=\eta_0\exp(\beta t/t_{\rm end})$, 고정 증발률 및 Euler 갱신. 아래와 같은 인공 반경 형상이다.

$$
h_{\rm profile}(r)=h_{\rm final}\left[1+
0.04\left(\frac{\eta_0}{0.02\ {\rm Pa\,s}}\right)^{0.4}
\left(\frac{3000\ {\rm rpm}}{N}\right)^{0.4}(r/R)^6\right].
$$

출처: https://github.com/One-Steel/spin-coating-simulator/blob/main/app.py . 이것은 측정된 공간 방정식이 아니라 코드에서 정한 휴리스틱이다.

알려진 구현 한계(코드 직접 읽기에서 판정):
- 두 상태의 용매/고형분 수지가 아니라 전체 h 하나를 적분하고 1 nm 하한으로 clamp한다. 이것은 잔류 고형분을 의미하지 않는다.
- 명시 Euler에서 $\delta t [(2\omega^2/3\nu)h^2+E/h]>1$이면 다음 두께가 음수가 될 수 있다(식에서 직접 유도). clamp는 적분 실패를 숨길 수 있다.
- 반경 점의 단순 평균을 면적 평균처럼 쓰지 말아야 한다.
- design exploration heatmap은 현재 최종 h를 그대로 사용하고 반경 보정만 바꾼다. 균일도 비율에서 h의 공통 배율은 상쇄되지만 각 점에서 실제 유출/증발 동역학을 다시 해석한 것은 아니다.
- validation view의 무증발 해석해 대 Euler 비교는 수치 검증이고 실제 포토레지스트 정확도 검증이 아니다.

출처: 같은 app.py. 본 조사에서는 정적 코드 검토만 했으며 실행하지 않았다. 이 저장소를 채택하기보다 이러한 수치 실패를 우리 구현의 회귀 시험에 포함할 것을 권고한다.

### 5.4 OpenFOAM 사례: 공개 solver와 비공개 case의 구별

Jinbo, Mizushima, Sanada (2022), Journal of Photopolymer Science and Technology 35(4), 359–364. https://doi.org/10.2494/photopolymer.35.359 ; https://www.jstage.jst.go.jp/article/photopolymer/35/4/35_359/_article/-char/en .

회전 웨이퍼 표면에서 액체의 거동을 OpenFOAM으로 계산하는 사례이다. PDF 약 883K, 공개 학회 논문이지만 해당 재현 case의 격자·경계·solver 설정·실행 스크립트·raw 측정 패키지는 not found. 대상은 세정액 거동이며 용매 증발과 고형분을 포함한 실제 레지스트 건조 모델의 증거는 아니다. OpenFOAM Foundation 코드는 GPL v3: https://openfoam.org/licence/ ; https://openfoam.org/licence/enforcing-gpl/ . 저널의 논문 저작권과 solver의 GPL은 별도이다.

[제안] 외부 OpenFOAM을 프로세스 경계로 연결해 2D/3D 고리, 젖음, 가장자리 유출, 기판 구조의 수치적 교차 검증용으로 평가할 수 있다. 실제 논문의 재현 case를 확보하지 못한 상태에서 재현에 성공했다고 표시하지 않는다. 일반 solver의 설치 가능 여부가 실험 벤치마크 보유 여부는 아니다.

### 5.5 계측 분석 도구: pyElli, WebPlotDigitizer

| 도구 | 취득·라이선스·크기 | 무엇을 검증할 수 있는가 | 한계 |
|---|---|---|---|
| pyElli | https://github.com/PyEllips/pyElli ; 설치 pip install "pyElli[fitting]"; 소스 GPL v3(https://github.com/PyEllips/pyElli/blob/master/LICENSE.txt), JOSS 논문 CC BY4.0; 릴리스별 용량 not found | 광학 층 모델의 스펙트럼 계산 및 타원계 피팅 재현, 동일 데이터의 두께 역산 비교 | 원시 측정·광학상수·교정 시료가 있어야 함. 유출/증발 모델은 아님 |
| WebPlotDigitizer | https://github.com/automeris-io/WebPlotDigitizer ; 공개 frontend AGPL-3.0 표기, 별도 클라우드 기능 전체의 OSS 여부와 배포 용량 not found | 공개 그림의 축 보정과 좌표 추출, 원본-추출 파일 provenance | 출판사 라이선스에 유의; 픽셀 정밀도가 원 실험 장비의 uncertainty가 아님 |

pyElli 논문: Marius J. Müller, Sangam Chatterjee, Florian Dobener (2025), Journal of Open Source Software 10(116), 8503, https://doi.org/10.21105/joss.08503 ; https://joss.theoj.org/papers/10.21105/joss.08503 . 해당 프로젝트의 2×2 및 4×4 광학 모델은 측정 원시 스펙트럼과 물리 층 모델에 적용할 수 있다. 원시 데이터가 없으면 합성 스펙트럼으로 코드 경로만 검사한다. 라이선스 파일 직접 열람 SHA 810fce6e9bf2aa10265b85614db5ac65941ecf81. WebPlotDigitizer의 코드·README 출처: https://github.com/automeris-io/WebPlotDigitizer .

[제안] 그림 전사 규칙: 원본 DOI·페이지·figure·다운로드 시각·hash·축 단위·축 보정점·추출 도구 버전·추출자·좌표 불확도 추정 근거를 보존한다. 단일 픽셀 높이의 두께 환산이 $p_y$ [nm/pixel]이면 단순 양자화 균등분포 가정의 표준불확도는 $p_y/\sqrt{12}$ [nm]이다. 이는 직접 도출한 최소 성분 예시일 뿐 선 두께·그림 변형·축 보정·독립 추출자 차이 등은 따로 추가해야 한다. 원실험 불확도가 not found이면 그 상태를 유지한다. 결합불확도 원리: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

### 5.6 Ha의 분사량 보정 장치: 소프트웨어와 실물 계측 패키지

YeongWoo Ha (2026-07-26), A low-cost, open-source add-on for dispensing at a defined angle and direction on commercial spin coaters, Zenodo v1.0.0, https://doi.org/10.5281/zenodo.21607587 ; https://zenodo.org/records/21607587 ; https://github.com/hyu-madelab/spin-coater-dispensing-geometry-addon/tree/v1.0.0 .

Zenodo 설명에는 STEP, 11개 STL, Arduino Mega 2560 firmware, Python 도구 4개, BOM/배선·조립 안내, 중량법·동영상·UV-Vis·AFM·프로필로미터 raw 데이터가 포함된다고 명시되어 있다. 분사 방향과 각도 45°, 67.5°, 90° 및 보정된 분사 유량·부피를 다룬다. 코드 GPL v3, 설계·문서·데이터 CC BY-SA 4.0, 상용 부품의 제3자 설계는 원권리 유지. HardwareX 제출 연관 자료이며 게재 완료 여부 not found. **레코드는 공개이나 실제 파일은 restricted로 표시**된다. 개별 파일 크기, raw 수치·교정 불확도·재현 실행은 not found. 공개 레코드에 기재된 설명과 실제 파일을 확인했다고 주장하는 것은 구분한다. 출처: https://zenodo.org/records/21607587 .

이 자산의 가치는 건조막 두께 예측기를 추가하는 데 있지 않고, 독립적으로 공급량 $V_{\rm disp}$와 분사 속도, 각도, 방향을 계측하여 모델 입력 신뢰도를 개선하는 것이다. [제안] 접근 허가 후 중량법 교정 자료·반복 정밀도·펌프 실제 명령과 관측 시계열을 얻어 분사 adapter의 입력 불확도 시험에 사용한다. 양산 DUV 레지스트의 특정 두께를 검증했다고 표시하지 않는다.

## 6. 경쟁·표준 벤치마크·접근 제한 자료 감사

일반 웹에서 spin coating dataset, photoresist radial thickness dataset, spin coating validation code, open source spin coater, reproducibility package, benchmark, challenge/competition, Zenodo, GitHub, J-STAGE, 교육기관 자료를 조합하여 검색했다. 다음은 유사 자료를 무조건 도입하지 않기 위한 분류이다. 전체 세계의 존재 여부를 증명한 것은 아니다.

| 자산 | 내용·취득·권리/크기 | 판정 및 한계 | URL |
|---|---|---|---|
| UCI SECOM | 2008 공개 반도체 공정 분류 자료, 1567 인스턴스·591 특징, 합격/불합격 및 시간, CC BY4.0 표기, 결측 존재 | 측정 스키마/결측 처리·분류기 benchmark에는 사용 가능. 레지스트 rpm·점도·농도·반경 두께의 대응 입력/출력이 특정되지 않으므로 건조막 물리검증 불가 | https://archive.ics.uci.edu/dataset/179/secom ; https://doi.org/10.24432/C54305 |
| Atthi 등 AZ-P4620 DOE | Asia-Pacific Journal of Science and Technology 13(3), 335–340, 2008호(온라인 아카이브 날짜와 구별); L16(4^5) 명목 16조건, 3인치 Si, 최적 조건 계산값 표기. 초록/저널 페이지 공개, 전체 실험 행·파일 크기·라이선스 not found | DOE 재현 설계 후보. 계산된 최적값을 독립 시험 관측과 혼용하면 안 됨; 회전수/공급 시간이 명목이라 분사 부피·계측 uncertainty not found | https://so01.tci-thaijo.org/index.php/APST/article/view/83062 |
| 최신 산업 코터 CFD 연구 후보 | Zheng 등, Results in Engineering (2026, DOI), UV26 및 실제 코터 비교, Fig.8 두 레시피 후보; 공개 raw는 not found, 본문 직접 접속 제한 및 데이터 요청형으로 확인된 범위 | 직접 원시 데이터 접근과 라이선스·회전수 이력 확인 전에는 신규 벤치마크에 승인하지 않음; 색상 지도나 비교 그림을 전체 raw 데이터로 간주 금지 | https://doi.org/10.1016/j.rineng.2026.112329 ; https://www.sciencedirect.com/science/article/pii/S2590123026033499 |
| 공개 dry-resist thickness 전용 경쟁/공통 테스트 리더보드 | not found | 공통 train/test, hidden label, 동일 평가 지표와 라이선스를 모두 만족하는 대회를 찾지 못함 | 조사 대상 예: https://zenodo.org/ ; https://github.com/ ; https://archive.ics.uci.edu/ |
| 완전 공개 양산 DUV 레지스트 독립 계수 + rpm(t) + 분사 이력 + 다중 속도 raw 반경 표 + 실제 U | not found | 현재 확보한 자산의 장점을 합해도 한 동일 레시피의 완전 검증 자료가 되지 않음 | https://doi.org/10.2494/photopolymer.33.445 ; https://doi.org/10.26434/chemrxiv-2023-jz9js-v2 ; https://zenodo.org/records/16752070 ; https://nanoscale.unl.edu/pdf/Photolithography_Participant_Guide.pdf |

[제한] Yuzen이라는 증발 액막 공개 solver의 소개와 SoftwareX 논문 식별자 https://doi.org/10.1016/j.softx.2026.103272 를 검색 중 발견했지만 1차 원문 및 정확한 소스 저장소, 라이선스·릴리스·재현 benchmark를 직접 확인하지 못했다. 따라서 도입 자산 수에 포함하지 않는다. 추가 접근 확인 후보일 뿐이다.

## 7. held-out 검증 설계 (e): 공개 수치 재연과 신규 실험을 분리

### 7.1 H0 — 공개 수치에 대한 코드 검증, 실험 정확도와 별개

[제안] COMSOL 예제의 비증발 맥락을 참고하여 다음 합성 케이스를 우리 회귀 테스트에 등록한다. 입력은 모델 개발자가 선택한 수치이며 COMSOL의 미확인 밀도를 대신 인용한 것이 아니다.

| 항목 | 동결 입력 |
|---|---|
| 초기 액막 | $h_0=10$ µm, 균일, 전면 젖음 |
| 회전수 | 0~120 s 동안 8000 rpm 일정 |
| 밀도·동적 점도 | 1000 kg/m³, 0.002 Pa·s; $\nu=2\times10^{-6}$ m²/s |
| 증발 | 0 m/s, 물성 일정 |
| 출력 | 시간에 따른 h(t) [nm], 120 s에서 h, 두 상태 고형분 비율, 질량 잔차 |
| 해석 기준 | $h(120)=[h_0^{-2}+4\omega^2(120)/(3\nu)]^{-1/2}$, 약 133.4 nm |
| 허용오차 | 수치 계약의 예로 해석해의 상대오차 10⁻⁶ 이하(정확 갱신 경로), 절대 nm도 보고; 시간 분할 적분은 별도 수렴 시험 |

이 수치는 해석식으로 계산한 합성 정답이며 독립 실험값이 아니다. 근거 https://doi.org/10.1063/1.1723300 ; 예제 맥락 https://www.comsol.com/model/photoresist-spin-coating-simulation-121451 . 같은 설정으로 저장·복원·동일 이력 재생, 반으로 줄인 내부 시간격자, 초기 $S,L$별 잔차 시험을 추가한다. 실제 구현과 실행은 이번 보고서에서 미수행.

### 7.2 H1 — 공개 데이터에서 그룹 홀드아웃 구조 만들기

[제안] B1 Wang 자료는 학습·검증의 독립 단위를 정의하기 좋다. 동일 웨이퍼의 여러 위치가 서로 다른 split에 들어가지 않도록 조건/웨이퍼 그룹 단위로 나눈다.

- 입력: PS 용액의 농도 mg/mL와 분자량, 동일 명목 2500 rpm·1000 rpm/s·30 s, 기판 준비 및 동일한 종료 시점.
- 보정: Data/raw_data_nm.csv의 분자량 8개 조건군. 이미 공개된 별도 25K·709K 시험값은 탐색 재연으로만 이용.
- 출력: $\hat h$ [nm]를 직접 예측. 원 논문의 역방향 농도 예측과 구분한다. 공개 test_evaluation.csv의 % 숫자는 이 평가의 두께 오차로 복사 금지.
- 결측: 900K와 PD의 누락/비수치 행은 사유와 포함 기준을 사전 명시. 시험 집합 선택의 사후 변경 금지.
- 한계: 명목 레시피만 알려져 있고 full input history 및 독립 물성이 없으므로 진정한 물리 검증은 아니다. 출처: https://doi.org/10.26434/chemrxiv-2023-jz9js-v2 ; https://github.com/EvX57/SpinCoating/blob/main/Data/test_data_nm.csv ; https://github.com/EvX57/SpinCoating/blob/main/model.py .

SCME의 6000 rpm 반례 역시 공개값을 본 후 계산했으므로 H1과 같은 retrospective benchmark이다. 모델을 그 결과에 맞춰 수정하고 동일 결과를 다시 holdout이라고 부르지 않는다.

### 7.3 H2 — 신규 측정으로 진짜 사전 등록 held-out 구성

[제안: 아직 실험하지 않음] A2의 수계 레지스트 계열과 공정을 이용해 새로운 속도와 완전한 입력 측정을 요구하는 검증 계약을 제시한다. 신규 2500 rpm은 Amano Fig.4의 보고된 세 회전수 사이에 있는 값이며 동일 재료군의 보간 검증이 목표다. 출판 그림의 결과를 목표로 맞춰 보정하는 것이 아니라, 실제 신규 웨이퍼를 측정하여 평가할 설계다. 기준 원문 https://doi.org/10.2494/photopolymer.33.445 ; https://www.jstage.jst.go.jp/article/photopolymer/33/4/33_445/_pdf/-char/en .

| 항목 | calibration C | withheld H |
|---|---|---|
| 재료·기판 | 동일 덱스트린 기반 조성/기판의 사전 적격성 시험; 동일 로트와 건조 고형분 정의 동결 | 보정에 쓰지 않은 웨이퍼; 동일 로트 내 검증. 다른 로트 일반화는 별도 H |
| 본 회전 | 1000, 2000, 3000 rpm | 새 2500 rpm |
| 반복 | 회전수별 5장 제안 | 새 웨이퍼 5장 제안 |
| 물성 | 농도/온도별 점도·밀도·용매분율, 동일 코터 증발률 독립 계측 | 동일 동결 물성만, H 두께를 이용해 계수 수정 금지 |
| 초기 액막 | 펼침 완료 직후 또는 초기 관측 시각의 $S,L,h_0$ 독립 결정 | H의 초기 액막 로그를 제공하되 최종 두께는 격리 |
| 관측 | spin-end 및 선택된 postbake 두께, 별도 잔류 용매 관측 가능 시 | 같은 두께 정의·좌표·광학 모델 |
| 고형분 | 용질 질량과 최종 건조 기준을 정의 | 실제 잔류 용매를 구분; 베이크 수축을 별도 시험 |

다음은 **새로 정한 입력 이력**이며 Amano의 전체 실제 램프를 확보했다는 뜻이 아니다. 장비 안전·재료 적격성이 확인되는 경우만 수행한다. 목표 온도·습도 및 배기 조건은 장비가 재현할 수 있게 사전에 지정한다. 여기서는 예시로 25°C, RH 40%, 고정 배기/덮개, 같은 코터를 선택한다. 논문의 온습도 값을 인용한 것이 아니다.

| 시각 [s] | H 목표 명령 및 필요한 실측 |
|---|---|
| 0~1 | 물 prewet 5.00 mL 명목, 실제 분사 질량과 공급 시간 기록 |
| 1~2 | 0→2000 rpm 목표 선형 램프, 실제 엔코더 기록 |
| 2~32 | 2000 rpm prewet plateau 30 s |
| 32~33 | 감속하여 공급 단계로 전환, 실제 상태 기록 |
| 33~34 | 명목 1.00 mL 레지스트 공급, 실제 분사량·온도·용액 농도 측정 |
| 34~35 | 2500 rpm까지 1 s 목표 램프, 펼침 종료 시각·$h_0$ 및 조성의 독립 관측. 초기 연속막 형성이 확인된 시각부터 축약 유출 모델을 시작 |
| 35~65 | 2500 rpm 본 회전 30 s |
| 65~66 | 2500→0 rpm 감속 |
| 66~71 | 정지 5 s, 동일 온도·기상. 정지 증발 계수가 없으면 이 단계의 예측은 보류 |
| 71 | post-spin 관측 기준 시점 |
| 선택적 별도 단계 | 120°C 60 s 베이크, 25°C에서 300 s 냉각 후 관측. 베이크 진입 시각·열이력 기록 |

논문 prewet/분사/본 회전/베이크 명목 조건의 출처: https://doi.org/10.2494/photopolymer.33.445 . 위 램프, 대기, 냉각, 반복 수 및 환경은 프로젝트 제안이며 공개 실험의 전체 이력을 복원한 것이 아니다. prewet 물이 레지스트에 혼입되는 정도, 실제 조성, 액막이 완전히 형성되는 시각, 장비의 측정 지연, $E(c,T,\omega)$의 실측값은 현재 not found. prewet 때문에 두 상태 단일 용매 가정이 깨지면 별도 물질 상태 또는 시작 경계 재측정이 필요하다.

### 7.4 측정 관측량과 오차 단위

[제안] 측정 좌표는 중심 1점과 $r/R=0.2,0.4,0.6,0.8,0.9$의 각 네 방향을 사전에 고정한다(21개 위치). 웨이퍼 노치와 edge exclusion 기준을 기록한다. 이 점 수는 제안이지 출판 데이터의 점 수가 아니다. 실제 평가 반경과 영역 가중치도 미리 동결한다. 시각별 출력은 post-spin 실제 두께, 등가 건조 고형분 두께, bake 후 두께를 분리하며 관측 불가 출력은 not found로 둔다.

$i$는 웨이퍼, $j$는 위치, $y_{ij}$ 관측 두께 [nm], $\hat y_{ij}$ 예측 두께 [nm], $A_{ij}$ 그 점의 사전 정의된 대표 면적 [m²].

$$
e_{ij}=\hat y_{ij}-y_{ij}\ [\mathrm{nm}],\quad
\overline y_{A,i}=\frac{\sum_j A_{ij}y_{ij}}{\sum_j A_{ij}},\quad
e_i=\widehat{\overline y}_{A,i}-\overline y_{A,i}.
$$

$$
\mathrm{Bias}=\frac{1}{n_w}\sum_i e_i,\qquad
\mathrm{RMSE}_{\rm mean}=\sqrt{\frac{\sum_i e_i^2}{n_w}},\qquad
\mathrm{RMSE}_{\rm spatial}=\sqrt{\frac{\sum_{ij}A_{ij}e_{ij}^2}{\sum_{ij}A_{ij}}}.
$$

각각 nm, $n_w$는 독립 웨이퍼 수. 원시 데이터가 점 위치/대표 면적을 지원하지 않는다면 $n_{\rm points}$로 나눈 단순 pointwise RMSE를 보고하고 면적 RMSE와 별개로 표시한다. 상대오차 $100e_i/\overline y_{A,i}$ [%]의 분모는 관측 평균이다. 균일도 half-range 정의를 채택한다면

$$
U_{\rm p-p}=100\frac{h_{\max}-h_{\min}}{2\overline h_A}\ [\%]
$$

이며 다른 문헌의 ± 표기와 동일하다고 가정하지 않는다. 잔류 용매는 막 전체 질량 대비 용매 질량 [kg/kg]의 절대 차이 또는 percentage point로 비교한다. 공간 포인트는 독립 반복의 분모가 아니다. 위 정의는 본 보고서의 사전 계약이며 개별 출판 논문의 오차 지표를 대체하지 않는다.

### 7.5 결과를 보기 전에 tolerance를 선택하는 방법

공개 dry-resist 보편 합격 허용오차는 not found. 공정 목적과 계측 성능에 맞춘 모델 사용 기준을 정해야 한다. ASME V&V 20의 검증/확인 체계 및 NIST TN 1297의 불확도 처리 참조: https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

[제안] 노광/현상에 허용되는 두께 및 공간 불균일 오차 예산에서 모델에 배정할 $T_{\rm mean},T_{\rm spatial}$ [nm]을 승인한다. 예를 들어 공정 책임자가 20 nm까지 모델 오차 예산을 배정했다고 가정하면 평균 두께 오차 및 공간 RMSE에 각각 20 nm를 제안할 수 있다. 이것은 임의 승인 예시이며 표준값이 아니고 H 결과에 맞춰 고른 값도 아니다. 잔류 용매가 검증 목적이면 별도 $T_v$ [kg/kg]를 승인한다. 계측 역량이 그 요구보다 부족하면 기준을 몰래 완화하지 않고 측정 개선 또는 판정 유보를 한다.

입력의 전파, 계측 및 수치 오차의 불확도를 합치는 일반 식:

$$
u_e^2=\sum_k g_k^2 u_k^2+2\sum_{k<l}g_k g_l\,\mathrm{Cov}(x_k,x_l),\qquad U_e=k_{\rm cov}u_e .
$$

$g_k=\partial e/\partial x_k$는 민감도, $u_k$는 입력의 표준불확도, $\mathrm{Cov}$는 입력 공분산, $u_e,U_e$는 nm, $k_{\rm cov}$는 포함계수. 개별 오차의 보수적 판정 예: $|e|+U_e\le T$이면 합격, $|e|-U_e>T$이면 불합격, 중간이면 유보. RMSE 집계량에는 적절한 반복 단위로 집계량 자체의 불확도를 산정한다. 이 guard band는 프로젝트 설계이며 ASME/NIST가 특정 20 nm 수치나 이 판단식을 요구한다는 주장이 아니다.

동결 및 공개 절차: (1) H 웨이퍼 관측을 별도 데이터 담당자가 격리한다. (2) 허용오차, 계측 교정, 모델 버전, 보정 집합, 재료 물성, 입력 이력, 좌표, 평가 코드를 고정하고 SHA-256을 등록한다. (3) H의 입력만 공개한 상태에서 예측 파일을 고정한다. (4) 관측을 공개하고 고정 코드로 판정한다. (5) 실패 이후 모델을 수정하면 H는 개발 집합으로 전환하고 새 독립 시험을 준비한다. 이 연구는 H2를 실제 수행하거나 사전 동결·성공을 확인하지 않았다.

## 8. 엔진 검증 라이브러리의 구체적 변경 제안

### 8.1 데이터 수용 단계

| 수준 | 필수 증거 | 이번 자산의 예 | 승인 범위 |
|---|---|---|---|
| L0 문헌/설정 | 출처 및 단위, 조건 | 기존 모델 논문, NANYTE | 모델 선정·입력 설계 |
| L1 수치 검증 | 해석 정답 또는 명시된 수치해석 조건 | H0, COMSOL, Samal 계산 부분 | 코드 구현·solver 교차검사 |
| L2 실측 예비 비교 | 공개 표·그림, 관측량·단위 | SCME, Amano | 알려진 조건의 사후 비교, 실패 탐색 |
| L3 반복 실측/독립 물성 | 반복별 값, 계측 조건, 권리 확인, 입력 범위 | Wang CSV, Chapman 점도 | 재료군/특정 조건의 보정 및 부분 독립 검증 |
| L4 완전 독립 공정 검증 | 신규 숨긴 결과·전체 입력·독립 물성·교정 U·사전 허용오차 | H2 계획; 해당 공개 패키지 not found | 지정 공정 범위의 승인 |

위 수준은 TAKT용 제안이며 국제 표준의 공식 등급이 아니다. 출처별 상세 근거는 §2–7에 기재했다. 한 데이터셋이 여러 등급의 자산을 담고 있을 때는 파일/측정 항목별로 등록한다. Samal의 simulation과 experiment, Wang의 raw/averaged/test, SCME의 서로 다른 활동지, Amano의 그림과 제조사 사양을 각각 분리한다.

### 8.2 제안하는 최소 데이터 명세

원본 위치(source_url, DOI, figure/page, upstream_sha), 권리(license_id, redistribution_status), 취득 시점과 SHA-256, 관측 종류(measured/derived/synthetic), 공정·재료·로트·웨이퍼 ID, 값의 단위·분모, 종료 시점, 입력 이력, 개별 계수의 독립 측정/추정 여부, 축·반경·방위각, 모델/계측 불확도 및 coverage factor, 데이터 분할, 데이터셋의 알려진 결함을 필수 필드로 둔다. null이 있는 값을 0으로 자동 대체하지 않는다.

이 프로젝트에서 필요한 실제 검증 라이브러리 파일은 연구 라이브러리 관리자가 출처별 라이선스를 검토한 다음 별도로 추가할 사항이다. 본 조사에서는 보고서 하나만 작성하며 외부 코드/CSV를 대상 저장소에 복제하지 않는다. 기존 S102 총론의 2-state 모델 결정은 유지하되, 데이터셋 취득 자체를 구현 정확도의 승인 근거로 사용하지 않는다.

### 8.3 조사 및 재현의 남은 결손

- 실제 ZIP 내부의 개별 CSV, Ha의 restricted 파일, 원시 광학 스펙트럼, COMSOL 전체 실행 프로젝트 및 재현 실행 결과는 이번 조사에서 확인하지 못했다.
- SCME와 Amano PDF의 일부 그림 렌더링 요청이 실패했다. 본문/표/그림 위치 확인 및 수치 요약은 수행했으나 그림에서 정확한 반경 좌표를 추출하지 않았다.
- Wang 및 One-Steel의 GitHub 파일은 직접 읽었으나 코드를 설치·실행하지 않았다. 별도 코드/데이터 라이선스가 확인되지 않은 자료를 재배포하지 않는다.
- 다중 속도에서 완전한 입력과 독립 물성 및 교정 불확도를 함께 제공하는 실제 양산 DUV용 공개 benchmark, 전용 competition, 신규 blind 검증 결과: not found.
- H2의 재료 선정, 2500 rpm, 5장 반복, 입력 이력과 20 nm의 예시 기준은 본 조사에서 제안한 선택이지 사용자 또는 공정 책임자의 승인·실험 결과가 아니다.

## 9. 최종 권고 — 이 시각이 우리 사례에 바꾸는 것

| 우리 사례에 바꾸는 것 | 근거 URL |
|---|---|
| 숫자가 있는 다중 회전수 공간 벤치마크로 SCME의 54점 표를 추가하되 물리 정확도 승인과 분리한다. | https://nanoscale.unl.edu/pdf/Photolithography_Participant_Guide.pdf |
| 실제 레지스트의 새 직경 그림을 추가하고 베이크/공간 변동/실제 계측 U를 분리한다. | https://doi.org/10.2494/photopolymer.33.445 ; https://www.kla.com/wp-content/uploads/Filmetrics_Datasheet_-_F20_Q8n.pdf ; https://www.epfl.ch/research/facilities/cmi/wp-content/uploads/2020/03/F20_User_Manual.pdf |
| PS의 240점 CSV로 농도·분자량 반응을 검사하고, 농도 역예측 오차를 두께 오차로 오인하지 않는다. | https://github.com/EvX57/SpinCoating/blob/main/Data/raw_data_nm.csv ; https://github.com/EvX57/SpinCoating/blob/main/model.py ; https://github.com/EvX57/SpinCoating/blob/main/Data/test_evaluation.csv ; https://doi.org/10.1557/s43579-024-00527-6 |
| 독립 점도 계측과 두께에서 피팅한 증발 계수를 다른 증거 등급으로 저장하고 농도·온도·전단률 외삽을 통제한다. | https://doi.org/10.3390/coatings11020198 ; https://doi.org/10.1002/eng2.12390 ; https://doi.org/10.1063/1.343754 |
| 수치해석 패키지는 먼저 무결성·실측/계산 라벨을 확인하고 비증발 유출 검증으로 제한한다. | https://zenodo.org/records/16752070 ; https://doi.org/10.3390/coatings15111271 ; https://www.comsol.com/model/photoresist-spin-coating-simulation-121451 |
| 단일 h Euler clamp 및 인위적 radial shape의 실패를 회귀 시험으로 등록하고 2-state 보존식을 유지한다. | https://github.com/One-Steel/spin-coating-simulator/blob/main/app.py ; https://doi.org/10.1063/1.1723300 ; https://doi.org/10.1063/1.325357 |
| 제조사 스핀 곡선 JSON은 provenance가 있는 경험식 기준선으로만 취급한다. | https://nanyte.com/photoresists/recipes.json ; https://nanyte.com/photoresists |
| 원시 스펙트럼 재분석·그림 추출·분사량 보정 도구를 별도 계측 adapter 후보로 관리하며 권리/접근을 확인한다. | https://doi.org/10.21105/joss.08503 ; https://github.com/PyEllips/pyElli ; https://github.com/automeris-io/WebPlotDigitizer ; https://zenodo.org/records/21607587 |
| 공개값 재연과 진짜 신규 held-out을 분리하고, 신규 속도에서 실제 입력·예측·판정 계약을 결과 공개 전에 고정한다. | https://doi.org/10.2494/photopolymer.33.445 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty |
