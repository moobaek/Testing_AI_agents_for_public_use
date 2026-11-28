---
id: M105-webgpt
question_id: M105
domain: manufacturing-processes
source: webgpt
title: 전지 권취 장력과 층 정렬 오차
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — CELL_WINDING 행의 공정 모델·실측 연결 한계
---
# M105 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# M105 연구 보고서 — 배터리 전극 권취의 횡방향 정렬 및 장력 축약 물리 모델

조사일: 2026-11-28. 대상: 이산시간 제조 시뮬레이터의 단위 공정 라이브러리. 딥리서치 사용하지 않음. 일반 웹 검색으로 배터리 권취, R2R(web handling), lateral dynamics, traction/capstan, 계측표준, 검증·불확도 문헌을 교차 조사했다. 영어·중국어·일본어 검색어를 사용했다. 원문 공개 학위논문, 연구기관 저장소, 저자 원고, 공개 저널, ASTM 공개 범위 설명을 우선한다. 원문 본문을 읽을 수 없는 경우 초록/검색 인덱스만 확인했다고 표시한다. 일부 PDF 그림의 웹 이미지 조회는 cache miss로 실패했으므로 본문과 추출된 그림 설명의 확인 범위를 넘는 수치 판독·디지타이징은 하지 않았다. 본 보고서는 물리 모델 채택 후보 및 검증 계약이지, 검증 완료된 생산 레시피가 아니다.

## 0. 핵심 결론 및 증거 수준

**권장안: 반경 성장·회전역학 + 자유 스팬의 축방향 탄성 장력 + 접촉별 마찰/슬립 한계 + 정상 진입법칙(normal entry rule) 기반 횡방향 정렬의 저차 결합 모델.** 각 전극과 분리막을 별도 웹으로 처리하고 권취점에서 길이/각도 좌표를 맞춰 완성품의 정렬 오차로 기록한다. 마찰 한계를 넘으면 무슬립 모델을 계속 계산하지 않고, 계측으로 식별된 슬립 모델 또는 범위 외 상태로 전환한다.

- [확립: 적용 가정 명시] 질량보존과 선형 탄성으로 자유 스팬 장력 방정식을 유도할 수 있다. 감김 길이가 늘어나면 원형 권취 반경·관성이 변한다. Kim et al. (2022), Sensors 22(8), 2917, §3–4, https://doi.org/10.3390/s22082917 ; Koç, Knittel, de Mathelin, Abba (2002), IEEE Transactions on Control Systems Technology 10(2), 197–208, https://doi.org/10.1109/87.987065 .
- [확립: 제한된 모델] 정상 진입의 횡방향 모델과 Euler–Bernoulli 스팬 해석은 안내 롤러의 각도와 위치, 속도 및 장력에 따른 웹 궤적을 설명한다. 저차 근사와 실제 2차 모델의 유효 주파수는 동일하지 않다. Shelton & Reid (1971), Journal of Dynamic Systems, Measurement, and Control 93(3), 180–186, https://doi.org/10.1115/1.3426494 ; Seshadri & Pagilla (2010), 동일 저널 132(1), 011006, https://doi.org/10.1115/1.4000074 .
- [확립: 접촉 조건] 마찰력이 충분하지 않으면 롤러 표면속도와 웹 속도를 같다고 가정할 수 없다. 공기 유입으로 실효 견인력이 변한다. Müftü & Jagodnik (2004), Journal of Tribology 126(1), 177–184, https://doi.org/10.1115/1.1631014 ; Sasaki et al. (2006), JSME Series C 72(718), 1943–1950, https://doi.org/10.1299/kikaic.72.1943 .
- [공통 실무] 구동기 속도 피드백과 장력 로드셀, 댄서, 반경 보상을 이용한 제어가 문헌의 산업 설비 구성이다. 제어기 설계는 설비에 종속된다. Chen & Ni (2023), Journal of Manufacturing Science and Engineering 145(11), https://doi.org/10.1115/1.4063233 ; Chen (2025), University of Michigan 박사학위논문 §2–3, https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1 .
- [조건부/논쟁 또는 미확립] 일정 장력, 테이퍼 장력, PID, 강인·적응제어 중 무엇이 항상 최적인지는 확립되지 않았다. 제어 추종 정확도와 완성품의 내부 층 정렬·응력은 다른 평가량이다. Chen & Ni 위 논문; Zhang Junhao et al. (2026), Mechanical & Electrical Engineering Technology 55(16), 70–75, https://opaj.napstic.cn/periodicalArticle/0120261000291147 ; Yan Zhaofeng et al. (2025), Machinery Manufacturing and Automation 54(3), 311–314, https://opaj.napstic.cn/periodicalArticle/0120250701264541 . 두 중국 논문은 공개 초록까지만 확인했다.
- [증거 공백] 양극/음극/분리막의 동시 권취 사이클 전체에 대해 시간 정렬된 실제 웹 속도, 반경, 축 토크, 각 장력, 양쪽 가장자리 좌표, 센서 교정 불확도, 독립 평가용 원시 데이터 파일을 모두 공개한 자료: **not found**. 공개된 부분 실험을 서로 다른 장비의 신호와 조합해 가상의 실험으로 만들지 않는다.

채택 등급(본 보고서 제안): 방정식/단위시험 구현 가능 = yes; 문헌 계수의 재사용 = 조건부; 독립적인 전극 권취 실측 정확도 검증 완료 = no; 실제 생산 레시피 허용범위 또는 불량률 보증 = no.

## 1. (a) 공정 경계, 측정량, 관측 가능한 제품 변화

### 1.1 공정의 시작·끝

본 보고서의 가정: 전해액 주입 전 건식 원통형 젤리롤(jelly roll), 중앙 구동(center winding), 웹의 종방향(MD, machine direction)을 양의 이송 방향, 축방향(CD, cross direction)을 양의 횡좌표로 정의한다. 양극 C, 음극 A, 분리막 S1/S2는 각각 롤에서 공급되고 자유 스팬·가이드·댄서·합류점을 거쳐 권취 맨드릴에 쌓인다. 이 모델의 경계는 공급 롤의 출구부터 권취점, 정지·절단 직후의 건식 권취체까지로 선택한다. 공정 구조 근거: Chen (2025) §2–3, https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1 ; Yang Ru-kun & Wang Li-song (2010), SAE Technical Paper TP-AAB-US_2010_P_08, 각형 권취기 연구 공개 초록, https://saemobilus.sae.org/papers/research-tension-control-improvement-prismatic-lithium-ion-batteries-winder-tp-aab-us_2010_p_08 .

각형/편평 코어, 표면구동, 복합 닙, 전극 코팅·압연·절단으로 변하는 물성을 일반 원형 코어 모델에 그대로 적용하지 않는다. 원통형 권취 중 집전체에 굽힘과 인장이 함께 작용한다는 실험적 근거: Ran Tao, Zhibo Liang, Shengxin Zhu, Le Yang, Lianhua Ma, Wei-li Song, Haosen Chen (2021), Acta Mechanica Solida Sinica 34, 297–306, https://link.springer.com/article/10.1007/s10338-020-00213-9 . 다음 공정에 넘기는 상태는 최종 길이, 반경, 질량, 각 층 정렬 프로파일, 장력/변형 이력, 범위외/슬립 사건 및 결측 여부이다. 전기적 수명, 내부 단락 확률, 젤리롤 내부 응력 분포를 이 모델에서 바로 예측한다고 주장하지 않는다.

### 1.2 계측 계약 (권장 구현)

아래 단위·수식은 SI로 통일한 측정 정의 또는 기하/역학에 따른 유도이다. 명령값과 실제 계측값을 각각 저장한다. 장비 구성을 뒷받침하는 공개 원문: Kim et al. (2022) §2, §5, https://pmc.ncbi.nlm.nih.gov/articles/PMC9032348/ ; Chen (2025) §2.6, https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1 ; Seshadri & Pagilla (2010) §4, https://citeseerx.ist.psu.edu/document?doi=7d2e361c45229b63c316ea08e7ea7589dd0dcfe4&repid=rep1&type=pdf .

| 관측량 | 단위/정의 | 추천 센서와 독립 교정 | 근거 URL |
|---|---|---|---|
| 웹 실제 속도 v | m/s; 길이 증가량/시간, 롤러 표면속도와 구별 | 측정 롤 엔코더 또는 비접촉 속도계; 미끄러짐 없는 별도 길이 기준으로 비교 | https://doi.org/10.3390/s22082917 |
| 각속도 ω | rad/s; 2πΔn/(PΔt), P=회전당 유효 펄스 수, Δn=펄스 증가량 | 각 구동축 엔코더, 기어비 및 부호 기록; 롤러 직경과 시간축 교정 | https://doi.org/10.3390/s22082917 |
| 권취 반경 R, 코어 R_c | m; 직경/2, 축 중심에서 권취 외면까지 | 레이저 변위/직경 센서 또는 정지 시 직경 측정; 편심은 회전 위상별 기록; v/ω는 교차 추정에만 사용 | https://doi.org/10.3390/s22082917 |
| 축 토크 τ | N·m; 권취축에 전달된 토크 | 축 토크센서 또는 교정한 모터 전류; 기어비·효율·베어링 손실·가속 토크 분리. 명령 전압을 토크로 간주 금지 | https://doi.org/10.1109/87.987065 ; https://doi.org/10.3390/s22082917 |
| 장력 T | N, 한 장의 웹 전체의 종방향 인장력 | 장력 측정 롤 양단 로드셀, 설치 상태에서 영점과 추/기준 힘 교정; 롤 무게 및 감김각 보정 | https://www-prod.isa.org/web/acom/article/how-to-achieve-optimal-web-tension-control ; https://store.astm.org/standards/e4 |
| 폭 w, 좌우 가장자리 x^-, x^+ | m; w=x^+−x^-, 중심 x_c=(x^++x^-)/2 | 두 가장자리 센서 또는 교정된 카메라; 공통 기계 좌표에서 양극·음극·분리막 각각 측정 | https://doi.org/10.1115/1.4000074 ; https://doi.org/10.1002/ente.202401046 |
| 두께 h, 질량 면밀도 m_A | m, kg/m²; 웹 총 두께 및 단위 평면적 질량 | 동일 자재 롯의 두께/질량/면적 측정, 탭·비코팅부 별도 | https://publikationen.bibliothek.kit.edu/1000176836/155847193 |
| 가이드 상태 θ,z 및 댄서 위치 q | rad, m, rad 또는 m | 실제 축 각도·가이드 변위 센서, 기계 도면 및 이동거리 교정 | https://doi.org/10.1115/1.4000074 ; https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1 |
| 최종 층별 overhang | mm; 양쪽 방향의 전극 가장자리 거리 | 권취 직후 광학/절단 단면/교정한 X-ray CT; 층·각도 대응 | https://doi.org/10.1016/j.est.2025.117835 ; https://rigaku.com/industries/environment-and-energy/batteries/application-notes/batt1009-winding-misalignment-anode-overhang-analysis |

측정 롤에서 진입/진출 장력이 같은 T이고 접촉 방향 변화각 β(라디안), 측정축이 두 장력 벡터 합의 방향에 정렬되어 있으며 롤 자중을 제거한 경우의 힘은

$$F_{LC}=2T\sin(\beta/2),\qquad T=\frac{F_{LC}}{2\sin(\beta/2)}.$$

장력이 서로 다르면 벡터 합의 측정축 투영을 사용해야 한다. 이 식은 힘 벡터 합에서 유도한 것으로, 로드셀 전압을 바로 장력으로 쓰거나 한쪽 지지점의 힘을 양단 합으로 오인하지 않는다. 감김각/측정 방향/진동의 영향은 ISA 기술 자료 https://www-prod.isa.org/web/acom/article/how-to-achieve-optimal-web-tension-control 및 구동 롤이 있는 실험 원문 https://doi.org/10.1109/ACCESS.2023.3285256 참조.

장력/응력 혼동 방지:

$$q_T=T/w\quad[\mathrm{N/m}],\qquad \sigma_{MD}=T/(wh)\quad[\mathrm{Pa}],\qquad \epsilon=\Delta L/L_0.$$

여기서 h를 코팅 포함 전체 두께로 쓰면 평균 응력이고, 금속 집전체 자체 응력은 별도 구성식이 필요하다. 복합 웹 전체 하중을 집전체 단면적으로 무조건 나누지 않는다. 인장 정의 근거: https://store.astm.org/e0345-24a.html ; https://doi.org/10.3390/s22082917 .

### 1.3 완성품 정렬 및 에너지 지표

본 보고서에서 정의하는 제품 지표(권장):

$$x_{j,c}=(x_j^++x_j^-)/2,\quad e_c=x_{A,c}-x_{C,c}-e_{c,set}$$

$$o_L=x_C^- - x_A^-,\qquad o_R=x_A^+-x_C^+.$$

양의 o_L,o_R는 음극이 해당 측면에서 양극을 덮는다는 뜻이다. 목표값은 제품 도면에서 가져온다. 필요하면 두 분리막 각각의 좌우 피복도 같은 부호 규칙으로 계산한다. 코팅 경계, 집전체 경계, 탭 경계를 구별해 제품 도면과 동일한 경계를 사용한다. 층별로 각도/길이와 실제 가장자리 신호를 대응시켜 min overhang, 평균, 최대 절대 오차, 허용범위 밖 길이 비율을 산출한다. 고정된 센서 위치가 서로 다른 경우 각 웹의 이송 지연은 길이 적분으로 보정한다. overhang 계측의 근거: Yao, Gorman, Chatzopoulos, Kubiak, Sun (2025), Journal of Energy Storage 132(B), 117835, https://doi.org/10.1016/j.est.2025.117835 (출판사 상세 인덱스 확인, 직접 열기 차단); Rigaku 응용 예시 https://rigaku.com/industries/environment-and-energy/batteries/application-notes/batt1009-winding-misalignment-anode-overhang-analysis (업체 시연, 독립 논문 아님).

$$f_{bad}=\frac{\sum_k\Delta s_k\,\mathbf1[\text{해당 길이 구간이 공차 밖}]}{\sum_k\Delta s_k},\qquad \Delta s_k=v_k\Delta t_k.$$

분모는 실제 권취된 유효 길이이며, 정지 시간 또는 결측/미권취 구간을 임의로 양품으로 세지 않는다. 분모가 0이면 not applicable. 결측 길이는 별도 분율로 표시한다. 장력/정렬 RMS 등은 §6 참조.

$$P_{\rm shaft}=\tau\omega\ [\mathrm W],\quad E_{\rm shaft}=\int P_{\rm shaft}dt\ [\mathrm J],\quad E_{\rm elec}=\int P_{\rm input}dt.$$

각 축의 기계출력, 소비/회생 전력 및 실제 전력계의 전기에너지를 별개로 저장한다. 축 기계출력을 설비 전기 사용량으로 동일시하지 않는다. 모터 효율·보조장치 계수 및 실제 설비 전력 범위: not found. 기계적 에너지 연결은 구동계 역학에서 유도한 정의이며 설비 모델 근거는 https://doi.org/10.1109/87.987065 ; https://doi.org/10.3390/s22082917 .

## 2. (b) 표준 참고문헌 및 장력·슬립 방정식

### 2.1 반경 성장 및 회전 관성

단일 웹, 원형 코어, 균일 권취 두께, 폭 변화 무시, 압축/공극을 일정한 실효 두께 h_eff로 표현하는 경우 부피보존:

$$\pi(R^2-R_c^2)w=h_{\rm eff}ws,$$
$$R(t)=\sqrt{R_0^2+\frac{h_{\rm eff}}{\pi}\int_0^t v_{\rm lay}(\xi)d\xi},\quad
\dot R=\frac{h_{\rm eff}v_{\rm lay}}{2\pi R}.$$

R_0은 시작 반경(기존 감김 포함), s는 추가 권취된 길이(m), v_lay는 실제 쌓이는 웹 속도(m/s). 언와인더는 제곱반경 증가항의 부호가 음이다. Kim et al. (2022) Eq. (14)–(15), https://doi.org/10.3390/s22082917 .

여러 웹이 서로 다른 반경에 놓이는 젤리롤에서는 각 웹의 실제 권취 길이와 단위길이 부피를 합산하는 일반화가 적절하다(본 보고서의 보존식 확장):

$$\pi B(R^2-R_0^2)=\sum_j w_j h_{{\rm eff},j}\,s_j,$$
$$R_{k+1}=\sqrt{R_k^2+\frac{\sum_j w_jh_{{\rm eff},j}\Delta s_{j,k}}{\pi B}}.$$

B는 명시한 유효 권취 폭(m). 외경이 폭 방향으로 계단형이면 단일 B와 R이 대표 부피반경에 불과하다. 각 웹의 폭/두께/길이를 실제로 측정해야 하며, 모든 웹 속도를 무조건 동일하게 놓지 않는다. 각 층의 중심 반경 r_j 및 각속도 ω로 무슬립 상태의 v_lay,j≈r_jω를 계산한다. 층의 두께에 비해 코어가 매우 작거나 비원형이면 층 단위 기하로 교체한다. h_eff를 공극률 φ로 표현할 때 고체/웹 공극의 중복 계산을 피하고, 실제 재료의 겉보기 웹 부피와 추가 층간 공극 정의를 명시한다.

균일 밀도 ρ_pack(kg/m³), 원형 링 근사에서:

$$m_{\rm pack}=\pi\rho_{\rm pack}B(R^2-R_c^2),\qquad J(R)=J_0+\frac{\pi\rho_{\rm pack}B}{2}(R^4-R_c^4).$$

J_0는 축·코어·구동기 환산 관성(kg·m²), J는 총 관성(kg·m²). 다른 밀도/폭이면 층별 m r²을 합산한다. 근거: Kim et al. §3.2 Eq. (9), https://doi.org/10.3390/s22082917 .

토크 부호: 권취 회전 방향을 양으로, τ_f는 회전을 방해하는 저항토크, T_j는 권취점 직전 인장력으로 정의한다. 준정적이고 무슬립이면

$$\tau_{\rm shaft}\simeq \sum_j r_jT_j+\tau_f,\qquad T\simeq(\tau_{\rm shaft}-\tau_f)/R\quad\text{(단일 웹)}.$$

따라서 일정 장력을 유지하려면 반경이 증가할수록 장력 몫의 토크도 증가한다. 일정 토크라면 다른 조건이 같을 때 T가 감소한다. 반대로 고정 각속도에서 R이 커지면 표면속도가 증가하여 공급속도와 차이가 생기고 장력 상승 원인이 된다. 둘은 서로 다른 제어 조건이지 모순이 아니다.

가속의 경우 질량 유입의 각운동량 수지를 명시한다. 본 보고서의 개방계 역학 유도:

$$\frac{d(J\omega)}{dt}=\tau_{\rm shaft}-\sum_jr_jT_j-\tau_f+
\sum_j\dot m_j r_jv_{t,j},$$
$$J\dot\omega=\tau_{\rm shaft}-\sum_jr_jT_j-\tau_f+
\sum_j\dot m_j r_jv_{t,j}-\dot J\omega.$$

여기서 v_t,j는 유입 접선속도, dot m_j는 유입 질량률(kg/s), dot J는 감김으로 증가하는 관성률(kg·m²/s). 무슬립 유입 v_t,j≈r_jω, dot J≈Σdot m_j r_j²이면 마지막 두 항이 상쇄되어 J dot ω≈τ_shaft−Σr_jT_j−τ_f가 된다. 권취 접촉·질량 경계에서 다른 가정을 취하는 문헌의 회전 방정식을 그대로 중복 결합하지 않는다. 비교 근거: Koç et al. https://doi.org/10.1109/87.987065 ; Kim et al. §3.2 Eq. (8)–(12), https://doi.org/10.3390/s22082917 . 논문은 표면 선속도로 회전역학을 표현하므로 본 보고서 각속도 표기와 항별 차원을 확인하여 연결한다. 미검증 가속/슬립 구간에서는 이 개방계 가정의 적용성을 별도 시험한다.

$$\tau_f(\omega)=\tau_c\,\operatorname{sgn}(\omega)+b_\omega\omega$$

는 본 보고서의 저속·정상 구간 저항토크 후보이다. τ_c 단위 N·m, b_ω 단위 N·m·s/rad. 영속도에서는 정마찰 또는 측정한 기동토크 맵 필요. 무부하 가속/감속, 여러 속도에서 토크 측정으로 식별한다. 해당 전극 권취기 축의 독립 측정 τ_c,b_ω 범위: not found.

### 2.2 자유 스팬의 탄성 장력

스팬 길이 L(m), 전체 웹의 종방향 인장강성 K_A=EA(N), E(Pa), A=wh(m²). 선형 탄성 범위에서 T=K_A ε. 복합 전극에서 층간 결합 및 동일 변형률 가정이 맞을 경우 K_A≈Σ E_j A_j; 실제로는 건식 복합 웹 전체 인장시험의 dT/dε를 우선 사용한다. 단면이 다른 자재의 E만 비교하지 않는다.

Kim et al. Eq. (1)–(4)의 질량보존을 일정 길이 스팬, 소변형, 균일 재료의 인장력 형태로 다시 쓰면:

$$L\dot T=K_A(v_o-v_i)+v_iT_i-v_oT,$$

v_i, v_o는 스팬 입·출구 실제 웹 속도(m/s), T_i는 들어오는 재료의 장력(N), T는 해당 스팬의 평균 장력(N). 동일 K_A 가정. 스팬 길이가 고정인 경우이며 댄서 움직임이 없다는 조건을 잊지 않는다. 근거: Kim et al. (2022), §3.1, https://doi.org/10.3390/s22082917 ; Chen (2025), Eq. (3.1)–(3.10), https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1 .

이 식을 사용할 때 출구 속도 v_o가 증가하면 탄성 장력 상승, 상류로부터 유입되는 변형률에 의해 장력 전달, 출구를 통한 변형된 웹 이탈의 효과가 포함된다. 정지에서 v_i=v_o=0이면 장력이 순간적으로 0이 되지 않는다. 같은 속도 v>0이면 T가 시간상수 L/v로 T_i에 접근한다. 단순 적분기 dT/dt=K_A(v_o−v_i)/L은 이류항을 무시한 짧은 시간 근사일 뿐이다.

댄서가 움직이는 경우(본 보고서 제안: 이동 경계 질량보존을 직접 적용):

$$\frac{d}{dt}\left(\frac{L(t)}{1+\epsilon}\right)=
\frac{v_i}{1+\epsilon_i}-\frac{v_o}{1+\epsilon}.$$

v는 이동 경계에 대한 재료 통과속도로 정의하고, L(t)는 가이드 위치에서 계산한 실제 스팬 길이이다. 좌변의 L 변화로 인해 댄서가 웹 길이를 늘리면 장력이 증가한다. 속도 좌표의 정의가 다르면 경계 이동속도 보정이 필요하다. Chen의 Eq. (3.10)은 댄서로 인한 변형을 분리한 다른 접근이므로 위 식에 댄서 항을 또 더하지 않는다. 정지·절단·느슨함(T≤0)·재장력 사건은 별도 모드이다. 작은 변형 근사에서 음의 장력은 압축력으로 계산하지 말고 slack 상태와 재료 길이 잔차를 관리한다.

점탄성이 필요한 분리막에서 후보는 Kelvin–Voigt T=K_A ε+η_A dot ε, η_A 단위 N·s이며, 정지 중 응력 완화까지 설명해야 하면 표준선형고체/실험 식별 모델로 확장한다. 특정 분리막의 η_A 및 완화 시간: not found. 점탄성 고려 웹 모델 근거: https://doi.org/10.1109/ACCESS.2023.3285256 ; 분리막 MD/TD와 변형률 속도·전해액 영향의 시험 보고: Sun, Rui, Tan, Bahuguna, Zhou, Xu (2025), Journal of Materials Chemistry A 13, 20673–20687, https://pubs.rsc.org/en/content/articlehtml/2025/ta/d5ta02137e (상세 인덱스 확인, 직접 열기 차단).

### 2.3 접촉 견인력과 슬립 전이 — 무슬립을 먼저 검증한다

캡스턴(Euler–Eytelwein) 식의 유연한 웹·원통·준정적 Coulomb 마찰 가정에서 감김각 β(rad), 저장력 T_lo>0, 고장력 T_hi에 대하여

$$\frac{T_{\rm hi}}{T_{\rm lo}}\le e^{\mu_{\rm eff,s}\beta},\qquad 
\mu_{\rm eff,s}=\frac{\ln(T_{\rm hi,crit}/T_{\rm lo,crit})}{\beta}.$$

등호는 이상적인 슬립 개시 경계이다. 구동/안내 롤러의 최대 전달 장력차와 토크는

$$\Delta T_{\rm max}=T_{\rm lo}(e^{\mu_{\rm eff,s}\beta}-1),\qquad 
|\tau_{\rm contact,max}|=R\,\Delta T_{\rm max}.$$

여기서 μ_eff,s는 해당 롤러·웹의 실효 정마찰계수(무차원); 미끄럼 상태에는 별도로 μ_eff,k를 쓰고, 마찰 저항의 부호는 상대운동을 방해하는 방향이어야 한다. 접촉 순서와 구동·피동 부호에 따라 고·저 장력 쪽이 바뀐다. 위 식의 출처는 Müftü & Jagodnik, Eq. (1) 저자 원고 https://www1.coe.neu.edu/~smuftu/Papers/Roller_Traction_SM.pdf 및 https://doi.org/10.1115/1.1631014 ; 마찰 측정 표준 ASTM G143-23 https://store.astm.org/standards/g143 .

직접 압력/닙을 가하는 접촉, 코어에 고정한 끝단, 겹겹의 내부 층간에는 이 두 자유 장력 사이 캡스턴 경계를 그대로 적용하지 않는다. T_lo=0이면 비율 정의 불능이다. 국소 인장된 웹의 곡면 접촉 압력 1차 근사는 p≈T/(wR) [Pa]이다. 층간 외압/닙이 있으면 접촉압 모델을 따로 사용해야 한다. 예를 들어 외부 정상하중 N_c [N]이 계측 가능한 닙은 단순 Coulomb 경계 |F_t|≤μ_s N_c를 후보로 둘 수 있으나, 실제 분포압 및 층간 미끄러짐 모델과 별개의 가정이다. Müftü & Jagodnik 위 원고; Yan et al. (2025) https://opaj.napstic.cn/periodicalArticle/0120250701264541 .

공기 동반 유입(air entrainment) 때문에 실제 접촉압 p_c가 줄어들면 μ 자체가 일정해도 견인력이 줄 수 있다. 따라서 μ_eff=f(v,R,T/w,β,표면 조도,재료,온습도,투기성,닙 조건)으로 시험한 영역의 테이블을 둔다. 근거: Sasaki, Kohno, Tanimoto, Takahashi, Hashimoto (2006), JSME Series C 72(718), 1943–1950, https://www.jstage.jst.go.jp/article/kikaic1979/72/718/72_718_1943/_article/-char/en ; Müftü & Jagodnik https://doi.org/10.1115/1.1631014 . 두 연구의 종이/불투기성 웹 조건을 전극에 수치 전이하지 않는다. 배터리 전극의 특정 조합별 μ_eff(v,R,T)의 독립 측정 맵 및 임계 속도: not found.

추천 이산 이벤트 처리(본 보고서 신규 설계):

1. 무슬립 후보에서 실제 웹 속도와 롤 표면속도가 같다고 계산하고, 양쪽 장력과 구동 토크 요구를 얻는다.
2. 접촉마다 η_traction=|ln(T_2/T_1)|/(μ_eff,s β) [무차원]를 평가한다. 분모 0 또는 장력 0이면 별도 모드. η≤1은 이상적 정마찰 가능 조건이지 슬립이 절대로 없다는 보증은 아니다. 실험 불확도·안전 여유를 적용한다.
3. η>1이면 slip_possible 또는 slip 모드. 속도·토크·접촉 마찰력을 동시에 풀어야 하며, 단순 장력 클리핑으로 속도만 계속 강제하지 않는다. 실효 동마찰계수/슬립 속도 정보가 없으면 예측 범위 외로 표시하고 무슬립 결과를 실제 결과로 사용하지 않는다.
4. 계측된 상대속도 u_rel=Rω−v [m/s], 상대 슬립률 s_rel=(Rω−v)/max(|Rω|,v_floor) [무차원]을 정의한다. v_floor>0는 정지 분모 보호용 사전 설정값이지 재료 상수가 아니다. 정지에 가까우면 u_rel만 사용하고 비율은 N/A. 미끄러짐 길이 ∫|u_rel|dt [m]와 누적 마찰 소산 ∫|F_t u_rel|dt [J]를 기록한다.
5. 선택적 확장: 순응 접촉 요소에 F_t=clip(k_s δ+c_s u_rel,−F_max,+F_max), dot δ=u_rel를 사용하고 stick/slip 때 δ의 투영 및 에너지 비음수 조건을 검증한다. k_s [N/m], c_s [N·s/m]은 실험으로 식별해야 하는 모델 계수이며 임의 기본값은 두지 않는다. 캡스턴 구간의 F_max는 해당 저·고 장력 관계에서, 압력구간은 μN_c에서 정한다. 정마찰 개시와 운동마찰의 차이를 별도 처리한다. 이 식은 문헌의 캡스턴식 그 자체가 아니라 추가 축약 모델 제안이다. 배터리용 k_s,c_s 독립 측정 범위: not found.

횡방향 견인력과 종방향 견인력은 같은 접촉 마찰 자원을 공유할 수 있다. 각 접촉이 등방성 Coulomb으로 근사되는 경우 국소 벡터 |f_t|≤μ p_c를 쓰거나, 단순 모델의 경우 이용률이 높은 구간을 횡정렬 모델 범위 밖으로 표시한다. μ에 여유가 없는 상태에서 횡방향 가이드 성능을 별개로 보장하지 않는다. 근거: ASTM G143-23 https://store.astm.org/standards/g143 및 https://doi.org/10.1115/1.1631014 . 코팅 전극/분리막의 이방성 마찰 항복면: not found.

### 2.4 횡방향 정렬 — 정상 진입법칙에서 출발

Shelton & Reid (1971)과 Seshadri & Pagilla (2010)의 일반 웹 모델에서 정상 진입 조건과 정적 스팬 굽힘 해석을 결합한다. 아래 y(x,t)는 기계 기준 횡변위(m), x는 종방향 거리(m), L은 자유 스팬(m), θ_L은 다운스트림 롤러 축의 기준 각도(rad), z_L은 가이드 병진 변위(m), v는 실제 웹 속도이다.

$$\dot y_L=v(\theta_L-\left.\frac{\partial y}{\partial x}\right|_L)+\dot z_L.$$

출처: Shelton & Reid, https://doi.org/10.1115/1.3426494 ; 후속 공개 수식 확인 https://www.mdpi.com/2076-3417/15/19/10638 (출판사 검색 인덱스 Eq. 6–7, 직접 열기 429); Seshadri & Pagilla §2, https://citeseerx.ist.psu.edu/document?doi=7d2e361c45229b63c316ea08e7ea7589dd0dcfe4&repid=rep1&type=pdf . 원래 가이드 좌표와 센서 위치를 일치시키고 부호를 실험으로 확인한다.

가장 저렴한 v0 모델(본 보고서의 저주파 근사): 스팬 기울기를 현(chord)의 기울기 (y_L−y_in)/L로 대체한다.

$$\dot y=\frac{v}{L}(y_{\rm in}-y+L\theta_g)+\dot z_g.$$

고정 병진 위치 및 일정 입력에서는 y가 y_in+Lθ_g에 접근하며 시간상수 τ_y=L/v [s]. 가이드가 회전하는 실제 설비는 기하에 따라 θ_g≈z_g/l_p(작은 각도, l_p=피벗 거리)로 연결할 수 있다. 위 1차식이 가이드 전체의 정확한 전달함수라는 뜻은 아니다. v→0에서 이송에 의한 회복항은 0이 되며 가이드의 직접 접촉 이동 여부는 별도 계측으로 확인한다.

정렬이 중요한 v1 모델: 스팬의 횡방향 굽힘 강성 EI [N·m²]를 사용한 준정적 경계값 문제와 시간 진입 조건을 결합하거나 2차 전달함수로 축약한다. 균일 선형 탄성 웹에서

$$EI\,\frac{\partial^4 y}{\partial x^4}-T\,\frac{\partial^2 y}{\partial x^2}=0,\quad
K=\sqrt{T/(EI)}\ [1/\mathrm m],\quad \tau=L/v.$$

단면이 균일하고 웹 평면 안에서 굽힘을 가정하면 I=h w³/12 [m⁴]. 코팅 복합재는 방향별 실효 굽힘강성 또는 적층 구성식으로 대체한다. 종방향·횡방향 축이 뒤바뀐 h³w/12를 무심코 대입하지 않는다. 경계 y, 기울기, 롤러 구속, guide type(RPG/OPG)를 명시하고 Seshadri & Pagilla Eq. (11)–(13) 또는 해당 가이드의 유도식을 따른다. KIT의 Husseini, Gupta, Schabel, Fleischer (온라인 2024, 2025호 Energy Technology 13(3), 2401046) Eq. (1)–(3)은 장력·속도를 횡모델에 연결하는 실제 배터리 전극 스택 조립 사례이다. https://doi.org/10.1002/ente.202401046 ; 공개 원문 https://publikationen.bibliothek.kit.edu/1000176836/155847193 . 관련 기초: https://doi.org/10.1115/1.3426494 ; https://doi.org/10.1115/1.4000074 .

실제 가이드 전달함수 식별은 속도·장력·폭·가이드 형식별로 수행한다. 입력 y_in, θ_g,z_g를 독립 기록하고 가이드 하류 y를 예측한다. 입구 y_in 신호를 출구 정답으로 재사용하지 않는다. 물질 이송 지연을 필요한 경우에만 추가하며 물리 전달함수의 지연을 중복 계상하지 않는다. 포화, 액추에이터 최대 속도, 백래시, 관측 노이즈를 계측으로 설정한다. 전극에 보편 적용 가능한 1차·2차 횡방향 계수 및 실패 주파수: not found.

## 3. (c) 표준, 공개 계수 및 운영 창

### 3.1 시험 표준·참고문헌

| 출처(문헌 종류) | 적용할 측정 | 한계 |
|---|---|---|
| ASTM G143-23, Standard Test Method for Measurement of Web/Roller Friction Characteristics, https://store.astm.org/standards/g143 | 실제 롤러-웹 접촉의 정/동마찰 | 내부 전극층 응력 해법이나 동적 권취 규격 자체가 아님 |
| ASTM D1894-24, https://store.astm.org/standards/d1894 | 플라스틱 필름의 정/동 평면 마찰, 분리막 접촉 비교 | G143과 다름; 접촉·속도·표면 상태 의존 |
| ASTM D882, 예: 2018판 https://store.astm.org/d0882-18.html | 얇은 플라스틱 필름 인장 물성, 분리막 MD/TD | 해당 재료와 시험판을 명시; 코팅 전극 전체에 무조건 적용 금지 |
| ASTM E345-24a, https://store.astm.org/e0345-24a.html | 금속박 인장 시험 | 복합 코팅 전극의 유효 강성과 별개 |
| ASTM E4-24, https://store.astm.org/standards/e4 | 정적/준정적 힘 시험기 교정 | 권취기 동적 설치 상태의 정확도를 자동 보증하지 않음 |
| JCGM 100:2008, GUM, https://doi.org/10.59161/JCGM100-2008E | 측정 결과의 불확도 표현 | 교정성적서와 실제 반복 측정 필요 |
| NASA-STD-7009B (2024), https://standards.nasa.gov/node/263 | 사용 목적과 사전 수용 기준을 명시하는 검증 계약의 참고 | 배터리 산업 전용 표준 아님 |
| Koç et al. (2002), IEEE TCST 10(2), https://doi.org/10.1109/87.987065 | 반경·관성 변화와 장력/속도 제어 | 대상 물성이 다르면 재식별 |
| Shelton & Reid (1971), https://doi.org/10.1115/1.3426494 ; Seshadri & Pagilla (2010), https://doi.org/10.1115/1.4000074 | 가이드의 2차 횡방향 모델 및 경계조건 | 접촉 실패, 구김, 층간 이동은 다른 현상 |

표준은 공개된 scope/significance 위주로 확인했다. 유료 전문을 읽었다고 주장하지 않는다. 전극 젤리롤 장력/정렬에 대해 모든 제품에 통용되는 수치 기준을 정한 공식 표준: not found. 시험 전 실제 적용 최신판·제품 규격을 확인한다.

### 3.2 출판된 수치 — 측정치, 모델 입력, 업체 보고 구분

다음 수치는 개별 문헌에서 확인한 조건점 또는 시험 조합이며 모집단의 최소/최대나 안전 운전 범위가 아니다. N은 웹 전체의 힘, GPa는 탄성률이다.

| 항목 | 수치 | 측정/적용 조건 및 품질 | 원문·위치 |
|---|---|---|---|
| 배터리 전극 웹 E, 폭, 두께 | E=3.79 GPa, w=72 mm, h=0.20 mm | 산업 R2R 권취기 프로토타입, 평균 폭/두께와 논문 보고 E. 인장시험 방향/시편 수/불확도 상세 not found. 계산 EA=54,576 N | Haozhen Chen (2025), Michigan 박사논문 §2.6.1 pp. 25–26, https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1 |
| 권취기 댄서 모델 입력 | E=1 GPa, A=3.2×10^-5 m²; J=1.5 kg·m², b=1 kg·m²/s, r=30 mm; v=3 m/s, T=6.8647 N(700 gf), τ_dancer=4.0173 N·m | §3.4.3의 선형화 작동점; 독립 측정치라고 단정하지 않음. 댄서 토크이지 맨드릴 축 토크 아님. EA=32,000 N (계산) | 같은 Chen 논문 §3.4.3 p.36, 위 URL |
| 전극 스택 조립 아노드 모델 입력 | E=40 GPa, A=23.76 mm², 장력 목표 12 N, 속도 목표 12 mm/s(표의 인쇄 값) | 권취형 핸들링을 쓰는 스택 조립의 모델 매개변수. EA=950,400 N(계산). 물성의 독립 시험 방법/불확도 not found | Husseini et al., Energy Technology 2401046, Table 1, https://publikationen.bibliothek.kit.edu/1000176836/155847193 |
| 구리 집전체 탄성률·포아송비 | E=110 GPa, ν=0.33 | 구리박 인장시험에서 얻었다고 보고; 무코팅 금속박의 FEM 재료값 | Tao et al. (2021), Acta Mechanica Solida Sinica §3, https://link.springer.com/article/10.1007/s10338-020-00213-9 |
| 일반 웹 횡모델 조건 | E=2.76 GPa, 폭 137.16 mm, 두께 0.127 mm, T=44.48 N, L=1.1684 m, v=2.54 m/s, 피벗 거리 0.7874 m | 불투명 웹 1의 nominal plant Appendix; 배터리 전극 아님 | Seshadri & Pagilla (2010), Appendix p.011006-10, https://citeseerx.ist.psu.edu/document?doi=7d2e361c45229b63c316ea08e7ea7589dd0dcfe4&repid=rep1&type=pdf |
| PET 권취 실험 | w=150 mm, h=0.18 mm, 코어 R=48 mm, 장력 목표 38 N, v=0.1, 0.2, 0.3 m/s, 웹 스팬 약 2.260 m | KIMM 2구동 R2R, 실제 실험; 배터리 아님 | Kim et al. (2022) §2, §6, Table 1, https://pmc.ncbi.nlm.nih.gov/articles/PMC9032348/ |
| 분리막 간 평면 마찰 | 건식 0.41–0.68; 습식 0.44–0.81 | 특정 분리막 조합의 특허 실시예, ASTM D1894, 전해액 60분 함침 전후. 코팅/코팅 0.68→0.81, 기재/기재 0.41→0.45, 코팅/기재 0.44→0.44. 정/동 구분 및 불확도 not found. 직접 원문 열기 실패, 검색 인덱스 표 확인. 독립 논문 아님 | KR102720527B1, 실험예 1 표 1, https://patents.google.com/patent/KR102720527B1/en ; 공개 미국 출원 대응 https://patents.justia.com/patent/20240186588 |
| 전극-분리막 건식 마찰 측정 방법 | 100 mm/min | JIS K7125:1999 준용, 양극 및 음극과 분리막 조합을 구분. 공개 특허 검색 인덱스 확인. 수치 범위의 독립 재현 증거 not found | JP7675695B2, https://patents.google.com/patent/JP7675695B2/en |
| 분리막 저장력 제어 | 평균 권취속도 300 및 500 mm/s | 2단 장력 제어 비교 공개 초록. 평균 분리막 장력 약 50% 감소, 300 mm/s 조건 변동 약 33% 증가 보고. 절대 장력·불확도 not found | Mao Dezhi, Lin Yuwei, Liang Jiaquan (2025), Mechanical & Electrical Engineering Technology 54(21), 132, https://doi.org/10.3969/j.issn.1009-9492.2025.21.023 ; https://openurl.ebsco.com/contentitem/gcd%3A190310469?crl=f&id=ebsco%3Agcd%3A190310469&jrnl=10099492&sid=ebsco%3Aplink%3Acrawler-gcd |

따라서 위 전극 모델 입력들의 E=1, 3.79, 40 GPa(서로 다른 재료/설비)의 차이를 같은 전극의 1–40 GPa 물성 범위로 쓰지 않는다. 110 GPa 구리박은 또 다른 재료이다. 실제 생산 로트의 유효 인장강성 및 횡굽힘강성을 별도로 측정하는 것이 필요하다. 특히 평면 분리막 마찰값 0.41–0.68을 금속 롤러의 실효 정마찰계수로 대입하지 않는다.

### 3.3 추가 독립 물성 측정 계획

- E 및 K_A: 자재 롯별 MD 방향의 실제 코팅·집전체 포함 폭을 측정해 하중-변형률 곡선 기록, 운전 장력 근방 기울기 K_A=dT/dε. TD, 온습도, 변형률속도, 코팅 방향과 위치 기록. 항복, 파손, 접착/코팅 박리 한계도 별도 기록. 근거: https://store.astm.org/e0345-24a.html ; https://store.astm.org/d0882-18.html ; https://doi.org/10.1002/ente.201600131 (2016 Energy Technology, 권취 굽힘 손상 시험 공개 초록 확인, 전문 직접 열기 차단).
- μ_s, μ_k 및 유효 견인력: 실제 롤러 표면과 자재 양면, 온습도, 오염/마모 상태, 감김각, 장력/폭, 속도를 제어하고 브레이크 토크 증가로 슬립 시작점을 측정한다. 동마찰은 상대속도와 함께 기록한다. 독립 측정 반복의 분산과 조건표를 보존한다. https://store.astm.org/standards/g143 ; https://www1.coe.neu.edu/~smuftu/Papers/Roller_Traction_SM.pdf .
- h_eff 및 ρ_pack: 길이-반경-질량 동시 측정에서 별도 롤의 반경제곱 기울기로 h_eff를 확인한다. 스프링백과 층간 공극은 포장 두께 계수로 시험한다. https://doi.org/10.3390/s22082917 .
- J, τ_c, b_ω: 빈 코어의 관성·가속과 토크, 무부하 회전 감속/정상 토크 기록. 권취 토크에서 장력 성분과 손실 성분을 분리한다. https://doi.org/10.1109/87.987065 .
- 횡모델: 알려진 y_in 및 실제 θ,z의 저주파·중간 주파수 가진, 다른 v,T에서 측정한 y_out으로 전달함수 식별. 정마찰/포화/상류 구간 경계를 별도 기록. https://doi.org/10.1115/1.4000074 .

위는 측정 계획이다. E, μ, J, 가이드 이득을 같은 폐루프 장력곡선만으로 전부 피팅하지 않는다. 예를 들어 실제 속도 차이, E 및 슬립이 서로 상쇄되면 하나의 장력 응답만으로 각 계수를 식별하기 어렵다(모델식으로부터의 식별성 판단).

### 3.4 적용 범위와 실패 조건

| 상태/판정 | 근사 실패 또는 확장 필요 조건 | 근거 및 현재 숫자 상태 |
|---|---|---|
| 선형 탄성 | 변형률이 소변형 범위 밖, 항복, 크리프·완화, 층간 박리 | Kim §3.1 가정 https://doi.org/10.3390/s22082917 ; 분리막 속도/방향 영향 https://doi.org/10.1039/D5TA02137E ; 실제 코팅 전극의 임계 strain not found |
| 원형 반경 | h_eff/R이 무시 불가, 비원형 코어, 탭·코팅 단차, 편심, 폭별 반경 불일치 | 반경식 가정 https://doi.org/10.3390/s22082917 ; 비원형 핸들링 변동 사례 https://doi.org/10.1002/ente.202401046 ; 수치 한계 not found |
| 굽힘 | 초기 작은 반경, 집전체 파손 또는 코팅 박리. 1차 굽힘 변형률 ε_b≈(h/2)/R, 단 균질 중립면 가정 | Tao et al. §4 및 Figs. 4,7 https://doi.org/10.1007/s10338-020-00213-9 ; 전극별 허용 맨드릴 반경 not found |
| 견인/슬립 | 마찰 한계 초과, 공기 유입, 롤러 구동·피동 차이, 마찰방향 결합 | https://doi.org/10.1115/1.1631014 ; https://doi.org/10.1299/kikaic.72.1943 ; 실제 전극 임계속도 not found |
| 가이드 저차식 | 가이드 고유 진동/스팬 고차 모드, 가이드 포화, 큰 각도, 느슨함, 횡 미끄럼 | https://doi.org/10.1115/1.3426494 ; https://doi.org/10.1115/1.4000074 ; 전극의 허용 주파수/각도 not found |
| 내부 층 이동 | 권취 후 층간 슬립, 텔레스코핑, 내부 압력 및 크리프 | Keshavan & Wickert (1997), Journal of Applied Mechanics 64(4), 916, https://doi.org/10.1115/1.2788999 (공개 초록); 표면 권취 FEM 예시 https://www.jstage.jst.go.jp/article/transjsme/advpub/0/advpub_20-00219/_article/-char/en ; 전극 내부 검증계수 not found |
| 속도/장력 제어 한계 | 구동 토크/속도 포화, 댄서 이동 한계, 센서 지연/왜곡 | Chen §2.3, PID가 2.5 m/s 초과의 예에서 성능 저하 보고. 물리식의 보편 임계속도가 아님. https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1 |
| 건식과 습식의 경계 | 전해액에 의한 물성·접촉 변화 | https://doi.org/10.1039/D5TA02137E ; 건식 계수의 주액 이후 적용성 not found |

구리박 권취 연구(Tao et al. 2021)의 시험과 FEM에서는 두께/인장조건에 따른 변형률 진화와 권취 진입 시 변형률 상승을 다룬다. 부록의 릴 반경 표기와 본문의 직경 표기가 서로 일치하지 않는 것으로 보이므로, 그림/저자 데이터로 확인하기 전에는 이를 정밀 검증 기하로 사용하지 않는다. https://link.springer.com/article/10.1007/s10338-020-00213-9 . 장력의 설정값을 만족했다고 파손이나 코팅 손상이 없다고 추정할 수 없다.

일정 장력/테이퍼 논점: 제어 목표를 T_ref(R)=T_0[1−α (R−R_c)/(R_end−R_c)]와 같이 설정할 수 있다(본 보고서의 선형 테이퍼 레시피 정의, α 무차원, 0≤α<1, R_end>R_c). 이는 물리식이 아닌 조작 가능한 레버이다. α=0은 일정 장력. 제품별 최적 α와 허용 장력/overhang의 독립 근거는 not found. Zhang et al. 2026의 특정 원통형 권취 실험 초록은 일정 장력 방식에서 ±5% 요구 만족을 보고하지만 모든 소재·반경·형상에 우월함을 증명하지 않는다. https://opaj.napstic.cn/periodicalArticle/0120261000291147 .

## 4. (d) 공개 실험 시계열과 원문 위치, 계측 불확도 감사

### 4.1 데이터 카탈로그

| ID/자료 및 저자·연도·학술지 | 공개된 원 데이터 또는 그림 위치 | 계측 정보/불확도 | 이용 가능 수준 |
|---|---|---|---|
| D1 Chen & Ni (2023), Journal of Manufacturing Science and Engineering 145(11); Chen (2025), Michigan 박사논문 | §2.3 Fig.2.4 PID, Fig.2.5 fuzzy PID; §2.6 Fig.2.15 실제 프로토타입 장력 결과; §3.7 Figs.3.12–3.13 PID/ILC 실험. https://doi.org/10.1115/1.4063233 ; https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1 | §2.6.1 ZL108-3KG 로드셀, LH-PT901A 앰프, PLC 빠른 scan 4 ms; §3.4.3 모델 이산화 2 ms. 교정성적서, 동적 N 단위 확장불확도, 원시 타임스탬프 파일: not found | 배터리 장력 곡선 직접 근거. Fig.2.4/2.5 속도는 reference임. 실제 속도·축 토크·반경·edge 동시 기록 not found |
| D2 Kim, Kim, Kim, Park, Lee, Lee, Kang (2022), Sensors 22(8), 2917 | Fig.9(a–c) 0–50 s 장력 추종/로드셀 장력/제어 전압; Fig.10(a) 전체 이송 속도, (b) 추정 반경; Table 1 0.2/0.3 m/s; Fig.11 가변 장력; Fig.13 공기 롤러 비교. https://doi.org/10.3390/s22082917 ; PDF https://pdfs.semanticscholar.org/aa1f/c08b35dc48a07183027c34a0a0549479df59.pdf | §5 DS1007 약 10 kHz 신호 표본화, Autonics E50S8-8000-3-T-5 엔코더, MAGPOWR TSA 앰프, 두 로드셀. 실제 장력·반경 교정 불확도, 센서 전달함수, 동시 원시 파일: not found | 일반 PET 직접 실험, 정량 반경/장력 부분 검증. Fig.9와 Fig.10은 기록 길이가 다르므로 하나의 완전 동시 사이클로 간주 금지 |
| D3 Seshadri & Pagilla (2010), JDSMC 132(1), 011006 | Figs.12–14 웹 1–3의 edge 위치 시간곡선(약 0–20 s), 센서 출력 및 일부 가이드 전압. Appendix nominal plant. https://citeseerx.ist.psu.edu/document?doi=7d2e361c45229b63c316ea08e7ea7589dd0dcfe4&repid=rep1&type=pdf ; https://doi.org/10.1115/1.4000074 | IR/광섬유 edge 센서 비교. 절대 교정 불확도 및 해당 각 시각의 실제 T,v,θ,z 원시표: not found | 비전극 횡방향 실험. 추종 오차는 센서 불확도가 아님 |
| D4 Husseini et al. (온라인 2024/권호 2025), Energy Technology 2401046 | Fig.6 실측 incoming edge z_in; Fig.5 장력과 속도는 모델 출력; Fig.9 가이드 출구 위치/제어량도 시뮬레이션. Table 1 설정. 공개 PDF pp.3–5 of 6. https://publikationen.bibliothek.kit.edu/1000176836/155847193 ; https://doi.org/10.1002/ente.202401046 | IR 센서와 BST ekr CON 600 net ET 제어기. Fig.6의 절대 교정 불확도·센서 세부 모델: not found. 저자의 데이터 이용 문구는 합리적 요청시 제공 | 실제 전극 edge 입력 외란의 참고. 독립 출력 검증에 Fig.5/9를 실측이라고 사용할 수 없음 |
| D5 Tao et al. (2021), Acta Mechanica Solida Sinica 34, 297–306 | Fig.4, Appendix Fig.7 구리박의 시간에 따른 변형률; Fig.6 시험 장치; Table 1 장력 센서 사양. https://link.springer.com/article/10.1007/s10338-020-00213-9 | JZHL-3 장력센서, DH3816N 변형률 시스템; 곡률에서 strain gauge 두께 보정. 표 위치 확인, 표의 수치/교정 불확도 완전 확인 not found | 권취 인장+굽힘 보조 검증. 장력 및 edge 동시 사이클은 아님 |
| D6 Yao et al. (2025), Journal of Energy Storage 132(B), 117835 | Fig.4a 및 Table 1 광학 기준과 XCT overhang 비교. https://doi.org/10.1016/j.est.2025.117835 ; https://www.sciencedirect.com/science/article/pii/S2352152X25025484 | 광학 기준 시편, 공초점 측정. 상세 인덱스에서 광학 xy resolution 120 nm 및 대부분 기준 step SD<10 μm 보고 확인. 이 값은 권취기 edge 동적 불확도가 아님. XCT 전체 불확도 값은 본 조사에서 not found | 완성품 형상 계측 참고; 권취 시간 신호 아님 |
| D7 Yang & Wang (2010), SAE TP-AAB-US_2010_P_08; Zhang et al. (2026), 중국 저널 | 각형 권취 장력 보상 실험, 원통형 일정 장력 실험에 대한 초록. https://saemobilus.sae.org/papers/research-tension-control-improvement-prismatic-lithium-ion-batteries-winder-tp-aab-us_2010_p_08 ; https://opaj.napstic.cn/periodicalArticle/0120261000291147 | 실험 원시 표, 그림 본문, 센서 불확도 not found | 배터리 직접 연구의 존재 및 연구 방향만 확인 |

공개 CSV/HDF5/MAT 등의 원시 데이터 검색: 'battery electrode winding tension edge position dataset', 'roll to roll web guiding experimental data csv', 'winding cycle electrode zenodo data', '锂电池 卷绕 张力 纠偏 实验' 등의 조합을 검색했으나 이 문제에 필요한 동기화 원시 데이터는 not found. 공개 그림을 점으로 변환하는 작업과 독립 실험 데이터의 확보는 구별한다. 공개되지 않았다는 절대 명제가 아니라 이번 검색의 발견 한계를 뜻한다.

### 4.2 정량적으로 확인 가능한 부분

Kim et al. (2022)의 Table 1을 이용해 반경 끝점 및 장력 제어 결과의 대응 관계를 정리한다. 전체 이송 시험과 50초 장력 기록을 혼합하지 않는다. 0.1 m/s의 Fig.10은 약 65.7 m의 PET 전체 이송에서 시작 반경 48 mm, 추정 반경 끝점 78.224 mm를 보고한다. 같은 논문의 0.2/0.3 m/s에서 반경 추정과 실제 측정 끝점은 다음과 같다. 출처: https://pmc.ncbi.nlm.nih.gov/articles/PMC9032348/ ; https://doi.org/10.3390/s22082917 , §6.1, Table 1.

| 속도 설정 (m/s) | 장력 기준 (N) | 보고된 장력 추종오차(기준 대비) | 추정 끝반경(mm) | 측정 끝반경(mm) |
|---:|---:|---:|---:|---:|
| 0.1 | 38 | ±0.79% (약 ±0.30 N) | 78.224 | 본 조사에서 해당 숫자 not found |
| 0.2 | 38 | ±1.32% (약 ±0.50 N) | 79.19 | 78.38 |
| 0.3 | 38 | ±1.58% (약 ±0.60 N) | 78.42 | 79.33 |

괄호 안 N 값은 T_ref×백분율의 계산값이다. 추정 끝반경−측정 끝반경은 0.2 조건 +0.81 mm, 0.3 조건 −0.91 mm로 계산된다. 측정 반경을 분모로 한 절대 상대오차는 각각 약 1.03%, 1.15%이며 Table 1과 일치한다. 논문의 결론에서 반경 오차를 약 1%로 표현한 것보다 원 표 값을 우선한다. 제어 추종오차는 모델 예측 정확도, 로드셀 교정 불확도와 별개이다.

Chen (2025) §3.7의 능동 댄서 제어 실험은 초기 T=798 gf, 상승시간 0.5 s 미만, 원하는 값 대비 장력 변동 ±5% 이내를 보고한다. 이는 특정 제어 결과이며 절대 오차를 새 모델 허용오차로 전용하지 않는다. 논문의 §2 모의실험 일부 장력 N 표기와 §3의 gf 표기가 혼재하므로 숫자·단위는 각 그림/장별로 분리해 검토해야 한다. https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1 .

Seshadri & Pagilla (2010) Figs.12–14는 웹 가장자리 실험의 출력 기준으로 유용하다. 예를 들어 광섬유 센서 기반 제어의 보고된 위치 조절 오차는 웹1 약 ±0.508 mm 미만, 웹2 약 ±0.635 mm 미만이며 IR의 웹2는 약 ±0.889 mm이다. 이것은 센서 교정 정확도와 동일하지 않으며 전극 공차도 아니다. https://doi.org/10.1115/1.4000074 ; https://citeseerx.ist.psu.edu/document?doi=7d2e361c45229b63c316ea08e7ea7589dd0dcfe4&repid=rep1&type=pdf .

### 4.3 계측 불확도 계산 계약(제안)

BIPM JCGM 100:2008 GUM https://doi.org/10.59161/JCGM100-2008E 에 따라 교정, 반복, 시간 동기화, 좌표, 해상도, 드리프트를 포함한 불확도 예산을 사전에 만든다. 예를 들어 독립 오차 근사에서 로드셀 F와 β에 대해

$$u_T^2=\left(\frac{u_F}{2\sin(\beta/2)}\right)^2+
\left(\frac{F\cos(\beta/2)}{4\sin^2(\beta/2)}u_\beta\right)^2+u_{\rm install}^2.$$

u_F[N], u_β[rad], u_install[N]은 표준불확도. 시간동기 오차 u_t[s]가 있으면 u_sync,T≈|dot T|u_t, u_sync,y≈|dot y|u_t를 추가한다. 상대 과오차/상관이 있을 경우 공분산을 반영한다. 예를 들어 o_R=x_A^+−x_C^+의 u_o²=u_A²+u_C²−2cov(A,C). 센서 분해능은 불확도와 같지 않다. 그래프만 디지타이즈한 경우 축·선 굵기·픽셀 환산·시간축 오차를 u_digitize에 포함하며 실제 센서의 unknown을 0으로 대체하지 않는다. 디지타이즈 파일은 원본 그림/추출 절차를 함께 저장한다.

실제 전극 장력/edge의 교정 확장불확도 값, 측정 토크의 교정 오차 및 전 채널 시간 동기 오차를 함께 제시한 공개 권취 데이터: not found. 따라서 D1–D7를 이용해 새 모델의 통합 불확도를 수치로 계산한 것으로 주장하지 않는다.

## 5. 이산시간 엔진에 넣는 형태(구현 제안)

### 5.1 상태 및 경계 소유권

공통 부품:
- WebSpan: L, EA, T 또는 ε, 유입 변형, slack 상태.
- Winder/Unwinder: R², J, ω, s, 손실 토크, 회전 위상.
- TractionContact: 접촉 쌍 ID, β, μ_eff 맵, slip 상태, u_rel, 소산.
- EdgeGuide: 입력/출력 edge/center, θ,z 및 액추에이터 상태, 선택적 지연 버퍼.
- Laydown: 길이/각도별 실제 쌓임, 층별 x^-/x^+, 품질 플래그, 완성품 overhang.

웹 종류별 변수를 공유하지 않는다. 같은 물리량을 두 솔버가 독립 적분하지 않도록 소유권을 하나로 둔다. 입력 모드는 (1) 실제 속도 이력 주도(장력·필요 토크를 예측), (2) 실제 축 토크/속도제어기 주도(ω 및 장력 동시 계산)로 나눈다. 동일 축에 속도와 토크를 둘 다 독립 강제하면 과구속이다. 실제 제어기를 복제하는 경우 목표값/계측값/센서 피드백을 구분하며, 실제 토크 입력으로 장력을 예측한 결과와 독립적으로 측정된 장력을 비교한다. 근거 모델: https://doi.org/10.3390/s22082917 ; https://doi.org/10.1109/87.987065 .

### 5.2 한 시간 스텝의 업데이트

고정 L, 스텝 내 계수 및 속도 일정, 장력 이류식을 적용할 때:

$$a=v_o/L,\qquad b=[K_A(v_o-v_i)+v_iT_i]/L,$$
$$T_{k+1}=e^{-a\Delta t}T_k+\frac{1-e^{-a\Delta t}}{a}b,\quad a>0,$$
$$T_{k+1}=T_k+b\Delta t,\quad a=0.$$

이는 §2.2의 선형 미분방정식의 정확한 구간 적분(본 보고서의 이산화 유도)이다. a[1/s], b[N/s]. 가이드 1차식도 v,L, 입력이 일정하고 z_g 고정이면

$$y_{k+1}=y_{\rm eq}+(y_k-y_{\rm eq})e^{-v\Delta t/L},\qquad
y_{\rm eq}=y_{\rm in}+L\theta_g.$$

가이드 속도 일정이라면 별도 상수 forcing으로 적분한다. 실제 스텝에서는 각속도/접촉/반경의 결합이 있으므로 이 식만으로 전체 시스템 안정성을 보장하지 않는다. implicit 또는 predictor-corrector와 접촉 이벤트 검출, 스텝 크기 수렴시험을 권장한다. 입력이 급변하거나 접촉 모드가 변경되면 스텝 분할한다.

명시 Euler로 단일 식 dot T=−aT+b를 계산할 경우 선형 안정 조건은 0<aΔt<2 (증폭인자 |1−aΔt|<1에서 유도). 그러나 정확도/가속/고유진동/접촉 전이를 위해 더 짧은 스텝이 필요할 수 있다. 내부 물리 substep과 상위 공장 단계 틱은 분리한다. 실제 배터리 권취 프로토타입의 제어 scan 예는 4 ms이고 별도 댄서 모델은 2 ms로 이산화한다(Chen §2.6.1, §3.4.3, 위 공개 학위논문 URL). 이는 공장 시뮬레이터의 필수 고정 tick을 뜻하지 않는다. 추천: 가장 빠른 검증대상 신호에 맞춰 내부 적분·센서 샘플링을 결정하고 Δt 절반 재계산에서 관측량 수렴을 확인한다.

알고리즘(의사코드):

    read time-stamped commands and known boundary inputs
    resolve controller/drive mode and actuator limits
    compute contact candidate (stick) and span/roll dynamics
    evaluate traction margin; split step on transition or mark outside envelope
    advance spans, drives, dancer/guide; use true transport speed for length
    update R_squared and J from material arriving at laydown
    align per-web edge coordinates by traveled length/angle
    append layer geometry, tension, strain, slip and energy observations
    assert material balance, positive radius, finite values
    persist states, clocks, delay buffers, contact modes, controller integrals

검증용 단위시험(본 보고서 정의): v_o=v_i에서 T→T_i; 정지 및 고정 스팬에서 T 보존; 반경·길이 보존 및 언와인더의 반경 감소; 준정적 일정 장력에서 τ∝R; 일정 토크에서 T∝1/R; T_hi/T_lo가 exp(μβ) 경계를 통과하는지; y=y_in+Lθ에서 가이드 입력 일정이면 횡변위 변화 없음; 일정 입력에서 정확 이산 적분과 해석해 일치; 양극/음극 같은 중심이면 좌우 overhang이 폭 차이의 절반; 결측 및 slack 구간 비정상 플래그; 중간 상태 저장/복원 후 동일 입력에서 재실행 일치. 이들은 코드 검증이며 독립 실험 정확도를 의미하지 않는다. 물리식 출처는 §2, 수용 기준 참고 https://standards.nasa.gov/node/263 .

## 6. (e) 홀드아웃 검증 계약 — 관측 결과 보기 전에 확정

### 6.1 공개 데이터에서 가능한 부분 시험과 불가능한 통합 시험

공개 자료의 끝점/성능 수치는 이미 본 보고서에서 읽었으므로 현재 조사의 모델 설계자에게 진정한 blind hold-out이 아니다. 따라서 다음을 '검증 후보'로만 등록한다. D2의 0.1 m/s에서 모델 구조와 재료 기하를 정하고, 0.2 및 0.3 m/s의 별도 시험 회차를 평가용으로 분리하는 설계가 가능하나 원시 입력 로그는 not found. 각 실제 길이·속도·회전수 이력, 초기/끝 반경, 보정된 로드셀 신호를 확보해야 한다. Fig.9/10/Table 1만으로 임의 시간축의 토크·장력 데이터를 생성하지 않는다.

부분 시험 P1: PET 반경, 입력 R_0=48 mm, h=0.18 mm, 총 이송 길이 약 65.7 m(D2 §6). 단일 웹 부피식에서 얻는 끝반경은 계산상 sqrt(0.048²+0.00018×65.7/π)≈77.90 mm. 이 값은 계산 예시이며 문헌의 78.224 mm 추정치와 비교 가능하나, 독립 실제 측정값이 아니므로 해당 숫자와의 일치만으로 모델 검증 통과 처리하지 않는다. 공개 데이터 원문: https://pmc.ncbi.nlm.nih.gov/articles/PMC9032348/ .

부분 시험 P2: 장력 이력. D2 Fig.11의 0.1 m/s, T_ref=48→28 N(20 s 선형), 28 N(10 s), 이후 38 N까지 증가 및 유지. 이 증가는 정확한 종료 시각을 그림/원시 로그로 확정하기 전에는 not found로 둔다. 예측 관측량은 실제 T(t) [N]. 알려진 목표만을 입력으로 쓰려면 해당 실제 제어기, 구동기, 초기 상태를 확보해야 한다. 명령값을 실제 속도 또는 실제 장력으로 대체할 수 없다. https://doi.org/10.3390/s22082917 .

부분 시험 P3: 횡정렬. D3 Appendix 명목 설정으로 전달함수를 코드화하고 Figs.12–14에서 독립 실험 조건을 선정한다. 실제 guide angle/translation과 y_in이 부족한 상태에서는 정량 검증을 보류한다. D4 Fig.6은 실측 외란 입력에 사용할 수 있으나 Fig.9는 시뮬레이션이므로 실측 출력 검증 데이터가 아니다. https://doi.org/10.1115/1.4000074 ; https://doi.org/10.1002/ente.202401046 .

### 6.2 신규 독립 실험 H1 — 실제 전극 건식 권취 전체 사이클

**사전등록 프로토콜 제안(미실행; 숫자는 연구용 계획이며 문헌 권고/안전 운전조건이 아님).** 실제 생산 공정의 재료·장비 안전한 범위 확인 후 실시한다. 한 가지 자재 조합에 대해 별도 자재/롤을 사용해 계수 측정 및 교정용 cycle A와 블라인드 cycle B를 분리한다. A의 원시 데이터로 E, J, μ_eff, h_eff 및 가이드의 지연·동특성을 식별하고, B를 결과를 보기 전에 고정한다. 전극·분리막 네 웹을 독립 측정한다. 실제 제조사 레시피의 수치 입력은 본 조사에서 not found.

아래의 H1 예시는 새 설비의 낮은 속도 시험을 위한 제안 입력 이력이다. 실제 코어·자재 한계가 이 계획보다 좁으면 시험을 시행하지 않고 새 프로토콜을 블라인드 해제 전에 승인받는다. 코어 및 자재 치수는 B의 실측 초기값을 사용한다. 모든 속도·장력·guide 교란의 수치는 외부 문헌의 입증값이 아닌 의도적으로 설정한 실험 입력이다.

| 시간 t (s) | 속도 목표 v_ref(m/s) | 각 웹 목표 장력 | 횡방향 입력 | 기록/예측 |
|---|---|---|---|---|
| 0–1 | 0 | 각 웹별 A에서 안전성을 확인한 초기 T0,j | 0 기준 | 초기 R, ω, T, edge, 제어기 상태 |
| 1–3 | 0에서 0.1까지 선형 | T0,j | 없음 | 기동 동역학 |
| 3–8 | 0.1 | T0,j | t=4–5 s의 상류 가이드 실제 이동, 목표 +0.10 mm 후 복귀(시험용 가정) | 외란 입력 y_in 및 독립 y_out |
| 8–10 | 0.1에서 0.2까지 선형 | T0,j | 없음 | 토크·반경 결합, 장력 상승/회복 |
| 10–15 | 0.2 | 10–12 s에 T0,j→1.05 T0,j, 이후 유지(안전 범위 내일 때) | t=13–14 s의 −0.10 mm 후 복귀 | 장력 변경 및 가이드 응답 |
| 15–18 | 0.2에서 0까지 선형 | 설비의 사전 확정 장력 해제 이력 | 기준 | 감속과 정지 |
| 18–20 | 0 | 안전 정지 상태 | 기준 | 잔류 장력/edge, 최종 외경 및 층 정렬 |

이 표의 20 s는 연구 예시이며 실제 한 제품의 길이가 이 시간에 대응하지 않으면 목표 길이에 맞춰 감속/정지 구간을 사전등록하여 변경한다. 속도 목표 적분 길이는 0.1+0.5+0.3+1.0+0.3=2.2 m(계산). 길이별 실제 값은 독립 속도계로 측정한다. 가이드 이동 명령이 실제 웹 edge 변화와 같다고 가정하지 않는다. 블라인드 입력 파일에는 명령 이력 외에 실제 구동축 토크/각속도, 실제 공급 속도·상류 장력·상류 edge, guide 위치, 댄서 위치, 초기 상태 및 시간축을 포함한다. 관측량 파일의 출력 T, 하류 edge, 실제 반경 및 제품 단면은 평가 전까지 숨긴다. 만약 반경을 실제 입력으로 사용하는 분기라면 그 반경은 평가 출력에서 제외한다. 마찬가지로 실측 장력을 입력으로 쓰는 횡모델은 해당 장력을 독립 예측했다고 주장하지 않는다.

H1 기본 시험은 무슬립 운영창 내에서 시행한다. 슬립 식별/검증은 완성 셀 생산과 분리된 안전한 롤러·자재 견인 시험으로 H2를 계획한다. G143의 시험 취지를 참고하여 A에서 고정한 견인 계수 맵과 다른 속도/감김각의 시험에서 슬립 개시 장력비 및 상대속도를 평가한다. 임의의 고장·파손 유도 레시피를 제조 설비에 사용하지 않는다. H2의 독립 마찰계수, 안전 운전 제한 및 데이터: not found. 근거: https://store.astm.org/standards/g143 ; https://doi.org/10.1115/1.1631014 .

### 6.3 평가량, 단위와 분모

비교 시각 t_k를 사전에 정한다. 센서 출력의 보정과 시간 지연은 교정시험 A에서 고정하며 검증 출력으로 최적 시차를 찾아 맞추지 않는다. 오차 e_k=hat z(t_k)−z_meas(t_k), Δt_k는 유효 샘플 구간(s), V는 사전에 정한 유효 샘플 집합이다.

$$\mathrm{RMSE}_z=\sqrt{\frac{\sum_{k\in V}\Delta t_ke_k^2}{\sum_{k\in V}\Delta t_k}},\quad
\mathrm{Bias}_z=\frac{\sum_{k\in V}\Delta t_ke_k}{\sum_{k\in V}\Delta t_k},\quad
\mathrm{MaxAE}_z=\max_{k\in V}|e_k|.$$

균일 간격에서는 가중치를 제거하고 분모 n=|V|로 한다. 상대 장력 오차를 별도로 표시할 경우 분모는 사전 선언한 양의 T_ref 또는 T0이며, 0장력 구간은 N 단위 절대오차로만 평가한다. 최대오차의 정지/기동/정상/가이드 변동 구간도 별도 계산한다. 결측·제외율과 유효 길이/시간을 공개한다.

| 예측 출력 | 오차 단위 | 평가 |
|---|---|---|
| 각 웹 T_j(t) | N (보조 %, 분모 T0,j) | RMSE, bias, MaxAE, 기동 overshoot |
| 하류 x_j^±(t), 중심 e_c(t) | mm | 각각 RMSE, bias, MaxAE |
| R(t), R_end | mm | 시계열 RMSE, 끝점 절대오차 |
| 층별 o_L, o_R 및 최소 overhang | mm | 동일 층·각도 쌍 비교, 최소값/위반 길이 분율 |
| 접촉 슬립 | m/s, s, 무차원 | u_rel 오차, 개시 시각 오차, 감지/누락 및 경계 이용률 |
| 축 토크(속도 입력 모드), 축 에너지 | N·m, J | 토크 RMSE, 에너지 차이 |
| 적분·복원 수치 오차 | 각 원래 단위 | Δt 감소 및 replay 차이 |

슬립 이벤트의 정밀도=TP/(TP+FP), 재현율=TP/(TP+FN). 정답 사건은 독립 속도 센서에서 정한 u_rel 임계와 최소 지속시간으로 정의하고 사전등록한다. 두 분모가 0인 경우 N/A이다. 사건 매칭 시간창을 먼저 정하고 일대일 대응시킨다. 위 지표는 본 보고서의 평가 정의이며 실제 검증값이 아니다. 측정·검증 관련 일반 참고: https://doi.org/10.59161/JCGM100-2008E ; https://standards.nasa.gov/node/263 .

### 6.4 결과를 보기 전에 수용 공차를 선택하는 방법

모델을 제품 합격 보증용으로 사용할지, 후보 레버를 비교하는 시뮬레이터용으로 사용할지 먼저 정한다. 다음은 위험에 맞춰 허용 오차를 배분하는 사전등록 방법(제안; 표준이 이 숫자를 강제하는 것은 아니다).

1. 제품 도면과 공정 관리계획에서 각 웹의 장력 허용 반폭 B_T,j [N], 좌우 정렬/overhang의 최소 여유 B_y [mm], 반경 허용오차 B_R [mm]를 얻는다. 원통형 모델에서 해당 실제 제품의 공차 수치: not found.
2. 장력과 edge 센서가 실제 제품 공차를 충분히 분해하는지 교정으로 확인한다. U_meas [원 단위], U_input 및 U_num(스텝 수렴) 등 표준 또는 확장 불확도를 같은 coverage 정의로 통일한다. 서로 독립인 표준불확도면 합성 u_c=sqrt(u_meas²+u_input²+u_num²), 적절한 coverage factor k_cov로 U=k_cov u_c. 상관 항이 있다면 반영한다. https://doi.org/10.59161/JCGM100-2008E .
3. 예시 수용 계약: 모델 예측에 허용할 RMSE δ_RMS=B/3, 최대오차 δ_max=B/2, bias δ_bias=B/5. 이 비율은 프로젝트가 승인할 위험 배분의 예시이지 공개된 권취 표준값이 아니다. 합성 불확도가 해당 기준을 분해하기에 너무 크면 판정 불가로 처리한다.
4. 보수적 규칙 예시: 평가 지표 M의 불확도 상계 U_M을 교정·입력 오차 전파와 독립 cycle 반복으로 구하고, M+U_M≤δ이면 pass, M−U_M>δ이면 fail, 그 밖에는 inconclusive. U_M을 단일 센서 분해능으로 대체하지 않는다. 최대 오차의 경우 pointwise 확장불확도를 단순 RMSE 불확도처럼 사용하지 않는다.
5. 모델 버전/hash, 데이터 split 단위(전체 cycle 또는 롤), 모든 계수/출처, 초기조건, 공차, 관측 파일 hash, 제외 규칙, Δt, 분석 스크립트, 시험 환경, 최소 독립 반복 횟수 및 통계방법을 저장한다. B 결과 공개 후에는 현재 판정 기준을 변경하지 않는다. 모델 수정 후 기존 B는 개발 데이터로 분류하고 새로운 C를 사용한다.

NASA-STD-7009B(2024)의 사용 목적·수용기준 원칙, https://standards.nasa.gov/node/263 ; ASME V&V 20-2009의 특정 validation point 및 불확도 비교 원칙, https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 (CFD/열전달 표준이므로 권취 규격으로 주장하지 않음).

결과 상태: H1/H2 미실행, blind prediction not found, 독립 T/edge RMSE 및 합격 여부 not found. 공개 성능 수치 ±5%나 일반 웹의 ±0.508 mm를 H1 합격 기준으로 그대로 적용하지 않는다.

## 7. 채택 결정 및 연구 라이브러리 저장 규칙

우선 채택은 v0(반경+회전+탄성 스팬+견인 경계+1차 정상진입)이다. 단, 매개변수 provenance와 적용 범위를 강제하고, 검증되지 않은 슬립 및 구김을 확정적 숫자로 내보내지 않는다. v1은 가이드별 2차 동특성, 동적 댄서, 점탄성으로 확장하며 층간 내부 응력/비원형 권취는 전문 모델로 넘긴다. 제어기는 장력 기준·속도 기준·테이퍼 계수·가이드 보정으로 분리하고, 레버 효과는 각각의 실제 입력을 바꿔 비교한다.

등록할 상태 분류: analytical/implemented/verified-code/calibrated/independent-validated/out-of-envelope/unknown. 위 분류는 본 보고서의 설계 선택이다. 내부 물리 적분 시간, 재료 상태, 계수 출처, 실험 식별조건, 사용목적, 독립 평가 데이터, 판정 계약이 연결되어 있어야 한다. 독립적인 출처가 없는 계수는 null 또는 unknown으로 보존한다. 문헌 보고값을 무단으로 운영 기본값으로 승격하지 않는다.

남은 주요 결손: 배터리 실제 코팅 전극-롤러/전극-분리막 접촉의 속도·반경별 견인 맵; 실제 각 웹의 동적 MD/CD 강성·완화 계수; 전극 권취 시작부터 종료까지 모든 센서의 동시 원시 로그 및 교정 불확도; 제품별 최소 overhang/장력 범위; 실제 내부 층 이동 모델 및 그 독립 검증. 모두 not found 또는 미실행으로 남긴다. 문헌 중 일부 원문은 접근 제한이 있어 초록이나 상세 인덱스로만 확인했다. 공개 PDF 본문은 확인했으나 그림 이미지의 직접 조회에 실패한 항목은 그림 좌표 추출을 하지 않았다.

## 8. 권장사항 ↔ 근거 URL 매핑 (최종 표)

| 권장사항 | 근거의 성격/채택 수준 | 출처 URL (전체 표기) |
|---|---|---|
| R² 기반 반경 성장과 J(R) | 원형·균일 권취 가정하의 보존식; 바로 코드화 후보 | https://doi.org/10.3390/s22082917 ; https://doi.org/10.1109/87.987065 |
| 토크/장력/각속도 일관된 회전 수지 | 역학 기반, 권취 질량 유입 처리 및 손실 식별 필요 | https://doi.org/10.1109/87.987065 ; https://doi.org/10.3390/s22082917 |
| EA 기반 자유 스팬 장력과 이류항 | 확립된 가정하의 모델, 실제 속도 필요 | https://doi.org/10.3390/s22082917 ; https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1 |
| 댄서·장력 피드백 및 물리 substep 분리 | 실제 설비 연구, 고정 시간스텝은 별도 검증 | https://doi.org/10.1115/1.4063233 ; https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1 |
| 접촉별 캡스턴 경계, 무슬립/슬립 모드 분리 | 마찰 모델 확립; 실제 전극 μ_eff 필요 | https://store.astm.org/standards/g143 ; https://doi.org/10.1115/1.1631014 ; https://doi.org/10.1299/kikaic.72.1943 |
| 건식 분리막/전극 실제 접촉을 별도 시험 | ASTM 및 공개 실시예, 특허값은 독립 검증 아님 | https://store.astm.org/standards/d1894 ; https://store.astm.org/standards/g143 ; https://patents.google.com/patent/KR102720527B1/en ; https://patents.google.com/patent/JP7675695B2/en |
| 로트별 인장강성·굽힘 및 손상 범위 측정 | 인장시험 기준 및 배터리 직접 연구 | https://store.astm.org/e0345-24a.html ; https://store.astm.org/d0882-18.html ; https://doi.org/10.1007/s10338-020-00213-9 ; https://doi.org/10.1002/ente.201600131 ; https://doi.org/10.1039/D5TA02137E |
| 정상 진입 1차 근사, 필요시 2차 가이드 모델 | 기본 이론, 일반 웹 실험, 배터리 스택 모델; 1차식은 본 보고서 축약 | https://doi.org/10.1115/1.3426494 ; https://doi.org/10.1115/1.4000074 ; https://doi.org/10.1002/ente.202401046 |
| 실측 가장자리 및 완성품 양쪽 overhang 계산 | 측정 연구/업체 예시, 제품 공차 별도 필요 | https://publikationen.bibliothek.kit.edu/1000176836/155847193 ; https://doi.org/10.1016/j.est.2025.117835 ; https://rigaku.com/industries/environment-and-energy/batteries/application-notes/batt1009-winding-misalignment-anode-overhang-analysis |
| 토크·속도·반경·장력 독립 계측과 로드셀 기하 보정 | 설비 실험 및 교정 실무 | https://doi.org/10.3390/s22082917 ; https://doi.org/10.1109/ACCESS.2023.3285256 ; https://www-prod.isa.org/web/acom/article/how-to-achieve-optimal-web-tension-control ; https://store.astm.org/standards/e4 |
| 장력/edge 공개 자료를 부분 검증 후보로 등록 | 실험 신호의 공개 범위가 다름; 통합 원시 데이터 not found | https://pmc.ncbi.nlm.nih.gov/articles/PMC9032348/ ; https://deepblue.lib.umich.edu/bitstream/handle/2027.42/197066/haozhenc_1.pdf?isAllowed=y&sequence=1 ; https://citeseerx.ist.psu.edu/document?doi=7d2e361c45229b63c316ea08e7ea7589dd0dcfe4&repid=rep1&type=pdf ; https://publikationen.bibliothek.kit.edu/1000176836/155847193 |
| 테이퍼/일정 장력은 검증할 레버로 유지 | 설비별 성능, 보편 최적값 not found | https://doi.org/10.1115/1.4063233 ; https://opaj.napstic.cn/periodicalArticle/0120261000291147 ; https://opaj.napstic.cn/periodicalArticle/0120250701264541 |
| 내부 층간 슬립/공기유입/비원형은 범위 외 또는 전문 모델 | 일반 웹 물리와 배터리 굽힘 연구, 수치 전이 금지 | https://doi.org/10.1115/1.2788999 ; https://doi.org/10.1115/1.1631014 ; https://doi.org/10.1007/s10338-020-00213-9 |
| 사전등록 H1/H2, 원 단위 오차와 불확도, 모델/입력/관측 분리 | V&V 일반 원칙, 구체 일정 및 수용비율은 제안, 실험 미실행 | https://doi.org/10.59161/JCGM100-2008E ; https://standards.nasa.gov/node/263 ; https://www.asme.org/codes-standards/find-codes-standards/standard-for-verification-and-validation-in-computational-fluid-dynamics-and-heat-transfer/2009 |
