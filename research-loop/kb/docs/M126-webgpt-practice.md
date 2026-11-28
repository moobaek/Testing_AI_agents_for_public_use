---
id: M126-webgpt-practice
question_id: M126
domain: manufacturing-processes
source: webgpt-practice
title: 부품 표면 세정 후 잔류 오염과 부착력
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — SENSOR_PAINT_CLEAN 행의 공정 모델·실측 연결 한계
---
# M126 · 웹 GPT 원문 · 시각: 현장 실무 · 표준 · 벤더

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M126 보완 연구 보고서 — 코팅 직전 부품의 잔류 오염: 현장 실무·표준·벤더 관점

조사일: 2026-11-29. 대상: TAKT의 배터리 부품·금속 가공·코팅·조립·취급 공정에 공통으로 연결할 이산시간 세정 모델. 기존 일반 조사(webgpt.md, master)를 GitHub 플러그인으로 읽고, 그 보고서의 Yan/Beaudoin 유막 동역학, Becker XPS, 일반적인 Young/OWRK 및 접착 실험의 재서술 대신 현장 측정 계약, 산업 레시피, 용수 관리, 벤더 계측, 산업 환경에서 수행된 신규 실험을 우선했다. 기존 보고서: https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/M126/webgpt.md .

## 0. 결론 — 제조 현장에서는 '세정률' 하나가 아니라 세 종류의 승인 게이트가 필요하다

**권고: 유기막 면밀도·수용성 잔류·표면 활성 상태를 분리하고, 실제 욕조와 반송액(drag-out) 상태를 공유 설비의 물리 상태로 구현하라. 젖음성 검사는 빠른 공정 제어용, 경화 후 접착시험은 별도의 제품 품질 검증용으로 사용한다.**

현장 관점에서 새로 중요한 사실은 다음과 같다.

- 자동차 부품 청정도 ISO 16232:2018은 유막·그리스 검출을 명시적으로 범위에서 제외한다. VDA 19.1의 2026년판도 입자 오염에 관한 규격이다. 따라서 입자 계수만 통과한 부품에 대해 유막 제거가 완료되었다고 판정해서는 안 된다. https://www.iso.org/standard/70267.html ; https://webshop.vda.de/QMC/en/volume-191_2026_englisch .
- 금속 세정제 제품별 운전 시간과 농도, 온도는 벤더가 제시하지만, 그 자료에 시간별 잔류 오염 질량이나 범용 제거 상수가 함께 제공되는 것은 확인되지 않았다. Henkel C-AK 338은 강재·알루미늄의 알칼리 적정값, 시간, 온도, 욕조 관리 및 헹굼을 지정한다. https://datasheets.tdx.henkel.com/BONDERITE-C-AK-338-en_GL.pdf .
- 미국 EPA 금속제품·기계 산업 보고서(2003)는 역류 다단 헹굼, drag-out 저감, 전도도에 의한 신수 제어를 실제 산업 설비의 방식으로 기록한다. 물 사용량만으로 제거량을 결정하지 말고, 탱크 수와 반송액의 농도 및 혼합을 모델링해야 한다. https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1009WH6.TXT .
- KRÜSS의 강판 세정 사례(2018)는 특정 시험에서 120 s 이후 표면에너지 증가가 정체되는 관측으로 체류시간을 정했다. Fraunhofer IVV와 Leibniz IPF의 산업 세정 연구(2026)는 형광 표지된 모사 오염과 실제 공정 보조제의 잔류가 복잡 형상에서 달라짐을 확인했다. https://www.sanyo-si.com/hubfs/pdf/report/kruss_report/kruss-ar286-en.pdf ; https://publica-rest.fraunhofer.de/server/api/core/bitstreams/d5da1942-26a2-4bde-b1bf-5246e67b6140/content .
- KRÜSS·BYK·Plasmatreat(2025)의 비교실험에서는 기존 젖음 접촉각보다 후퇴 직후 접촉각이 격자 절개 등급과 잘 연결되는 경우가 많았지만, 모든 조합에서 우월하지는 않았다. ISO 2409 자체도 그 시험이 접착력의 정량 측정은 아니라고 밝힌다. https://www.kruss-scientific.com/files/kruss-ar301-en.pdf ; https://www.iso.org/standard/76041.html .

판정 기준:

| 표시 | 의미 |
|---|---|
| 확립 | 정의된 적용 범위에서의 표준 요구·시험 정의, 질량 보존, 명시한 가정에서 유도한 수학식 |
| 통상 실무 | 규격, 정부 산업 조사, 벤더 장비·레시피·응용자료로 확인한 방법. 모든 공장에 보급되었다는 뜻은 아님 |
| 조건부/논쟁적 | 실험에서 성립했어도 기재·오염·세정·도료 조건을 바꾸면 재검증이 필요하거나 반례가 존재하는 주장 |
| 제안/유도 | 이 보고서가 설계한 축약 모델, 수치 예시, 판정 규칙 또는 공개 관측에서 계산한 겉보기 계수 |
| not found | 이번 공개 자료 검색에서 요구하는 증거를 확인하지 못함. 존재하지 않는다는 의미가 아님 |

가정: 첫 버전은 세정 가능한 비다공성 금속 및 제한된 고분자 부품, 액상 또는 잔류 유기 오염 및 물에 용해되는 공정액 성분을 대상으로 한다. CAD의 실제 처리 면을 알고, 개별 부품 또는 랙의 작업 이력과 설비의 계측 이력을 연결할 수 있다고 가정한다. 배터리 활성 전극·전해액에 대한 호환성은 가정하지 않는다. 화성피막·활성화·프라이머·건조는 별도 단계이며 오염 제거와 같은 양으로 환산하지 않는다. 물리 시간은 s, 작업 이벤트 시간은 엔진 시계에서 변환한다.

조사 방식: 일반 웹 검색, ISO/ASTM/VDA/AMPP 및 정부 보고서, Henkel·SITA·KRÜSS·BYK·Plasmatreat·DeFelsko 원문과 산업 적용 연구를 조회했다. 유료 표준은 공개 범위·공식 요약까지만 확인했다. 일부 PDF의 페이지 스크린샷은 cache miss로 실패했으므로 추출된 원문 텍스트·표·그림 설명만 근거로 삼고 그림 좌표를 실제 원시 계측값이라고 표시하지 않았다. 기존 일반 보고서의 근거를 재사용하는 경우는 공통 식의 최소 연결에 한정했다. 중국·한국 OEM의 비공개 개별 부품 승인치, 전용 세정액의 제거계수, 실제 현장 블라인드 검증 데이터: not found.

## 1. (a) 산업 공정 경계 및 입력 계측

### 1.1 현장 경계는 세정기 한 대를 넘어선다

제안 경계는 다음과 같다.

가공/프레스/절삭/주조 → 오일 및 이형제 부하 측정 → 알칼리 또는 용제 세정 → 배액 → 1차/최종 헹굼 → 배액 및 건조 → (필요할 때만) 전환피막 또는 플라스마 활성화 → 대기·운반 → 코팅 직전 검사 → 도포/경화 → 접착 및 필요 시 환경 내구시험.

실제로 전처리 공급사 Henkel의 농기계·건설장비용 카탈로그는 세정, 전환피막, 마감 단계를 구분하고, 제품별 분사 및 침지 처리를 구별한다. 단일 세정과 복합 세정/피막 제품도 별개다. EPA의 금속 표면처리 자료에서는 앞 탱크에서 부품과 랙에 부착된 액체가 다음 탱크를 오염시키는 경로를 기술한다. https://dm.henkel-dam.com/is/content/henkel/AgCon_Solutions.pdf ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1009WH6.TXT .

| 공정 기록 | 실측량 및 단위 | 측정 계약(제안) 및 출처 |
|---|---|---|
| 기재와 형상 | 소재·표면 마감, 처리 면적 A [m²], 랙/포켓 식별 | CAD 코팅 대상 면과 추출·센서의 ROI를 분리. 사각·나사구멍은 대표 ROI를 둔다. Fraunhofer 2026 Fig. 5–7: https://publica-rest.fraunhofer.de/server/api/core/bitstreams/d5da1942-26a2-4bde-b1bf-5246e67b6140/content |
| 최초 유기 오염 | M_o [mg/part], m_o=M_o/A [mg/m²] | 동일 소재의 공시편, 용매 추출 NVR, 필요 시 성분별 분석. ASTM F331 범위는 추출 기반 NVR: https://store.astm.org/standards/f331 |
| 용해성 잔류 | M_s [mg/part], 농도 C [mg/L], 전도도 κ [µS/cm] | 염 추출 및 전도도; 오일과 별도. ISO 8502-6/-9: https://www.iso.org/standard/73862.html ; https://www.iso.org/standard/73863.html |
| 입자 | 크기 구간별 입자 수 및 시험면/부품 분모 | 입자와 유막을 혼동하지 않음. https://www.iso.org/standard/70267.html |
| 세정 접촉시간 | t [s] | PLC의 공정 시작/끝뿐 아니라 분사 실제 on 시간, 침지 시각, 배액 시간 구분. 제품별 시간표: https://datasheets.tdx.henkel.com/BONDERITE-C-AK-338-en_GL.pdf |
| 화학 조건 | 제품 ID, 실제 농도 [%v/v 또는 %w/w], free-alkali points [mL], 온도 [°C], 필요시 pH | 원액 투입 농도, 적정량, pH는 서로 다른 입력이다. 제품별 분석법을 고정. https://datasheets.tdx.henkel.com/BONDERITE-C-AK-338-en_GL.pdf |
| 기계력 | 노즐/유량/압력, 분사 거리, 초음파 주파수 [kHz] 및 실효 노출 | 설비별 보정; Hz만으로 세정 제거율을 지정하지 않음. https://publica-rest.fraunhofer.de/server/api/core/bitstreams/d5da1942-26a2-4bde-b1bf-5246e67b6140/content |
| 헹굼 | 신수 Q_f [L/s], 재순환 Q_c [L/s], 반송액 v_d [L/part], 탱크 부피 V_i [L] | 유량 적산, 시편 배액 전후 중량차 및 밀도, 배치 배분 규칙. https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1009WH6.TXT |
| 세정 후 관측 | 형광 RFU, 시험액 접촉각 θ [°], SFE [mJ/m²] | 모델명, 센서 거리, 시험액, 방울 부피·판독 시각, 위치, 교정 기록. https://www.sita-messtechnik.de/download/BA_CleanoSpector_V2.1_ENG_REV14_A5.pdf ; https://www.sanyo-si.com/hubfs/pdf/report/kruss_report/kruss-ar286-en.pdf |
| 후속 도포/경화 | 도료 ID, 막 두께 [µm], 시간·온도, 접착 등급/응력 | 같은 로트의 대응 쿠폰 및 파괴모드. https://www.iso.org/standard/76041.html ; https://www.defelsko.com/positest-at |

유도하는 추출 질량 산식(실험실에서 물질별 회수율을 확인한다):

$$m_o=\frac{M_{\rm extract}-M_{\rm blank}}{A R_{\rm rec}},\qquad M_{\rm extract}=C_{\rm extract}V_{\rm extract}.$$

여기서 M은 mg, C_extract는 mg/L, V_extract는 L, A는 m², R_rec은 별도의 스파이크 회수 시험으로 정하는 무차원 회수율이다. NVR은 방법상 회수된 비휘발성 잔류량이며, 특정 오일에 대한 선택적 정량값으로 쓰려면 다른 NVR 성분의 영향을 검증한다. 추출 범위 출처: https://store.astm.org/standards/f331 . 동일 부품을 세정 전 추출하면 초기 상태를 바꾸므로 초기량은 동일 도포 로트의 별도 쿠폰 또는 검증된 비파괴 센서로 측정한다(제안). 초기 면밀도 기준 제거율은

$$\eta=100\frac{m_0-m_t}{m_0},\quad m_0>0.$$

m_0, m_t의 분모 A와 방법을 동일하게 한다. m_0=0이면 정의하지 않으며, m_t>m_0이면 음의 제거율로 표시한다. 식은 정의에서 유도했다.

부품당 신수량:

$$V_{f,p}=\int_{t_0}^{t_1}Q_f(t)dt,\quad v_{f,A}=V_{f,p}/A.$$

V_f,p는 L/part, v_f,A는 L/m². 배치 공정에는 배치 전체 유량, 적재량, 실제 배분 기준(예: 처리 면적 비율)을 별도로 저장한다. 욕조 충전·보충·교환·폐수 및 순환량은 다른 계정이다. EPA 역류식의 물 사용량 정의를 출처로 삼고, 부품별 할당은 제안한다. https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1009WH6.TXT .

배액 후 액량은 공시편의 건조 질량과 비교하여 다음과 같이 추정할 수 있다(제안):

$$v_d=(M_{\rm wet}-M_{\rm dry})/\rho_l.$$

M은 kg, ρ_l은 kg/L, v_d는 L/part. 흡수·증발·부식이 있을 때에는 해당 영향을 제거하거나 별도의 tracer 시험을 사용한다. EPA가 배액시간·랙 설계·공기 칼을 drag-out 저감 수단으로 설명한다는 것이 이 상태를 두는 근거다. https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1009WH6.TXT .

### 1.2 자동차 청정도와 코팅 청정도를 규격 번호로 분리

| 표준/기관·연도 | 현장 역할과 명시된 범위 | 적용하면 안 되는 해석 | 공식 URL |
|---|---|---|---|
| ISO 16232:2018, Road vehicles | 자동차 부품의 입자 오염 검사, 제조 단계 관리 | 유막 검출, 모든 부품의 공통 허용치 | https://www.iso.org/standard/70267.html |
| VDA 19.1, 3판 2026-02 | 기능 관련 자동차 부품의 입자 청정도 | 유기막 질량 합격 증빙 | https://webshop.vda.de/QMC/en/volume-191_2026_englisch ; https://vda-qmc.de/en/education/vda-19-1-inspection-of-technical-cleanliness-upgrade-from-2015-to-2026-id-981/ |
| AMPP/SSPC SP 1 | 금속 도장 전 육안으로 확인되는 가용성 오염 제거 | 분자막이 0 mg/m²라는 판정 | https://protect-perform.ampp.org/surface-prep-standards-a-quick-summary/ |
| ISO 12944-4:2017 | 탄소강/저합금강 구조물 등의 방청도장 표면 준비 등급 | 광택·가공경화면 및 모든 배터리/고분자 부품의 기준 | https://www.iso.org/standard/64836.html |
| ISO 14644-10:2022 | 청정실 고체 표면의 화학적 오염 평가 | 침착·노화·운반·취급 동역학 규정 | https://www.iso.org/standard/76891.html |
| ECSS-Q-ST-70-01C Rev.1, 2025 | 우주 프로젝트 성능 요구에 따른 오염 민감품 식별, 청정도와 문서·인수 관리 | 우주 임무 허용치를 자동차 부품에 그대로 적용 | https://ecss.nl/standard/ecss-q-st-70-01c-cleanliness-and-contamination-control-15-october-2025/ |
| ASTM F331 | 추출 용매 기반 비휘발성 잔류량 관측 방법 | 기재에 남은 모든 화학종의 완전 검출 보장 | https://store.astm.org/standards/f331 |
| ISO 19403-2 | 접촉각 기반 고체 표면에너지 | 유막의 절대 질량 및 경화 도막 접착강도 역산 | https://www.iso.org/standard/87262.html |
| ASTM D2578-23 | PE/PP 필름의 지정 액체에 대한 젖음장력 | 강재 일반 표면에너지 또는 접착력 | https://store.astm.org/d2578-23.html |
| ISO 2409:2020 | 격자 절개 후 도막 박리 저항, 합격/불합격 또는 여섯 등급 | 절대 접착력 MPa, 총 두께 250 µm 초과 또는 질감 도막 적용 | https://www.iso.org/standard/76041.html |
| ASTM D3359-23 | 테이프 시험의 제한된 등급 평가 | ISO 2409와 기술적으로 동일, 연속 수치 접착력 | https://store.astm.org/standards/d3359 |
| ISO 4624/ASTM D4541 | pull-off 방식의 접착 시험 | 오염량의 직접 측정 | https://www.iso.org/standard/83350.html ; https://store.astm.org/standards/d4541 |

공식 범위에서 확인한 사항이다. 해당 규격의 미열람 세부 조항을 적용했다고 주장하지 않는다. 필름 오염에 대한 범산업 통일 합격치 또는 ISO/IEC/SEMI/VDA/VDI/SAE가 공표한 보편 제거속도 상수: not found. 자동차 입자 등급과 같은 이름의 숫자 등급을 유기막 상태에 복사하지 않는다.

## 2. (b) 실무에서 쓰는 축약식과 관측식

### 2.1 세정 유기막: 레시피별 계수와 국부 상태

일반 조사에서 제안한 1차 완화식은 유지하되 현장 레시피 및 오염종별로 구분한다. 이 식을 표준이 의무화하거나 아래 벤더가 모든 재료에 대해 검증한 것은 아니다.

$$\dot m_o=-k_r(m_o-m_{\infty,r}),\qquad
m_o(t+\Delta t)=m_{\infty,r}+[m_o(t)-m_{\infty,r}]\exp(-k_r\Delta t).$$

m_o와 m_infty,r: mg/m²; k_r: s⁻¹; Δt: 실제 접촉시간 s; r은 (기재, 오염, 세정액 제품, 농도/적정값, 온도, 설비/분사·초음파 설정, 욕조 상태, 면 역할)의 보정된 조합이다. m_infty는 해당 레시피의 유효 잔류 평형이지 영구 부착량이 아니다. k=0은 제거가 일어나지 않는 근사. 실제 기판에서 다른 잔류 종류가 생길 수 있으므로 염, 수분, 입자, 산화 및 기능성 피막을 별도 상태로 둔다. 후기 1차 근사의 기존 근거: https://doi.org/10.1021/ie00037a018 . 현장 적용에서 일정 계수의 한계와 실제 곡선: https://publica-rest.fraunhofer.de/server/api/core/bitstreams/d5da1942-26a2-4bde-b1bf-5246e67b6140/content .

조업 중 탱크에서 유막 제거가 일어났다면, 제안된 공유 상태 B_o [mg]의 질량수지는

$$B_{o,n+1}=B_{o,n}+\sum_p A_p(m_{p,n}-m_{p,n+1})-\Delta M_{\rm skim}-\Delta M_{\rm filter}-\Delta M_{\rm drain}+\Delta M_{\rm in}.$$

여기서 A_p [m²], 모든 ΔM [mg]. 제거된 오일을 모두 이 욕조로 이동한다고 가정한 경우에 한하며, 휘발·별도 배출·부착 상태로 분기된다면 해당 질량을 추가한다. 욕조 농도 B_o/V_b [mg/L]. m_infty를 욕조 농도에 종속시키는 경우 독립 보정이 필요하다. 벤더 TDS에서 오염 축적 및 배출·보충을 실제 운영 대상으로 지정한다. https://datasheets.tdx.henkel.com/BONDERITE-C-AK-338-en_GL.pdf .

표면 평균은 질량 보존 관점에서

$$\bar m_o=\frac{\sum_i A_i m_{o,i}}{\sum_i A_i}.$$

각 i는 코팅 및 세정 접근성이 구별되는 면/ROI. 판정에는 별도로 중요 ROI 최대값 또는 규격에 정의한 면적 비율을 저장한다. 예를 들어 코팅 예정 실링 홈의 m_o가 높은데 평면적이 커서 평균이 낮아지는 상황은 합격으로 처리하지 않는다(제안). 실물 형상의 근거: Fraunhofer Fig. 5–7 및 SITA FluoScan 3D 실링 홈 검사 사례. https://publica-rest.fraunhofer.de/server/api/core/bitstreams/d5da1942-26a2-4bde-b1bf-5246e67b6140/content ; https://www.sita-messtechnik.de/en/products/sita-fluoscan-3d .

### 2.2 헹굼: EPA 역류 다단식과 이산 탱크 질량수지

기관: US EPA Office of Water, February 2003, Development Document for the Final Effluent Limitations Guidelines and Standards for the Metal Products and Machinery Point Source Category, EPA-821-B-03-001, Section 8.1.1, Figure 8-1 및 Equation 8-1 (인쇄 p.8-5~8-6). 전문 HTML: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1009WH6.TXT ; PDF: https://www.epa.gov/sites/default/files/2015-11/documents/mp-m_dd_2003.pdf .

EPA의 설계 근사:

$$Q_f\approx D\left(\frac{C_0}{C_N^{\rm target}}\right)^{1/N}.$$

Q_f: 각 단을 역방향으로 통과하는 유량(L/min); D: 부품의 반송액 유량(L/min); C_0: 앞 공정 탱크 농도(mg/L); C_N^target: 최종 헹굼 목표 농도(mg/L); N: 헹굼 탱크 수. 신수가 마지막 탱크로 들어오므로 단마다 신수 소비량을 N배 합산하지 않는다. EPA는 충분한 교반과 체류시간을 전제로 이 식을 제시하며, 덜 효율적인 시스템에서 단계 추가에 따른 용수 절감이 50–75% 정도로 낮아질 수 있다고 보고했다. 수치는 2003년 해당 산업 보고서의 설명이지 현재 공장에 대한 보증치가 아니다. 위 EPA Section 8.1.1.

실제 이산 엔진에는 다음처럼 탱크 수지를 쓰는 것이 더 적합하다(제안/유도). 동일한 반송액 유량 D=λv_d, 처리율 λ [part/min] 및 v_d [L/part], 각 탱크의 일정 부피 V_i [L], 완전 혼합, 오일과 반응하지 않는 용해성 성분, 같은 D가 각 탱크에 들어가고 나온다고 가정한다.

$$V_i\frac{dC_i}{dt}=D(C_{i-1}-C_i)+Q_f(C_{i+1}-C_i),\qquad i=1,\dots,N.$$

C_i: 탱크 i의 용해성 오염 농도 mg/L, t:min, 경계 C_0=공정액 농도, C_{N+1}=신수 농도 C_f. 정상상태에서 C_f=0, r=Q_f/D>0이면

$$\frac{C_N}{C_0}=\frac{1}{1+r+r^2+\dots+r^N}.$$

따라서 r이 충분히 크면 C_N/C_0≈r^{-N}이고 EPA의 근사가 도출된다. r=1이면 C_N/C_0=1/(N+1). 이 정확 정상상태 식은 본 보고서의 보존식 유도이며 EPA가 일반 형상에서 검증한 식이라고 표시하지 않는다. 탱크 i를 지나 부품에 남는 용해성 성분(건조 때 완전 잔류하고 휘발하지 않는다고 가정)은

$$m_s=\frac{v_d C_i}{A}\quad[\mathrm{mg/m^2}].$$

실제 마지막 배액 v_d를 사용한다. 포켓에 이전 농도가 그대로 남으면 이 식은 실패한다. 불완전 교환은 탱크와 별도로 부품 보유액 상태 c_p [mg/L]에 대한 경험 계수 ε_i∈[0,1]로 근사할 수 있다.

$$c_{p,\rm out}=(1-\varepsilon_i)c_{p,\rm in}+\varepsilon_i C_i.$$

교환 질량 v_d(c_in-c_out) [mg]를 탱크에 반영한다. ε_i=1은 완전 혼합/교환, 0은 단락·미처리 극한. ε_i는 tracer 측정 대상이며 범용 계수: not found. 세정기 공유 상태는 idle 중에도 신수 유입, 배출, 교반/순환, 농도 센서의 영향을 받는다. 탱크 부피에 대응하는 단위시간과 PLC 이벤트 시계를 구분하고, 순간 랙 반입·반출은 질량 이벤트, 신수 흐름은 연속 또는 정확한 구간 적분으로 구현한다.

설명 예시(실험값 아님): D=0.1 L/min, C_0/C_N^target=1000이라면 EPA 근사로 1단 100 L/min, 2단 약 3.16 L/min, 3단 1 L/min이다. 세 경우 모두 같은 D와 목표 희석비를 적용한 연산 결과이며, 2단의 신수는 2×3.16이 아니다. 실제 단락흐름·욕조 오염·제품의 carry-over 및 체류시간을 측정하지 않고 절감량을 보장할 수 없다. EPA 근사 및 적용 한계 출처는 위 문서다.

EPA Table 8-1 (인쇄 p.8-3~8-4)은 현장 방문/설문과 가중 추정치를 구별한다. 예를 들어 역류식 방문시설 110, 설문시설 130, 추정시설 1,569; 전도도 프로브 40, 29, 320. 이는 1996 상세설문 등을 바탕으로 2003 보고서가 정리한 미국 폐수 배출시설 수이며 현재 보급률로 쓰지 않는다. https://www.epa.gov/sites/default/files/2015-11/documents/mp-m_dd_2003.pdf . 이 근거는 헹굼 모델을 실제 제조 공정 설비 구성으로 지원할 이유이지 세정제별 잔류 질량의 실험 데이터는 아니다.

### 2.3 형광 계측: 모델 상태와 검사 장비 출력을 구별

SITA Messtechnik, CleanoSpector Operating Instructions, Rev.14, §2 및 §11은 형광성 가공유·그리스·이형제 등의 검사와 상대 형광값 RFU를 기술한다. 형광 강도는 장비 기준물에 상대화된 신호이며 면밀도 자체가 아니다. https://www.sita-messtechnik.de/download/BA_CleanoSpector_V2.1_ENG_REV14_A5.pdf .

제안하는 관측 모델(얇은 막과 고정 기하에서 교정된 범위):

$$I=I_b+a_o m_o+\epsilon_I,\qquad
m_o=(I-I_b)/a_o.$$

I, I_b: RFU, a_o: RFU/(mg/m²), ε_I: RFU. 동일 오일·기재·거리·각도에서 여러 추출량의 대응 쿠폰으로 a_o 및 절편, 잔차를 구한다. 다성분이라면 I=I_b+Σ a_j m_j는 검증할 선형 근사일 뿐이다. 하나의 I에 미지수 여러 개가 있으면 유일하게 역산할 수 없다. 포화, 기재 배경, 형광을 내지 않는 오염, 혼합유, 다른 센서 위치에서는 해당 근사를 중지한다.

정규화 센서 잔류율(제안):

$$R_I=100\frac{I_t-I_b}{I_0-I_b},\quad I_0-I_b>0.$$

I_0은 세정 전 신호, I_t는 동일 위치/기하의 세정 후 신호. R_I가 질량 잔류 %와 같은 것은 선형성·오염종·관측 조건이 유지될 때만 가능하다. Fraunhofer 연구에서 실제로 정해진 ROI의 초기 대비 형광 회색값을 비교했다. https://publica-rest.fraunhofer.de/server/api/core/bitstreams/d5da1942-26a2-4bde-b1bf-5246e67b6140/content .

SITA FluoScan 3D 제품 페이지에는 다이캐스트 알루미늄 접착 전 실링 홈 및 PCB 패드 검사가 산업 응용으로 제시되어 있다. 이는 벤더 사례 설명이며 독립적인 생산 수율/접착 개선량은 not found. https://www.sita-messtechnik.de/en/products/sita-fluoscan-3d .

### 2.4 젖음 관측과 실제 접착의 별도 계약

기존 보고서와 중복되는 이론은 현장용 측정 정의만 연결한다. Young–Dupré의 이상적 평형 액체-고체 접착 일:

$$W_A=\gamma_L(1+\cos\theta).$$

γ_L: 시험액 표면장력 N/m, θ: 접촉각(rad 또는 계산 시 °를 rad로 변환), W_A: J/m². 이 값은 실제 경화 도막의 pull-off 파괴 응력과 단위도 물리량도 다르다. 현장 계측기에서 쓰는 OWRK는

$$\gamma_L(1+\cos\theta)=2\left(\sqrt{\gamma_S^d\gamma_L^d}+\sqrt{\gamma_S^p\gamma_L^p}\right),\qquad
\gamma_S=\gamma_S^d+\gamma_S^p.$$

d, p는 분산/극성 성분, 각 γ는 mN/m(수치상 mJ/m²와 동일). 알려진 극성/분산 비가 다른 시험액 두 종류 이상으로 고체 성분을 추정한다. 이론 출처: D. Owens, R. Wendt (1969), Journal of Applied Polymer Science 13, 1741–1747, https://doi.org/10.1002/app.1969.070130815 ; 벤더의 측정법 설명: https://pchk.kruss-scientific.com/en/know-how/glossary/adhesion ; ISO 19403-2: https://www.iso.org/standard/87262.html .

현장에서는 접촉각의 이력(젖음 직후, 후퇴 직후, 시간의존성)을 별도 필드로 둔다. 히스테리시스는 Δθ=θ_adv−θ_rec [°]로 기록한다. KRÜSS AR301의 RACA/RRCA는 각각 최근 전진/후퇴한 뒤 측정한 값이므로 동적 전진각·후퇴각의 정의와 무조건 같다고 취급하지 않는다. AR286에서는 계면활성 오염이 시험액에 녹아 시간에 따라 접촉각이 낮아지는 상황을 설명한다. 따라서 낮은 물 접촉각이 '깨끗한 유기막 없는 표면'을 유일하게 보증하지 않는다. https://www.kruss-scientific.com/files/kruss-ar301-en.pdf ; https://www.sanyo-si.com/hubfs/pdf/report/kruss_report/kruss-ar286-en.pdf .

시험 잉크(dyne ink)는 단순 현장 선별 도구로 두고 접촉각 기반 OWRK 총 표면에너지와 동일 관측값으로 취급하지 않는다. ASTM D2578-23의 PE/PP 필름 범위, Fraunhofer IFAM의 사용자 의존성 설명, KRÜSS AR272의 극성/분산 성분 비교가 근거다. https://store.astm.org/d2578-23.html ; https://www.ifam.fraunhofer.de/en/technologies/wettability-of-surfaces-for-secure-adhesion.html ; https://pceu.kruss-scientific.com/en/know-how/application-reports/ar272-why-test-inks-cannot-tell-the-full-truth-about-surface-free-energy .

코팅 성능: pull-off 명목 응력

$$\sigma_{\rm pull}=\frac{4F_{\max}}{\pi d^2}.$$

F_max는 N, d는 돌리 직경 mm, σ_pull은 N/mm²=MPa. 실패 위치(계면, 코팅 내부, 기재 내부, 돌리 접착제)를 함께 기록한다. 코팅 내부/기재의 응집 파괴 결과는 계면 접착강도의 정확한 수치가 아닐 수 있다. ISO 4624/ASTM D4541 및 실제 도막 시험의 출처: https://www.iso.org/standard/83350.html ; https://store.astm.org/standards/d4541 ; https://www.mdpi.com/2079-6412/8/12/457 .

격자 시험의 출력은 ISO 2409의 순서형 등급 c∈{0,1,2,3,4,5} (0이 가장 양호)이며 연속 MPa가 아니다. ASTM D3359와 등급 방향 및 방법을 동일하다고 가정하지 않는다. 실무 승인 계약에만 쓰고 회귀 기반 예측을 채택한다면 재료·도료·경화별로 P(c≤c_limit | m_o, m_s, θ_rec, 활성화 상태, 도포·경화 이력)를 보정한다(제안, 확률 모델 계수 not found). 관련 공식 범위: https://www.iso.org/standard/76041.html ; https://store.astm.org/standards/d3359 .

## 3. (c) 실제 산업 설정 범위, 측정 계수, 적용 영역

### 3.1 벤더 제품의 설정창 — 물리 계수 범위가 아니다

Henkel, Agricultural and Construction Equipment Solutions 카탈로그, p.30–31의 제품별 세정 레시피 예. 카탈로그의 발행연도는 공개 검색 결과상 약 2019년이나 문서 자체 명시 연도 확인은 not found. 모든 숫자는 해당 카탈로그의 제품표에서 읽은 조건이며 제품 TDS와 지역·개정에 따라 확인해야 한다. https://dm.henkel-dam.com/is/content/henkel/AgCon_Solutions.pdf .

| 제품/적용 | 온도 °C | 원액 체적 농도 % | 접촉시간 | 방식 |
|---|---:|---:|---:|---|
| BONDERITE C-AK 305N (인산염 없는 세정) | 37–60 | 1–3 | 5–25 s | 분사 |
| C-AK 305 (강재) | 37–60 | 2–4 | 5–25 s | 분사 |
| C-AK 412 (Al) | 54–82 | 1–5 | 1–15 min | 분사/침지 |
| C-AK 1520M (다금속) | 43–60 | 1–3 | 30–80 s | 분사/침지 |

추가 벤더 공식 제품 페이지: C-AK ZX-1의 공정에 따른 49–82 °C 및 30 s–6 min 범위는 위 표의 강판 단시간 분사와 다르다. https://next.henkel-adhesives.com/us/en/products/industrial-cleaners/central-pdp.html/bonderite-c-ak-zx-1/BP596496.html 를 사용한다.

더 세부적인 자료: Henkel (May 2022), BONDERITE C-AK 338 Technical Data Sheet, p.1–2. 판재/스트립라인 분사용 알칼리 세정제. https://datasheets.tdx.henkel.com/BONDERITE-C-AK-338-en_GL.pdf .

| 기재 | 조액 원액 투입량(lb/100 gal, TDS 표기) | free alkali 적정 points(mL) |
|---|---:|---:|
| Al | 6–12 | 7–14 |
| 강재·전기아연도금 | 6–25 | 강재 7–30 |
| 용융아연도금 | 3–15 | 아연도금 3.5–18 |

TDS의 접촉시간 5–25 s, 온도 140–180 °F(단위 변환: 60–82.2 °C), 10 mL 욕조 시료에 지정 시약으로 적정해 free-alkali points를 관리한다. 최적점에서 ±0.5 point 유지라는 제품 지침도 있다. 욕조 오염 축적에 따른 폐기/일부 배출, 뜨거운 분사수 헹굼 및 넘침 관리를 요구한다. 이 제품에 대한 정보이며 다른 알칼리 세정제의 지침이 아니다. 원문 Bath Control 후반에 C-AK 1523 등 별도 제품명이 섞여 있어 그 환산식은 338의 검증된 계수로 채택하지 않았다. TDS의 gallon 종류 및 해당 환산식의 명확한 설명: not found. https://datasheets.tdx.henkel.com/BONDERITE-C-AK-338-en_GL.pdf .

제안: product_id와 tds_revision으로 운전창을 저장한다. 농도 표현이 체적%, 질량%, 적정 mL일 경우 독립 필드로 두고 임의 환산하지 않는다. 이 시간창은 안전/재료 적합성 및 운전 설정의 참고이며 오일을 몇 mg/m²까지 제거한다는 보증값이 아니다. 공개 TDS에서 m(t), k_r [s⁻¹], m_infty [mg/m²], 온도별 활성화 에너지, 헹굼 ε 및 부품별 접착 합격치: not found.

### 3.2 벤더 장비 사양과 현장 관측의 불확도

| 계측기/시험 | 공개 사양/조건 | 우리 모델에서의 의미 | 출처 |
|---|---|---|---|
| SITA CleanoSpector, Rev.14 §11 | 0–2000 RFU, 최대 편차 범위의 0.5%, 분해능 0.1 RFU, 측정점 지름 1 mm, 거리 4.7 mm | 최대 표시 편차 10 RFU(계산값). 0.1 RFU가 질량 정확도가 아니다. 해당 매뉴얼의 조건에서의 기기 사양. | https://www.sita-messtechnik.de/download/BA_CleanoSpector_V2.1_ENG_REV14_A5.pdf |
| SITA FluoScan 3D | 0–2000 RFU, 최대 편차 범위의 0.5% | 3D ROI 검사; 고분자는 일부만 적합하다고 공급사 명시 | https://www.sita-messtechnik.de/en/products/sita-fluoscan-3d |
| KRÜSS MSA, AR286 | 각 조건 강판 4개, 시험액·강판당 2 µL 방울 5개, 그림 3의 표준편차 | 방울 반복 산포는 교정 불확도와 다르다. MSA의 해당 시험 실측 교정 U: not found | https://www.sanyo-si.com/hubfs/pdf/report/kruss_report/kruss-ar286-en.pdf |
| DeFelsko PosiTest AT, 20 mm | 0.7–20 MPa, 0.01 MPa 분해능, ±1% full scale | 해당 범위 최대 표시 정확도 ±0.20 MPa(계산). 실제 돌리·접착제·부품 편차 별도 | https://www.defelsko.com/positest-at |

SITA의 RFU 최대 편차를 불확도 계산에 이용할 경우 교정성적서·분포에 대한 가정을 기록한다. 예를 들어 ±10 RFU를 직사각형 분포의 한계로 보는 경우 표준불확도 10/√3 RFU는 계산 예시이지 제조사가 명시한 불확도가 아니다. 개별 샘플의 불확도는 기판 배경, 위치, 거리, 오일 혼합, 회귀계수 및 추출법의 회수율까지 포함해야 한다. m=(I−I_b)/a_o에서 독립이라는 가정 하의 1차 전파식(제안/유도):

$$u_m^2=\frac{u_I^2+u_{I_b}^2}{a_o^2}+\frac{(I-I_b)^2u_a^2}{a_o^4}+u_{\rm fit}^2.$$

각 u_m, u_fit는 mg/m², u_I·u_Ib는 RFU, u_a는 RFU/(mg/m²). 공분산이 있으면 포함한다. JCGM 100:2008 GUM의 전파 원칙: https://doi.org/10.59161/JCGM100-2008E ; ILAC G17 테스트 불확도 지침: https://ilac.org/publications-and-resources/publications-list/ .

### 3.3 산업 환경의 공개 잔류량 실험과 겉보기 제거계수

Susanne Höhne, Petra Uhlmann, Vincent Eisenrauch, Sebastian Jacob, Carolin Böhm, Hannes Kettner, Eva Bittrich, Enrico Fuchs, Jens-Peter Majschak, Marc Mauermann (2026), “Adhesion-adapted polymer coating systems as filmic model systems for homogeneous geometry-independent surface coating for cleaning analyses”, Food and Bioproducts Processing 156, 610–618. Leibniz IPF/Fraunhofer IVV; Petrofer Chemie가 오염·세정제를 제공하고 KLN Ultraschall AG 산업 테스트실에서 복잡 부품 세정 시험 수행. 공개 전문: https://publica-rest.fraunhofer.de/server/api/core/bitstreams/d5da1942-26a2-4bde-b1bf-5246e67b6140/content .

원문의 Table 1(p.614)에서 초기 관측값 대비 잔류율 %의 일부를 전사한다. n.m.은 미측정. ±는 보고된 시편 표준편차이지 개별 기기 교정 U나 신뢰구간이 아니다. 타원편광 측정은 각 시점 6개 시편, 표면 4점. FC=Feroclean N-AR. 표의 웨이퍼는 Si/Al 기재이며 3D 공정과 동일 온도·주파수라고 가정하지 않는다.

| 오염 및 FC 농도·측정법 | 0 s | 30 s | 120 s | 300 s |
|---|---:|---:|---:|---:|
| AC-S8, 1%, 타원편광 | 100 | n.m. | 56.5 ± 11.8 | 42.2 ± 1.4 |
| AC-S8, 2%, 타원편광 | 100 | n.m. | n.m. | 0 ± 0.3 |
| DY-S8, 2%, 타원편광 | 100 | 40.9 ± 7.7 | 0 ± 0.2 | 0 ± 0.0 |
| DY-S8, 2%, 형광 | 100 | n.m. | 0 ± 0.1 | n.m. |
| Isotect, 2%, 형광 | 100 | n.m. | 5.6 ± 4.5 | n.m. |

원문 §2.6은 SE402 및 Alpha-SE 타원편광 장비, 70° 입사, 미지 고분자 굴절률 1.50 가정 등을 설명한다. 거친 소재에서 타원편광 두께 추정이 어려워 형광 측정을 이용했으며, 웨이퍼의 얇은 세정된 막은 형광 검출에도 제약이 있었다. 기기별 교정 불확도 및 정량한계, 각 개별 시편의 모든 시간별 절대 질량·원시 측정값: not found. 표의 0은 보고된 숫자이며 진정한 물리적 완전 무오염을 의미하지 않는다.

위 표로부터 계산할 수 있는 **국소 유효계수**:

$$k_{\rm eff}(t_1,t_2)=-\ln(R_2/R_1)/(t_2-t_1).$$

R_1, R_2는 동일 관측방법의 초기 대비 잔류 분율(0~1), 시간은 s. m_infty=0이고 양의 측정값일 때만 적용. 초기막 두께나 질량이 균일하고 관측이 해당 부하에 비례한다고 전제한 겉보기 계산이다. 원 저자가 이 k를 보고한 것이 아니며 ±값을 대입한 범위는 ±1 SD 민감도이지 계수의 신뢰구간이 아니다.

| 조합 및 시간 구간 | 유도 k_eff [s⁻¹] | 해석 |
|---|---:|---|
| DY-S8 2% FC, 타원편광 0–30 s | 0.0298 | R=0.409; R=0.332~0.486 대입 시 0.0240~0.0368 |
| AC-S8 1% FC, 타원편광 0–120 s | 0.00476 | R=0.565 |
| AC-S8 1% FC, 타원편광 120–300 s | 0.00162 | R=0.422/0.565; 초기 구간과 다름 |
| AC-S8 1% FC, 타원편광 0–300 s | 0.00288 | 시간평균에 가까운 계수 |
| Isotect 2% FC, 형광 0–120 s | 0.0240 | 신호 잔류 0.056 기준; 질량 상수가 아님 |

모든 계산 근거: Höhne et al., Table 1, 위 URL. 서로 다른 오염·농도·측정방법의 값을 묶어 보편 제거계수 범위를 만들지 않는다. 0으로 보고된 표 값에 ln(0)을 적용하지 않는다. 상한·하한을 계산하려면 검출한계와 실제 censoring 규칙이 필요하다.

같은 초기 30 s 계수로 DY-S8을 120 s까지 예측하면 R_hat=(0.409)^4≈0.0280 (2.80%)인데, 보고 관측은 0±0.2%. 이는 1차식이 해당 초기 계수로 전체 시간 구간을 재현한다고 가정할 수 없음을 보여주는 공개 자료에 대한 사후 확인이며, 원 실험의 독립 블라인드 검증이 아니다. AC-S8의 120~300 s 속도 감소도 단일 계수 가정을 점검하게 한다. 허용오차·검출한계가 미확정이므로 이 수치만으로 엔진 정식 합격/불합격을 선언하지 않는다.

### 3.4 산업 장치에 옮길 때 실패하는 영역

동 연구 §2.5, §3.3, Fig. 5–7 (p.615–617)의 복잡 부품: 100×100×40 mm 분할 가능한 시험체, 조립 상태로 세정, KLN 혼합 초음파 58/132 kHz, 2 wt% FC, 시작 35 °C에서 약 40 °C까지 상승. 60, 90, 120, 150, 180, 210, 600 s 관측. 작은 M3·M5 나사구멍에서는 실제 Isotect와 DY-S8의 초기 부착 양상이 달라 세정 곡선도 달랐고, 계단 구멍에서는 차이가 상대적으로 작았다. 세정 후 물 헹굼·건조가 있었으나 실제 물량 및 각 시점별 온도 곡선, 음향 출력: not found. https://publica-rest.fraunhofer.de/server/api/core/bitstreams/d5da1942-26a2-4bde-b1bf-5246e67b6140/content .

| 영역 이탈 | 엔진 판정(제안) | 근거 |
|---|---|---|
| 같은 기재라도 실제 가공유와 형광 모사 오염이 다름 | soil_id 교체, 재보정 | Höhne 2026 Fig. 6–7, 위 공개 전문 |
| 막이 거칠기·나사홈·접합부에 갇힘 | ROI별 모델; 평균 적합만으로 형상 예측 승인 금지 | 동일 연구 Fig. 5–7 |
| 액막이 충분히 교환되지 않거나 헹굼 탱크 단락흐름 | EPA 완전 혼합 설계식 적용 중지, tracer로 ε 측정 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1009WH6.TXT |
| 약품 농도·온도·운전시간이 TDS 범위를 이탈 | recipe_out_of_range; 일반화 금지 | https://datasheets.tdx.henkel.com/BONDERITE-C-AK-338-en_GL.pdf |
| 형광성 오일과 비형광성 오염이 혼재 | RFU로 전체 m_o 추정하지 않음 | https://www.sita-messtechnik.de/download/BA_CleanoSpector_V2.1_ENG_REV14_A5.pdf |
| 표면 활성화나 계면활성제 잔류로 θ가 변함 | 유막 상태와 별도 관측 및 활성화 상태 | https://www.sanyo-si.com/hubfs/pdf/report/kruss_report/kruss-ar286-en.pdf ; https://www.kruss-scientific.com/files/kruss-ar301-en.pdf |
| 후속 코팅·경화 또는 기재를 변경 | 동일 wetting-to-adhesion 변환 중지 | https://www.kruss-scientific.com/files/kruss-ar301-en.pdf ; https://www.iso.org/standard/76041.html |

실제 배터리 집전체(Al/Cu 포일), 전극 코팅, 실링 부품, 용접 전 세정의 공통 잔류 m_o 합격치, 실효 제거계수 및 헹굼용수량: not found. 위 강판 알칼리 레시피를 배터리 활성 소재에 그대로 쓰지 않는다.

## 4. (d) 공개 표면에너지·접착 대응 시편과 원자료 위치

### 4.1 강판 세정의 벤더 공정 최적화 사례: AR286

Maria Mihailova, Daniel Frese (October 2018), KRÜSS Application Report AR286, “Determine how clean surfaces are: Quickly and on the go — Optimizing residence times in cleaning baths.” PDF 공개본: https://www.sanyo-si.com/hubfs/pdf/report/kruss_report/kruss-ar286-en.pdf ; 벤더 HTML: https://pceu.kruss-scientific.com/en/know-how/application-reports/ar286-determine-how-clean-surfaces-are-quickly-and-on-the-go .

- Elma Elmasonic S10H 초음파 욕조, 보고서 표기 주파수 50/60 kHz, 3% Mucasol 용액. 3%의 질량/부피 분모 명확한 설명, 실제 온도·유량·초기 유막 질량: not found.
- 세정 시간 0, 10, 60, 120, 300, 600 s. 각 4개 강판, 시험액별·판별 방울 5개(2 µL), MSA로 OWRK SFE를 계산했다.
- Fig. 3(p.2)에 총 SFE·극성·분산 성분과 표준편차. 10 s에도 변화, 120 s 부근에서 관측 SFE 최대에 도달한 사례이다.
- Fig. 4(p.2)의 자동화 절차에는 극성 성분 >30 mN/m라는 예시 선별 기준을 설정한다. 이것은 해당 벤더 사례의 현장 설정 예이지 국제 표준의 합격치나 해당 도막의 접착 검증 결과가 아니다.

위 자료는 젖음 관측을 이용한 사이클타임 선정 사례로 적합하다. 하지만 동일 강판 세정 시간별 절대 잔류 질량, 접착시험 결과, 개별 방울 각도 및 보정 계수, 측정기 교정 불확도는 not found. Fig. 3 점들의 정확한 수치 표는 not found이며 스크린샷 조회 실패로 디지타이징하지 않았다. 이 데이터만으로 k_o나 접착강도 계수를 보정하지 않는다.

### 4.2 코팅 공급사·계측기·플라스마 장비사의 공동 사례: AR301

Andrew Mellor (KRÜSS), Petra Della Valentina (BYK), Dennis Winkler (Plasmatreat), May 2025, KRÜSS Application Report AR301, “Moving Beyond Cross Hatch: The Stood-Up Drop Technique as a New Route to Assess Coating Adhesion.” https://www.kruss-scientific.com/files/kruss-ar301-en.pdf .

실무 대응 조건: 코팅 전 DSA100 계열에서 물방울 젖음 2 µL와 후퇴 직후 0.4 µL의 각도를 비교, BYK 도료, ISO 2409:2020에 따른 격자 시험, 주요 실험의 경화 48 h. 플라스마는 FG5001S/PCU-M 및 RD1004 회전 노즐을 사용하고 노출 수준을 변경했다. 주요 결과의 원문 위치: Fig. 3–4 (p.3), Fig. 5–6 (p.4), Table 1 (p.4–5).

| 코팅·기재 대응 처리군 | 젖음각 회귀 R² | 후퇴 직후 각 회귀 R² |
|---|---:|---:|
| Setal 1715, 강재/아연도금강/Al/Q-panel Al | 0.074 | 0.846 |
| Setal 1715, PA/PMMA/ABS/PP | 0.680 | 0.941 |
| 1K 수계, 플라스마 PET | 0.806 | 0.977 |
| 1K 수계, 플라스마 PA | 0.977 | 0.854 |
| 2K 수계, 플라스마 PP | 0.816 | 0.980 |
| 2K 수계, 플라스마 PA | 0.981 | 0.978 |
| Melamine clearcoat, polyester+BYK-SILCLEAN 3700 | 0.850 | 0.997 |

표의 수치는 AR301 Table 1의 부분 전사다. R²는 원문 선형 적합의 적합도이며 모델 예측 오차나 새로운 부품에 대한 적중률이 아니다. 예컨대 Setal 1715 금속 처리군은 ISO 등급 1(Al, Zn-steel), 2(N-steel, Q-panel Al) 두 종류의 등급만 관측한 경우다. 1K 수계 PA에서는 젖음각의 적합도가 오히려 더 높다. 저자 소속상 제품 이해관계가 있는 공급사 자체 비교이고 독립 시험기관의 재현 결과: not found.

이 자료는 코팅 전 물 접촉각과 같은 기재·처리 조건의 코팅 후 ISO 2409 결과를 연결하므로 현장 품질 예측 방법을 선별하는 증거가 된다. 하지만 두 액체 이상으로 구한 SFE 자체, 유막 질량·세정 시간·헹굼 물량, 개별 쿠폰 매칭 ID, 교정 U, 모든 원시 좌표는 not found. 플라스마의 절대 파워·노출시간·거리별 수치표 역시 not found. 따라서 AR301만으로 원래 질문의 초기 잔류량→에너지→MPa를 한 번에 검증할 수 없다. 벤더가 비파괴 선별의 대체 가능성을 제안하더라도 ISO 2409 자체는 접착력의 절대 측정법이 아니며, 당사 고객 승인 시험을 삭제할 근거로 쓰지 않는다. https://www.iso.org/standard/76041.html .

### 4.3 산업용 대형 복합재 공구에서 SFE와 pull-off를 비교한 공개 자료

Philipp Sauerbier, James Anderson, Douglas J. Gardner (2018), “Surface Preparation and Treatment for Large-Scale 3D-Printed Composite Tooling Coating Adhesion,” Coatings 8(12), 457. DOE/Oak Ridge 지원의 해양 산업용 복합재 공구 코팅 적용 연구. https://doi.org/10.3390/coatings8120457 ; https://www.mdpi.com/2079-6412/8/12/457 .

이 자료는 일반 동역학 논문을 추가 수집하려는 목적이 아니라 실제 산업 도료·시험 장비를 적용한 대응 쿠폰의 예로 채택한다. 공개 원문 §2–3, Fig. 1–2에 표면에너지, Fig. 3–5에 pull-off의 처리군별 박스플롯. 시편은 PP/PLA/SMA 및 충전재 배합, 세정·샌딩·프라이머·플라스마 처리. SFE는 플라스마 후 1 h 이내에 측정했고, 실용 도료 Duratec 707-002를 분사한 뒤 DeFelsko PosiTest AT-M의 20 mm 돌리로 ASTM D4541-02/ISO 4624 기반 시험을 시행했다. 본문에 PP의 표면에너지 약 35 mN/m(세정 조건) 및 미처리 PP pull-off 평균 0.23 MPa, 샌딩 PLA 평균 1.16 MPa가 기술되어 있다. 이 숫자는 동일한 개별 쿠폰의 대응 원자료라고 주장하지 않는다. 별도 처리군 및 측정 단위를 보존해야 한다.

품질 검토: 본문 일부 pull-off 수치에 mN/m가 붙은 단위 오류가 있으므로 그 값은 원래 그림 및 저자 원자료를 재확인하기 전까지 계수 피팅에 넣지 않는다. 일부 SMA의 응집파괴는 계면 접착 측정에 유효하지 않다고 그림에서 구별한다. 해당 논문의 장비 모델은 확인되지만 실험 당시 교정성적서, 개별 쿠폰 단위 SFE–MPa 매칭 원시표 및 초기 유막 면밀도·신수량은 not found. 현재 PosiTest AT 제조사 사양(20 mm 범위 ±1% full scale)을 참고할 수 있지만 2018년 개별 장비의 교정 결과로 소급 대체할 수 없다. https://www.defelsko.com/positest-at .

### 4.4 금속 가공유 세정/접착의 공정 사례 후보(부분 확인)

Carlos Rodríguez-Villanueva, Noemí Encinas, Juana Abenojar, Miguel A. Martínez (2013), “Assessment of atmospheric plasma treatment cleaning effect on steel surfaces,” Surface & Coatings Technology 236, 450–456, https://doi.org/10.1016/j.surfcoat.2013.10.036 ; 기관 서지: https://researchportal.uc3m.es/display/act418415 ; 출판사: https://www.sciencedirect.com/science/article/abs/pii/S0257897213009705 .

가공 윤활유가 있는 강재에서 대기압 공기 플라스마 처리, 질량 측정, 접촉각, FTIR, XPS 및 pull-off를 함께 사용한 공정형 사례이다. 출판사 공개 결론에 1 m/min의 조건에서 질량 손실 >90%라는 관측이 있으나 플라스마 이동속도이며 습식 세정의 제거시간 상수가 아니다. Table 2 접촉각 관련 발췌를 확인했지만 모든 원시 테이블·접착 그림의 정확한 값과 실험 장비의 불확도, 절대 초기량: not found. 원자료 확보 전까지 정량 검증 데이터가 아니라 산업 공정 사례 후보로 분류한다.

### 4.5 데이터셋의 증거 수준과 채택 목적

| 데이터셋 | 공개 원문 위치 | 직접 확인된 연결 | 결손 / 채택 |
|---|---|---|---|
| Höhne 2026, 산업 초음파 세정 | Table 1, Fig. 5–7 | 시간–잔류 두께/형광 비율 및 복잡 형상 | SFE와 실제 후속 도막 접착은 not found; 잔류 모델의 조건부 보정/형상 반례 |
| KRÜSS AR286 | Fig. 3–4 | 시간–OWRK SFE 및 선별 설정 | 초기 mg/m²와 접착은 not found; 젖음 관측 검증 후보 |
| AR301 KRÜSS/BYK/Plasmatreat | Fig. 3–6, Table 1 | 코팅 전 물 각도–경화 후 격자 등급 | SFE·질량·교정·개별 매칭 원시자료 not found; 순서형 선별 근거 |
| Sauerbier et al. 2018 | Fig. 1–2, Fig. 3–5 | 동일 처리군 SFE–pull-off | 개별 쿠폰 매칭/교정/초기량 not found; 실용 도료 사례·반례 |
| Rodríguez-Villanueva et al. 2013 | 출판사 초록/부분 본문, 기관 서지, Table 2 일부 | 윤활유 질량 제거–표면 분석–pull-off | 원시 숫자·불확도 일부 not found; 원문 확보 우선 |

출처 순서대로: https://publica-rest.fraunhofer.de/server/api/core/bitstreams/d5da1942-26a2-4bde-b1bf-5246e67b6140/content ; https://www.sanyo-si.com/hubfs/pdf/report/kruss_report/kruss-ar286-en.pdf ; https://www.kruss-scientific.com/files/kruss-ar301-en.pdf ; https://doi.org/10.3390/coatings8120457 ; https://doi.org/10.1016/j.surfcoat.2013.10.036 .

**완전하게 대응하는 공개 원시자료의 판정:** 초기 질량·세정액 농도·시간·헹굼량·동일 쿠폰군 SFE·후속 접착 MPa·기기 교정 불확도·시편별 원시 측정값이 모두 공개된 산업 데이터셋은 not found. 위 자료는 각각의 하위 모델을 점검하는 자료이며 서로 다른 출처의 행을 합쳐 하나의 훈련 데이터로 만들어서는 안 된다.

## 5. (e) 사전 허용오차를 명시하는 검증 케이스

### 5.1 공개 자료 재현 P1 — Fraunhofer Table 1

사후 검토용으로 공개 숫자를 사용한다. 데이터 분할을 실제 새로운 블라인드 실험과 구별한다.

| 계약 | 정의 |
|---|---|
| 입력 | Si/Al 웨이퍼의 DY-S8, 2% FC, Table 1의 초기 잔류 1, 30 s 잔류 0.409를 보정에만 사용; 실제 세정 장치 상세 이력과 헹굼량 중 미보고 값은 not found |
| 고정식 | m_infty=0인 단일 지수, k=−ln(0.409)/30=0.0298 s⁻¹ |
| 예측 관측 | 120 s의 타원편광 기반 정규화 잔류율 100×(0.409)^4≈2.80% |
| 평가 관측 | Table 1, 120 s에서 0±0.2% |
| 오차 | 예측−관측 평균 +2.80 percentage points; 0에 대한 상대 %오차는 정의하지 않음 |
| 상태 | 이미 공개 결과를 열람한 사후 재현. 신규 독립 홀드아웃, 사전 계약에 따른 합격 여부, 실제 절대 mg/m² 오차: not found |

출처: https://publica-rest.fraunhofer.de/server/api/core/bitstreams/d5da1942-26a2-4bde-b1bf-5246e67b6140/content . 동일 값으로 계수를 다시 맞춘 후 120 s 성능을 독립 검증이라고 주장하지 않는다. 후속 홀드아웃은 새로운 쿠폰 로트와 보관된 결과를 필요로 한다.

### 5.2 신규 독립 홀드아웃 P2 — 금속 분사 세정·헹굼·코팅

아래는 현장 실행을 위한 사전 등록 제안이며 수치 설정·계수·허용오차 예시는 문헌에서 검증된 조업 레시피나 고객 요구치가 아니다. Henkel C-AK 338의 공개 TDS에 있는 강재 운전창 안에서 예시점을 선택했지만 실제 조업은 공급사, 안전·설비·재료 적합성 및 고객 도료 사양 검토 후 승인해야 한다. 근거: https://datasheets.tdx.henkel.com/BONDERITE-C-AK-338-en_GL.pdf . 세정 후 헹굼 설계 참고: https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1009WH6.TXT .

| 사전 등록 항목 | P2의 제안 입력·관측 이력 |
|---|---|
| 보정과 검증 분리 | 앞선 실험에서 다른 쿠폰/오일·세정제 로트의 계수 및 검증 범위를 동결. 재료·오염종을 변경하는 외삽은 별도 시험. 검증 로트 결과는 독립 평가자가 보관 |
| 시편 | 단면 마스킹된 강재 0.0100 m²; 동일 표면 마감, 각각 명시된 가공유 로트. 초기 목표 m_0=100 mg/m²(1.00 mg/쿠폰 계산). 실제 초기량은 자매 쿠폰으로 측정 |
| 0–15 s | C-AK 338 강재용 분사, 65 °C, free alkali 12 points 예시; 실제 압력·노즐·유량·욕조 오염을 보정 범위 안에서 고정·계측 |
| 15–20 s | 배액, 질량차로 v_d 측정; 기존 욕조에 반환/다음 단계로 반송 구분 |
| 20–40 s | 신수 분사 헹굼 20 s, 예시 1.5 L/min, 실제 적산 V_f=0.50 L 목표, 온도 60 °C 예시. 측정 유량 이력 저장. 용수량 및 온도는 P2 설계값이지 TDS 보증값 아님 |
| 40–100 s | 지정 건조 프로파일; 표면 수분 및 온도 기록, 실험실 동일 환경 |
| 100–160 s | 지정 운반·밀폐 대기, 비접촉 홀드아웃 및 취급 재오염 분기군을 별도로 보관 |
| 필수 출력 | 15, 40, 160 s의 NVR 기반 잔류 mg/m², 용해성 잔류 mg/m², 160 s의 물/지정 액체 접촉각 및 OWRK SFE mJ/m², 지정 위치별 RFU |
| 후속 코팅 | 고객이 사전에 지정한 도료·두께·경화조건 고정, 동일 로트 자매 쿠폰의 ISO 2409 등급 및/또는 pull-off MPa와 파괴 위치 |
| 반복 | 시작안으로 관측별 독립 쿠폰 5개 이상, 보정 실험의 산포와 허용오차로 실제 표본수 확정. 동일 쿠폰의 다섯 물방울을 독립 다섯 제품으로 세지 않음 |

수치 예시(검증 코드의 입력/출력 점검을 위한 임의 파라미터이며 실측이 아님): k=0.08 s⁻¹, m_infty=5 mg/m², 초기 100 mg/m²로 가정하면 15 s 후 m_hat=5+95 exp(−1.2)≈33.61 mg/m². 헹굼 및 대기 동안 유기막 제거와 재침착이 없다는 단순 예에서는 40, 160 s도 33.61 mg/m²다. 실제 P2에서는 보정에서 얻은 각 단계 계수를 사용하며 이 예시값을 초기 레시피 기본값으로 저장하지 않는다. 면적당 신수 목표는 0.50/0.0100=50 L/m²이며, 이는 설정상 계산값이다. 용해성 잔류는 측정 C_final과 v_d에 대해 m_s_hat=v_d C_final/A로 예측한다. SFE와 MPa는 별도 보정이 없는 동안 not found로 반환한다.

P2 결과의 실제 계수, 예측 정확도, 승인 여부: not found (실험 미실시). 별도 수분/전환피막/플라스마를 P2에 임의 추가하지 않는다. 활성화가 있는 라인은 활성화 세정의 독립 검증을 추가한다.

### 5.3 판정 계약과 계측 불확도(사전 등록)

ILAC G8:09/2019, Guidelines on Decision Rules and Statements of Conformity는 ISO/IEC 17025:2017 실험실의 적합성 진술에서 판정 규칙을 다룬다. ILAC G17:01/2021은 시험 불확도 보고 지침이다. https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://ilac.org/publications-and-resources/publications-list/ . ISO 14253-1:2017은 GPS 수량값에 대한 사양 부근의 불확도를 고려하는 규칙을 다루며, 코팅용 표준 허용치가 아니라 판정 계약의 참고로만 사용한다. https://www.iso.org/standard/70137.html .

사전 고정할 항목: (i) 품질 부서가 관리하는 실제 잔류/접착 허용 규격과 판정 위험, (ii) 그 결정에 필요한 시뮬레이션 오차 예산 T_y, (iii) 사용 기기·교정·시편 내 및 시편 간 반복, (iv) 실제 독립 관측 개수와 결측/파괴모드 처리, (v) 예측과 측정의 불확도, (vi) 범위 이탈시 판정, (vii) 홀드아웃 데이터 해시와 레시피/계수 버전. 품질 허용치 S와 모델 오차 허용치 T는 별개다.

$$e_i=\hat y_i-y_i,\quad
{\rm bias}=\frac{\sum e_i}{n},\quad
{\rm MAE}=\frac{\sum|e_i|}{n},\quad
{\rm RMSE}=\sqrt{\frac{\sum e_i^2}{n}}.$$

n은 사전에 정의된 독립 시편 또는 시점별 시편 평균의 개수. y와 e의 단위는 잔류량 mg/m², RFU, 각도 °, SFE mJ/m², 접착 MPa, 또는 정규화 잔류 pp 중 각각 독립적으로 보고한다. 순서형 ISO 2409에는 등급 간 거리의 물리적 등가성을 가정하지 않고 혼동행렬, 기준 초과를 합격으로 예측한 비율 및 분모(실제 불합격 건수)를 별도 계산한다.

$$u_e^2=u_{\hat y}^2+u_y^2-2\,{\rm cov}(\hat y,y),\qquad U_e=k_{\rm cov}u_e.$$

모든 u와 U는 관측량과 동일 단위, k_cov는 포함인자. 독립이면 공분산 0. GUM 근거: https://doi.org/10.59161/JCGM100-2008E . 개별 모델 오차에 대한 보수적 예시 규칙(제안): |e|+U_e≤T이면 해당 검증점 합격, |e|−U_e>T이면 불합격, 그 사이는 불확정. U는 계측기 분해능 그 자체가 아니다.

예시로 구매자와 공정 책임자가 잔류 오차 예산을 5 mg/m²로 명시했다면, T_m=5 mg/m²를 결과 공개 전에 동결한다. 이는 임의 계약 예시이지 ASTM이나 Henkel 수치가 아니다. 그때 U_e가 2 mg/m²라면 |e|≤3 mg/m²만 명확한 합격이 되는 계산이다. 기기의 불확도가 너무 커 판정이 불가능하면 측정 개선 또는 새 승인 계약이 필요하다. 젖음·접착의 실제 제품 합격치, 필요한 검증 오차 예산 및 사전 수락오차: not found; 고객 도면·품질·도료 사양으로 지정해야 한다. 사후 결과에 맞춰 T를 변경하지 않는다.

## 6. 현장 운영 모델과 학술 모델 사이의 차이 및 도입 계획

학술적으로 정교한 유막 전단 모델을 가지고 있어도 현장의 레시피 TDS가 제공하는 입력만으로 모든 물성을 확정할 수는 없다. 반대로 현장 선별의 합격/불합격만을 시뮬레이터의 물리 상태로 두면 물·세정제·시간을 바꿨을 때의 실제 잔류량을 보존하는 모델이 없다. 아래 구조는 양쪽을 연결하기 위한 제안이다.

| 구분 | 현장 근거 | TAKT 변경 |
|---|---|---|
| 제품 TDS | C-AK 338처럼 운영 시간, 온도, 적정 포인트, 욕조 관리 지정 | 세정액 ID별 레시피 창과 분석법. 제거 k는 별도 보정 |
| 장비 공유 상태 | EPA의 역류조, drag-out, 전도도 제어 | 욕조/헹굼 탱크 농도, 액량, 배출/보충 및 오일 축적이 다음 부품에 영향 |
| 국부 검사 | SITA 3D 실링 홈 검사; Fraunhofer 나사구멍 | CAD face_role → ROI별 면밀도와 실제 계측 위치 |
| 빠른 품질 선별 | KRÜSS AR286 SFE 체류시간, AR301 후퇴각 | 직접 질량과 광학 신호를 별도 보정; 선별 상태와 제품 품질 상태 분리 |
| 고객 승인 | ISO 2409/4624와 ASTM D3359/D4541 | 도포·경화 후 별도 판정, 파괴모드 및 등급 방향 보존 |

출처: https://datasheets.tdx.henkel.com/BONDERITE-C-AK-338-en_GL.pdf ; https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1009WH6.TXT ; https://www.sita-messtechnik.de/en/products/sita-fluoscan-3d ; https://publica-rest.fraunhofer.de/server/api/core/bitstreams/d5da1942-26a2-4bde-b1bf-5246e67b6140/content ; https://www.sanyo-si.com/hubfs/pdf/report/kruss_report/kruss-ar286-en.pdf ; https://www.kruss-scientific.com/files/kruss-ar301-en.pdf ; https://www.iso.org/standard/76041.html ; https://www.iso.org/standard/83350.html ; https://store.astm.org/standards/d3359 ; https://store.astm.org/standards/d4541 .

권장 데이터 계약(모두 제안):
- SurfaceState: part_id, material_id, face/ROI, area_m2, oil_mg_m2, soluble_mg_m2, particle_counts_by_size, activation_state, last_clean_time, last_contact.
- BathState: bath_id, volume_L, chemistry_product, tds_revision, free_alkali_points, bath_oil_mg, dissolved_species_mg_L, flow_history, dump/makeup/filtration ledger.
- RinseState: tank volumes, arrangement, dragout_L_per_part, fresh_L, circulated_L, conductivity, tracer_exchange_factor, retained_liquid_L.
- Calibration: k_s_inv, equilibrium_mg_m2, a_RFU_per_mg_m2, fit covariance, measurement conditions, material/soil key, evidence_url, data_kind(measured/fitted/assumed/not_found), applicability.
- Observation: sensor_id, method/edition, ROI, raw_value/unit, denominator, replicate_id, calibration_date, uncertainty, limit_of_quantification, censor_flag.
- CoatingResult: coating_and_cure_id, thickness, ISO2409_class 또는 ASTM_D3359_rating, pull_off_MPa, failure_mode, accepted_by, validation_revision.
- Utility ledger: freshwater_L, recirculation_L, chemical makeup_kg, energy_J, disposal_L. 이 항목들의 측정값이 잔류 오염 질량과 일관된 물리 경계로 연결되는지 검사한다.

저장·복원 시 단순히 부품 세정률만 복원하지 않고 공유 탱크의 액량/농도, 잔여 시간 및 밸브 상태를 같이 복원해야 한다(제안). 단일 구간 업데이트와 같은 설정으로 여러 물리 소구간을 나눈 결과가 일치하는지, 비음수 농도 및 질량 수지를 확인한다. 유효범위 밖의 레버 조작은 일반화된 모델의 자동 추천 대상에서 제외하고 별도 계측 요구로 반환한다. 이 계산 체크는 수치 검증이지 실물 정확도 검증이 아니다.

도입 순서: (1) 질량 상태와 세정·헹굼·반송액 장부 및 레시피 창, (2) Fraunhofer Table 1의 공개 재현과 국부 ROI 상태, (3) 현장용 RFU·각도 보정 및 P2 독립 검증, (4) 제품별 접착 품질 검증, (5) 검증이 확보된 영역에서만 용수·시간·에너지 최적화. 이 순서와 데이터 계약은 사용자 요청의 공통 물리 엔진을 위해 선택한 설계 제안이며 현재 엔진에 구현되어 있다고 주장하지 않는다.

## 7. 최종 판정 및 우리 사례에 바뀌는 점 → 출처

채택: 계측 가능한 단계별 유기막·용해성 잔류 모델, 공용 탱크 상태와 유틸리티 장부, 현장 계측의 관측 함수, 제품별 규격과 시험 판정 분리. 조건부 채택: 논문 Table 1로 유도한 겉보기 계수, 특정 센서의 RFU와 실측 질량의 관계, 후퇴각–격자 등급 상관관계. 보류: 모든 업종에 공통인 제거계수·합격치·젖음각→접착 MPa 변환, 상용 벤더의 선별기만으로 기존 파괴검사를 대체하는 승인, 완전한 공개 matched-coupon 데이터와 독립 블라인드 합격 주장. 미확인 사항은 not found로 유지한다.

| 우리 사례에 바뀌는 점 | 출처 URL(지원 범위) |
|---|---|
| 입자 표준 합격을 유막 제거 성공으로 쓰지 않는다 | https://www.iso.org/standard/70267.html ; https://webshop.vda.de/QMC/en/volume-191_2026_englisch |
| SP1 육안 청정도, 화학 오염 계측, 제품 접착 승인 각각 별도 | https://protect-perform.ampp.org/surface-prep-standards-a-quick-summary/ ; https://www.iso.org/standard/76891.html ; https://www.iso.org/standard/76041.html |
| 레시피를 화학 제품·기재별로 버전 관리, TDS 시간창과 k 분리 | https://datasheets.tdx.henkel.com/BONDERITE-C-AK-338-en_GL.pdf ; https://dm.henkel-dam.com/is/content/henkel/AgCon_Solutions.pdf |
| 신수·순환수·drag-out·욕조 노화를 분리하고 역류 탱크 모델 추가 | https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=P1009WH6.TXT |
| 평균 세정률 대신 나사홈·실링 홈·계단 구멍별 ROI; 모사 오염/실제 오염 구분 | https://publica-rest.fraunhofer.de/server/api/core/bitstreams/d5da1942-26a2-4bde-b1bf-5246e67b6140/content ; https://www.sita-messtechnik.de/en/products/sita-fluoscan-3d |
| RFU를 mg/m²와 구별하고 센서별 교정·검출한계 관리 | https://www.sita-messtechnik.de/download/BA_CleanoSpector_V2.1_ENG_REV14_A5.pdf |
| 시간별 SFE plateau는 세정 종료 후보이지 잔류 0의 증명 아님 | https://www.sanyo-si.com/hubfs/pdf/report/kruss_report/kruss-ar286-en.pdf |
| 단일 접촉각 대신 측정 이력 및 후퇴각을 선택적으로 기록 | https://www.kruss-scientific.com/files/kruss-ar301-en.pdf ; https://www.ifam.fraunhofer.de/en/technologies/wettability-of-surfaces-for-secure-adhesion.html |
| 도막 격자 등급과 MPa를 분리하고 응집파괴·기기 full-scale 사양 반영 | https://www.iso.org/standard/76041.html ; https://store.astm.org/standards/d3359 ; https://www.defelsko.com/positest-at ; https://doi.org/10.3390/coatings8120457 |
| 공개 보정 후보의 k는 국소 겉보기 계수, 0 관측은 검출한계 미확인 | https://publica-rest.fraunhofer.de/server/api/core/bitstreams/d5da1942-26a2-4bde-b1bf-5246e67b6140/content |
| 별도 홀드아웃 및 사전 오차 예산·불확도·판정계약을 필수화 | https://ilac.org/latest_ilac_news/revised-ilac-g8-published/ ; https://ilac.org/publications-and-resources/publications-list/ ; https://www.iso.org/standard/70137.html ; https://doi.org/10.59161/JCGM100-2008E |
