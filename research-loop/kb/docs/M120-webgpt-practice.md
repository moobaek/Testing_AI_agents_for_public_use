---
id: M120-webgpt-practice
question_id: M120
domain: manufacturing-processes
source: webgpt-practice
title: 픽앤플레이스의 흡착 유지와 이송 성공률
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — ROBOT_PICK_PLACE 행의 공정 모델·실측 연결 한계
---
# M120 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M120 연구 보고서 — 가속 진공 이송의 흡착 유지: 현장에서 사용하는 선정식, 제어, 계측 및 인수시험

조사일: 2026-11-29. 조사 방식: 일반 채팅에서 직접 검색, 원문 열람. Deep Research 미사용.

## 0. 결론 및 일반 보고서와의 차이

기존 일반 보고서(https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M120/webgpt.md )를 GitHub에서 읽고, 그 보고서에서 이미 검토한 학술 접촉 모델과 공개 연구 데이터에 관한 장문의 반복을 피했다. 이번에는 SMC, Festo, Piab, Schmalz의 현장 선정 문서 및 개별 모델 사양, Wood's Powr-Grip(WPG)의 운전·시험 매뉴얼, ISO의 로봇·공압 시험 규격, AMPC의 산업용 로봇 시험 보고서를 우선한다.

**결론: 공통 물리 엔진에는 '컵별 압력–힘 성능표 + 실제 공압 유량–압력 성능표 + 시간별 하중 여유 + PLC/진공 스위치 상태기계'를 기본으로 등록하는 것이 좋다.** 일반 보고서의 보존식은 유지하되, 단일 마찰계수나 펌프 정격 유량을 모든 제품에 전용하지 않는다. 구매 사양과 실험으로 확인된 계수, 보수적인 선정값, 규격상 검사 기준, 물리적 파단 및 제어 실패를 별개로 저장한다.

근거: SMC, Vacuum Equipment — Model Selection, https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf ; Piab, piCOBOT General manual, rev.06, https://www.piab.com/globalassets/productimages/0222731_rev06_manual-picobot_general_en-gb.pdf ; Piab, BFFT60P-2 datasheet, 2025-10-31, https://www.piab.com/globalassets/productimages/0222773_datasheet_suction_cup_bfft60p_2_polyurethane_60_60_30__t_slot__with_mesh_filter_en-gb.pdf ; ISO 10218-2:2025, https://www.iso.org/standard/73934.html .

| 요청 | 이번 관점에서 새로 확보한 근거 | 판정 |
|---|---|---|
| (a) 공정 경계·계측 | SMC 선정 및 스위치 확인 절차; ISO 9283 로봇 성능시험; 실제 압력 스위치 사양 | 채택 후보 |
| (b) 지배식 및 표준 | 제품별 횡력/흡착력 표, 이젝터 흡입유량표, 누설 추정 예제 및 PLC 동작 | 제한 채택 |
| (c) 계수·운영 범위 | Piab BFFT 및 Schmalz SAF 구체적 제품 수치; WPG 누설 검사; 공급조건 및 센서 사양 | 조건부 확보 |
| (d) 낙하·미끄럼 시험, 진공 이력, 불확도 | AMPC 실무 낙하 사례 및 압력 스위치 개선, SMC 시험 절차, 제조사 정량 성능표 | 일부 확보; 낙하와 동기화된 연속 실측 진공·가속도·불확도 원시자료: not found |
| (e) 보류 검증 | 제품 데이터 기반 사양 일관성 검증, 신규 가속·진공 이력 보류 시험 계약 | 설계 완료; 실물 독립 검증 결과: not found |

### 0.1 근거 분류 및 가정

- **확립**: 단위 정의, 보존식, 운동방정식. 마찰계수 상수 근사는 해당 접촉의 가정이다.
- **통상 관행**: 공급사 카탈로그 선정, 흡착 확인·해제 확인, 누설 검사, 예비 진공 및 경보. 업체별 절차를 전체 산업의 통계로 해석하지 않는다.
- **조건부 데이터**: 구체적인 모델 번호·표면·시험 환경에서 얻은 사양 또는 시험값. 공급사 성능표는 독립적인 제3자 시험 보고서와 다르다.
- **논쟁/불확실**: 경험 마찰계수의 전용, 힘–압력 선형성, 준정적 경계에서 실제 미끄럼·낙하 시점을 정확히 추정할 수 있다는 주장.
- **제안**: TAKT 구현 계약, 수치 사례, 모델 비교 및 허용오차 절차. 설계 책임자의 최종 승인이나 안전 인증이 아니다.
- **not found**: 이번 검색에서 직접 확인할 근거가 없거나 접근하지 못했다는 뜻이며, 자료의 부존재를 뜻하지 않는다.

가정: 밀폐된 시험치구/로봇 셀에서 공기식 진공 컵이 강체에 가까운 공작물을 이송하는 경우가 1차 범위다. 변형이 큰 파우치, 박막, 다공질 및 곡면은 별도 자산 프로파일과 검증을 요구한다. 실제 TAKT 컵 모델, 공작물 재질별 낙하율, 설비 허용오차: not found. 공정의 물리 시간은 초이며 공장 스케줄 틱과 다르다. 안전 설계는 자격 있는 설비 통합 담당자의 별도 업무다.

## 1. (a) 실제 설비의 공정 경계 및 계측

### 1.1 한 사이클은 단순히 진공 ON에서 OFF까지가 아니다

SMC의 선정 자료 A. Timing for Vacuum Generation, B. Suction Verification, C. Set Pressure for Vacuum Pressure Switch 및 Timing Chart Example(인쇄 p.011)은 진공 발생 명령, 흡착 확인, 이송, 진공 해제를 구분한다. 일정 대기시간만으로 들어 올리면 공작물을 놓칠 수 있으므로 확인 신호를 다음 동작의 조건으로 쓰도록 설명한다. 공급사 압력 스위치 출력은 위치나 변위 관측 그 자체가 아니다. 출처: https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf .

제안 공정 경계:

| 단계 | 입력/실제 계측 | 결과·상태 |
|---|---|---|
| Approach | 로봇 위치, 컵과 부품 간 거리, 밸브 명령 | 접근 상태 |
| Contact | 접촉 위치, 실제 예압, 컵 변위, 적용 표면 | 밀봉 가능 여부 |
| Evacuate | 공급압력, 컵 압력, 유량, 밸브 | 진공 상승 이력, 흡착 확인 대기 |
| Verify | PP(part present) 스위치 및 독립 부품 확인(있는 경우) | ATTACHED 또는 PICK_FAIL |
| Accelerate/transport | 실제 TCP 자세·가속도, 컵 압력과 유량, 압력 경보 | 여유·미끄럼 위험, 위치 변화 |
| Settle/release | 목표위치, 해제 밸브·블로오프, 압력·실제 부품 위치 | RELEASED 또는 RELEASE_FAIL |
| Recovery | 경보, 공급 차단, 보조 유지장치, 설비 상태 | 경보/정지/복귀; 부품 상태 보존 |

단계 구분 근거: SMC 위 문서; Piab piCOBOT 매뉴얼 §8 https://www.piab.com/globalassets/productimages/0222731_rev06_manual-picobot_general_en-gb.pdf ; Scott Technology/AMPC의 해제 지연 사례 §5.2–5.3 https://ampc.com.au/media/ptqac54y/ampc_pickandpackendeffectorgripper_finalreport.pdf?ext=.pdf .

제안: 흡착하지 못한 부품, 미끄러졌지만 붙어 있는 부품, 운반 도중 분리, 의도적 해제 이후 잘못 떨어진 부품은 서로 다른 사건으로 유지한다. 이벤트 발생 시 해당 공작물의 ID, 실제 위치 및 자세, 손상 여부(미검사이면 UNKNOWN)를 업데이트한다. 후속 조립 공정의 위치오차 및 불량을 연결하려면 낙하 여부 외에 상대 미끄럼·회전을 측정해야 한다.

### 1.2 계측 사양서

| 대상 | 기호/단위 | 현장 계측 및 기록 제안 | 근거/참고 |
|---|---|---|---|
| 부품 질량 | $m$ [kg] | 실제 공작물과 동반 흡착물만 저울로 계량; 공구 자중 별도; 동일 품목 로트 내 범위 기록 | SMC 선정 입력: https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf |
| 질량중심·형상 | $\mathbf r_G$ [m], $\mathbf I_G$ [kg m²] | CAD 질량 속성 및 균형 검사, 편심 및 배치 검증. 구멍/곡면/오염 상태 기록 | SMC suction cup allocation 및 WPG p.3 https://www.wpg.com/media/documents/MRPT89AC.pdf |
| 컵 유효면적 | $A_{\rm eff}$ [m²] | 형번별 사양의 이론 흡착력과 압력차에서 역산, 독립 저속 법선 시험으로 확인. 외경 및 면적 구분 | Schmalz SAF 60 사양 https://www.schmalz.com/en-us/products/automation-743270/vacuum-grippers-746238/vacuum-suction-cups-301609/flat-suction-cups-round-301610/flat-suction-cups-saf-303827/10.01.01.11450 |
| 컵 진공 | $p_c,p_a$ [Pa abs], $\Delta p=p_a-p_c$ [Pa] | 공동 근처 센서, 대기압, 매니폴드 센서 위치, 각 구역별 이력, 센서 ID·단위 | Festo 기술자료 https://media.festo.com/media/114150_documentation.pdf ; SMC 압력 스위치 https://www.smcworld.com/upfiles/_manual/e/PSxx-OMS0007.pdf |
| 압축공기 공급 | $p_{\rm feed}$ [Pa, abs/gauge 명기], $q_{N,\rm supply}$ [NL/s] | 발생기 입구 압력 및 표준 체적유량 기록; 컵 진공과 혼동하지 않음 | Piab piCOBOT §11 https://www.piab.com/globalassets/productimages/0222731_rev06_manual-picobot_general_en-gb.pdf |
| 실제 운동 | $\mathbf a_G$ [m/s²], $\boldsymbol\omega$ [rad/s], $\boldsymbol\alpha$ [rad/s²] | 시간 동기화된 로봇 위치·속도 로그와 가속도계/광학 계측. 명령 가속도와 실현 가속도 구분; 로봇 축 기준과 부품 법선 통일 | ISO 9283:1998 https://www.iso.org/standard/22244.html ; SMC 선정 가속도 https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf |
| 컵 접촉 상태 | 예압 [N], 변위 [mm], 접선력 [N], 거칠기 [µm], 유막 [g/m²] | 힘/토크계, 변위계, 표면계, 유막량 및 온도; 시험마다 기록 | Piab BFFT 사양 https://www.piab.com/globalassets/productimages/0222773_datasheet_suction_cup_bfft60p_2_polyurethane_60_60_30__t_slot__with_mesh_filter_en-gb.pdf |
| 유지 결과 | $x_{\rm rel}$ [mm], $\theta_{\rm rel}$ [rad], $t_{\rm slip},t_{\rm sep}$ [s] | 영상 또는 변위계로 첫 상대 운동 및 분리 관측; PLC 신호와 비교 | AMPC §5 https://ampc.com.au/media/ptqac54y/ampc_pickandpackendeffectorgripper_finalreport.pdf?ext=.pdf |

정의: 진공 표시가 -60 kPa(gauge)라면 진공 크기는 +60 kPa이며, 대기압이 101.3 kPa abs일 때 컵 내부는 41.3 kPa abs다(단위 변환 예시, Festo 위 자료의 압력 기준). 가속도계의 specific force는 운동학적 가속도와 다르므로 좌표·중력 보정을 명시한다. 회전이 있으면 TCP와 질량중심의 가속도를 같은 값으로 놓지 않는다. 실제 계측 센서의 교정성적서와 동기 오차: not found.

## 2. (b) 표준 및 현장 지배식

### 2.1 규격을 어디에 적용하는가

| 기관·문서 | 확인한 범위와 실무적 의미 | 원문 URL |
|---|---|---|
| ISO 10218-2:2025, Robotics — Safety requirements — Part 2 | 산업용 로봇 적용·셀의 통합과 안전. 엔드이펙터를 포함한 시스템 검토에 사용. 크레인 같은 범용 인양기는 적용 범위에서 제외. 컵별 마찰계수 표가 아님 | https://www.iso.org/standard/73934.html |
| ISO 12100:2010, Safety of machinery | 기계 위험 평가 및 저감, 기록과 검증의 기본 틀. 2026-11-29 조회 당시 개정 초안 진행 중이나 현행 발행판은 2010 | https://www.iso.org/standard/51528.html ; https://www.iso.org/standard/88578.html |
| ISO/TR 14121-2:2012 | 위험 평가의 실용적인 방법/사례. 본 시험의 위험 통제를 설계할 때 참고 | https://www.iso.org/standard/57180.html |
| ISO 9283:1998, Manipulating industrial robots — Performance criteria and related test methods | 로봇 성능 평가의 표준 참고. 2021 확인된 현행판. 공개 범위만 확인; 조항별 가속도 계측 오차는 not found | https://www.iso.org/standard/22244.html |
| ISO 6358-1:2013 + Amd 1:2020 + Amd 2:2026 | 압축성 유체의 공압 부품 정상류 시험, 유효 컨덕턴스 및 불확도 개정. 강한 히스테리시스·내부 피드백 등이 있는 부품은 원래 정상류 적용 대상에서 제외될 수 있음. 변형 컵 접촉면 누설에 자동 적용하지 않음 | https://www.iso.org/standard/56612.html ; https://www.iso.org/standard/88078.html |
| ISO 8573-1:2010 | 압축공기 입자·수분·오일 청정도 분류. 진공 흡착계수와는 별개 입력. 개정 작업 중인 문서와 발행판 구별 | https://www.iso.org/standard/46418.html ; https://www.iso.org/standard/93584.html |
| EN 13155:2020+A1:2025 | 비고정 하중 인양 부속기기에 관한 규격. 산업 로봇 셀과 구분. 공개 규격 판매정보 확인; 개정판 전문 및 적용성 판정 not found | https://store.uni.com/en-13155-2020-a1-2025 |
| ASME BTH-1/B30.20 | 후크 아래 인양장치의 설계·검사 영역. WPG 실제 제품의 명시 사례가 있다. 특정 로봇 셀에 보편 적용할 근거 not found | https://www.asme.org/codes-standards/find-codes-standards/design-of-below-the-hook-lifting-devices ; https://www.wpg.com/media/documents/MRPT89AC.pdf |
| UK HSE, Vacuum lifting equipment | 실제 재료·최대 가감속을 고려한 인양기의 시험 및 유지 지침. UK 지침이지 모든 지역의 로봇 법적 요구는 아님 | https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm |
| JCGM 100:2008, GUM | 측정불확도 평가. 실제 센서의 불확도 자료나 합격한계 자체는 아님 | https://doi.org/10.59161/JCGM100-2008E |

SEMI, VDA, VDI, ASTM, SAE에서 이 가속 진공 유지 문제에 바로 대입할 수 있는 컵별 실측 동적 계수·낙하 시험 공통 표준: not found. 특정 반도체·자동차 업체의 사내 인수시험 문서: not found. 위 표의 공개 표준 목록은 규격 적합성 선언이 아니며 전문을 구매하거나 자격 있는 담당자가 적용 여부를 확인해야 한다.

### 2.2 선정식과 물리 경계는 별개의 계산

평면 밀봉과 균일 압력에서의 기초식(확립):

$$H=\Delta p A_{\rm eff}.$$

$H$ [N], $\Delta p$ [Pa], $A_{\rm eff}$ [m²]. 카탈로그에서 $P$ [kPa, 양의 진공 크기], $A$ [cm²]로 사용할 때 $H=0.1 P A$ [N]. SMC 정적 선정표 p.004의 예: 지름 20 mm의 명목 면적 3.14 cm²에서 -40/-80 kPa이면 이론값은 각각 약 12/25 N으로 표기된다. 출처: https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf .

공작물에서 컵으로 향하는 법선 단위벡터 $\mathbf n$, 실제 가속도 $\mathbf a_G$, 중력벡터 $\mathbf g$에 대해(회전하지 않는 강체 및 별도 외력 없음):

$$\mathbf F_{\rm req}=m(\mathbf a_G-\mathbf g),\quad h=\mathbf n\cdot\mathbf F_{\rm req},\quad T=\|\mathbf F_{\rm req}-h\mathbf n\|.$$

$h,T$ [N]. 일반 보고서의 힘 분해를 유지한다. $h>0$은 인장 요구력, $T$는 접선 요구력. $g=9.81$ m/s²는 SMC 예제의 값이다. $\mu$는 무차원 마찰계수. 1차 보수적 요구 흡착력은

$$D=\max(h,0)+T/\mu,\quad M=H-D,\quad M_{\rm design}=H-SD.$$

$S$는 설계 안전계수, $M,M_{\rm design}$ [N]. 이 식은 제조사 load case와 비교 가능한 본 보고서의 준정적 유도다. 음의 $h$로 마찰능력을 추가 확보한다는 근거가 없으면 그 효과를 신뢰하지 않는다. 물리 경계 $M=0$과 선정 여유 $M_{\rm design}=0$는 의미가 다르다. 출처: SMC 동적 선정 예 및 Schmalz load cases https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf ; https://www.schmalz.com/en-de/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup .

| 실제 선정 예 | 요구 흡착력 $D$ [N] |
|---|---|
| 컵을 위에 대고 상승 | $m(g+a_z)$, 양의 인장 범위 |
| 컵을 위에 대고 횡이동 | $m(g+|a_x|/\mu)$ |
| 컵을 옆에 대고 상승 | $m|g+a_z|/\mu$ |

자유로운 자세에서 위 세 식을 억지로 연결하지 않고 벡터식으로 계산한다. SMC 공개 기술자료의 골판지 상자 예는 $m=5$ kg, $a=29.4$ m/s², $\mu=0.6$, $S=2$에서 이론 이송 요구력이 약 588 N이다. 이는 선정 계산 예시이며 실제 실험에서 3g를 통과했다는 증거가 아니다. 원문: https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf (이송 부하 선정 예; 추출된 수식 표의 일부 기호보다 예제의 명확한 계산식을 우선 확인).

### 2.3 제품 성능표를 우선하는 이유

제품별 정적 법선 한계 $H_{\rm cat}(P)$ [N]와 횡력 한계 $L_{\rm cat}(P,s)$ [N]를 성능표의 범위 안에서 보간한다. $s$는 표면·컵 재질·온도 등 시험 조건 ID다. 카탈로그 값에 안전계수가 포함되어 있는지도 저장한다.

법선과 접선 한계를 함께 쓰는 최소 구현 제안:

$$r_n={\max(0,h)\over H_{\rm cat}},\quad r_t={T\over L_{\rm cat}},\quad r=r_n+r_t.$$

$$M_{\rm eq}=H_{\rm cat}(1-r),\qquad r_{\rm design}=Sr.$$

두 한계가 양수이고 적용범위 내일 때만 사용한다. 순수 법선 또는 순수 접선에서는 각각의 사양과 일치한다. 단순 선형 상호작용 경계 $r=1$은 복합하중 시험이 없는 경우의 **보수적인 후보 근사이지 보증된 파단 포락선이 아니다**. $r<1$도 실제 파단 또는 유지 성공을 단정할 수 없다. $r>1$을 즉시 실제 낙하로 기록하지 않는다. 미끄럼 위험 상태와 미검증 상태를 제공한다. 한계가 0 또는 결측이면 유효범위 검사로 보낸다. 편심·회전·다중 컵에서는 모멘트 및 하중분배 자료 없이는 단순 총합을 금지한다.

Schmalz는 횡력 사양이 명시된 컵에 대해 $L/H$를 선정용 유효 마찰비로 계산하도록 안내한다. 이것을 모든 압력에서 일정한 재료 고유의 $\mu_s$로 선언하지 않는다. Piab의 서로 다른 진공에서의 법선·횡력 성능표는 실제로 비례관계가 일정하지 않음을 보여준다(§3). 출처: https://www.schmalz.com/en-de/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup ; https://www.piab.com/globalassets/productimages/0222773_datasheet_suction_cup_bfft60p_2_polyurethane_60_60_30__t_slot__with_mesh_filter_en-gb.pdf .

### 2.4 누설은 추상적인 효율이 아니라 유량으로 연결

SMC는 실제 컵과 공작물을 조합하고 이젝터가 동작하는 상태에서 평형 진공을 읽어 해당 이젝터 흡입유량 곡선에서 누설을 추정하는 선정 절차를 제시한다. 예시 ZH07□SA: 공급압력 0.45 MPa, 진공 -60 kPa일 때 흡입유량과 누설이 약 5 L/min(ANR)으로 대응된다. 이는 해당 선정 예이며 모든 컵의 일반 누설량이 아니다. 평형이거나 압력 변화가 충분히 작고 기타 누설이 포함된 유량이어야 한다. 원문 §3 Leakage Volume during Workpiece Adsorption, Leakage Volume from Suction Test: https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf .

같은 기준 상태의 체적유량을 써서 질량수지를 적으면(확립된 기체수지, 등온·고정 체적의 제안 이산식):

$$\dot n={p_N\over R T_N}(q_{N,l}-u_p q_{N,e}),\qquad
p_c V=nRT_c,$$

$$p_{c,k+1}=p_{c,k}+{\Delta t\,p_N T_c\over V T_N}(q_{N,l,k}-u_{p,k}q_{N,e,k}).$$

$n$ [mol], $R$ [J/(mol K)], $T_c,T_N$ [K], $p_c,p_N$ [Pa abs], $V$ [m³], $q_{N,l},q_{N,e}$ [m³/s, 동일 기준 상태], $u_p$=0/1(실제 이젝터 밸브 상태), $\Delta t$ [s]. 압축공기 공급 소비유량 $q_{N,\rm supply}$는 흡입유량 $q_{N,e}$와 별개다. 기준 상태 변환: $1$ L/min = $10^{-3}/60$ m³/s(동일 기준 상태일 때). ANR와 Nl의 기준 압력·온도가 다르면 변환한 다음 수지한다. 절대압이 대기압보다 낮은 정상 흡입 모드만 이 식의 범위이며 블로오프 등 양압 해제는 별도 모델이다.

기체수지의 물리 근거: https://www.leybold.com/en-uk/knowledge/vacuum-fundamentals/vacuum-generation/how-to-choose-a-pump-size ; 유량 시험 체계: https://www.iso.org/standard/56612.html ; 실제 제품 흡입유량 곡선: Piab piCOBOT §11.1 https://www.piab.com/globalassets/productimages/0222731_rev06_manual-picobot_general_en-gb.pdf .

독립된 펌프 정지 구간에서 압력 상승으로 누설을 추정한다:

$$q_{N,l}={V T_N\over p_N T_c}{dp_c\over dt}.$$

단, $V,T_c$가 일정하고 다른 유량 경로가 차단된 경우다. 컵을 들어 올려 체적이 변화하면 $d(p_cV)/dt$가 필요하고, 누설과 변형은 압력 하나로 식별하기 어려워진다. 현장 누설검사의 사례는 WPG 매뉴얼 p.25 https://www.wpg.com/media/documents/MRPT89AC.pdf . 구간별 계수와 독립 측정이 없으면 실측 진공 재생 모드만 허용한다.

### 2.5 이젝터 유량표로 보는 운영상의 의미

Piab, piCOBOT General manual rev.06, §11.1, p.29. 공급압력 pump/nozzle 0.51/0.45 MPa 조건, 공기 소비 0.58 Nl/s, 최대 진공 84 kPa(진공 크기). 원문 표의 일부:

| 진공 크기 [kPa] | 흡입유량 [Nl/s] |
|---:|---:|
| 0 | 0.70 |
| 20 | 0.50 |
| 40 | 0.23 |
| 60 | 0.12 |
| 70 | 0.07 |
| 80 | 0.01 |

시험조건: 20±3 °C, 대기압 101.3±1.0 kPa, RH 20–70%. 출처: https://www.piab.com/globalassets/productimages/0222731_rev06_manual-picobot_general_en-gb.pdf §11.1–11.3. 공기 소비유량은 공급 측이며 표의 흡입유량과 같지 않다. PDF 이미지 렌더링 실패로 텍스트 표를 사용했다; 이송 중 압력 이력이나 불확도 원데이터는 not found.

유도 예(합성 계산): 같은 기준 상태에서 누설량이 0.10 Nl/s로 일정하고 발생기가 위 조건에서 연속 동작한다고 가정하면 60–70 kPa 사이의 선형 보간으로 평형 진공은 약 64 kPa다. 70 kPa에서 흡입 0.07<누설 0.10이므로 목표 진공을 유지할 수 없다. 이는 표의 보간값이지 현장 실측이나 권장 설정값이 아니다. 공급압력·필터·배관이 달라지면 새 곡선이 필요하다. SMC와 Piab의 서로 다른 이젝터의 수치끼리 직접 결합하지 않는다.

전력·공기 소비의 제안 계측:

$$V_{N,\rm pick}=\sum_k q_{N,\rm supply,k}\Delta t,\quad E_{\rm pick}=\sum_k P_{\rm elec,k}\Delta t.$$

$V_{N,\rm pick}$ [NL/시도], $E_{\rm pick}$ [J/시도], $P_{\rm elec}$ [W]. 위 제품이 0.58 Nl/s로 실제 1 s 동안 켜진 경우 0.58 NL이다(예시). 생산 KPI는 전체 pick 시도와 성공 pick을 각기 분모로 보고한다. 압축공기를 공장 전력으로 변환할 때 실측 컴프레서/공급 계통 자료가 없으면 전력으로 임의 환산하지 않는다.

### 2.6 압력 스위치와 에너지 절약을 엔진에 명시

Piab piCOBOT rev.06 매뉴얼 §8의 메뉴 기본값은 PP 진공 40 kPa, ES(Energy Saving) 진공 70 kPa, PP 히스테리시스 2 및 ES 히스테리시스 8(메뉴 단위는 매뉴얼 표에 별도 표기, 실제 기기 설정과 확인)이다. 절전 제어는 진공을 상한에서 정지하고 하한에서 재개하는 모드를 갖는다. ALD는 사이클에서 관측한 최대 진공에 따라 절전 설정을 조정하는 옵션이다. 출처: https://www.piab.com/globalassets/productimages/0222731_rev06_manual-picobot_general_en-gb.pdf .

다음 상태 갱신은 **수동 히스테리시스 모드의 엔진 제안**이다. $P$는 진공 크기 [kPa], $P_{\rm ES,hi},P_{\rm ES,lo}$는 실제 설정을 환산한 상·하한:

$$u_{p,k+1}=\begin{cases}
0 & P_k\ge P_{\rm ES,hi}\\
1 & P_k\le P_{\rm ES,lo}\\
u_{p,k} & \text{otherwise}
\end{cases}$$

단, 공급 중단·PLC 해제 명령·차단 경보가 우선한다. PP 신호는 별도의 설정과 히스테리시스 및 지연을 따른다. 위 기본값을 다른 컵의 필요 유지압력으로 해석하지 않는다. 실제 연속 아날로그 진공과 이산 스위치 신호를 동시에 기록한다. 필터 막힘으로 부품이 접촉하지 않았는데 신호가 나타날 수 있는 문제도 Piab §12 Troubleshooting에 언급된다. 따라서 PP=1은 물리적으로 붙었다는 확증이 아니다. SMC도 흡착 확인 및 설정값 선정에 실제 이송 가속도를 반영하도록 안내한다: https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf .

## 3. (c) 제조사 계수 및 운전 조건: 실제 숫자의 의미

### 3.1 경험 마찰값과 안전계수의 비교

| 제조사/문서 | 표면별 선정값 $\mu$ (무차원) | 안전계수/선정 의미 | 출처 |
|---|---|---|---|
| Festo, Basic principles of vacuum technology | 유막 0.1, 젖음 0.2–0.3, 건조 목재/금속/유리/석재 0.5, 거친 표면 0.6 | 일반 수평면 1.5–2, 까다롭거나 다공질이면 ≥2; 회전·수직면은 더 크게 | https://media.festo.com/media/114150_documentation.pdf |
| SMC, 동적 theoretical transfer load | 유막/미끄러운 표면 0.1, 젖음 0.2–0.3, 일반 0.5, 거친 면 0.6 | 평활 비투과 1.5; 불확실/다공질 등 ≥2; 수직/반전/회전 ≥2.5 | https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf |
| SMC, 정적 lifting force 선정표 | 개별 $\mu$를 이 식에 쓰지 않음 | 수평면 인양 4 이상, 수직면 인양 8 이상(가급적 회피라는 그림 주석) | https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf 인쇄 p.004 |
| Schmalz, Theoretical Holding Force | 일반 유막 컵 0.1–0.3; 특정 횡력 사양이 있으면 횡력/흡착력 | 자세·조건별 선정, 회전은 높은 여유 필요 | https://www.schmalz.com/en-de/support/know-how/vacuum-knowledge/the-vacuum-system-and-its-components/system-design-calculation-example/theoretical-holding-force-of-a-suction-cup |

이 수치들은 **선정 가이드**이며 실험 반복 평균·표준편차·정지 마찰 시험 조건이 공개된 범용 계수 구간이 아니다. SMC의 정적 4/8과 동적 1.5/2/2.5는 같은 식에 곱해야 할 두 안전계수가 아니다. 전자는 정적 인양 가능력 선정, 후자는 운동 하중을 명시한 선정 절차다. 그 차이는 위 문서에서 확인되지만 두 방법을 통합하는 단일 등가 안전계수: not found. 사용자 설계에서 어떤 규칙을 채택했는지 프로파일에 명시하고 임의로 더 작은 수치를 선택하지 않는다.

### 3.2 Schmalz 개별 컵: 이론 흡착력과 실측 횡력의 분리

Schmalz 공식 제품 페이지의 Technical Data와 주석에서 진공 -600 mbar(-60 kPa), 평활·평면 건조/유막 조건의 횡력과 건조·평면의 이론 흡착력을 확인했다. 아래 $A_{\rm cat}=H/60000$ [m²]와 $\mu_{\rm cat}=L/H$는 직접 계산한 값(반올림)이다. 실제 개별 파단력 및 표준불확도는 not found.

| 형번 | 재질 | 이론 H [N] | 건조 횡력 [N] | 유막 횡력 [N] | 역산 면적 [cm²] | 건조/유막 유효비 | 원문 |
|---|---|---:|---:|---:|---:|---|---|
| SAF 40, 10.01.01.10647 | NBR Shore A60 | 69 | 52 | 50 | 11.50 | 0.754 / 0.725 | https://www.schmalz.com/en-kr/products/automation-743270/vacuum-grippers-746238/vacuum-suction-cups-301609/flat-suction-cups-round-301610/flat-suction-cups-saf-303827/10.01.01.10647 |
| SAF 50, 10.01.01.10688 | NBR A60 | 100 | 80 | 76 | 16.67 | 0.800 / 0.760 | https://www.schmalz.com/en-us/products/automation-743270/vacuum-grippers-746238/vacuum-suction-cups-301609/flat-suction-cups-round-301610/flat-suction-cups-saf-303827/10.01.01.10688 |
| SAF 60, 10.01.01.11450 | NBR A45 | 150 | 105 | 85 | 25.00 | 0.700 / 0.567 | https://www.schmalz.com/en-us/products/automation-743270/vacuum-grippers-746238/vacuum-suction-cups-301609/flat-suction-cups-round-301610/flat-suction-cups-saf-303827/10.01.01.11450 |
| SAF 125, 10.01.01.10666 | NBR A60 | 660 | 475 | 400 | 110.00 | 0.720 / 0.606 | https://www.schmalz.com/en-kr/products/automation-743270/vacuum-grippers-746238/vacuum-suction-cups-301609/flat-suction-cups-round-301610/flat-suction-cups-saf-303827/10.01.01.10666 |
| SAOF 60×23, 10.01.05.00385 | NBR A60 | 57 | 37 | 33 | 9.50 | 0.649 / 0.579 | https://www.schmalz.com/en-us/products/automation-743270/vacuum-grippers-746238/vacuum-suction-cups-301609/flat-suction-cups-oval-302593/flat-suction-cups-saof-oval-303953/10.01.05.00385 |

이는 특수 고횡력 컵의 제한된 제품 사례다. 유막 경험값 0.1과 제품별 유효비 0.57–0.76이 다르다는 사실은 경험값을 무조건 바꿔도 된다는 의미가 아니다. 횡력/이론 흡착력의 비율은 물성 시험에서 측정한 정지마찰계수와 동일하다고 확인되지 않았다. 시험 속도, 인장하중 동시 적용, 유막 질량과 종류, 시험 횟수 및 분산: not found.

SAF 60의 예: 명목 60 mm 원형의 면적은 약 28.27 cm²이나 카탈로그 이론력 역산은 25.00 cm²(명목 면적의 약 88.4%). 컵 사양의 최소 볼록 곡률반경은 75 mm, 자체 체적 16.7 cm³, 추천 호스 내경 6 mm(약 2 m 길이 조건)이다. 이 값은 해당 형번의 제약이며 압력 공동 총체적에는 연결 호스·매니폴드·센서 공간을 더해야 한다. 출처: SAF 60 위 제품 페이지. CAD 명목 외경만으로 힘 또는 공압 응답을 확정하는 것은 금지한다.

### 3.3 Piab BFFT60P-2: 동일 모델, 압력과 표면 상태별 차이

Piab, Datasheet 0222773, BFFT60P-2 Polyurethane 60/60/30, 2025-10-31, Performance – Lifting forces 표. 대상은 특히 얇은 유막 금속판(제품 설명의 0.6–0.8 mm 판재, 프레스 오일 0.1 g/m² 초과에 적합하다는 벤더 설명)이다. 제조사 기본 시험환경은 20±3 °C, 대기압 101.3±1.0 kPa, 상대습도 20–70%. 명시된 재료 온도 범위 10–50 °C, 최소 곡률반경 30 mm, 컵 자체 체적 34 cm³. 실제 특정 시험의 오일 양, 종류, 속도, 표본수, 힘센서 불확도 및 동시 하중 경계: not found.

| 표면 | 진공 크기 [kPa] | 법선 방향 성능 [N] | 평행 방향 성능 [N] | 계산 L/H | 계산 H/P [cm²] |
|---|---:|---:|---:|---:|---:|
| 건조 | 20 | 50 | 44.6 | 0.892 | 25.00 |
| 건조 | 60 | 130 | 82.5 | 0.635 | 21.67 |
| 건조 | 90 | 142.9 | 92.6 | 0.648 | 15.88 |
| 유막 | 60 | 129 | 63.4 | 0.491 | 21.50 |
| 유막 | 90 | 141 | 87.6 | 0.621 | 15.67 |

모든 카탈로그 수치 및 시험조건: https://www.piab.com/globalassets/productimages/0222773_datasheet_suction_cup_bfft60p_2_polyurethane_60_60_30__t_slot__with_mesh_filter_en-gb.pdf . Vertical/Parallel 표를 법선/표면 평행의 단일 방향 성능으로 해석하되 복합하중 성능으로 간주하지 않는다. $H/P$는 사양상의 등가 면적이며 별도로 측정한 기하 면적이 아니다. PDF 화면 확인이 실패하여 추출된 표로 확인했다.

**사양 내부의 모델 반례(직접 계산):** 건조 60 kPa에서 H=130 N을 고정 면적으로 환산하고 90 kPa까지 선형 외삽하면 195 N이 된다. 실제 카탈로그 표는 142.9 N이므로 +52.1 N, 표 값 대비 +36.5% 과대 예측이다. 60 kPa 건조에서 구한 유효비로 20 kPa의 횡력을 추정할 때, 20 kPa 표의 법선력을 주더라도 31.73 N(실제 표 44.6 N)으로 -12.87 N 차이가 난다. 단일 계수의 범용성을 뒷받침하지 않는다. 이 비교는 이미 읽은 사양표에 대한 사후 일관성 검토이지 진정한 블라인드 검증이 아니다.

유막에서 20 kPa 값은 not found. 90 kPa 건조·유막 수치를 제품의 도달 가능한 진공과 혼동하지 않는다(앞 절 piCOBOT 이젝터의 최대 84 kPa는 별개의 제품). 컵–이젝터–배관의 조합 단위로 모델을 선택해야 한다.

### 3.4 누설 검사와 전원 상실: 현장의 실제 숫자

Wood's Powr-Grip Co., Inc., MRPT89AC(O) Operating Instructions #35060, Rev 35.0/4-24, p.3 및 p.25. 크레인용 인양 장치이며 로봇 소형 컵과 동일하게 해석하지 않는다.

- 인양기 공칭 최대 총 하중 455 kg, 8개의 명목 23 cm 패드, 사양 기준 진공 크기 54 kPa 및 깨끗하고 평평한 비다공질면, 마찰계수 1. 운전온도 0–40 °C와 고도 상한 1828 m가 명시된다.
- 정격에 해당하는 적절한 시험재로 전원 차단 후 5분 진공 저하가 14 kPa를 넘지 않는지 검사하는 절차가 있다.
- 원문: https://www.wpg.com/media/documents/MRPT89AC.pdf .

위 검사 기준은 해당 제품의 **합격한계**이지 대표 누설 측정값이 아니다. 평균 진공 감소율의 한계로 환산하면 14/300=0.0467 kPa/s이다. 분모는 검사 지속시간 300 s. 체적 및 압력 곡선의 상세 자료가 없어 이 제품의 실측 누설 유량 [Nl/s]이나 순간 피크를 구할 수 없다(not found). 실제 부하를 걸고 하는 검사에는 안전조치와 자격 있는 담당자가 필요하다.

HSE의 일반 인양기 지침은 가능한 경우 펌프 실패에 대비한 5분 유지와 정상 작동 진공의 80% 미만 경보를 언급하며, 최소 작동 진공에서 정격의 두 배 하중 및 실제 최대 가감속을 고려한 시험을 안내한다. 출처: https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm . 이 수치들을 소형 고속 로봇의 법적 또는 물리적 파단 조건으로 복사하지 않는다. TAKT의 보류 시험에서는 해당 장치 매뉴얼과 위험 평가에 맞춘 별도 경보·정지 조건을 둔다.

### 3.5 계측기의 숫자를 곧바로 검증 허용오차로 쓰지 않는다

| 실제 사양 예 | 공개 수치와 조건 | 한계 및 원문 |
|---|---|---|
| SMC ZSE20 진공 스위치 | 정격 0~−101 kPa(gauge), 표시 최소 0.1 kPa, 표시 정확도 ±2% FS ±1 digit(25±3 °C), 반복성 ±0.2% FS ±1 digit | 101 kPa 범위를 기준으로 표시 정확도 한계는 약 ±2.12 kPa(계산). 반복성은 절대 정확도와 다름. https://www.smcworld.com/upfiles/_manual/e/PSxx-OMS0007.pdf |
| SMC ZSE20 스위치 지연 | 1.5 ms 이하(기본 조건), 채터링 방지 설정 20/100/500/1000/2000/5000 ms, 디지털 필터 설정 별도 | 실제 기기 필터·PLC·통신·호스 지연은 추가. 스위치 지연은 연속 압력의 표본 간격이 아님. https://www.smcworld.com/upfiles/_manual/e/PSxx-OMS0007.pdf ; https://www.smcworld.com/webcatalog/en-th/switches-sensors-controllers/electronic-pressure-switches-sensors-self-contained-type/ZSE20%28F%29-ISE20-E/ |
| Piab piCOBOT rev.06 §11, p.28 | 아날로그 출력 1–5 V, 아날로그 출력 정확도 ±3% FS, 밸브 응답 10±2 ms | 출력 사양을 실물 시험의 확장불확도로 간주 금지. 출력 환산범위·센서 옵션 및 교정 확인. https://www.piab.com/globalassets/productimages/0222731_rev06_manual-picobot_general_en-gb.pdf |

예: 면적 25 cm²인 컵의 압력 표시 오차 한계가 2.12 kPa라면 압력만의 힘 오차 규모는 5.3 N(본 보고서 계산)이다. 모델 요구 허용오차가 2 N이라면 이 스위치의 표시만으로 검증하기에는 불충분할 수 있다. 별도 압력계 및 힘센서의 교정·시간응답 평가 필요. 실제 산업 시험 장비의 교정성적서·통합 불확도: not found.

### 3.6 제조 현장의 적용 영역과 실패 조건

| 라인 / 상황 | 현장 제품·설계 관행 | 시뮬레이터에서 중단 또는 확장할 조건 |
|---|---|---|
| 프레스 금속판 | Schmalz SAB, 홈과 내부 지지 구조로 횡력 및 박판 변형 대응, 벨로즈로 곡면 대응. 공급사 사례 | 기름·컵 형번·판 두께·곡률이 바뀌면 성능표를 재선택. 실제 동적 한계·가속도 시계열 not found. https://www.schmalz.com/en/solutions/media-center/vacuum-suction-cups-sab-within-the-automotive-press-plant |
| 배터리 파우치 셀 | Piab PCG는 독립 두 진공 구역 및 ESD 컵을 제공; Schmalz는 박막 변형 억제용 구조와 부드러운 흡착을 제시 | 공통 단일 압력 및 무조건 강체 가정 금지. 구역 차단, 변형과 잔류 자국, 전기적 취급 요구를 따로 둔다. 손상 임계압·실측 낙하율 not found. https://www.piab.com/en-us/custom-line-solution/custom-battery-production-solutions/pcg ; https://www.schmalz.com/en/career-company/latest/news/velvet-gloves-for-batteries |
| 전극/분리막 | Schmalz는 넓은 접촉 및 부드러운 진공, 고유량 방식 등의 전용 설계를 설명 | 표면 밀봉, 다공성, 제품 휨, 오염, 이중 픽 등 별도 검사. 정량 불량률 not found. https://www.schmalz.com/ko-kr/solutions/industries-and-applications/battery |
| 코팅·유리·조립 | 자동차 유리의 자국 방지 컵 소재 및 곡면 접촉 설계 사례 | 낙하하지 않았다고 자국·코팅 손상·위치 정밀도를 합격시키지 않음. 코팅별 허용압 및 slip 거리 not found. https://www.schmalz.com/en/solutions/industries-and-applications/automotive |
| 다공질·거칠거나 부분 접촉 | SMC는 실제 흡착 시험으로 누설을 확인하고 발생기를 선정하도록 안내 | 평형 진공이 목표에 도달하지 않는 경우, 누설 모델 계수가 없거나 접촉 미확인인 경우 UNKNOWN/흡착 실패로 분리. https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf |

공통적으로 외삽 금지 조건: 표의 진공 구간 밖, 다른 컵 재료·형번·노화·표면·온도, 공급압력·배관 변경, 큰 컵 변형, 복합 모멘트, 충격 또는 공기 공급 중단. 적용영역 경계의 정확한 jerk, 회전 및 박리 임계값: not found. 제품 자료의 권장 범위가 모델 정확도의 실험적 보장 범위와 동일하다는 근거도 not found.

## 4. (d) 실제 산업 시험과 공개 데이터의 수준

### 4.1 Scott Technology (2016), AMPC 산업 보고서 — 로봇 인수·최적화 시 실제 낙하

Scott Technology, Pick and Pack – End Effector Gripper Development, 프로젝트 2014/1010, Australian Meat Processor Corporation(AMPC), 2016-02, 산업 프로젝트 최종 보고서. 원문: https://ampc.com.au/media/ptqac54y/ampc_pickandpackendeffectorgripper_finalreport.pdf?ext=.pdf .

이 사례는 식품 공정의 실물 이송이며 금속/배터리 물성에는 적용할 수 없다. 다만 실제 진공 로봇의 가속, 해제 신호, 배관 지연과 사이클 최적화의 사례로 유용하다.

| 원문 위치 | 실험 또는 관측 | 사용할 수 있는 검증 |
|---|---|---|
| §5.1–5.2, p.19, Trial1–4 | 저속과 고속·가속도 변경 시험을 진행. 고속에서 공작물의 흔들림이 늘었으며 Trial3에서 해제 지연으로 이탈하는 사례를 보고 | 모델이 미끄럼/가속 중 이탈과 해제 실패를 구분하는지 확인 |
| Fig.17, p.20, Trial3 | 목표 위치 부근에서 해제가 완료되지 않은 채 로봇이 움직여 부품이 떨어진 사례의 사진 | RELEASE_FAIL 이벤트의 산업 근거. 순수 가속 유지 실패 라벨로 전용 금지 |
| §5.3, pp.20–21 | 흡착 및 해제 확인 스위치를 추가. 진공 발생 명령 위치와 스위치 검출 시각을 최적화 | PLC 확인 이벤트와 지연을 모델에 포함 |
| Fig.18, p.21(추출 텍스트의 Fig.188은 번호 중복 표기로 보임) | 접근 오프셋에 따른 흡착 시간 그래프. 본문상 최적 오프셋은 큰 컵 100 mm, 작은 컵 200 mm | 위치와 압력 검출 지연의 관계; 곡선 자체는 압력 시계열이 아님 |
| Table 2, p.22 | 다섯 공작물에 대한 로봇 프로그램 타이머 기반 평균 picking 2.4022 s, placing 2.4826 s(합계 4.8848 s, 직접 계산) | 사이클 시간의 정의 및 기준 사례. 실제 낙하 확률이나 진공 물리 검증은 아님 |

보고서가 언급하는 Excel Vacuum Gripper Test Results 및 영상 Trial3/8의 개별 데이터 파일 위치·다운로드: not found. 실제 가속도 수치, 개별 낙하의 컵 공동 압력 이력, 압력센서 교정 정보, RobotStudio 타이머 정확도 및 동기 불확도: not found. 원문 PDF 텍스트와 그림 캡션을 확인했으나 스크린샷 렌더링은 실패하여 곡선에서 수치를 읽지 않았다.

### 4.2 다른 공개 산업 근거의 데이터 적합성

| 출처 및 원시자료 위치 | 무엇을 실제로 얻을 수 있는가 | 빠진 정보/판정 |
|---|---|---|
| Piab 2025 BFFT60P-2, Performance – Lifting forces 표 https://www.piab.com/globalassets/productimages/0222773_datasheet_suction_cup_bfft60p_2_polyurethane_60_60_30__t_slot__with_mesh_filter_en-gb.pdf | 압력별 건조·유막 단일 방향 성능 및 시험환경 | 동적 slip/drop 원시 시계열 및 힘계측 불확도 not found |
| Schmalz SAF 60, Technical Data/Note https://www.schmalz.com/en-us/products/automation-743270/vacuum-grippers-746238/vacuum-suction-cups-301609/flat-suction-cups-round-301610/flat-suction-cups-saf-303827/10.01.01.11450 | 진공 -60 kPa에서 건조/유막 횡력 사양 | 시험별 시계열·분산·교정 및 압력 이력 not found |
| SMC ZH07□SA, Leakage Volume from Suction Test 그래프 https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf | 이젝터의 평형 흡입 유량으로 누설을 추정하는 예 | 실제 가속 중 낙하·미끄럼 및 개별 시계열 not found |
| SMC Timing Chart Example p.011, 같은 URL | PLC 명령과 압력 스위치의 시퀀스 개념 | 설명용 타이밍 차트; 측정 파형으로 간주하지 않음 |
| WPG MRPT89AC p.25 https://www.wpg.com/media/documents/MRPT89AC.pdf | 전원 차단 압력저하 합격 기준 및 시험 절차 | 검사별 실제 압력 이력 및 압력계 불확도 not found |
| Schmalz 자동차 프레스 SAB 현장 영상 https://www.schmalz.com/en/solutions/media-center/vacuum-suction-cups-sab-within-the-automotive-press-plant | 제품과 사용 사례 | 비교 가속도, 실패건수/시도수, 동기 압력 데이터 not found |

기존 일반 조사에서 다룬 GOMP-ST, Huh 등의 학술 실험 및 Rocca 데이터는 중복 설명하지 않는다. 그 보고서 역시 결합 검증의 완전한 원시자료에 대한 한계를 명시했다: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M120/webgpt.md .

**이번 관점의 (d) 최종 판정:** 업체 또는 산업체의 공개 자료 중 '시험별 부품 질량·실제 가속도·컵 공동 진공 이력·slip/drop 시각·동기화된 독립 관측·계측 불확도'를 모두 포함하는 원시 데이터는 not found. 압력 스위치 사양과 실제 장치 시험의 교정 불확도를 섞어 가짜 신뢰구간을 만들지 않는다. 이러한 공개자료 부족은 기술의 부정적 실증이 아니라 검증 자료 부족이다.

## 5. (e) 사전 계약으로 수행할 보류 검증

### 5.1 사양 회귀, 교정, 진짜 보류 검증을 구별

1. 사양 회귀시험 V0: 제조사 정적 선정 계산, 카탈로그 표의 매듭점, 압력/유량 단위, 스위치 히스테리시스 상태 전이 검증.
2. 계수 교정 C1: 지정 부품 표면과 컵의 법선 및 횡력 시험, 압력–유량 및 격리 누설 시험, 밸브 지연·센서 시간응답을 계측.
3. 독립 보류 V1: 교정과 다른 부품/이송 이력을 사전에 봉인하고 실제 압력만 재생한 경우에 접촉 위험 예측 검증.
4. 독립 보류 V2: 압력 측정 대신 공급압력·유량 곡선·밸브 이력으로 압력과 위험을 함께 예측. 실제 압력은 평가에만 사용.
5. 인수시험 V3: 제품별 위치·파손·품질 및 설비 안전계약과 따로 비교. 시뮬레이터 검증을 실제 안전성 증명으로 확대하지 않음.

기준 자료: SMC 선정 및 누설시험 https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf ; ISO 6358-1 및 불확도 개정 https://www.iso.org/standard/56612.html ; https://www.iso.org/standard/88078.html ; ISO 10218-2 https://www.iso.org/standard/73934.html ; ISO 12100 https://www.iso.org/standard/51528.html . 단계는 본 프로젝트 제안이다.

### 5.2 H-M120-PRACTICE-1: 실제로 명세할 수 있는 신규 보류 케이스

목적: Piab BFFT60P-2의 유막 금속판 성능표를 단일 방향의 초기 계수로 사용하고, 알려지지 않은 동적 시험에서의 접선 미끄럼 시작 및 압력 예측을 검증한다. 카탈로그 60 및 90 kPa 유막 횡력은 각각 63.4 N 및 87.6 N이다(위 §3.3 출처). 60–90 kPa 사이의 선형 보간 모델을 사전에 동결한다.

$$L(P)=63.4+(87.6-63.4)(P-60)/30 \quad [N],\quad 60\le P\le90.$$

$P$ [kPa, 양의 진공 크기]. 이것은 카탈로그를 보간한 후보식이지 동적 성능 보증이 아니다. 법선에 인장 하중이 없도록 구성된 단일 컵 접선 시험을 가정한다. 실제 시험 전 별도 계수 교정 C1을 수행하면 그 결과와 보간 방식을 기록 후 동결하고 아래 합성 예측을 필요시 새로 사전 등록한다. 설비의 위험 평가 및 안전 제한이 선행되며, 아래 수치는 가상 입력 계약이지 실기 로봇 운전 명령 또는 안전 허용 가속도 권고가 아니다.

| 항목 | 신규 실물 보류 시험의 목표 입력 이력(본 보고서 제안) |
|---|---|
| 컵, 공작물 | BFFT60P-2 형번 0222773, 지정 유막 판재/치구, 질량 3.00 kg 목표, 질량중심이 컵 접촉면에 최대한 가까운 조건; 실제 질량·편심 측정 |
| 자세 | 수직 흡착면, 중력·운동이 접선 방향, 회전 없음, $h=0$ 근사; 실제 정상 반력과 모멘트를 확인 |
| 초기 조건 | 안전 시험치구에서 밀봉, $P(0)=75$ kPa 목표, 실제 예압·대기압·온도·표면 상태 로그 |
| $0\le t\le1$ s | 목표 진공 이력 $P(t)=75-15t$ kPa, 위쪽 운동학적 가속도 $a(t)=15t$ m/s²; 초 단위의 $t$를 대입 |
| 종료 | 사전 제한 도달/시험 종료/실제 실패 시 안전 절차에 따른 상태 처리. 진공 해제는 별도 기록 |
| 입력 분리 | V1은 실측 P(t)와 실제 a(t)를 입력, V2는 공급압력·밸브·배관만을 이용해 P를 예측; 관측 결과 은닉 |
| 관측 | 독립 영상/변위 및 힘/토크, 컵 압력의 공통 시각; 최초 slip, 분리, 손상, 중지 이벤트 |
| 보류 분할 | C1 교정에 사용한 시편·동작과 다른 시편 및 동적 이력. 시행 순서 사전 고정, 동일 시험의 샘플을 무작위로 학습·검증에 섞지 않음 |

합성 목표 입력이 정확히 실현되고 고정 컵·편심 없음·단일 방향 근사가 맞는다고 가정한 사전 예측:

$$T(t)=3(9.81+15t)=29.43+45t\quad[N],$$

$$L(P(t))=75.50-12.10t\quad[N],$$

$$M_t(t)=L-T=46.07-57.10t\quad[N].$$

첫 여유 소진 시각 $\hat t=46.07/57.10\approx0.807$ s, 예상 진공 크기 약 62.9 kPa. 끝점의 여유는 -11.03 N. 이는 실제 첫 미끄럼을 검증할 대상이며 물리적 낙하 시각의 확정 예측은 아니다. 목표 압력과 실제 압력이 다를 경우 사전 계약대로 V1 예측을 실제 입력으로 재계산한다(계수 재학습은 금지). V2는 동적 압력 예측 자체를 평가한다. 실제 압력·가속도·결과 로그 및 장비 가용성: not found. 시험 실행 및 합격: not found.

안전상 이력의 위험한 부분을 승인받지 못하면 가속 가능한 저하중 영역으로 대체하고 새로운 이력을 사전등록한다. WPG의 장비 시험 또는 HSE 인양기 시험 숫자를 이 소형 로봇 테스트의 허용 가속도로 쓰지 않는다. 위험 통제 근거: https://www.iso.org/standard/73934.html ; https://www.iso.org/standard/51528.html .

### 5.3 사전 허용오차와 분모

| 지표 | 정의/단위 | 분모 및 판정 |
|---|---|---|
| 압력 RMSE | $\sqrt{\sum_k(\hat p_k-p_k)^2/N}$ [kPa] | V2의 유효한 동기 샘플 수 N. 결측 구간과 재표본 규칙 사전 고정 |
| 힘 한계 오차 | $\hat L-L_{\rm observed}$ [N] | 독립 한계 시험, 힘센서 축·속도·압력 조건 동일 |
| 최초 slip 시각 오차 | $\hat t_{\rm slip}-t_{\rm slip}$ [ms] | 동일 사건을 모두 검출한 시험만 오차 계산. 미검출/오경보는 별도 |
| slip 거리 오차 | $\hat x-x$ [mm] | slip 거리 모델이 검증된 경우만 활성화. 그렇지 않으면 not found/unsupported |
| false-safe 비율 | 실제 실패인데 유지 가능 판정 / 실제 실패 시도수 | 실제 실패 0건이면 undefined; UNKNOWN은 별도 보고 |
| false-alarm 비율 | 실제 유지 성공인데 실패 위험 판정 / 실제 성공 시도수 | 실제 성공 0건이면 undefined. 경보의 공정 영향 별도 |
| 성공률 | 목표 위치까지 의도치 않은 분리 및 합의된 품질 위반 없이 완료한 시도 / 전체 pick 시도 | 초기 미흡착·해제 실패 포함; 품질 미측정이면 보류 |
| 적용영역 밖 비율 | UNKNOWN 시도 / 전체 시도 | 누락하여 성능을 부풀리지 않음 |
| 공기 소비 | 표준공기 NL / 전체 pick 시도 및 별도의 성공 pick 수 | 기준 온도/압력과 공급 위치 기록 |

지표 정의는 본 프로젝트 제안이다. 측정불확도 평가의 근거: JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E ; ISO 6358-1:2013/Amd 2:2026 https://www.iso.org/standard/88078.html .

사전 허용오차는 현장 담당자가 실제 허용 위치오차, 힘 여유, 경보 대응시간 및 손상한계에서 결정한다. 예를 들어 힘 오차 예산 중 압력 항이 $\epsilon_{F,p}$ [N]이고 국소 압력–힘 민감도가 $b_p=|\partial H/\partial P|$ [N/kPa]라면 $\epsilon_P=\epsilon_{F,p}/b_p$ [kPa]. 시간 오차는 상대 미끄럼 허용거리 $x_{\rm tol}$ [mm]를 상대속도 상한 $v_{\rm rel,max}$ [mm/s]으로 나눈 값 이하를 하나의 보수적 예산으로 삼을 수 있다. 위 케이스의 실제 공정 허용거리, 힘 여유, 정지 응답 및 요구 신뢰수준: not found.

독립적인 시험용 힘센서·압력계·동기화 오차를 계측한 뒤 선형 구간에서 민감도에 따라 전파한다. 예를 들어 $M_t=L(P)-m(g+a)$라면 독립 작은 오차에서

$$u^2(M_t)\simeq (L'(P)u(P))^2+(g+a)^2u^2(m)+m^2u^2(a)+u^2_{\rm curve}.$$

$u(P)$ [kPa], $u(m)$ [kg], $u(a)$ [m/s²], $u_{\rm curve}$ [N], $u^2(M_t)$ [N²]. 상관은 공분산 항으로 추가하고 센서 지연·보간·표면 변동을 따로 평가한다. 사양표의 측정 분산 및 교정 정보가 없는 상태에서는 $u_{\rm curve}=0$으로 놓지 않는다.

예시 판정 정책(표준의 강제식이 아닌 제안): 오차 절대값 $|e|$와 확장불확도 $U$에 대해 $|e|+U\le\epsilon$이면 합격, $|e|-U>\epsilon$이면 불합격, 그 사이면 미결정. 사전에 $U$ 계산법·포함계수·반복 수·누락/오경보 처리를 기록한다. 공정 허용오차를 측정 결과를 보고 늘리는 것은 금지한다. 실제 V1/V2의 수치 오차와 합격 결과: not found.

## 6. 현장 관행을 TAKT 공통 물리 엔진으로 옮기는 방법

### 6.1 입력과 소유권

기존 일반 모델의 입력 스키마에 제품별 provenance를 추가한다. 아래는 구현 제안이다.

| 객체 | 추가 필드 |
|---|---|
| CupAsset | vendor, model_no, rev_date, material/hardness, surface_profile, effective_area_basis, normal_force_map, lateral_force_map, map_validity, safety_factor_basis, rated_curvature, cup_volume, wear_status |
| PneumaticAsset | ejector_id, feed_pressure_basis, normalized_flow_reference, suction_flow_map, supply_consumption_map, check_valve, zone_id, hose volume, filter state, isolated leak curve, leakage_test_limit, leak_measurement_uncertainty |
| ControlAsset | part_present_setpoint, part_present_hysteresis, energy_saving_mode, hi/lo thresholds, sensor/filter/PLC delay, blowoff mode, warning, stop/recovery behavior |
| Part | mass, COM, inertia, surface, contamination, curvature, flexibility, damage limit, pose, slip event, inspection status |
| TrialEvidence | source_url, document_rev, table_or_figure, coefficient_kind(theoretical/catalog measured/independently measured/guide), sample_count, instrument_IDs, uncertainty, validation_split, tolerance_contract, applicability and status |

특히 pressure_source=MEASURED_REPLAY/PREDICTED를 나누고, 압력 센서 하나로 다중 구역을 동일 진공으로 가정하지 않는다. Piab의 독립 구역 적용 사례 https://www.piab.com/en-us/custom-line-solution/custom-battery-production-solutions/pcg 및 piCOBOT 제어 사양 https://www.piab.com/globalassets/productimages/0222731_rev06_manual-picobot_general_en-gb.pdf 가 이 설계의 근거다.

### 6.2 단계 갱신 알고리즘

1. 실제 물리 시간 및 PLC 명령을 읽어 공급과 밸브의 상태를 업데이트한다.
2. 구역별 압력·누설·공기 소비를 적분한다. 실측 압력 재생은 압력 예측과 별도 기능이다.
3. 형번·표면에 맞는 법선/횡력 성능표를 평가한다. 제품 사양 밖의 수치는 자동 외삽하지 않는다.
4. 실제 가속도 및 자세로 수요를 계산하고 설계 여유·물리 위험을 분리한다. 편심·회전·다중 컵이 검증 범위 밖이면 UNKNOWN.
5. PP, ES, 경보 및 RELEASE 신호의 실제 지연을 반영한다. 센서 이상 및 전원 상실도 다른 입력 사건으로 처리한다.
6. 물리 경계 교차는 구간 내 탐색하고, slip risk, actual slip(검증된 모델/측정이 있을 때), separation, release fail을 구분해 공작물 상태에 반영한다.
7. 품질 관측과 유틸리티 사용을 합산한다. 불량 여부를 모를 경우 보류 상태 유지.
8. 최종 로그에 입력–계수–판정 근거를 남기고 중간 상태 저장/복구 시 PLC와 공압 상태도 함께 복구한다.

제안 세부 시간 간격은 입력 운동 피크 및 실제 센서·밸브·제어 응답 중 중요한 가장 짧은 시간에 맞춰 선정하고, 간격을 반분하여 사건 시각과 최소 여유가 수렴하는지 검증한다. SMC 스위치의 ms 단위 사양 및 Piab 밸브의 ms 단위 응답은 공장 스케줄 간격으로 전환해 소실하면 안 되는 동적 입력 사례다: https://www.smcworld.com/upfiles/_manual/e/PSxx-OMS0007.pdf ; https://www.piab.com/globalassets/productimages/0222731_rev06_manual-picobot_general_en-gb.pdf . 범용적인 고정 시간 간격의 표준값: not found.

### 6.3 현장과 학술 모델의 간극

| 관점 | 일반적인 저차 모델 | 현장 설계에서 추가할 것 |
|---|---|---|
| 압력 | 일정 진공 또는 지수 감쇠 | 이젝터 압력–흡입량, 유막·다공질별 누설, 독립 구역, PP/ES |
| 힘 | $H=\Delta pA$ 및 고정 $\mu$ | 제품별 비례하지 않는 힘표와 안전계수 적용 방식 |
| 낙하 | 순간 힘 한계 초과로 실패 | 밀봉 실패, 미끄럼, 부착 상태 유지, 해제 지연, 경보 대응을 각각 기록 |
| 속도 | 최대 가속도를 최적화 | 실제 가속도·감속·품질 위치오차, 정상/비정상 시퀀스 |
| 검증 | 수식 적합도와 단일 성능 지표 | 구매사양, 설치상태의 시험, 유지·보전, 계측 교정, 보류 실물 시험 |
| 품질 | 이송 성공 | 판 변형·표면 흔적·ESD·오염·정렬·중복 픽을 독립 검사 |

표는 SMC, Piab 및 AMPC의 문서를 기반으로 작성한 비교 해석이며 모든 연구나 업체를 대표한다고 주장하지 않는다. 출처: https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf ; https://www.piab.com/globalassets/productimages/0222773_datasheet_suction_cup_bfft60p_2_polyurethane_60_60_30__t_slot__with_mesh_filter_en-gb.pdf ; https://www.piab.com/globalassets/productimages/0222731_rev06_manual-picobot_general_en-gb.pdf ; https://ampc.com.au/media/ptqac54y/ampc_pickandpackendeffectorgripper_finalreport.pdf?ext=.pdf ; https://www.piab.com/en-us/custom-line-solution/custom-battery-production-solutions/pcg .

## 7. 한계, 유보 및 결정사항

- 일반 조사 원문을 확인했다. 이번 조사는 학술 문헌을 전부 다시 조사한 것이 아니며 새로운 표준·공급사 및 산업 실무 근거 중심이다.
- 일부 PDF는 웹의 화면 렌더링이 실패했다. SMC 정적 선정 p.004 화면은 확인했으나 Piab, WPG, AMPC 등은 추출된 본문과 표/캡션에 의존했다. 실제 그림에서 숫자를 디지타이즈하지 않았다. SMC의 추출 표 중 수식 기호가 불명확한 부분은 예제 산식과 대조했다.
- 산업체 원시 낙하·미끄럼의 동기 압력과 가속도, 측정기 교정성적서 및 통합 불확도: not found. AMPC가 언급한 원시 Excel과 영상 접근: not found.
- ISO/EN/ASME의 공식 공개 적용범위 확인과 유료 전문 조항 검토는 다르다. 로봇 셀별 법적 적합성 및 특정 공장의 검사 허용오차: not found.
- 제조사 계수의 실제 표본 분산, 속도·유막 종류·예압·노화의 영향 및 복합하중 파단 포락선: not found. 특정 자료를 해당 장비 밖에서 일반화하지 않는다.
- 명시적 설계 선택: 제품별 성능표, 단일 방향 시험에서의 국소 보간, 미검증 복합하중의 후보 경계, 압력 예측과 재생 모드 분리, 위험/실제 실패/제어 실패 구분 및 UNKNOWN 처리. 사용자가 승인한 최종 물리 모델은 아니다.
- 제안 보류 시험은 가상 입력 및 사전 예측을 정의한 것이고, 설비 실행·데이터 분석을 한 것이 아니다. 신규 실물 시험 결과와 합격 여부: not found.

## 8. 이 관점이 우리 사례에서 바꾸는 것 — 권고와 직접 근거 대응표

| ID | TAKT 변경 권고 | 근거 URL |
|---|---|---|
| M120-P01 | 전용 모델은 표준의 적용 범위를 구별하고 로봇 셀 위험 평가와 분리 | https://www.iso.org/standard/73934.html ; https://www.iso.org/standard/51528.html ; https://store.uni.com/en-13155-2020-a1-2025 |
| M120-P02 | 공작물·컵의 형번별 실제 힘표와 압력 계측을 등록, 고정 마찰계수는 fallback | https://www.piab.com/globalassets/productimages/0222773_datasheet_suction_cup_bfft60p_2_polyurethane_60_60_30__t_slot__with_mesh_filter_en-gb.pdf ; https://www.schmalz.com/en-us/products/automation-743270/vacuum-grippers-746238/vacuum-suction-cups-301609/flat-suction-cups-round-301610/flat-suction-cups-saf-303827/10.01.01.11450 |
| M120-P03 | 정적 선정계수, 동적 선정계수, 물리적 slip 경계를 별도 기록 | https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf ; https://media.festo.com/media/114150_documentation.pdf |
| M120-P04 | 발생기의 흡입유량 곡선과 소비유량을 분리하고 누설을 독립 계측 | https://www.piab.com/globalassets/productimages/0222731_rev06_manual-picobot_general_en-gb.pdf ; https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf ; https://www.iso.org/standard/56612.html |
| M120-P05 | PP 및 ES 히스테리시스, 해제 확인, 압력 스위치 지연을 공정 상태에 포함 | https://www.piab.com/globalassets/productimages/0222731_rev06_manual-picobot_general_en-gb.pdf ; https://ca01.smcworld.com/catalog/BEST-technical-data-en/pdf/Vacuum-Common_en.pdf ; https://www.smcworld.com/upfiles/_manual/e/PSxx-OMS0007.pdf |
| M120-P06 | 공급 중단과 누설 검사 한계를 별도 매뉴얼 프로파일로 관리 | https://www.wpg.com/media/documents/MRPT89AC.pdf ; https://www.hse.gov.uk/work-equipment-machinery/vacuum-lifting-equipment.htm |
| M120-P07 | 배터리 독립 구역, 박막 변형, 금속판 유막, 코팅·조립 자국을 별도 조건으로 처리 | https://www.piab.com/en-us/custom-line-solution/custom-battery-production-solutions/pcg ; https://www.schmalz.com/en/career-company/latest/news/velvet-gloves-for-batteries ; https://www.schmalz.com/en/solutions/media-center/vacuum-suction-cups-sab-within-the-automotive-press-plant ; https://www.schmalz.com/en/solutions/industries-and-applications/automotive |
| M120-P08 | 가속 중 분리와 의도 해제 지연 낙하를 구분하고, 실제 로봇 운동의 로그를 요구 | https://ampc.com.au/media/ptqac54y/ampc_pickandpackendeffectorgripper_finalreport.pdf?ext=.pdf ; https://www.iso.org/standard/22244.html |
| M120-P09 | 제품 사양 회귀 후 V1(압력 재생)과 V2(압력 예측) 신규 실물 보류시험, 사전 허용오차 동결 | https://www.piab.com/globalassets/productimages/0222773_datasheet_suction_cup_bfft60p_2_polyurethane_60_60_30__t_slot__with_mesh_filter_en-gb.pdf ; https://doi.org/10.59161/JCGM100-2008E ; https://www.iso.org/standard/88078.html |
