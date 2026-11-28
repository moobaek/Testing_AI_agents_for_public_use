---
id: S111-webgpt
question_id: S111
domain: semiconductor-processes
source: webgpt
title: 평탄화 제거율과 슬러리 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CMP 행의 공정 모델·실측 연결 한계
---
# S111 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# S111 연구보고서 — 웨이퍼 CMP 제거량 및 슬러리 사용량의 이산시간 축약 물리모델

조사 기준일: 2026-11-28. 대상: 제조 시뮬레이터의 단위공정 물리 검증 라이브러리. 일반 웹 검색으로 원논문, 대학 학위논문, 공정 절차서, 공식 표준의 공개 범위, 공개 경진대회 자료를 교차 확인했다. Deep Research는 사용하지 않았다.

## 0. 결론 및 채택 판정

**채택 권고: 재료별 Preston 제거율 × 슬러리 공급 제한 함수 + 웨이퍼별 유량 적분.** 일차 구현은 blanket wafer의 평균 막 두께에 적용한다. 공간 균일도가 필요하면 동일식을 반경별 또는 면적 격자별로 적용하고, 압력과 상대속도 및 슬러리 공급 분포를 별도로 입력한다. 유량 변경에 따른 응답 지연을 검증할 경우 신선 슬러리 가용도를 하나의 상태변수로 추가한다.

이 권고는 Preston 관계가 일반적인 첫 근사라는 근거(University of Utah Nanofab, 2010, CMP System SOP §7: https://www.nanofab.utah.edu/assets/svn/__svn__/public/documents/Microfab-Planarization/CMP/cmpSOPv1.pdf), 슬러리 부족 시 제거가 제한되는 실험(Kopanski, 2005, MIT 석사논문: https://dspace.mit.edu/entities/publication/eecc877d-f094-4d68-93e3-30c1c9206d2c), 신선 슬러리 전달 및 혼합의 영향(Bahr et al., 2017, Micromachines: https://doi.org/10.3390/mi8060170), 공급 전환의 시간 응답(Cho et al., 2022, Applied Sciences: https://doi.org/10.3390/app12094339)에 기반한 **본 보고서의 구현 제안**이다. 하나의 보편적 표준 방정식이라고 주장하지 않는다.

| 판단 대상 | 판정 | 이유 및 근거 |
|---|---|---|
| 압력×상대속도에 대한 국소 제거율 | 조건부 채택 | 기존 경험식. https://doi.org/10.1007/s40544-013-0035-x |
| 시간 적분에 의한 제거 두께와 공급 슬러리 부피 | 채택 | 정의 및 물질수지에 따른 계산. https://files.core.ac.uk/download/pdf/4397691.pdf ; https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-liquid-flow |
| 공급 부족에서 증가하고 충분한 공급에서 포화하는 함수 | 조건부 채택 | 포화 또는 평탄 응답 관찰, 고유량에서 감소하는 반례도 존재. https://doi.org/10.1088/1674-4926/34/12/126001 ; https://doi.org/10.1149/1.1758818 |
| 모든 막·패드·유량에서 동일 Preston 계수 | 기각 | 재료·소모품·화학·압력·속도에 의존. https://doi.org/10.3390/lubricants12020063 |
| 실제 두께 맵까지 독립 검증 완료 | 보류 | 압력 및 유량 변화와 짝지어진 2차원 원시 맵, 계측 불확도, 독립 검증을 모두 충족하는 공개 세트: not found |
| 공개 실측값으로 검증한 공장 전체 CMP 정확도 | 보류 | 본 조사에서는 시뮬레이터 실행 및 블라인드 결과 대조를 수행하지 않았다. |

### 0.1 조사 분류 규칙

- [확립] 정의, 보존관계, 표준 공개 범위 또는 특정 실험에서 실제 보고된 결과. 실험 결과의 확립은 그 실험 조건에 한정된다.
- [관행] 장비·공정 문헌에 등장하는 실무 접근법이며, 보편적 법칙 또는 모든 제조사의 규격이라는 뜻은 아니다.
- [조건부/논쟁] 문헌 간 상이한 응답 또는 기작 해석, 일반화되지 않은 경험식.
- [제안] 본 연구의 시뮬레이터 설계, 식별·시험·판정 절차. 출처는 설계의 근거이며 제안식 자체가 해당 논문에 실려 있다는 뜻은 아니다.
- not found: 이번 일반 웹 조사에서 요청 수준의 공개 근거를 찾지 못함. 세상에 존재하지 않는다는 주장이 아니다.

### 0.2 전제와 범위

회전식(face-down rotary) 단일 웨이퍼 CMP, 한 종류의 노출 막, 고정된 막/슬러리/패드/컨디셔닝 레시피를 첫 대상이라고 가정한다. CMP 헤드의 설정 압력과 실제 표면 압력은 구분한다. 제안은 TAKT의 특정 소스 코드 수정이 아니라 공정 어댑터 설계이며 물리시간을 초 단위로 관리하는 것으로 가정한다. 내부 프로젝트 설명에는 CMP가 기존 12단계 대표 맵에 명시되지 않으므로, 본 보고서는 새로운 공정 프로파일의 추가 제안으로 취급한다. 현장 레시피 값, 합격 한계, 웨이퍼 지름, 공정 스텝의 실제 위치는 제공받지 않았으므로 임의 확정하지 않는다.

## 1. (a) 공정 경계 및 계측

### 1.1 경계

[관행] CMP에서는 패드, 상대운동, 하중 및 슬러리의 조합으로 표면을 제거한다. 화학적 표면 변성과 기계적 제거의 결합이 막 종류와 공정에 따라 달라진다. 근거: Dewen Zhao, Xinchun Lu (2013), Chemical mechanical polishing: Theory and experiment, Friction 1(4), 306–326, https://doi.org/10.1007/s40544-013-0035-x ; Kassapa Gamagedara, Dipankar Roy (2024), Experimental Strategies for Studying Tribo-Electrochemical Aspects of Chemical–Mechanical Planarization, Lubricants 12(2), 63, https://doi.org/10.3390/lubricants12020063 .

[제안] 공정 경계는 wafer load → pad 접촉 → 실제 연마 → endpoint/overpolish → 접촉 해제 → wafer unload로 정한다. 준비·패드 예비 공급·rinse·conditioning의 시간 및 소비량은 별도 이벤트로 기록하고, 동일 스테이션에서 일어나더라도 연마 시간과 혼동하지 않는다. 후세정은 별 공정으로 연결한다. 장비 물리와 제품 이동의 경계를 구분하면 막 두께가 변화하지 않는 시간에 슬러리만 소비되는 것도 계산 가능하다. 절차 참고: University of Utah Nanofab (2010), Strasbaugh 6EC SOP §§6–13, https://www.nanofab.utah.edu/assets/svn/__svn__/public/documents/Microfab-Planarization/CMP/cmpSOPv1.pdf ; Bahr et al. (2017), https://doi.org/10.3390/mi8060170 .

### 1.2 입력·출력 계측 계약

| 물리량 | 기호 및 단위 | 계측·저장 권고 | 출처 |
|---|---|---|---|
| 웨이퍼 반지름 및 nominal area | Rw [m], Aw=πRw² [m²] | 지름 실측 또는 웨이퍼 규격과 측정 제외 영역을 기록. | https://files.core.ac.uk/download/pdf/4397691.pdf (Kopanski Ch.5) |
| 평균 압력 | P [Pa] | 순 하중 F [N]을 교정된 로드셀로 얻고 해당 nominal area로 나눔. 공압 설정값, 링 하중, 영점, 실제 힘을 별도 필드로 저장. | https://doi.org/10.3390/lubricants12020063 ; https://jingangyi.rutgers.edu/pdfs/IEEE_SM_2003.pdf |
| 국소 유효 접촉압 | pj [Pa] | 존 압력→막/패드 접촉 전달함수 또는 압력 분포 측정으로 식별. 공급 공압을 그대로 국소 접촉압으로 사용하지 말 것. | https://www.sciencedirect.com/science/article/abs/pii/S0007850622001032 ; https://doi.org/10.1109/TSM.2003.818987 |
| 회전 및 이동 | np,nw [rpm], ωp,ωw [rad/s], d(t) [m] | 엔코더/제어기 로그의 실속도, 방향, 두 회전축 오프셋, head sweep의 시간 이력. | https://files.core.ac.uk/download/pdf/4397691.pdf (Ch.2,5) |
| 슬러리 공급 유량 | Q [m³/s] 또는 q [mL/min] | 노즐에서 교정된 유량계 또는 시간별 채취 질량/밀도. 레시피 명령과 실측 구분, 여러 노즐 합산. | https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-liquid-flow ; https://doi.org/10.3390/mi8060170 |
| 공급 조성 | slurry_id, 밀도 ρs [kg/m³], 고형분 질량분율 cs [-], pH, T [K] | 배치번호, 혼합/희석 전후 조성, 노즐 위치, 측정 온도 및 패드 상태. | https://doi.org/10.1016/S0040-6090(98)00896-7 ; https://doi.org/10.1149/1.1758818 |
| 시간 | t [s], χ(t) [-] | 접촉·회전·공급의 각 on/off 시각을 공통 시간축에 기록. χ는 기계 연마 활성 표시. 전체 설비 점유시간과 다름. | https://www.nanofab.utah.edu/assets/svn/__svn__/public/documents/Microfab-Planarization/CMP/cmpSOPv1.pdf |
| 막 두께 | hpre,j,hpost,j [nm] | 같은 웨이퍼·동일 좌표·동일 광학모델로 전후 측정. 산화막의 경우 타원편광계/반사율계. 금속은 해당 막 스택에 적합한 검증 계측법 또는 질량차. | https://store-us.semi.org/products/mf057600-semi-mf576-test-method-for-measurement-of-insulator-thickness-and-refractive-index-on-silicon-substrates-by-ellipsometry ; https://doi.org/10.3390/app12094339 ; https://files.core.ac.uk/download/pdf/4397691.pdf |
| 검증 출력 | D̄ [nm/wafer], MRR [nm/min], B [mL/wafer], WIWNU [%] | wafer_id, stage, 좌표, edge exclusion, 반복수, 계측불확도, raw 파일 식별자 저장. | https://doi.org/10.1109/TSM.2003.818987 ; https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf |

표의 계측·저장 방법 중 장비 로그 결합과 데이터 구조는 설계 제안이다. 계측기 형식별 현장 허용오차는 not found. 하중계 정확도와 유량계 정확도를 논문의 설정값 자릿수로 추정하지 않는다.

[확립/정의] P=F/Aw는 nominal pressure이다. 미세 접촉점의 실제 접촉 면적과 nominal area를 혼동하면 계수가 바뀐다. 고체와 유체가 부담하는 하중을 분리하는 모델에서는 고체 접촉압을 별도 정의한다. 실측 또는 추정 방식과 면적 기준을 명시해야 한다. 관련 접촉모델: D. G. Thakurta, C. L. Borst, D. W. Schwendeman, R. J. Gutmann, W. N. Gill (2000), Thin Solid Films, https://doi.org/10.1016/S0040-6090(00)00748-3 ; Gamagedara & Roy (2024), https://doi.org/10.3390/lubricants12020063 .

### 1.3 속도: rpm을 그대로 Preston의 V로 사용하지 않는다

[확립/운동학] 패드 중심 Cp, 웨이퍼 중심 Cw, 웨이퍼 위 위치 x를 동일 좌표계에 둔다. 평면 강체 회전의 속도차를 쓰면:

$$
v(x,t)=\left\|\omega_p(t)\hat z\times(x-C_p)-\{\dot C_w(t)+\omega_w(t)\hat z\times(x-C_w)\}\right\|.
$$

$$
\omega_i=2\pi n_i/60,\qquad d=\|C_w-C_p\|.
$$

여기서 v [m/s], n [rev/min], ω [rad/s], x,Cp,Cw [m], 중심 이동속도 dCw/dt [m/s]. 각속도는 회전 방향에 따라 부호를 갖는다. 두 축이 고정되고 동일 방향·동일 각속도이면 v=|ω|d로 위치에 무관하다. 이 단순화는 Kopanski의 §5.4 식 (5.12)과 일치한다. https://files.core.ac.uk/download/pdf/4397691.pdf .

웨이퍼를 분할한 경우 평균 상대속도보다 평균 압력×속도 곱을 직접 계산한다. 균일하지 않은 경우 일반적으로 평균(Pv)와 평균(P)×평균(v)는 다르다. 이 점은 수학적 정의이며 국소 Preston식에 적용한 것이다. https://doi.org/10.1007/s40544-013-0035-x .

### 1.4 제거량과 슬러리 사용량

[확립/정의] 각 측정점 j의 제거량 Dj=hpre,j−hpost,j [nm]. 실제 연마 시간 Tp [s]이면:

$$
\overline D=\sum_{j=1}^{N}w_jD_j,\quad \sum_jw_j=1,\qquad \overline{MRR}=60\overline D/T_p\ [\mathrm{nm/min}].
$$

wj는 면적 가중 또는 실측 프로토콜 가중(무차원). 균일 면적격자는 wj=1/N. 면적이 다른 환형 격자는 wj=Aj/ΣAj. 논문이 단순 측정점 평균을 쓰면 모델도 해당 위치에 샘플하여 동일한 평균을 비교한다. 전체 물리적 제거 체적과 측정점 평균은 같은 면적 정의일 때에만 직접 비교할 수 있다. 참고: Kopanski (2005), Eq.5.10–5.12, https://files.core.ac.uk/download/pdf/4397691.pdf ; Yi et al. (2003), https://doi.org/10.1109/TSM.2003.818987 .

$$
\Delta V_{\rm film}=\sum_j A_jD_j10^{-9}\ [\mathrm{m^3}],\quad \Delta m_{\rm film}=\rho_f\Delta V_{\rm film}\ [\mathrm{kg}].
$$

단일 균일 재료를 전제한 관계이다. ρf [kg/m³]는 막 밀도이며 질량차 검증에는 해당 막의 독립 밀도값을 사용한다. 혼합 재료가 제거되면 성분별로 계산한다. 근거: Kopanski (2005), Eq.5.10, https://files.core.ac.uk/download/pdf/4397691.pdf .

$$
B_{\rm dispensed}[\mathrm{mL/wafer}]=\int_{t_0}^{t_1} q(t)/60\,dt,\quad B_{\rm polish}=\int \chi(t)q(t)/60\,dt.
$$

q [mL/min], t [s]. 이는 노즐에서 공급된 총 슬러리 양이다. 준비 공급·연마·후속 flushing 중 슬러리 사용을 분리한다. 공유 노즐이면 실측한 총량을 배부 규칙과 함께 기록하고 개별 웨이퍼에 중복 계상하지 않는다. 소비량은 공급량 자체이지 접촉부를 통과한 비율과 곱한 양이 아니다. 신선 슬러리 이용률 η를 별도 계측하면 유효 유량 Qeff=ηQ로 계산할 수 있으나 비용 장부는 총 Q를 쓴다. 근거: Philipossian & Mitchell (2003), MRS Symposium, https://doi.org/10.1557/PROC-767-F1.4 ; Bahr et al. (2017), https://doi.org/10.3390/mi8060170 .

[제안] q의 독립 측정은 수집된 슬러리 질량 변화 Δms를 밀도 ρs와 채취시간 Δt로 나눈다. SI에서 Q=Δms/(ρsΔt). 여러 유량 setpoint 및 펌프 기동/정지에 대해 반복하고 저울·시간·밀도·증발·펄스의 오차를 포함한다. NIST의 액체 유량 교정 원리를 적용하되 NIST 물 유량 표준의 성능 숫자를 현장 슬러리 센서의 정확도라고 쓰지 않는다. https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-liquid-flow ; https://doi.org/10.6028/NIST.SP.250-98 .

### 1.5 균일도 지표와 측정 불확도

[관행] Yi, Sheng, Xu (2003), IEEE Transactions on Semiconductor Manufacturing 16(4), 609–620, DOI https://doi.org/10.1109/TSM.2003.818987 ; 저자 공개 본문 https://jingangyi.rutgers.edu/pdfs/IEEE_SM_2003.pdf 는 표준편차/평균과 최대·최소 범위 지표를 구분한다.

$$
s_D=\sqrt{\frac{\sum_{j=1}^{N}(D_j-\bar D)^2}{N-1}},\quad WIWNU_{\rm SD}=100s_D/\bar D.
$$

$$
WIWNU_{\rm range}=100(D_{\max}-D_{\min})/(2\bar D).
$$

같은 연마시간인 경우 D 대신 MRR로 계산해도 같은 비율이다. 여기서는 동일 가중 측정점 표본표준편차 정의를 채택한다. 면적 가중을 쓸 경우 모집단 가중분산으로 별도 명명한다. N은 실제 포함점 수, 평균 D̄가 0이거나 유효 점 수가 부족한 경우 지표는 undefined로 표시한다. 반경 방향 선 프로파일과 2차원 맵을 혼동하지 않는다.

[확립] NIST TN 1297, Appendix A 및 §§5–7에 따라 측정량의 차이 불확도는 다음과 같다.

$$
u^2(D_j)=u^2(h_{{pre},j})+u^2(h_{{post},j})-2\operatorname{cov}(h_{{pre},j},h_{{post},j}).
$$

$$
u_c^2(y)=\nabla f^\top\Sigma\nabla f,\quad U=k_u u_c.
$$

u [nm 또는 해당 측정량 단위], Σ는 입력 공분산, k_u는 coverage factor. 전후 계측의 상관을 모를 때 단순 독립 가정은 가정임을 표시한다. 여러 점을 평균할 때 공통 계측 바이어스가 1/√N로 줄어든다고 가정하지 않는다. 출처: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .

## 2. (b) 표준 문헌, 지배식, 슬러리 부족의 포화 모델

### 2.1 기본 Preston 식

F. W. Preston (1927), The Theory and Design of Plate Glass Polishing Machines, Journal of the Society of Glass Technology 11, 214–256(국립국회도서관 서지; 학회 판매 목록 끝 페이지 표기는 257로 차이), https://ndlsearch.ndl.go.jp/en/books/R100000136-I1572824500899733760 ; https://sgt.org/store/viewproduct.aspx?id=15737409 . 원논문 전문 무료 공개본은 not found. 원래 유리 연마에 관한 역사적 출처이지 반도체 전 재료의 실험 검증이 아니다.

[관행/확립된 경험식] 현재 CMP에 사용하는 식은 Utah Nanofab SOP §7과 Zhao & Lu (2013)의 문헌 검토를 근거로 다음과 같이 정의한다.

$$
r_j(t)=-dh_j/dt=K_{P,j}p_j(t)v_j(t).
$$

r [m/s], h [m], Kp [Pa⁻¹=m²/N], p [Pa], v [m/s]. 제거량은 양의 부호로 정의한다. Kp는 해당 재료/슬러리/패드/상태에서의 유효 경험 계수이지 독립적인 보편 물성치가 아니다. 출처: https://www.nanofab.utah.edu/assets/svn/__svn__/public/documents/Microfab-Planarization/CMP/cmpSOPv1.pdf ; https://doi.org/10.1007/s40544-013-0035-x ; https://doi.org/10.3390/lubricants12020063 .

실무 단위 변환은 다음과 같다(단위 정의로부터 산출).

$$
MRR[\mathrm{nm/min}]=60\cdot10^9K_P P[\mathrm{Pa}]V[\mathrm{m/s}].
$$

1 Å=0.1 nm, 1 psi≈6.895 kPa, 1 mL/min=10⁻⁶/60 m³/s. 따라서 rpm 단위의 Preston 계수를 Pa⁻¹로 옮기려면 패드·웨이퍼 회전축 및 운동학이 필요하다.

### 2.2 슬러리 공급 부족: 제안하는 최소 포화식

[확립/조건부] Kopanski의 Cu 실험은 낮은 공급 유량에서 제거율이 증가하고 더 높은 유량에서는 감소하는 형태를 보여준다. Wang 등의 300 mm Cu DOE에서는 유량 증가에 따른 평균 제거율의 추가 개선이 작았다. Bahr 등의 산화막 실험에서는 같은 총유량에서 노즐 배치와 신선 슬러리의 재혼합 정도에 따라 제거율이 달라졌다. 출처: https://files.core.ac.uk/download/pdf/4397691.pdf ; https://doi.org/10.1088/1674-4926/34/12/126001 ; https://doi.org/10.3390/mi8060170 .

[제안 M1] 고유량 감소나 강한 화학적 제거가 나타나지 않는, 별도 검증된 범위에서만 사용한다.

$$
r_j=\chi K_{P,\infty,j}p_jv_j f(Q_{\mathrm{eff},j}),\qquad f(Q_e)=\frac{Q_e}{Q_e+Q_{50}}.
$$

Qe 및 Q50은 같은 유량 단위 [m³/s 또는 mL/min]. Q50>0은 f=0.5인 유효 공급 유량. Kp,∞ [Pa⁻¹]는 동일 레시피의 충분한 공급 조건에서의 점근값. f [-]는 공급 제한 보정. χ∈{0,1}는 연마 활성 상태. Qe=0이면 기계적 제거의 이 항은 0이지만, 실제 남은 액체·무슬러리 마찰·화학 용해가 반드시 0이라는 뜻은 아니다. 잔류 공급은 아래 동적 모델이 담당한다. 이 유리함수는 본 보고서의 축약 모델이며, 해당 논문들이 동일 식이나 동일 Q50을 입증했다는 주장이 아니다.

비교할 더 단순한 대안(제안 M1b):

$$
f(Q_e)=\min(1,Q_e/Q_s),\quad Q_s>0.
$$

Qs [유량 단위]는 포화 시작점이다. 데이터가 적으면 설명 가능한 구간선형 또는 측정점 사이의 단조 보간이 유리하다. Q50이나 Qs는 웨이퍼 크기, 노즐 위치, 패드 홈, 회전 및 슬러리 조성에 따라 다시 식별한다. 독립적으로 계측된 보편적 Q50, Qs 범위: not found. 문헌의 최적 유량 또는 COF의 포화 시간은 각각 이 계수와 다른 물리량이다.

유량계가 측정하는 총 공급 Q와 접촉부에 도달하는 Qe의 관계는 Qe=ηQ로 단순화할 수 있다. η [-]는 접촉부로 유입되는 슬러리 유량/총 공급 유량이며 독립 tracer 시험으로 식별할 후보이다. 공간 분할 시 유효 유량을 격자별로 중복 배정하지 않고 유입 분포 또는 정규화된 가용도 가중치로 표현한다. η가 독립 측정되지 않았다면 총 유량 q에 대해 f(q;q50,apparent)를 직접 맞추고 η와 q50을 동시에 추정하지 않는다. 유량-제거율만으로는 두 계수가 식별 불가능하기 때문이다. 근거: https://doi.org/10.1557/PROC-767-F1.4 ; https://doi.org/10.3390/mi8060170 .

### 2.3 유량 이력 및 슬러리 교체 지연

[제안 M2] 짧은 단계 또는 유량 전환에는 가용도 a(t)∈[0,1]를 추가한다.

$$
da/dt=(f(Q_e)-a)/\tau,\quad r=\chi K_{P,\infty}pv a.
$$

τ [s]는 응답 시간상수, a는 정상 공급을 기준으로 한 상대 가용도이며 실제 슬러리 농도라고 단정하지 않는다. 독립 형광 tracer 또는 fresh slurry fraction 자료로 응답을 식별하고, COF를 대리 계측으로 사용한다면 COF와 제거율의 관계도 별도로 확인한다.

정상상태 입력이 일정한 작은 시간 구간 Δt [s]에서 정확한 해는:

$$
a_{n+1}=f_n+(a_n-f_n)e^{-\Delta t/\tau}
$$

$$
I_{a,n}=\int_{t_n}^{t_{n+1}}a(t)\,dt=f_n\Delta t+(a_n-f_n)\tau(1-e^{-\Delta t/\tau}).
$$

$$
\delta D_n=K_{P,\infty}p_nv_nI_{a,n}\quad [\mathrm{m}].
$$

이것은 제안한 일차 ODE의 해이며 출판된 CMP 지배식의 전재가 아니다. 이 방식은 입력이 구간 상수일 때 단순 Euler 적분보다 가용도 범위를 보존하고, Δt가 응답 시간보다 커도 구간 평균 가용도를 계산한다. 실제 이벤트 시각에서 시간구간을 잘라 p,v,Q,χ가 바뀌는 구간을 각각 적분한다.

근거: Cho, Liu, Jeon, Lee, Bae, Hong, Kim, Kim (2022), Applied Sciences 12(9), 4339, https://doi.org/10.3390/app12094339 , Fig.7–8, 12와 Table 4는 fresh slurry 응답과 COF의 전환을 연구했다. 이 연구에서 SST(정상화 판정 시각)는 τ 그 자체가 아니다. 단순 step 응답에서 97% 도달 시각을 t97이라 정의할 때에만 τ=t97/[-ln(0.03)]이다. 실제 COF 기준과 가용도 상태가 동일하다는 독립 검증은 not found.

### 2.4 보존 기반 대안 M2b

[제안] 좀 더 물리적인 인터페이스 모델이 필요하고 유효 액체 체적을 계측할 수 있다면, 일정 Veff [m³]의 잘 혼합된 접촉 구역에 신선분율 c [-]를 두고 다음 물질수지로 표현할 수 있다.

$$
V_e\,dc/dt=Q_e(c_{in}-c)-\lambda V_e c.
$$

cin [-]은 유입 신선분율, λ [s⁻¹]는 유효 반응·소진 계수. 고정 공급에서

$$
c_{ss}=\frac{Q_e c_{in}}{Q_e+\lambda V_e},\qquad \tau=\frac{1}{Q_e/V_e+\lambda}.
$$

cin=1일 때 Q50=λVe에 해당한다. 이는 완전혼합·일차 손실이라는 가정에서 도출한 후보식이다. 실제 패드의 비혼합, 역혼합, 유체막 압력 및 국소 접촉은 더 복잡할 수 있다. 독립 Ve와 λ의 공개 계수 범위: not found. tracer·실효 체적·반응 손실을 각각 계측할 수 없으면 M2보다 우선 채택하지 않는다. 근거: Kopanski (2005), Ch.3–4, https://files.core.ac.uk/download/pdf/4397691.pdf ; Bahr et al. (2017), https://doi.org/10.3390/mi8060170 ; Rosales-Yeomans, Lee, Suzuki, Philipossian (2012), Thin Solid Films 520(6), 2224–2232, https://doi.org/10.1016/j.tsf.2011.08.029 .

### 2.5 비 Preston 및 고유량 반례

| 문헌 및 조건 | 실제 보고 결과 | 모델 대응 |
|---|---|---|
| W. Tseng, Y.-L. Wang (1997), Journal of The Electrochemical Society 144(2), L15–L17. 열산화막. https://doi.org/10.1149/1.1837417 | 압력의 5/6승과 속도의 1/2승 의존성을 보고. | P,V를 독립적으로 변화시키고 지수 모델과 원 Preston 비교. |
| Q. Luo, S. Ramarajan, S. V. Babu (1998), Thin Solid Films 335, 160–167. Cu, 알루미나 슬러리. https://doi.org/10.1016/S0040-6090(98)00896-7 | 단순 Preston으로 충분하지 않으며 추가 속도항과 화학항이 개선. | 필요할 때 r=(Kp p+B)v+rc. |
| Z. Li, L. Borucki, I. Koshiyama, A. Philipossian (2004), J. Electrochem. Soc. 151(7), G482–G487. https://doi.org/10.1149/1.1758818 | 특정 Cu 조건에서 같은 Pv라도 p,v 조합에 따라 다르며 유량 증가가 냉각으로 제거율을 낮춤. | 온도 독립 계측 및 열/반응 항 필요. |
| Leo Chau-Kuang Liau, Keng-Min Lin (2023), Microelectronics Reliability 146, 115021. https://doi.org/10.1016/j.microrel.2023.115021 | W CMP에서 기계항은 유량 증가로 포화, 화학항은 고유량에서 냉각으로 감소. | 기계항과 화학항을 분리. |
| Kopanski (2005), MIT S.M. thesis, Fig.5.2 및 Table B.3. https://files.core.ac.uk/download/pdf/4397691.pdf | 공급 부족 구간과 최적점 이후 감소를 같은 실험에서 관찰. | 단조 포화식을 고유량에 외삽 금지. |

[제안] 확장 모델은 충분한 독립 실험이 있는 경우에만 사용한다. 예를 들어

$$
r=r_* (p/p_*)^\alpha(v/v_*)^\beta f(Q_e)+r_c(T,C).
$$

r*,rc [m/s], p* [Pa], v* [m/s]는 기준값, α,β [-], C는 화학 조성 벡터. Luo식의 B는 무차원(속도항을 곱하면 [m/s]), rc는 [m/s]이다. α=β=1, rc=0이면 원 Preston형으로 환원된다. 화학항은 침지 시험과 기계 연마 시험의 차이로 조사하지만, 정적 식각률이 항상 동적 화학항과 같다고 가정하지 않는다(Luo et al.). 유량·온도·압력의 상호작용이 크면 단일 f(Q)로 분리하는 가정도 기각한다.

## 3. (c) 공개 계수 및 측정 조건, 운전 범위

### 3.1 가장 재현성이 높은 수치 자료: Kopanski (2005)

Krzysztof D. Kopanski (2005), Analysis of Slurry Flow in Chemical-Mechanical Polishing, MIT Department of Mechanical Engineering, S.M. thesis. 공식 저장소 https://dspace.mit.edu/entities/publication/eecc877d-f094-4d68-93e3-30c1c9206d2c ; 공개 본문 https://files.core.ac.uk/download/pdf/4397691.pdf .

**데이터 위치**: 인쇄 p.87 Table 5.2, p.88 Eq.5.9–5.12, p.89 Fig.5.2, pp.90–91 해석, p.106 Appendix B Table B.3. 분석 방식은 blanket Cu의 연마 전후 질량차를 이용한 평균 제거 체적 및 평균 Preston 계수의 계산이다. 전후 공간 두께 맵은 아니다.

측정 조건: nominal 100 mm wafer, Rodel IC1400 동심 홈 패드, Cabot ICUE 5001 슬러리와 30% 과산화수소 용액을 부피 기준 10% 첨가, 명목 압력 14 kPa, 중심 거리 약 88.9 mm, 대부분 4분 연마(3 mL/min 행 5분). Table B.3에는 두 각속도 8.37 rad/s, Fig.5.2는 v≈0.75 m/s라고 적혀 있으나 Table 5.2에는 7.8 rad/s로 표시된다. 이 불일치는 해결되지 않았다. 아래 계산은 Fig.5.2의 0.75 m/s를 우선 사용한다. 이 선택은 계수 환산에 영향을 주므로 명시적으로 보관한다. 원본 표 OCR의 지수 표기 또한 깨져 있어 SI 환산은 직접 재계산했다.

| 공급 q (mL/min) | 연마 시간 (min) | 제거 체적 (mm³; Table B.3) | 평균 제거 두께 (nm; 계산) | 유효 Kp (10⁻¹³ Pa⁻¹; 계산) | 공급량 (mL; 계산) |
|---:|---:|---:|---:|---:|---:|
| 0 | 4 | 0.01 | 1.3 | 0.005 | 0 |
| 3 | 5 | 1.82 | 231.7 | 0.74 | 15 |
| 7 | 4 | 2.13 | 271.2 | 1.08 | 28 |
| 12 | 4 | 3.61 | 459.6 | 1.82 | 48 |
| 15 | 4 | 2.77 | 352.7 | 1.40 | 60 |
| 15 | 4 | 3.40 | 432.9 | 1.72 | 60 |
| 15 | 4 | 3.31 | 421.4 | 1.67 | 60 |
| 20 | 4 | 4.55 | 579.3 | 2.30 | 80 |
| 30 | 4 | 3.93 | 500.4 | 1.99 | 120 |
| 45 | 4 | 2.34 | 297.9 | 1.18 | 180 |

표 전체 출처(실측 제거 체적·유량·시간): https://files.core.ac.uk/download/pdf/4397691.pdf#page=106 . D, Kp, 공급량은 본 보고서 계산이며 논문의 별도 독립 측정값이 아니다. 반올림된 입력을 사용했다. 계산 가정:

$$
A=\pi(50\ {\rm mm})^2=7853.98\ \mathrm{mm^2},
\quad D[\mathrm{nm}]=10^6\Delta V[\mathrm{mm^3}]/A[\mathrm{mm^2}],
$$

$$
K_{P,app}=\frac{D\,10^{-9}}{60t_{\min}\,(14000)(0.75)},\qquad B=q t_{\min}.
$$

해석(해당 실험에 한정):

- 양의 공급 조건에서 유효 Kp 약 0.74×10⁻¹³–2.30×10⁻¹³ Pa⁻¹. 유량을 포함하여 역산한 apparent Kp이며, 포화 상태 Kp,∞의 독립 측정 범위가 아니다.
- 20 mL/min은 시험된 점에서 최고 제거량/시간이며, 보편적인 Qs나 최적점의 정밀 추정값이 아니다. 30 및 45 mL/min에서 제거량 감소. 12와 15의 차이에서도 산포 및 단조성의 한계가 보인다.
- 15 mL/min 세 반복의 평균 제거량 약 402.3 nm, 표본 표준편차 약 43.4 nm(표의 반올림된 체적으로부터 산출). 이것은 공정+계측 반복 산포이지 저울 불확도 자체가 아니다.
- 0 mL/min 행을 정확한 건식 마모의 증거로 보지 않는다. 남은 액체·저울 오차·막 이외 질량변화 가능성을 배제하는 자료는 not found.
- 계측기 교정성적서, 질량 전후의 공분산, 유량 센서의 불확도, 실제 압력 이력, 계측 시간 이력, 웨이퍼마다 공간 맵: not found. 따라서 이 세트는 정적 평균 제거의 탐색적 실측 근거이며 검증 완료 표시는 금지한다.

### 3.2 다른 문헌과 비교: 단위 및 전이 가능성

| 파라미터/연구 | 보고 수치 및 실험 조건 | 증거 성격/제한 | 출처 URL |
|---|---|---|---|
| Cu Preston 계수 | 금속 Cu 등의 전형적 예 약 10⁻⁷ MPa⁻¹ = 10⁻¹³ Pa⁻¹ | Gamagedara & Roy (2024) 종설. 정확한 재료/패드별 원시 데이터는 아래 별도 실험을 사용. | https://doi.org/10.3390/lubricants12020063 |
| 산화막 Preston 계수 | 약 10⁻⁸–10⁻⁶ MPa⁻¹ = 10⁻¹⁴–10⁻¹² Pa⁻¹ | 동일 종설의 문헌 범위, 공통 레시피 규격 아님. 모든 개별 원논문의 교정·불확도: not found. | https://doi.org/10.3390/lubricants12020063 |
| Cu 독립 실험의 apparent Kp | Luo et al. (1998): 48 kPa, 35 rpm에 해당하는 논문 표기 16.8 m/min, 3.5 mL/s, 초기/12번째 제거율 130/200 nm/min. 이를 v=0.28 m/s로 사용하면 1.61–2.48×10⁻¹³ Pa⁻¹ | 패드 break-in에 따른 유효 역산값; 원 논문은 단순 Preston 불충분을 보고한다. 이 값은 고유 Kp가 아니다. | https://doi.org/10.1016/S0040-6090(98)00896-7 |
| 열산화막 P,V 지수 | Tseng & Wang (1997), P 4–11 psi, carrier 10,20,30,40,50 rpm, platen 20 rpm, slurry 200 sccm, 17점 두께 측정. α≈5/6, β≈1/2의 모델. | 특정 장비/열산화막의 실험, carrier rpm을 그대로 SI 상대속도로 해석 금지. | https://doi.org/10.1149/1.1837417 ; https://www.researchgate.net/publication/244684564_Re-examination_of_Pressure_and_Speed_Dependences_of_Removal_Rate_during_Chemical-Mechanical_Polishing_Processes |
| 슬러리 이용률 η | 2–22% | Ara Philipossian, Erin Mitchell (2003), MRS Proceedings 767 F1.4; 접촉부 유입 슬러리/총 공급. 압력·속도·유량·홈에 의존. 세부 개별 조합과 계측 불확도 전문: not found. | https://doi.org/10.1557/PROC-767-F1.4 |
| 300 mm blanket Cu 포화 쪽 사례 | 1.5 psi, 300 mL/min, platen/carrier 97/103 rpm, 제거율 >6452 Å/min (=645.2 nm/min), WIWNU <4% | Wang et al. (2013), J. Semicond. 34, 126001, 알칼리 Cu 슬러리와 AMAT Reflexion LK. 축간 거리와 실제 접촉압 없이 SI Kp 확정 금지. | https://doi.org/10.1088/1674-4926/34/12/126001 |
| 300 mm 산화막 공급 조건 | Bahr et al. (2017), 150 및 250 mL/min, Semi-Sperse 25를 고형분 12.5 wt%로 희석. | 노즐 방식에 따라 동일 유량도 다른 MRR. 고유량 포화점 계수는 not found. | https://doi.org/10.3390/mi8060170 |
| 산화막 슬러리 공급 전환 | Cho et al. (2022), 21 kPa, platen/head 93/87 rpm, 160 mL/min. Table 4: 100 mm 실험 SST R0 21.52 s, R32 16.06 s; CFD 20.44 s, 15.54 s. | COF 정상화에 기반한 SST이지 MRR 포화 함수의 τ가 아님. 논문 초록 R0 25.52 s와 Table 4 21.52 s 불일치. | https://doi.org/10.3390/app12094339 ; https://www.mdpi.com/2076-3417/12/9/4339 |
| 유체막 두께와 체제 | Thakurta et al. (2000), 대략 40–70 μm의 유체막을 lubrication regime으로, 더 얇은 막을 contact regime으로 모델화. | 논문별 체제 분류이지 전체 장비의 안전/실패 경계가 아니다. | https://doi.org/10.1016/S0040-6090(00)00748-3 |
| Q50, Qs, 독립 λ, Ve, τ 및 고유량 열보정 계수의 공통 수치 범위 | not found | 레시피별 측정 또는 모델 후보 간 판정 필요. | https://doi.org/10.1149/1.1758818 ; https://doi.org/10.3390/app12094339 |

Luo 수치 환산은 논문의 표기 속도를 실제 상대속도로 해석한다는 가정하의 예이다. 그 장비의 oscillation 때문에 위치별 v가 달라질 수 있으며 유효 Kp 추정에 불확도가 추가된다. Cho의 Table 4 실험 SST를 97% 응답 시각이라고 간주하는 **가정** 아래 τ 환산값은 R0 약 6.14 s, R32 약 4.58 s이다(21.52/3.5066 및 16.06/3.5066). 초록의 25.52 s를 적용하면 R0 약 7.28 s가 된다. 어느 것도 독립 실측 τ로 채택하지 않는다. 표 4와 Fig.12의 기준을 추가 원문 확인 후 사용한다.

### 3.3 운전 포락선 및 실패 경계

[제안] 레시피별 envelope의 정의는 독립 계측으로 확인한 유효 P,V,Q,T, 조성, pad age, film stack, injection geometry 및 시간 이력의 결합 범위이다. P 최소·최대와 Q 최소·최대를 단순 곱한 직육면체 전체가 검증되었다고 간주하지 않는다.

| 경계 | 판정 규칙 | 근거 |
|---|---|---|
| 스타트 및 공급 부족 | Q=0 또는 검증 하한 아래는 OUT_OF_DOMAIN/잔류 슬러리 모델. 정상상태만 쓰는 M1의 기동 예측 제한. | https://files.core.ac.uk/download/pdf/4397691.pdf ; https://doi.org/10.3390/app12094339 |
| 충분한 공급 이후 | 유량 증가 시 MRR이 감소하면 M1 단조식 기각 또는 해당 구간을 제외하고 온도/화학 확장. | https://doi.org/10.1149/1.1758818 ; https://doi.org/10.1016/j.microrel.2023.115021 |
| P,V 비선형/접촉체제 변화 | 같은 Pv의 다른 조합에서 재현성 한계 밖 차이가 나면 단일 Kp 기각. | https://doi.org/10.1149/1.1837417 ; https://doi.org/10.1016/S0040-6090(00)00748-3 |
| 패드 수명·컨디셔닝 변화 | 상태별 독립 교정, pad change/reset 이벤트. 새로운 pad와 안정화 pad를 혼합 교정하지 않음. | https://doi.org/10.1016/S0040-6090(98)00896-7 ; https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf |
| 막 경계/endpoint | 노출 재료가 바뀌면 해당 재료 모델과 selectivity로 전환; 데이터 없으면 정지하고 미검증 표시. | https://doi.org/10.1007/s40544-013-0035-x |
| 패턴/국소 형상 | blanket 모델로 dishing, erosion, 패턴 밀도, scratch, defect를 자동 예측하지 않음. | https://doi.org/10.1007/s40544-013-0035-x ; https://doi.org/10.1088/1674-4926/34/12/126001 |

공장 설비 전반에 적용 가능한 절대 P,V,Q 안전 상한, 최소 접촉압 및 허용 최대 슬러리 온도: not found. 실험 구간은 운전 안전 지시가 아니다. 첫 Cu 예의 경우 오직 해당 100 mm 조건의 3–20 mL/min 시험을 저유량 모델의 출발 근거로 삼을 수 있으며, 그 구간 전체의 단조성이나 300 mm 전이 가능성을 보증하지 않는다.

## 4. (d) 공개 데이터: 두께 맵, 하중·유량 스윕, 원표/그림 및 불확도

### 4.1 데이터 접근성 감사

요구 수준은 동일 wafer_id에서 (x,y,hpre,hpost), 하중 P(t), 상대속도 V(t), 유량 Q(t), 연마시간, 막/패드/슬러리, 계측 불확도와 반복 정보를 결합한 원시 데이터로 정의한다. 조사 결과 전체 조건을 만족한 공개 세트는 **not found**. 다음은 각기 다른 부분을 충족한다.

| 자료·저자/연도/venue | 실측 관측량 및 sweep | 데이터 위치(원표/원그림) | 장비/불확도 및 접근 | URL |
|---|---|---|---|---|
| Kopanski, 2005, MIT 석사논문 | Cu blanket 전후 질량 및 체적, 0–45 mL/min 공급 sweep, 고정 하중 | Table 5.2, Fig.5.2, Appendix B Table B.3, 인쇄 p.106 | 두께 맵 not found; 저울·유량 불확도 not found. 공개 PDF 본문 추출 확인. | https://files.core.ac.uk/download/pdf/4397691.pdf ; https://dspace.mit.edu/entities/publication/eecc877d-f094-4d68-93e3-30c1c9206d2c |
| Chenwei Wang, Suohui Ma, Yuling Liu, Rui Chen, Yang Cao, 2013, Journal of Semiconductors 34(12), 126001 | 300 mm Cu, 압력/유량에 따른 평균 MRR 및 WIWNU. 패턴 웨이퍼 시간별 step height 및 AFM | Table 1 DOE; Fig.1 하중 sweep; Fig.2 유량 sweep; Fig.3 위치별 step height/time; Fig.4 AFM | 저널 페이지에서 그림 위치와 표 및 초록 확인. 원시 x,y 전후 두께 CSV 및 계측 불확도 not found. Fig.1/2 수치 전체 직접 추출 미실시. | https://www.jos.ac.cn/article/doi/10.1088/1674-4926/34/12/126001?pageType=en ; https://doi.org/10.1088/1674-4926/34/12/126001 |
| Tseng & Wang, 1997, J. Electrochem. Soc. 144(2), L15–L17 | 열산화막 P와 carrier speed sweep, 17개 위치 전후 두께 차 평균 | Fig.1 속도 sweep, Fig.2 압력 sweep, Table I 모델 파라미터 | Nanospec. 17점 개별 전후 값·교정 불확도 not found. 원문 재게시본의 일부 공개 텍스트 확인. | https://doi.org/10.1149/1.1837417 ; https://www.researchgate.net/publication/244684564_Re-examination_of_Pressure_and_Speed_Dependences_of_Removal_Rate_during_Chemical-Mechanical_Polishing_Processes |
| Matthew Bahr, Yasa Sampurno, Ruochen Han, Ara Philipossian, 2017, Micromachines 8(6), 170 | 산화막 300 mm, 150/250 mL/min, 노즐 배치, 평균 제거율 및 형광 유동 관측 | §2, Fig.3 제거율, Fig.5 등 형광 분포 | SENTECH reflectometer, 전후 막 측정. 연구 자체에서 WIWRRNU 미측정. 형광 그림은 두께 맵이 아니다. 원시 전후 값 및 계측 불확도 not found. | https://pmc.ncbi.nlm.nih.gov/articles/PMC6189973/ ; https://www.mdpi.com/2072-666X/8/6/170 |
| Yeongkwang Cho et al., 2022, Applied Sciences 12(9), 4339 | 300 mm 산화막 전후 측정, 같은 선 위 50점. 고정 recipe, R0/R8/R32 pad groove 비교 | §3, Fig.11a 평균 MRR/NU, Fig.11b 실측 제거율 선 프로파일, Fig.12 COF, Table 4 SST | K-Mac ST5030-SL reflectometer. 50점 x,y,hpre,hpost 파일 및 계측 불확도 not found. 하중·공급 유량 자체의 sweep이 아님. | https://www.mdpi.com/2076-3417/12/9/4339 ; https://doi.org/10.3390/app12094339 |
| Jingang Yi, Ye Sheng, C. Shan Xu, 2003, IEEE TSM 16(4), 609–620 | 선형 CMP, air-bearing 압력/높이 DOE와 반경별 실측 및 예측 제거율 | Table I/IV 조건; Fig.8 실험과 모델; Fig.9 오차; Fig.10–11 프로파일; Table V | 저자 공개 PDF. Fig.11의 스윕곡선 중 모델 예측과 실제 실험 기준을 구분. 2D 원시 두께 맵 및 계측기 불확도 not found. | https://jingangyi.rutgers.edu/pdfs/IEEE_SM_2003.pdf ; https://doi.org/10.1109/TSM.2003.818987 |
| PHM Society, 2016, Annual Conference Data Challenge | 장비별 wafer-stage 센서 시계열, 압력·회전·슬러리 flow line 신호, 전후 두께에 근거한 평균 MRR 라벨 | 공식 CFP Table 1(25열), Table 2(라벨); CMP-training-ddd.csv, CMP-training-removalrate.csv, test 파일 등 | 열의 값이 비공개 상수로 scaling되어 실제 SI 계수 역산에 부적합. 맵, 센서 물리 단위/scale, 계측 불확도 not found. 공식 설명 확인, ZIP의 실제 다운로드/실행은 미수행. | https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ |
| D. Rosales-Yeomans et al., 2012, Thin Solid Films 520(6), 2224–2232 | 200 mm CMP 도구에서 압력, slurry flow, 홈 패턴에 따른 in-situ slurry film thickness | 논문 초록에서 실험 범위 확인 | UV fluorescence 기반 유체막 두께이며 웨이퍼 재료 막 두께가 아님. 전문 표/그림 및 불확도 not found. | https://doi.org/10.1016/j.tsf.2011.08.029 |

추가로 Lu, Rogers, Manno, Philipossian, Anjur, Moinpour (2004), Measurements of Slurry Film Thickness and Wafer Drag during CMP, Journal of the Electrochemical Society 151(4), G241–G247, 공개 원문 후보 https://citeseerx.ist.psu.edu/document?doi=de77e6d6642386ff3a419dfb25882206ac3fa7a3&repid=rep1&type=pdf 는 유체막과 drag 계측을 설명한다. 이 자료는 슬러리 transport 측정의 후보이지 웨이퍼 제거 두께 맵은 아니다. 본 조사에서는 전문에서 계수와 불확도를 별도 확정하지 않았다.

### 4.2 가장 가까운 공간 검증 후보의 구체적 위치

Cho et al.의 Fig.11b는 동일한 recipe에서 패드 홈 변경에 따른 선 방향 제거율 프로파일이며, Fig.11a에서 보고된 NU는 R0 4.65%, R8 2.67%, R32 1.56%이다. 수치의 공간적 분모와 표본은 원문 측정 프로토콜과 맞춰야 한다. 이 데이터로 패드 교체 효과를 비교할 수 있지만 flow sweep 및 load sweep의 2D 맵으로 재분류하지 않는다. https://www.mdpi.com/2076-3417/12/9/4339 .

Yi et al.의 Fig.8 및 Table IV는 저자들의 별도 실험에 대한 모델 대조를 제공한다. Table V의 NN/RSM maximum error 377/1000 Å/min, 표에 표시된 standard deviation 153/294 Å/min은 모델 비교 오차이며, 계측 불확도가 아니다. Fig.12의 2% metrology white noise는 시뮬레이션 가정이지 실측 장비의 인증 불확도가 아니다. Fig.11의 압력 변화 곡선 전체를 실측으로 오인하지 않는다. https://jingangyi.rutgers.edu/pdfs/IEEE_SM_2003.pdf (pp.615–618), https://doi.org/10.1109/TSM.2003.818987 .

### 4.3 표준 및 측정 추적성

[확립] SEMI MF576-0812 (Reapproved 1023), Test Method for Measurement of Insulator Thickness and Refractive Index on Silicon Substrates by Ellipsometry. 공식 스토어는 이를 현재 판으로 표시하며 단색광을 이용한 실리콘 위 절연막 두께/굴절률 측정을 설명한다. 표준 전문은 유료이며 공개 범위만 확인했다. https://store-us.semi.org/products/mf057600-semi-mf576-test-method-for-measurement-of-insulator-thickness-and-refractive-index-on-silicon-substrates-by-ellipsometry .

ASTM F576-01 (Withdrawn 2003), SEMI로 이관되었다는 공식 기록: https://store.astm.org/f0576-01.html . 따라서 폐지 ASTM 판을 현행 반도체 표준으로 인용하지 않는다.

B. J. Belzer, D. Chandler-Horowitz, D. B. Novotny, G. A. Candela, M. C. Croarkin (1988), NBS SP 260-109, SRM-2530 certification, https://doi.org/10.6028/NBS.SP.260-109 ; https://www.nist.gov/publications/standard-reference-materialspreparation-and-certification-srm-2530-ellipsometric . SiO₂-on-Si의 인증 계측 참고문헌이다. 해당 CMP 논문들의 reflectometer가 이 SRM으로 교정되었다는 증거 및 실제 논문 장비 불확도: not found. 금속막 스택에 대한 해당 장비의 직접적 적용성과 교정 결과도 not found.

[제안] 계측 불확도의 최소 구성은 (i) 막 두께 교정, (ii) 동일 wafer 재장착 반복, (iii) 좌표 매칭, (iv) 광학모델/굴절률, (v) 시간 동기화, (vi) wafer 간 공정 변동으로 분리한다. (vi)는 계측 불확도에 무조건 섞지 않고 예측 대상이 개별 웨이퍼인지 모평균인지에 따라 별도로 모델링한다. NIST TN 1297: https://www.nist.gov/pml/nist-technical-note-1297 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty .

### 4.4 데이터 추출 및 재현성 절차

[제안] 그림밖에 없는 경우 원문 DOI, 그림 번호, 실측/예측의 legend, 축 단위, edge exclusion, 디지털 판독 방법과 판독 오차를 남긴다. CSV로 제공되지 않은 점을 원시 데이터라고 명명하지 않는다. 실제 전후 맵은 wafer_id, x_mm, y_mm, h_pre_nm, h_post_nm, measurement_uncertainty_nm, valid_mask 필드로 받고 정렬 및 제외 반경을 명시한다. 시간 로그는 wafer_id, stage, t_s, force_N, p_zone_Pa, platen_rpm, carrier_rpm, offset_m, q_ml_min, temperature_K, contact_on, slurry_id, pad_id 필드를 권고한다. 불확도와 단위의 누락은 자동 결측 표식으로 유지한다.

공개 접근 한계: MIT, Rutgers, Utah PDF는 검색/열기에서 본문 추출을 확인했으나 웹 페이지 스크린샷 호출은 해당 PDF들에서 cache miss로 실패했다. PHM 공식 PDF의 Table 1–2는 스크린샷까지 확인했다. MDPI와 PMC의 일부 원문 열기는 429 또는 CAPTCHA가 발생하여 검색 색인에 공개된 해당 원문의 본문·표와 대학 서지/DOI를 교차 확인했다. 모든 원문 PDF의 시각적 확인·모든 표 수치의 직접 판독을 완료했다고 주장하지 않는다. Preston 원문 전문, 일부 유료 저널 전문, 저자 원시 파일 및 특정 계측기 교정서: not found. 따라서 상기 미확인 자료는 정량 합격의 직접 근거로 사용하지 않는다.

## 5. 계수의 독립 식별 및 모델 선택

### 5.1 최소 식별 절차

[제안] 동일 장비·재료·레시피를 고정하고 다음 시험을 분리한다. 아래는 실험 계획이며 문헌상의 범용 기준 수치를 주장하지 않는다.

1. 유량과 하중·회전·시간을 각각 독립 교정한다. 유량은 노즐 실측, 온도 및 slurry concentration을 함께 기록한다. 기계 접촉압이 정의되는 방식에 맞춰 계측한다.
2. 충분한 공급으로 판명된 범위에서 P와 V를 독립 변화시키는 교정 웨이퍼로 Kp를 구한다. Pv가 같은 두 조합을 포함해 곱 분리의 적절성을 판정한다.
3. 동일 P,V에서 유량 sweep을 하고 증가/포화/감소 구간 및 반복 산포를 확인한다. 포화가 관찰되지 않으면 Kp,∞와 Q50을 모두 식별했다고 주장하지 않는다.
4. η 및 τ를 tracer step response로 별도 측정한다. COF만 있으면 대리 측정으로 분류한다. η가 불명확할 때는 apparent q50만 유지한다.
5. 소모품 상태, 시간, 온도를 block으로 구성하고 별도의 웨이퍼를 검증에 남긴다. 같은 웨이퍼의 여러 위치를 train/test로 분할하는 것은 독립 wafer validation이 아니다.

근거: https://doi.org/10.1149/1.1837417 ; https://doi.org/10.1557/PROC-767-F1.4 ; https://doi.org/10.3390/mi8060170 ; https://doi.org/10.3390/app12094339 ; https://doi.org/10.1016/S0040-6090(98)00896-7 .

### 5.2 추정식

충분한 공급에서 측정된 개별 웨이퍼 제거량 Di [m], 각 이력의 dose Xi=∫χP(t)V(t)dt [Pa·m]를 계산한다. 영절편의 가중 최소제곱 추정은

$$
\widehat K_P=\frac{\sum_i w_i X_iD_i}{\sum_i w_i X_i^2}.
$$

여기서 wi≥0은 관측의 역분산 기반 또는 사전에 정한 동일 가중. Xi는 P와 V의 실제 이력으로 계산한다. 본 추정식은 기본 Preston 방정식에 대한 최소제곱의 대수적 해이다. 화학적 제거 offset이 유의하면 영절편 조건을 폐기하고 별도 후보를 비교한다. 독립 물성으로 측정된 Kp가 아니라 별도의 calibration wafer에서 추정한 경험 계수다. https://doi.org/10.1016/S0040-6090(98)00896-7 ; https://files.core.ac.uk/download/pdf/4397691.pdf .

M1의 f를 적합할 때 Kp와 η를 독립 확정했다면

$$
\widehat Q_{50}=\arg\min_{Q_{50}>0}\sum_i w_i\{D_i-\widehat K_P\int p_i v_i f(Q_{e,i})dt\}^2.
$$

두 계수가 함께 자유로우며 모든 Q가 Q50보다 작으면 Kp/Q50의 비만 주로 관측되므로 비식별 문제가 생긴다. Q가 충분히 큰 쪽만 실험하면 Q50이 비식별될 수 있다. 이는 제안식의 극한에서 얻는 수학적 결과이다. 불확도는 반복 wafer에 대한 추정 구간 및 예측 구간을 분리한다. https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty .

### 5.3 데이터 수준별 권고

| 레벨 | 상태와 모델 | 합격 주장 가능 범위 |
|---|---|---|
| L0 | 슬러리 총량 적분, 제거량 단위·부호·한계 검증 | 코드/계산 검증만 |
| L1 | 고정 recipe Preston, 평균 막 두께 | 별도 측정점의 평균 제거량만 |
| L2 | 레시피별 공급 함수 M1, 또는 측정표 구간 보간 | 유량 검증 구간 내 평균 제거 및 소비 |
| L3 | M2 또는 독립 transport state, 반경별 압력/가용도 | 시간 이력 및 실제 공간 계측으로 입증된 범위 |
| L4 | 막 전환, 패턴 밀도, 열/화학, 결함 및 공정 제어 | 독립 전문 검증을 통과한 기능만 |

레벨은 본 보고서가 제안하는 개발 단계다. 시뮬레이터가 L1을 실행할 수 있다는 사실과 실제 외부 실험에 합격했다는 사실은 분리한다.

## 6. (e) Held-out 검증 — 입력 이력, 예측량, 오차 단위 및 사전 판정

### 6.1 공개 표를 이용한 재현 연습 H1 (회고적, 블라인드 아님)

[제안] Kopanski Table B.3의 유량 12 mL/min, 4분 행을 holdout 대상으로 지정하는 연습이 가능하다. 다른 wafer 및 유량만 교정 세트로 사용하되, 공개 표 전체를 본 연구자가 이미 열람했으므로 이번 문서의 계산을 진정한 결과 은닉 시험이라고 부르지 않는다. 출처 https://files.core.ac.uk/download/pdf/4397691.pdf#page=106 .

입력은 blanket Cu 100 mm, 14 kPa, 동일 방향 각속도(원문 Table B.3의 8.37 rad/s), 축간 약 88.9 mm, Fig.5.2 기준 v=0.75 m/s, q=12 mL/min, nominal contact/polish 0≤t<240 s, IC1400 및 ICUE 5001 recipe. 실측 ramp/priming history는 not found이므로 일정값 가정임을 표시한다.

예측 observable: Dhat [nm/wafer], 평균 MRRhat [nm/min], Bhat=12×4=48 mL/wafer(가정된 접촉 중 공급량). 측정 두께 proxy는 Table B.3의 제거 체적/면적으로 환산한다. 슬러리 총 사용량의 독립 실측 결과는 not found이므로 Bhat의 수치 일치 검증은 별도 적산 유량계가 없으면 실행할 수 없다.

단순 비교 모델 M0: 공급 영향 없이 Kp가 일정한 모델. M1b: 저유량 구간에서 선형 증가 후 포화. 표의 포화 여부가 확실하지 않으면 7과 15 mL/min calibration 조건의 평균 MRR을 이용하는 보간 기준선을 추가한다. 구간 선택과 계수는 결과 은닉 평가 전에 동결한다. 현재 문헌 산포를 볼 때 이를 완벽한 단조 포화식의 검증 사례라고 판정하지 않는다.

### 6.2 독립 미래 실험 H2 (실제 블라인드 검증 권고)

[제안] H1과 같은 소재·장비·패드·화학 조건을 재현할 수 있다면 아래 합성 입력 스케줄을 **새 웨이퍼에 적용**하고 결과는 별도 평가자가 보관한다. 원문에 실린 기존 실험이라고 주장하지 않는다. 목적은 같은 평균 유량과 같은 총액을 가지더라도 시간 이력에 따라 제거가 달라지는지를 검사하는 것이다. 수치 선택은 Kopanski의 시험 범위 내의 예이며 해당 범위 안에서 사전 교정이 성공했다는 조건부이다.

| 시간 구간 s | nominal P kPa | v m/s | q mL/min | χ | 단계 |
|---|---:|---:|---:|---:|---|
| 0–60 | 14 | 0.75 | 7 | 1 | 공급 부족 |
| 60–180 | 14 | 0.75 | 15 | 1 | 공급 증가 |
| 180–240 | 14 | 0.75 | 12 | 1 | 공급 감소 |

초기 상태 a0는 실제 준비 절차의 tracer 측정값을 사용하고 기록한다. DIW pre-rinse 후 fresh slurry 가용도 0에서 시작한다는 가정은 독립 확인 없이는 고정하지 않는다. 공급 command 대신 시간 동기화된 실측 P,v,q를 평가 입력으로 사용하는 것이 우선이다. 비교군의 일정 유량은 같은 총 공급을 갖는 12.25 mL/min이다. 두 군의 총 공급량은 7×1+15×2+12×1=49 mL, 실제 유량이 표의 값일 때의 명목 예측이다. 원문과 같은 고정 조건 출처: https://files.core.ac.uk/download/pdf/4397691.pdf ; transient 모델 근거 https://doi.org/10.3390/app12094339 .

M1 정적 예측은 다음과 같이 완전히 명세된다:

$$
\widehat D=10^9\widehat K_{P,\infty}(14000)(0.75)\{60f(7)+120f(15)+60f(12)\}\quad\mathrm{nm}.
$$

f의 입력 단위를 mL/min으로 정했으며 η를 별도 사용할 경우 f(ηq)로 대체한다. 동적 M2는 각 구간의 Ia를 대입하고 a 상태를 전달한다. 독립 계수값이 없는 상태에서 특정 Dhat 숫자를 꾸며내지 않는다. MRRhat=Dhat/4 [nm/min], Bhat=49 mL/wafer. 비교군에도 같은 파라미터와 초기 상태를 적용한다.

H2의 실제 측정 데이터: not found(신규 실험 설계). 실제 Dhat 수치와 오차 및 합격 여부: not found(현장 교정·예측 동결·새 측정 미수행).

### 6.3 독립 공간 비교 후보 H3

[제안] Yi et al. (2003) Table IV, Fig.8은 이미 저자가 별도 조건으로 모델 비교를 한 공개 사례다. 해당 공정은 **선형 CMP**로 H1/H2 회전식과 동일 모델로 간주하지 않는다. 보고된 입력은 200 mL/min, head pressure 5 psi, belt speed 225 ft/min, head speed 20 rpm, conditioning linear/100%/5 psi/7 s per sweep, air-bearing Pb=15, Pc=50, Pd=5, Pe=10 psi, platen height=12 mil이다. Fig.8 관측량은 반경별 MRR [Å/min], Table V는 3 mm edge exclusion을 적용한다. 연마시간·raw 좌표별 전후 두께·계측 불확도: not found. 이 사례는 실제 센서 교정 및 국소 압력 전달함수가 준비됐을 때만 공간 모델의 독립 검증 후보로 쓴다. https://jingangyi.rutgers.edu/pdfs/IEEE_SM_2003.pdf#page=7 ; https://doi.org/10.1109/TSM.2003.818987 .

PHM 2016의 공개 validation/test 분할도 별도 시계열 예측 후보이다. 단, 열 scaling이 숨겨져 있으므로 해당 데이터로 물리 압력(Pa), 상대속도(m/s), 소비 부피(mL) 및 SI Kp의 정확도를 주장할 수 없다. 정규화 입력에 대한 데이터 기반 MRR 예측의 보조 시험으로만 채택한다. 공식 CFP: https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf .

### 6.4 오차와 합격 기준(결과를 보기 전에 결정)

[제안] H2에서는 독립 wafer i를 단위로 평균 제거량, 슬러리 소비량을 공동 일차 지표로 선언한다. 공간 프로파일이 필요한 경우만 별도 지표로 추가한다.

$$
e_{D,i}=\widehat D_i-D_i\ [\mathrm{nm}],\qquad e_{B,i}=\widehat B_i-B_i\ [\mathrm{mL}].
$$

$$
RMSE_D=\sqrt{\frac{1}{N_w}\sum_i e_{D,i}^2}\ [\mathrm{nm}],\quad bias_D=\frac{1}{N_w}\sum_i e_{D,i}.
$$

$$
RMSE_B=\sqrt{\frac{1}{N_w}\sum_i e_{B,i}^2}\ [\mathrm{mL}],\quad MAE_D=\frac{1}{N_w}\sum_i |e_{D,i}|.
$$

Nw는 독립 검증 웨이퍼 수이며 측정 지점 수가 아니다. 공간 비교는 사전에 정한 유효 점 Np를 사용한다.

$$
RMSE_{\rm map}=\sqrt{\frac{1}{N_p}\sum_j(\widehat D_j-D_j)^2}\ [\mathrm{nm}].
$$

WIWNU 오차는 %가 아니라 두 비율의 차이인 percentage points로 보고한다. 진짜 면적 가중 평가가 목표일 경우 사전에 wj로 정의를 대체한다. 모델 예측의 층 경계 도달 시각, 목표 두께 허용범위 등을 별도 관측량으로 정의 가능하다. 표본 평균과 불확도 결합 근거: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty ; CMP 공간 지표 사례 https://doi.org/10.1109/TSM.2003.818987 .

허용 오차의 선택은 다음과 같이 한다.

- 우선 실제 사용 목적에서 허용 가능한 두께 예측 오차 TD [nm]와 소비량 오차 TB [mL]를 공정 소유자가 지정한다. 예: 남은 허용 두께 마진과 재고 장부의 결정 단위에서 모델에게 배정할 오차를 산정. 공정별 절대 기준값은 not found. 일괄 5% 같은 사후 숫자를 채택하지 않는다.
- 교정 자료 및 반복 측정만으로 측정불확도, 입력전파, 모델 파라미터 불확도, time discretization 오차를 사전에 산정한다. 예측-관측 오차의 확장불확도 Ue=ku√(u_pred²+u_obs²−2cov(pred,obs))로 계산할 수 있다. 비독립성 및 분포를 고려해 ku와 coverage를 명시한다. NIST TN 1297 §§5,6,7: https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-5-combined-standard-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty .
- 개별 wafer 계약의 보수적 제안: |eD|+UeD≤TD 이고 |eB|+UeB≤TB이면 pass, |eD|−UeD>TD 또는 |eB|−UeB>TB이면 fail, 그 사이면 inconclusive. 이 guard band는 본 보고서의 정책 제안이며 NIST 표준이 이 합격식을 직접 규정한다는 의미는 아니다. U가 TD에 비해 너무 큰 경우에는 기준을 넓히지 말고 계측을 개선하거나 검증 불가로 판정한다.
- 모집단 평균을 예측하는 목적이라면 사전 표본 수 산정 및 목표 신뢰구간 폭, wafer-level 오차의 집계 방식, 동시 지표에 대한 다중성 정책을 계약에 포함한다. 개별 웨이퍼 예측 오차와 평균의 오차를 바꾸어 판정하지 않는다.
- 예측이 공개되기 전에 calibration set, source hash, code/model version, coeffs, 단위, 입력 시간 이력, edge mask, 오차 허용치, 불확도 결합법, 예외 규칙, 종료 조건을 잠근다. 평가자가 측정 결과를 개봉하고 비교한다. 실패한 뒤 재적합한 모델은 새로운 held-out 웨이퍼로 검증한다.

수치 예시(실제 합격 기준이 아닌 산술 검증): 만약 공정 소유자가 TD=20 nm를 부여하고 독립 오차 확장불확도 UeD=5 nm라면 관측 오차의 절대값이 15 nm 이하일 때 위 guard-band 식을 만족한다. TD와 UeD 모두 가상 값이며 문헌 실측값이 아니다. 이처럼 기준은 관측 결과가 아니라 목적과 계측 가능성에서 정한다.

## 7. 구현 계약 — 이산시간 공통 엔진 어댑터

[제안] 내부 계산 단위는 SI, 출력은 nm/wafer, nm/min, mL/wafer로 제한한다. 물리 상태와 비용 장부 상태를 독립 보관한다. 외부 simulator가 사용하는 tick의 길이가 CMP 레시피보다 크더라도 물리 단계의 이벤트와 접촉 시간을 정확히 적분한다. 이 구현은 §1–2의 운동학 및 정의에 따른 설계다. 근거: https://files.core.ac.uk/download/pdf/4397691.pdf ; https://doi.org/10.3390/app12094339 .

### 7.1 최소 상태와 이벤트

| 분류 | 저장 항목 |
|---|---|
| 웨이퍼 | wafer_id, material_layer_id, h[j] [m], Rw, area weights, initial thickness map id |
| 공정 | physical_time_s, contact_on, recipe_segment, P(t), angular velocities, offset, actual flow, temperature |
| 가용도 | a[j] 또는 a, tau, f profile id; 필요할 때만 |
| 자산 | pad_id, conditioning state, accumulated use, slurry batch id, tool_id, uncertainty model |
| 장부 | dispensed volume [m³], polishing-only volume, allocated prime volume, removed volume per material |
| 검증 | coeff_version, calibration_data_id, validated envelope, quality flag, out_of_domain_reason |

각 시간 스텝 n의 길이 Δt [s] 및 상수 입력에 대해:

$$
\delta h_{j,n}=\min\big(h_{j,n},\max(0,r_{j,n}\Delta t)\big),\quad
h_{j,n+1}=h_{j,n}-\delta h_{j,n}.
$$

동적 모델이면 rΔt 대신 §2.3의 적분량을 사용한다. 다음 막에 도달했을 경우 초과분을 무조건 버리지 않는다. 정확히 도달하는 시간을 계산하여 새로운 재료 모델로 나머지 구간을 적분하거나 해당 스텝을 중지한다. 다음 층 계수 not found이면 OUT_OF_DOMAIN.

$$
B_{n+1}=B_n+Q_n\Delta t,\qquad
V_{{removed},n+1}=V_{{removed},n}+\sum_jA_j\delta h_{j,n}.
$$

B [m³], Q [m³/s]. 공급이 진행되지만 접촉이 없으면 막 제거는 이 기계 모델에서 0이고 B는 증가한다. 후속 화학 용해 모델이 있다면 별도 항으로 연결한다.

### 7.2 회귀시험과 물리 검증의 분리

| 시험 | 입력·예상 관계 |
|---|---|
| 코드 단위·부호 | 0≤h, B는 Q≥0에서 비감소; r의 단위 m/s |
| 선형 해 | 고정 P,V,K, 충족된 공급 상태에서 D=KPVT |
| 분할 불변성 | 동일 구간 상수 입력에서 1 step과 여러 substep의 결과 일치(위 정확적분 사용 시) |
| 슬러리 장부 | 150 mL/min × 60 s =150 mL, 접촉 여부와 별도 |
| 체적 보존 | 두께 변화의 면적 적분 = 제거 체적; 밀도까지 알면 제거 질량 |
| 상태 복원 | save→restore→동일 입력에서 h, a, B 및 이벤트 타이밍 일치 |
| 외삽 방지 | 훈련되지 않은 막, pad, 온도, 유량 체제에서 OUT_OF_DOMAIN |
| 물리 판정 | 새로운 독립 웨이퍼 H2 및 실제 운전 조건에서 오차 계약 적용 |

위 테스트의 숫자 150 mL/min 및 60 s는 단위 계산을 확인하기 위한 예이며 공정 범위의 주장과 무관하다. 수치 회귀 통과를 현장 정확도 통과로 치환하지 않는다.

## 8. 조사 결손과 증거 채택 수준

| 요청 사항 | 이번 결과 |
|---|---|
| 완전한 pressure×flow factorial의 raw 2D before/after wafer maps + 시간로그 + 계측 불확도 | not found |
| 공개된 압력 및 유량 sweep의 실제 평균 제거 데이터/그림 | Wang 2013 Fig.1–2, Kopanski 2005 Table B.3 |
| 공간 제거율의 공개 그림 | Cho 2022 Fig.11b, Yi 2003 Fig.8 및 관련 그림 |
| 모든 시료의 계측기 calibration certificate/불확도 | not found |
| η의 문헌 실험 범위 | Philipossian & Mitchell 2003, 2–22%; 개별 조합의 불확도는 not found |
| 특정 recipe의 독립 Q50 또는 Qs, 별도 λ와 Ve | not found |
| 온도 및 화학까지 결합된 모든 막의 보편 계수 | not found |
| 공개 PHM 실측 신호를 SI로 복원할 scaling 정보 | not found |
| 실제 TAKT 코드의 실행 검증 및 새 held-out 판정 결과 | not found; 연구 및 검증 설계만 수행 |

전문 접근 및 근거 한계는 §4.4에 명시했다. 현장 레시피 미지정 상태에서 Cu blanket rotary를 수치 예시로 선택한 것, 단조 포화 함수와 동적 일차 가용도 상태를 후보로 선택한 것, 보수적 오차 계약을 제안한 것은 사용자의 별도 승인 없이 연구상 정한 가정이다. 이들 가정은 실제 장비의 검증 및 소유자 결정에 종속된다.

## 9. 최종 권고–출처 URL 대응표

| ID | 권고 및 판정 | 뒷받침하는 출처 URL(전체) | 근거 성격 |
|---|---|---|---|
| S111-R01 | 단일 막의 Preston형 평균 제거율을 첫 후보로 채택 | https://sgt.org/store/viewproduct.aspx?id=15737409 ; https://www.nanofab.utah.edu/assets/svn/__svn__/public/documents/Microfab-Planarization/CMP/cmpSOPv1.pdf ; https://doi.org/10.1007/s40544-013-0035-x | 역사적 출처 및 SOP/종설 |
| S111-R02 | 실제 하중·운동학으로 P,V 정의, rpm과 zone 공압의 직접 대입 금지 | https://files.core.ac.uk/download/pdf/4397691.pdf ; https://doi.org/10.1109/TSM.2003.818987 ; https://www.sciencedirect.com/science/article/abs/pii/S0007850622001032 | 원문 실험 및 운동학 |
| S111-R03 | 노즐 총 유량 적분으로 mL/wafer, 슬러리 이용률과 비용 분리 | https://www.nist.gov/pml/sensor-science/fluid-metrology/fluid-metrology-calibration-services-liquid-flow ; https://doi.org/10.1557/PROC-767-F1.4 ; https://doi.org/10.3390/mi8060170 | 유량 교정 원리와 CMP 공급 실험 |
| S111-R04 | 부족–충분 공급 포화 함수를 제한적으로 식별 | https://doi.org/10.1088/1674-4926/34/12/126001 ; https://files.core.ac.uk/download/pdf/4397691.pdf ; https://doi.org/10.3390/mi8060170 | 실측 근거, 식 자체는 제안 |
| S111-R05 | 고유량 냉각/화학 반례, 비선형 압력·속도 모델 판정 | https://doi.org/10.1149/1.1758818 ; https://doi.org/10.1149/1.1837417 ; https://doi.org/10.1016/S0040-6090(98)00896-7 ; https://doi.org/10.1016/j.microrel.2023.115021 | Cu·oxide·W 원논문 |
| S111-R06 | 정적 유량–제거 표로 Cu apparent Kp 범위 및 계측 방법을 검토, 전이 금지 | https://dspace.mit.edu/entities/publication/eecc877d-f094-4d68-93e3-30c1c9206d2c ; https://files.core.ac.uk/download/pdf/4397691.pdf#page=106 ; https://doi.org/10.3390/lubricants12020063 | 공개 원표 및 종설, 범위 재계산 |
| S111-R07 | tracer/COF에 의한 공급 전환 측정 후 일차 상태변수 후보를 평가 | https://doi.org/10.3390/app12094339 ; https://doi.org/10.1016/j.tsf.2011.08.029 ; https://doi.org/10.1557/PROC-767-F1.4 | 독립 공급 관측, ODE는 제안 |
| S111-R08 | 공간 검증 자료의 실제 관측량 및 압력/유량 축을 구분 | https://doi.org/10.1088/1674-4926/34/12/126001 ; https://www.mdpi.com/2076-3417/12/9/4339 ; https://jingangyi.rutgers.edu/pdfs/IEEE_SM_2003.pdf ; https://doi.org/10.3390/mi8060170 | 공개 표·그림의 접근 범위 감사 |
| S111-R09 | 광학 두께 계측 표준, 기준 물질, 전후 차 불확도 명시 | https://store-us.semi.org/products/mf057600-semi-mf576-test-method-for-measurement-of-insulator-thickness-and-refractive-index-on-silicon-substrates-by-ellipsometry ; https://store.astm.org/f0576-01.html ; https://doi.org/10.6028/NBS.SP.260-109 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-appendix-law-propagation-uncertainty | 공식 표준/측정 지침 |
| S111-R10 | 새 wafer holdout과 입력 이력 동결, nm 및 mL 오차를 사전 계약 | https://files.core.ac.uk/download/pdf/4397691.pdf ; https://doi.org/10.3390/app12094339 ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-6-expanded-uncertainty ; https://www.nist.gov/pml/nist-technical-note-1297/nist-tn-1297-7-reporting-uncertainty | 독립 검증의 설계 근거, 합격 계약은 제안 |
| S111-R11 | PHM 2016은 스케일된 데이터 기반 보조 검증에 한정 | https://phmsociety.org/wp-content/uploads/2016/05/PHM16DataChallengeCFP.pdf ; https://phmsociety.org/conference/annual-conference-of-the-phm-society/annual-conference-of-the-prognostics-and-health-management-society-2016/phm-data-challenge-4/ | 공식 데이터 제공자 |
| S111-R12 | 재료 전환·pad age·온도·패턴을 범위 밖으로 표시하고 별도 물리 검증 | https://doi.org/10.1007/s40544-013-0035-x ; https://doi.org/10.1016/S0040-6090(98)00896-7 ; https://doi.org/10.1149/1.1758818 ; https://doi.org/10.1016/S0040-6090(00)00748-3 | 서로 다른 조건의 반례 및 공정 기작 |
