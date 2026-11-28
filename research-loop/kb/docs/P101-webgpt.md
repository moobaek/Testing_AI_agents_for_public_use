---
id: P101-webgpt
question_id: P101
domain: common-engine
source: webgpt
title: 진공 펌프의 유동 영역 전환과 배기 시간
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — VACUUM_PUMP 행의 공정 모델·실측 연결 한계
---
# P101 · 웹 GPT 원문

- 방식: 일반 채팅 + 웹 검색(딥리서치 한도 때문에)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# P101 연구 보고서 — 유동 영역 전이를 포함한 진공 용기 배기(pump-down) 축약 모델

조사일: 2026-11-28. 범위: 공정 독립 공통 물리 엔진에서 CAD/STEP으로 얻은 용기와 배관, 실제 펌프 성능, 기체 물성, 경계조건을 결합하여 압력 이력과 목표 압력 도달 시간을 예측하는 모델. 원문 웹 검색으로 조사했으며 Deep Research는 사용하지 않았다.

## 0. 결론 및 증거 수준

**권고: 단일 용기의 기체 질량보존 ODE + 배관별 압력 의존 컨덕턴스(conductance) + 펌프 입구 성능곡선의 결합을 기본으로 채택한다.** 길고 곧은 원형 배관, 건조 공기, 등온 및 층류/희박기체 조건에서 Leybold의 완전 Knudsen 식을 1차 구현 대상으로 한다. 압력비가 크거나 정밀도가 중요하면 국소 컨덕턴스 적분 또는 kinetic-theory 기반 표를 별도 모델로 검증한다. 펌프 입구와 챔버 압력을 같다고 가정하지 않는다. 상수 유효 배기속도는 제한된 압력 구간의 회귀시험으로만 유지한다. 근거: Walter Umrath 편, Leybold, *Fundamentals of Vacuum Technology*, 2016년 12월 개정본, §§1.5.2–1.5.3, 2.3; https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf ; S. A. Tison (1993), *Vacuum* 44(11–12), 1171–1175, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920807 .

| 분류 | 내용 | 판정 |
|---|---|---|
| 확립된 관계 | 이상기체 질량보존, 층류 Poiseuille 극한, 분자유동 투과확률, 직렬 저항, 펌프 속도의 측정 정의 | 적용 가정 안에서 채택 |
| 공학 관행 | 평균 압력을 쓰는 완전 Knudsen 보간, 제조사 배기속도 곡선의 보간, 구간별 유효 속도 | 제한된 형상/가스/압력에서 조건부 채택 |
| 모델 의존·쟁점 | 전이 영역의 정확도, 큰 압력비, 짧은 관, 표면 산란, 복잡한 엘보·밸브, 방출가스 및 냉각 | 별도 실측·검증 필요 |
| 독립 검증 | 공개 실제 곡선 및 일부 표 존재. 그러나 실측 배관 전체 치수, 독립 펌프 성능, 운전 이력, 계측 불확도, 전이 전후 원자료를 모두 만족하는 실물 원형 배관 시스템 | not found |
| 현재 프로젝트 상태 | 사용자 제공 현황: 성숙도 65/100, 불확도·실측 피드백 4/10, 승인된 독립 실험 정확도 없음 | 사용자 내부 현황이며 공개 문헌으로 확인한 값이 아님 |

위 분류의 근거: ISO 21360-1:2020 제2판 https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/99/79940.html ; Knudsen (1909), *Annalen der Physik* 333(1), 75–130, https://doi.org/10.1002/andp.19093330106 ; Sharipov & Seleznev (1998), *Journal of Physical and Chemical Reference Data* 27(3), 657–706, https://doi.org/10.1063/1.556019 ; Tison (1993), 위 원문. 마지막 행은 프로젝트 맥락이다.

핵심 설계 결정은 본 보고서의 제안이며 표준의 의무사항이 아니다. 여기서 검증은 수치적 verification과 독립 실험 validation을 구별한다. 이번 작업은 문헌 조사 및 검증계획 설계이며 실제 엔진 코드 실행, 원자료 ZIP 수치 분석, 독립 합격 판정은 수행하지 않았다.

## 1. 조사 범위와 표준

일반 웹에서 ISO 진공펌프·진공계 표준, Leybold/Pfeiffer 기술서, NIST 희박기체 논문, CERN 진공 강의, Fermilab 및 일본 대학 저장소의 실험 보고서, JFM과 Scientific Reports, Zenodo 공개 데이터를 검색했다. 아래는 접근 가능한 본문 또는 표준 미리보기와, 별도로 표시한 초록 기반 자료의 구분이다. PDF는 해당 페이지 이미지 확인도 시도했으나 일부 서버에서 오류가 발생하여 텍스트로 확인했다. Tison의 p.1172 원문 페이지 이미지는 확인했다.

| 문헌 | 적용 절/위치 | 역할·접근 한계 |
|---|---|---|
| ISO 21360-1:2020, 제2판 | §§3, 5.1–5.3, 5.4–5.5, Annex A/B | 펌프 체적유량, 기저압, 압축비, 배압, 측정불확도. 공식 개요 및 공개 미리보기 확인. https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/99/79940.html ; https://standards.iteh.ai/catalog/standards/iso/f4895d34-49cb-48a4-9510-46843447f682/iso-21360-1-2020 |
| ISO 21360-2:2020 | §5.1.3–5.1.4 | 용적식 펌프에 대한 추가 시험 조건. 공개 미리보기. https://www.iteh.asia/catalog/standards/iso/e7852ece-5e87-400f-9408-26c99511695c/iso-21360-2-2020 |
| ISO 3567:2026, 제2판; ISO 27893:2026, 제2판 | 각각 §1, 교정 및 불확도 관련 절 | 진공계 직접비교 교정 및 불확도 산정. 2026년판 공식 개요/미리보기 확인, 전문 유료. https://www.iso.org/standard/85890.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/58/85889.html |
| Walter Umrath 편, Leybold, 2016년 12월 개정본 | §§1.5.2–1.5.3, 식 1.24–1.28; §§2.3.1–2.3.4 | 엔지니어링 계산식. PDF 판 번호는 별도 확인되지 않음(not found); 발행본은 Part No. 199 90, 서문 날짜 2016-12. https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf |
| Pfeiffer, *Vacuum Technology Book*, Vol. II, Part 2 | §1.2.8, Fig. 1.8, 식 1-18–1-22 | 간단 합산 근사 및 초크 유동에 대한 공학 지침. 명시적 판 번호 not found. https://www.pfeiffer-vacuum.com/api/empolis/resource/environment/project1_p/documents/pfeifferSharepointProd/10256-vacuum-technology-book-ii-part-2.pdf |
| Sharipov & Seleznev, 1998, JPCRD 27(3), 657–706 | §2.9, §3, §5 | 기체-벽 상호작용, 긴 관 및 유한 길이 관의 희박유동 기준 자료. https://srd.nist.gov/jpcrdreprint/1.556019.pdf |
| Tison, 1993, Vacuum 44, 1171–1175 | §§2–5, Eq. 1–4, Figs. 1–5 | 실제 고압력비 모세관 실험, Knudsen 및 slip 근사 비교. https://doi.org/10.1016/0042-207X(93)90342-8 ; https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920807 |
| NASA-STD-7009B, 2024-03-05 | §1 및 M&S credibility 체계 | 의도된 용도에 대한 판정 기준을 프로젝트가 정하도록 하는 근거. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 |
| JCGM 100:2008 (GUM) | §§4–6, 측정불확도 전파 | 입력량과 측정량 불확도 평가. https://doi.org/10.59161/JCGM100-2008E |

ISO의 측정 규격을 특정 전이 컨덕턴스 식의 정확도 보증으로 오해하지 않는다. 또한 제조사 기술서는 공학 참고자료이지 모든 실제 형상의 검증 증거가 아니다.

## 2. (a) 공정 경계와 계측

### 2.1 경계

공정 시작은 챔버의 초기 기체 상태가 준비되고 배기 밸브가 실제로 열리는 시각이다. 종료는 지정 위치의 절대압이 목표압 이하가 되는 사건 또는 사전 지정 종료시간이다. 목표에 도달하지 않으면 도달시간을 임의로 채우지 않고 미도달로 기록한다. 권고하는 경계는 다음과 같다.

    유입/누설/벽면 방출 -> [용기 V_c, p_c, T_c]
                             -> [포트·밸브·배관 C(p,T)]
                             -> [펌프 입구 p_s]
                             -> [펌프 S(p_s,gas,rpm,backing)]
                             -> 배압 경계

챔버 내부의 자유 기체 부피와 배관 내부 부피를 구분한다. 배관 압력 변화와 저장량을 무시할 수 없는 경우 펌프측 별도 체적 V_s를 둔다. 가스 유입, 밸브 및 펌프 구동 이력은 입력이며 목표압, 압력 이력, 배기량, 유동 영역 이력은 출력이다. 물리 근거: Leybold §§1.5.2–1.5.3 및 2.3 https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf ; ISO 21360-1 §5.3.2 Fig.6 https://standards.iteh.ai/catalog/standards/iso/f4895d34-49cb-48a4-9510-46843447f682/iso-21360-1-2020 .

### 2.2 계측 계약

| 입력 또는 출력 | SI 단위 | 어떻게 측정/기록할 것인가 | 출처 및 성격 |
|---|---|---|---|
| 자유 체적 V_c, V_s | m³ | 밀폐된 내부 유체 영역 CAD 체적에서 치구·제품 체적을 제외. 독립 기준체적과 기체 팽창/압력 평형으로 교차 확인. 밸브 상태에 따라 연결되는 dead volume 포함. | 실제 기준체적 이용 사례: Kunze et al. 2024, Methods §Mass flow rate measurement facilities, https://www.nature.com/articles/s41598-024-59027-1 |
| 배관 D, L, 단면, 밸브 | m, m² | 내경과 중심선 길이 실측, 최소 단면·변형·밸브 실제 개도·엘보 및 티 위치 기록. 외경이나 DN을 내경으로 대체하지 않음. 미세관은 광학/단면 계측. | Leybold §1.5.3, https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf ; Kunze et al. 2024 Table 1, https://www.nature.com/articles/s41598-024-59027-1 |
| 기체 종, 몰질량 M, 점도 μ | kg/mol, Pa·s | 가스 공급 성적서, 조성/수분 이력 및 독립 물성식. 명목 공기를 질소·He·수증기에 무단 적용하지 않음. | Kadoya, Matsunaga & Nagashima 1985, JPCRD 14(4), 947–970, https://doi.org/10.1063/1.555744 ; Tison 1993 §3, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920807 |
| T_c(t), T_s(t), 벽온 T_w | K | 교정된 RTD/열전대 및 위치, 응답, 시각 기록. 벽 온도만 측정할 경우 기체온도 대용이라는 가정을 명시하고 과도 냉각을 확인. | ISO 21360-1 §5.3.1, https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/99/79940.html ; Kunze et al. 2024, https://www.nature.com/articles/s41598-024-59027-1 |
| p_c(t), p_s(t), p_back(t) | Pa 절대압 | 교정 진공계를 용기와 펌프 입구에 각각 배치. 여러 범위는 중첩 구간 확인. 영점, 가스 의존성, 응답, 교정서 및 원시 시각을 보존. | ISO 3567:2026 https://www.iso.org/standard/85890.html ; ISO 27893:2026 https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/58/85889.html |
| S_p(p_s), 펌프 기저압 p_b | m³/s, Pa | 독립 시험돔으로 gas throughput 또는 pump-down 시험; 가스 종, 속도, 가스밸러스트, 배압, 온도 및 펌프 상태별 기록. 제조사 곡선만 있으면 출처와 불확도 미확인을 명시. | ISO 21360-1 §§5.1–5.5 및 ISO 21360-2 §5.1.4, https://standards.iteh.ai/catalog/standards/iso/f4895d34-49cb-48a4-9510-46843447f682/iso-21360-1-2020 ; https://www.iteh.asia/catalog/standards/iso/e7852ece-5e87-400f-9408-26c99511695c/iso-21360-2-2020 |
| Q_load(t), 공급·밸브 이력 | Pa·m³/s, s, 개도 무차원 | 펌프 격리 후 압력상승 시험, 누설 시험, 가스 유입량 독립 측정. 시간별 운전 로그와 벽/제품 사전 이력 기록. | ISO 21360-1 §5.3.1; https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/99/79940.html ; Miki et al. 1994 §§III–IV, https://ir.soken.ac.jp/record/574/files/%E7%94%B297_%E6%9C%AC%E6%96%87.pdf |

기준체적 V_r에 압력 p_r, 미지체적 V_x에 압력 p_x를 준비한 뒤 등온 평형압 p_e를 측정하면 질량보존으로 다음 식을 얻는다(본 보고서 유도).

$$ V_x=V_r\frac{p_r-p_e}{p_e-p_x} $$

조건: 같은 기체, 같은 T, 연결 후 충분한 평형, 누설/흡착/연결관 부피 보정. 분모가 작으면 불확도가 커진다. 기준체적 실험 방법의 사례: Kunze et al. 2024, https://www.nature.com/articles/s41598-024-59027-1 .

펌프의 독립 throughput 시험은 정상상태에서 주입한 기체의 throughput Q와 펌프 입구 압력 p_s를 재어 S를 얻는다. 기저압 보정형의 간단한 표현은 S=Q/(p_s-p_b)이다. 펌프다운 시험에서는 등온·누설 무시·속도 일정 구간에서 S=(V/Δt) ln[(p_1-p_b)/(p_2-p_b)]를 유도할 수 있다. 이 단순식은 ISO의 상세 보정식 전체를 대신하지 않는다. ISO 21360-1 §5.1.6은 throughput 시험의 유량 표준불확도 2.5%, 압력 표준불확도 3% 미만을 제시하고 전체 체적유량 불확도 10% 미만을 요구한다. §5.3.2–5.3.3은 시험돔 부피를 예상 체적유량×120 s 이상, 빠른 밸브의 개폐시간을 0.5 s 미만, 측정 구간을 8 s 초과로 규정/권고한다. ISO 21360-2 §5.1.3은 소형 펌프 예시를 0.01 m³/s까지로 제시한다. 이는 펌프 시험 조건이며 공장 챔버 크기나 시뮬레이터 오차 허용치가 아니다. https://standards.iteh.ai/catalog/standards/iso/f4895d34-49cb-48a4-9510-46843447f682/iso-21360-1-2020 ; https://www.iteh.asia/catalog/standards/iso/e7852ece-5e87-400f-9408-26c99511695c/iso-21360-2-2020 .

## 3. (b) 지배방정식

### 3.1 기호와 단위

| 기호 | 뜻 | 단위 |
|---|---|---|
| t, h | 물리 시간, 내부 적분 간격 | s |
| p_c, p_s, p_b, p_1, p_2, p̄ | 챔버, 펌프 흡입, 기저, 관 양단 및 평균 절대압 | Pa |
| V, V_i | 자유 기체 체적 | m³ |
| n, m_g | 기체 몰수, 질량 | mol, kg |
| R, k_B, M, m_0 | 보편기체상수, Boltzmann 상수, 몰질량, 단일 분자 질량 | J/(mol·K), J/K, kg/mol, kg |
| R_s=R/M, T | 비기체상수, 절대온도 | J/(kg·K), K |
| Q, C, S_p, S_eff | 기체 throughput, 컨덕턴스, 펌프 속도, 챔버 유효 속도 | Pa·m³/s, m³/s, m³/s, m³/s |
| D, L, a=D/2, A | 관 내경, 길이, 반경, 면적 | m, m, m, m² |
| μ, λ, Kn, Re, Ma | 점도, 평균자유행로, Knudsen·Reynolds·Mach 수 | Pa·s, m, 무차원 |
| W | 분자유동 투과확률 | 무차원 |
| Q_load | 누설·방출·공정 유입의 합 | Pa·m³/s |

단위 정의는 ISO 21360-1 §§3–4 및 Leybold §1.5에 맞춘 SI 구현 계약이다. https://standards.iteh.ai/catalog/standards/iso/f4895d34-49cb-48a4-9510-46843447f682/iso-21360-1-2020 ; https://www.leybold.com/en-us/knowledge/vacuum-fundamentals/fundamental-physics-of-vacuum/how-to-calculate-vacuum-conductance .

단위 변환: 1 L/s=10⁻³ m³/s, 1 mbar=100 Pa, 1 Torr≈133.322 Pa. 1 micron Hg=10⁻³ Torr. 질량유량과 throughput의 관계는 같은 기준온도 T에서 Q=R T·dn/dt=R_s T·dm/dt이다. 표준상태 체적유량(sccm 등)과 펌프 입구에서의 실제 체적유량 S는 구별해야 한다.

### 3.2 용기의 상태방정식 및 보존식

이상기체 가정에서

$$ pV=nRT=m_g R_s T. $$

같은 온도에서 유입/유출 throughput을 환산하면 고정 체적에서

$$ V\frac{dp_c}{dt}=Q_{\rm load}-Q_{\rm line}+\frac{p_c V}{T_c}\frac{dT_c}{dt}. $$

등온이면 마지막 항을 제거한다.

$$ Q_{\rm line}=C(p_c,p_s,T)(p_c-p_s),\qquad Q_{\rm pump}=S_p(p_s,T,g,\omega,p_{\rm back})(p_s-p_b). $$

여기서 g는 가스 종류, ω는 회전수 또는 펌프 속도 상태다. 기저압을 무시할 때 Q_pump=p_s S_p. 위 p_b 보정은 단순 순배기 모델의 제안이며 제조사/표준에 정의된 gross speed, net speed, 기저압 보정을 중복 적용하면 안 된다.

배관 저장량이 작고 준정상인 경우:

$$ Q_{\rm line}=Q_{\rm pump},\qquad V_c\dot p_c=Q_{\rm load}-Q_{\rm line}. $$

고정 C, 고정 S_p, p_b=0이면 두 식을 결합하여

$$ S_{\rm eff}=\frac{CS_p}{C+S_p},\qquad \frac{1}{S_{\rm eff}}=\frac1C+\frac1{S_p}. $$

p_b가 0이 아니면 상수 계수에서 Q=S_eff(p_c-p_b). 일반적으로 C와 S_p가 국소 압력 함수이므로 p_s를 미지수로 풀어야 한다. p_s를 p_c로 치환하거나 C의 평가 압력을 무조건 p_c로 놓는 것은 근사이며 별도 검증해야 한다.

비등온/가변 체적/혼합가스의 확장에서는 각 종 몰수 n_i와 필요시 에너지 상태를 직접 적분하고 p=Σn_i RT/V로 복원한다. 단일 온도 throughput 식을 온도가 다른 노드에 그대로 보존량으로 공유하지 말고 몰 또는 질량 유량으로 공유한다. 비등온 원식의 예: Kunze et al. 2024 식 (1)–(5), https://www.nature.com/articles/s41598-024-59027-1 . 직렬 속도식은 Leybold 식 (1.24), https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf . 본 절의 나머지 식은 이 관계 및 이상기체식에서 유도한 모델 계약이다.

### 3.3 유동 영역 판정

희박성은 압력만으로 판정하지 않고 해당 통로의 특성 길이를 함께 사용한다. 이 모델에서는 원형관의 D를 기준으로 Kn_D=λ/D를 정의한다. 반경 기준 문헌은 Kn_a=λ/a=2Kn_D로 변환한다. 단단한 구형 분자의 단순 평균자유행로 모델은 λ=k_B T/(√2 π σ² p), σ는 유효 충돌 직경[m]이다. 실제 물성 데이터와 일치하는 다른 λ 정의도 사용할 수 있으나 정의를 함께 저장한다. Tison은 점도에 근거한 λ 정의를 사용한다(원문 p.1173 각주). 희박유동에는 gas-wall accommodation도 관여한다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920807 ; Sharipov & Seleznev 1998 §§2.9, 3, https://srd.nist.gov/jpcrdreprint/1.556019.pdf .

| 영역 | Leybold, 공기 20 °C 긴 원형관, x=D[m]·p̄[Pa]의 수치 | 처리 |
|---|---:|---|
| 점성 층류 극한 | x > 0.6 Pa·m | Poiseuille 극한을 사용 가능하나 층류·저관성 확인 |
| 전이 영역 | 0.01 ≤ x ≤ 0.6 Pa·m | 완전 Knudsen 식 또는 검증된 kinetic table |
| 분자유동 극한 | x < 0.01 Pa·m | 분자유동 투과확률 기반 C |

출처: Leybold 식 (1.26)–(1.28). 원 단위 mbar·cm는 수치상 Pa·m와 동일하다. https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf . Pfeiffer의 Fig.1.8은 전이 경계를 Kn≈0.01 및 5로 나타낸다. 서로 다른 Kn 정의와 허용 오차 기준을 같은 절대 스위치로 혼용하지 않는다. https://www.pfeiffer-vacuum.com/api/empolis/resource/environment/project1_p/documents/pfeifferSharepointProd/10256-vacuum-technology-book-ii-part-2.pdf .

Re=ρ|u|D/μ=4|dm/dt|/(πDμ), Ma=|u|/c_s; ρ[kg/m³], u[m/s], c_s[m/s]는 밀도, 평균 유속, 음속. Kn이 작아도 고속/난류/초크 유동 가능성을 별도로 판별한다. 정확한 임계 Re나 Ma를 모든 형상에 적용할 단일 검증값은 not found. 특히 펌프다운 초기에 밸브·오리피스에서 음속 제한이 생길 수 있으므로 층류 식을 대기압까지 자동 연장하지 않는다. Pfeiffer §1.2.8 blocked flow, 위 URL; Tison §4, 위 URL.

### 3.4 점성 및 분자유동 극한

정상, 완전 발달, 등온, 압축성 이상기체, 층류의 원형관에서 평균 압력 p̄=(p_1+p_2)/2를 쓰면

$$ C_v=\frac{\pi D^4}{128\mu L}\bar p,\qquad Q_v=\frac{\pi D^4}{256\mu L}(p_1^2-p_2^2). $$

분자유동에서 평균 분자속도 v̄=√(8RT/(πM)), 오리피스의 C_o=A v̄/4. 관의 C_m=C_o W. 길고 곧은 원형관, 확산 반사 극한에서 W≈4D/(3L)이므로

$$ C_m=\frac{\pi D^3}{12L}\sqrt{\frac{8RT}{\pi M}}. $$

분자유동에서 C_m은 등온·고정 기체/형상 아래 압력과 독립이다. 짧은 관의 투과확률은 반드시 별도로 계산하며 긴 관 근사를 쓰면 W가 1을 초과할 수도 있으므로 물리적으로 잘못된다. CERN JUAS 2013, Paolo Chiggiato & Roberto Kersevan, p.35, https://indico.cern.ch/event/218284/contributions/1520555/attachments/352229/490756/JUAS_2013_Vacuum_Technology-3.pdf ; Leybold §§1.5.2–1.5.3, https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf ; Sharipov & Seleznev 1998, §§2.11, 3, https://srd.nist.gov/jpcrdreprint/1.556019.pdf .

### 3.5 권고 모델: 완전 Knudsen 보간

Leybold 식 (1.26)의 원 단위: d,l[cm], p̄[mbar], C[L/s], 공기 20 °C, l≥10d.

$$ C_K=135\frac{d^4}{l}\bar p+12.1\frac{d^3}{l}\frac{1+192d\bar p}{1+237d\bar p}. $$

SI 변환(본 보고서 유도): D,L[m], p̄[Pa], C[m³/s].

$$ C_K=1350\frac{D^4}{L}\bar p+121\frac{D^3}{L}\frac{1+192D\bar p}{1+237D\bar p}. $$

1350의 단위는 (Pa·s)⁻¹, 121은 m/s, 192 및 237은 (Pa·m)⁻¹. x=Dp̄에 대한 식이므로 mbar·cm 값을 Pa·m로 바꾸면서 x 계수를 추가로 100배 변환하면 오류다. 점성항과 분자항의 합산과 달리 전이 영역의 완만한 최소값을 표현한다. x→0이면 C_m, x→∞에서는 C_v가 지배한다. 이 완전식을 유효 범위 전체에서 연속적으로 사용하는 것이 권고안이다. 영역 태그는 진단·모델 적합성 검사용으로만 사용하고 구간 경계에서 압력 상태를 초기화하지 않는다. https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf .

단순 C_v+C_m은 Pfeiffer §1.2.8의 공학적 근사이며 기본 모델의 비교 기준으로만 사용한다. 조화평균으로 C_v와 C_m을 섞으면 p→0에서 C→0이 되어 올바른 분자유동 극한을 잃는다(식으로부터의 귀결). 출처: https://www.pfeiffer-vacuum.com/api/empolis/resource/environment/project1_p/documents/pfeifferSharepointProd/10256-vacuum-technology-book-ii-part-2.pdf .

Tison (1993) Eq.(2)은 반경과 평균자유행로를 쓰는 형태를 제시한다.

$$ C_K=\frac{\pi a^4\bar p}{8\mu L}+\frac{4a^3}{3L}\sqrt{\frac{2\pi k_BT}{m_0}}\frac{1+2.507(a/\lambda)}{1+3.095(a/\lambda)}. $$

이 식의 2.507, 3.095는 무차원이다. 평균자유행로 정의와 물성에 주의하여 사용한다. 가스별 모델의 후보이지만 공기 20 °C 기술서 계수와 임의 혼합하지 않는다. 큰 압력비에 대해서는 본래 작은 압력 구배용 국소식을 관을 따라 적분하는 방법이 검토되어 왔다. 국소 K(p)=L C_K(p) [m⁴/s]를 정의하고 등온·국소 준정상 가정에서

$$ Q_{\rm int}=\frac1L\int_{p_2}^{p_1}K(p)\,dp. $$

이 식은 본 보고서의 일반화 유도이며 적분형 보간 역시 실제 고압력비 실험에 대한 보편적 정확도가 보장되지 않는다. Tison은 큰 압력비 자료에서 이론 및 경험식 간의 차이를 지적한다. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920807 .

### 3.6 압력 의존 펌프 및 연결망

각 시간에 p_c, T, 밸브, 펌프 상태를 주고 다음 잔차를 푼다.

$$ F(p_s)=C(p_c,p_s,T)(p_c-p_s)-S_p(p_s,\ldots)(p_s-p_b)=0. $$

정상 순방향·양의 컨덕턴스 조건에 p_c≥p_b인 단일 분기를 대상으로 [p_b,p_c]에서 브래킷을 구성한다. 근 존재, 잔차, 물리적 분기 선택을 확인한다. 비단조 펌프 특성, 역류, 압축비 한계는 별도의 상태/조건을 요구한다. 곡선 외삽은 금지하고 지원 압력·배압 밖에서는 out-of-domain을 반환한다. Miki et al. 1994 Fig.2는 실제 유효 속도가 전이 영역에서 최대점을 가질 수 있음을 보여준다. https://ir.soken.ac.jp/record/574/files/%E7%94%B297_%E6%9C%AC%E6%96%87.pdf .

직렬, 병렬 관계:

$$ C_{\rm series}^{-1}=\sum_j C_j^{-1},\qquad C_{\rm parallel}=\sum_j C_j. $$

상수 컨덕턴스에 대해 직접 적용되며 압력 의존 C_j는 각 요소 양단 압력에서 평가하고 내부 노드의 유량 보존을 풀어야 한다. 저장 체적이 있으면 각 노드에 V_i dp_i/dt=ΣQ_in−ΣQ_out+Q_load,i를 부여한다. 근거 Leybold 식(1.24–1.25), https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf . 임의 3차원 엘보와 근접 엘보 상호작용에 대한 단일 범용 전이식 계수 및 오차 한계: not found. 형상별 실측/분자궤적 또는 continuum/kinetic solver 검증으로 승격한다.

### 3.7 이산시간 계산

상수 S_eff, 일정 Q_load, 일정 p_b인 구간의 정확해:

$$ p_\infty=p_b+Q_{\rm load}/S_{\rm eff}, $$
$$ p_{k+1}=p_\infty+(p_k-p_\infty)e^{-S_{\rm eff}h/V}. $$

무부하에서 목표압 p*에 도달하는 시간:

$$ t_*=\frac{V}{S_{\rm eff}}\ln\frac{p_0-p_b}{p_*-p_b}. $$

p*≤p_∞이면 유한 시간 도달이 보장되지 않는다. S_eff=0인 경우에는 V dp/dt=Q_load를 별도로 적분한다. 이 식은 Leybold §2.3 및 Fermilab Fitzpatrick 1987 p.3의 지수 감소식을 확장한 유도이다. https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf ; https://lss.fnal.gov/archive_notes/d0-en/fermilab-d0-en-117.pdf .

일반 압력 의존 모델은 다음 중 하나를 사용한다(구현 권고).

- 상태는 몰수 또는 양의 절대압; 펌프 입구 대수방정식과 보존식은 동일 시점에 계산.
- 적응형 ODE/DAE 적분 또는 backward Euler: p_{k+1}=p_k+h[Q_load(t_{k+1})−Q_line(p_{k+1})]/V. 비선형 잔차와 양의 상태를 확인한다.
- 준정상 계수를 한 작은 substep에서 동결한 지수 갱신은 빠른 근사. 전이 구간/밸브 사건에는 substep을 쪼개고 h, h/2, h/4에서 압력 및 도달시간 수렴을 확인.
- 큰 외부 게임 tick과 물리 적분 간격을 분리한다. 단순 Euler가 음압을 만든 뒤 0으로 자르는 방식은 질량보존을 깨므로 금지한다.
- 밸브 개폐, 펌프 cut-in, 목표압 통과 시점을 이벤트로 기록한다. 양의 압력에서 로그 스케일 출력 및 목표시간의 내부 이벤트 시각을 보존한다.

이것은 위 보존식에서 얻은 수치 설계이며 특정 알고리즘의 보편 정확도를 주장하지 않는다. 수치 검증 기준은 NASA-STD-7009B의 verification/validation 구분에 따른 프로젝트 제안이다. https://standards.nasa.gov/standard/NASA/NASA-STD-7009 .

## 4. (c) 출판 계수, 측정 조건, 유효 범위

### 4.1 출판 값과 계측값을 구분

| 출처/항목 | 값 및 단위 | 조건 | 사용 판정 |
|---|---|---|---|
| Leybold 점성 계수 | 1350 (Pa·s)⁻¹, SI로 환산 | 공기 20 °C, L/D≥10, 층류 | 식의 기준값. 독립 실험 불확도 not found. https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf |
| Leybold 분자 계수 | 121 m/s, SI로 환산 | 동일 가스/온도/긴 원형관 | 기준값. 재질별 범위 not found. 같은 URL |
| Leybold 전이 계수 | 192, 237 (Pa·m)⁻¹ | 동일 조건 | 완전 Knudsen 식 상수. 통계 신뢰구간 not found. 같은 URL |
| Knudsen 반경식, Tison Eq.2 | 2.507, 3.095, 무차원 | 작은 압력 구배용 원형관식 | 일반 가스 후보, λ 정의와 세트로 사용. https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920807 |
| Tison Eq.4의 수정 계수 | 0.1472, 3.50, 5.17, 무차원 | 명목 일정 내경 스테인리스 모세관, 큰 압력비 | 해당 데이터에 피팅한 값이며 일반 배관 상수가 아님. 같은 URL |
| Tison Eq.4의 형상 피팅값 | a=1.08 μm, L=2 mm | 일정 내경 모세관 | 실제 정밀 실측치가 아니므로 독립 기하 입력으로 사용 금지. 같은 URL |
| Miki et al. 실제 유효 속도 | N₂ roughing line 약 48 L/s(압력 <10⁻³ Torr), main line 약 150 L/s(10⁻⁴ Torr대) | 초건조 N₂, 알루미늄 UHV, 정상 throughput 측정 | 해당 장치의 실측. 펌프 명목 속도 250 및 1600 L/s는 별도. https://ir.soken.ac.jp/record/574/files/%E7%94%B297_%E6%9C%AC%E6%96%87.pdf |
| Miki et al. 환산 컨덕턴스 | N₂ roughing 59 L/s, main 160 L/s; H₂O 73 및 200 L/s | 분자유동, 측정 S_eff 및 명목 S_p로 역산 | 독립 관 컨덕턴스 실측이 아님. 같은 URL |
| 점도 물성 | Kadoya et al. 1985의 건조 공기 상관식 범위 85–2000 K, 최대 100 MPa | 비희박 벌크 물성 상관식 | 이 범위가 Knudsen 펌프다운 모델의 유효 범위를 뜻하지 않음. 저압·온도별 실제 사용값은 물성식에서 취득. https://doi.org/10.1063/1.555744 |
| 범용 누설률/방출가스율/펌프 속도, accommodation의 통계 범위 | not found | 재질·표면·습도·처리·기체·펌프 이력 의존 | 개별 장치에서 독립 측정 또는 제한된 문헌 사례만 사용 |

유효 계수의 실험 간 범위라고 해서 2.507–3.50 등의 단일 구간으로 취급하면 안 된다. 모델 형태와 압력비 조건이 다르며 동일 물리량의 표본 범위가 아니다.

### 4.2 전이유동의 1차 실험 증거

**Tison, S. A. (1993), Experimental data and theoretical modeling of gas flows through metal capillary leaks, Vacuum 44(11–12), 1171–1175.** NIST 공개 원문 §2–5, Figs.1–5: https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920807 ; 출판사 https://doi.org/10.1016/0042-207X(93)90342-8 .

- 일정 내경 및 압착된 스테인리스 모세관의 유량 측정 범위는 10⁻⁸–10⁻¹⁴ mol/s. 출구압은 10⁻² Pa 미만, 압력비는 1000 초과, 입구압은 100 Pa 초과였다. 일정 내경 He 실험 범위는 100 Pa–0.4 MPa이며 다른 기체는 더 제한적이었다.
- 장치의 유량 측정 불확도는 10⁻⁶ mol/s에서 1%, 10⁻¹⁴ mol/s에서 8%라고 보고했다. 이 수치를 개별 압력계의 불확도로 오인하지 않는다.
- Fig.1에서 작은 압력 구배의 Knudsen식과 선형 Boltzmann 해는 수 % 이내 차이를 보였고 slip 모델은 분자유동 극한에서 약 20% 과소예측했다. Fig.5의 일정 내경 고압력비 실험에서는 slip 모델의 과소예측이 약 40%였다.
- 따라서 continuum slip의 전이 전 범위 외삽은 부적합하며, 압착관과 일정 내경 관에 같은 전이 계수를 강제하지 않는다. 해당 논문의 Fig.5는 정상 유량/컨덕턴스 자료이지 챔버 압력-시간 원자료가 아니다. 원본 기계 판독용 표는 not found.

**Marino, L. (2009), Experiments on rarefied gas flows through tubes, Microfluidics and Nanofluidics 6, 109–119.** 기관 저장소 초록 및 공개 논문 사본 §2–3 확인: https://hdl.handle.net/11573/41385 ; https://doi.org/10.1007/s10404-008-0311-7 ; https://www.researchgate.net/publication/225992070_Experiments_on_rarefied_gas_flows_through_tubes .

실험은 설정한 유량과 양단 압력으로 원형관의 컨덕턴스를 평가했다. 긴 관 묶음의 내부 반경 (55±1) μm, 길이 (150±0.05) mm, 짧은 관 L/D=0.5,1,1.5,2,4,8. 반경 기준 입구 Kn 범위 0.001–100. 절대압 센서 MKS 672의 명시 정확도는 읽기값의 0.12%, 차압 센서 MKS 223은 0.3%. 낮은 유량에서 질소, 높은 유량에서 공기를 사용했다. 센서의 명시 정확도를 전체 실험의 확장불확도로 대체할 수 없다. 이 연구는 긴 관과 짧은 관의 구분 및 계수 독립 측정의 근거이지 압력시간 검증자료는 아니다.

**Sharipov & Seleznev (1998), Data on Internal Rarefied Gas Flows, JPCRD 27, 657–706.** NIST 공개 평가 자료 https://srd.nist.gov/jpcrdreprint/1.556019.pdf . 다양한 희박도, 관 길이, 산란 경계에 따른 kinetic 계산자료를 정리하고 있다. 고정밀 모델은 해당 표의 압력/온도 구배, rarefaction 정의, accommodation 가정을 그대로 따라야 한다. 임의 CAD 원형관에서 모든 압력비에 대한 검증 오차 상한은 not found.

### 4.3 적용 실패 조건과 승격

| 조건 | 기본식 실패 이유 | 처리 |
|---|---|---|
| L/D<10, 복잡한 입구/엘보/밸브 | 긴 원형관 가정 위반 | 분자유동 투과확률 또는 실측 국소 C, 고압은 별도 유동 모델. Leybold §1.5.3, https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf |
| 큰 압력비 또는 국소 유동 영역의 공간 변화 | 평균압으로 국소 Kn 변화가 가려짐 | 적분형/분할 관/kinetic 모델 비교, 고압력비 별도 실험. Tison §4–5, https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920807 |
| 난류·관성·초크 유동 | 점성 층류 완전발달식 범위 밖 | 압축성 continuum/밸브 모델로 전환 또는 입력 거부. Pfeiffer §1.2.8, https://www.pfeiffer-vacuum.com/api/empolis/resource/environment/project1_p/documents/pfeifferSharepointProd/10256-vacuum-technology-book-ii-part-2.pdf |
| 가스 온도 급변 | 압력 변화에 기체량 변화뿐 아니라 냉각/가열이 기여 | 에너지 상태 추가, 기체온도 계측. ISO 21360-1 §5.3.1 https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/99/79940.html |
| 습윤 제품·기체흡착·증발·벽 방출·가상누설 | Q_load가 시간 및 표면 상태의 함수 | 독립 방출·흡착 모델과 연결. Miki et al. 1994, https://ir.soken.ac.jp/record/574/files/%E7%94%B297_%E6%9C%AC%E6%96%87.pdf |
| 기저압/압축비/배압/시동 제한 | S(p) 자체가 바뀌거나 역류·포화 | 펌프 맵과 실제 rpm, interlock 및 배압 측정. ISO 21360-1 §§5.4–5.5, https://standards.iteh.ai/catalog/standards/iso/f4895d34-49cb-48a4-9510-46843447f682/iso-21360-1-2020 |
| 비등온 희박가스 또는 혼합가스 | 단일 T, 단일 가스 벽산란 가정 위반 | 종별 몰수, 에너지, 열천이 필요성 판정. Sharipov & Seleznev §§2.13, 5.3, https://srd.nist.gov/jpcrdreprint/1.556019.pdf |

## 5. (d) 공개 압력-시간 데이터 및 독립성 판정

### 5.1 Miki–Itoh–Enomoto–Ishimaru: 실제 초고진공 배기

M. Miki, K. Itoh, N. Enomoto, H. Ishimaru (1994), *Characteristics of extremely fast pump-down process in an aluminum ultrahigh vacuum system*, Journal of Vacuum Science & Technology A 12(4), 1760대(확인한 원문 pp.1762–1765), Miki 1994 학위논문 부록 B에 논문 원문 수록. https://ir.soken.ac.jp/record/574/files/%E7%94%B297_%E6%9C%AC%E6%96%87.pdf .

실험 입력: 알루미늄 주 챔버 8 L, 표면적 2600 cm²; 밸브와 연결관까지 포함한 배기 부피 약 10 L. Roughing branch ICF114 밸브와 Edwards 250 L/s TMP, rotary backing; main branch ICF152 밸브와 1600 L/s cryopump. N₂ 초건조 가스의 760 Torr 초기압, 10분 유지 후 roughing branch 개방. TMP run-up 약 80 s. S-P gauge에서 10⁻⁵ Torr 미만 이후 B-A gauge로 전환하며 main branch를 열고 roughing branch를 닫는다. Case A는 moisture trap, case B는 moisture trap+MonoTorr로 가스 전처리가 다르다. 별도의 낮은 초기압 0.75/0.075 Torr 실험도 있다. 원문 §§II–IV, Figs.1–7.

| 원문 위치 | 실제 공개 자료 | 활용 |
|---|---|---|
| Fig.1 | 장치 개략도 및 명목 치수/속도 | topology 비교 |
| Fig.2 | N₂ 유효 속도 대 압력 측정 | 전이에서 S_eff가 달라짐 확인 |
| Fig.3 | 유효 속도 및 TMP 회전수 대 시간 | 시동상태 모델 검토 |
| Figs.4, 6 | 760 Torr 초기압의 A/B 압력시간 곡선 및 30–50 s 확대 | 실제 곡선의 특징 비교 |
| Figs.5, 7 | 0.75/0.075 Torr 초기압, 0–6 s 확대 | 작은 초기압의 교차조건 시험 후보 |
| Table I, p.1764 | A/B의 압력 도달시간 표 | 수치 비교 가능한 일부 결과 |

Table I의 일부를 단위와 함께 옮기면 다음과 같다(문헌의 관측값; 전이 모델의 계수 피팅에 쓰지 않는다).

| 압력 [Torr] | Case A [s] | Case B [s] |
|---:|---:|---:|
| 10⁻⁷ | 90 | 80 |
| 10⁻⁸ | 250 | 150 |

S-P 게이지 응답 약 10 ms, 사용 구간 1–10⁻⁵ Torr. B-A 게이지 측정 하한 약 10⁻¹¹ Torr. 이 값은 측정응답 및 범위이지 절대압 교정 불확도가 아니다. 논문 내 이 곡선 전 구간에 대한 수치화된 압력 교정 불확도, 연결관의 실측 내경/길이 전체, 독립 펌프 입구 속도맵 및 완전한 밸브 구동 시각 원자료: not found. 기계 판독 가능한 전체 p(t) 표: not found. 일부 그림과 Table I은 접근 가능하다. 출처 위 학위논문 부록 B. 해당 연구의 저압곡선에서 재료 및 기체의 방출 현상까지 존재하므로 전이 컨덕턴스 단독의 합격 증거로 삼지 않는다.

### 5.2 Fermilab CC Cryostat: 산업 규모의 실제 시간표

J. B. Fitzpatrick (1987-10-13), *CC Cryostat Vacuum Pumping Efficiency*, Fermilab D-Zero Engineering Note 3740.214-EN-117, FERMILAB-D0-EN-117. https://lss.fnal.gov/archive_notes/d0-en/fermilab-d0-en-117.pdf ; https://doi.org/10.2172/1030703 .

계산에 사용한 inner vessel 부피 4.59×10⁴ L(약 45.9 m³), 배관 길이 약 842 cm, 내경 9.83 cm, 90° long-sweep elbow 및 tee. Stokes 1721-S의 rough pump 명목 150 cfm, blower 1600 cfm, blower cut-in 10 mm Hg. 보고서의 실제 실험은 계산과 '유사한' 구성이라고 밝히므로 모든 명목 치수를 실제 실험 확정값으로 격상시키지 않는다. 계산 가스는 20 °C 공기; 실제 기체 조성/온도 이력은 not found.

원문 p.6 *ACTUAL INNER VESSEL PUMPDOWN*에 있는 실측표:

| 절대압 [μm Hg] | 경과시간 [h] |
|---:|---:|
| 760000 | 0 |
| 217578 | 0.33 |
| 20721 | 0.83 |
| 1000 | 1.00 |
| 160 | 1.17 |
| 90 | 1.33 |

원문 p.5 *ACTUAL ANNULAR SPACE PUMPDOWN DATA*에는 누설 발견/수리 때문에 장시간 지연된 별도 데이터가 있고, 후속 overlay plot도 수록되어 있다. p.4 계산표와 p.6 실측표를 구분해야 한다. 문헌에서 inner vessel 1000 μm Hg 도달 계산시간 0.84 h와 실측 1.00 h를 보고한다. 차이의 원인은 저자의 추정이며 실제 구성의 차이와 펌프 효율 불확실성이 남아 있다. 사용 진공계 모델/교정 불확도, 실제 펌프 속도곡선, 실제 배관 전 요소 치수, 희박 영역까지의 전체 압력 이력: not found. https://lss.fnal.gov/archive_notes/d0-en/fermilab-d0-en-117.pdf .

따라서 이 자료는 대형 시스템, blower cut-in, 실제 로그 포맷의 회귀시험에 유용하나 전이 전후의 엄격한 독립 모델 검증 자료로는 부적합하다.

### 5.3 공개 원자료가 있는 희박유동 벤치

Simon Kunze, Pierre Perrier, Rodion Groll, Benjamin Besser, Stylianos Varoutis, Andreas Lüttge, Irina Graur, Jorg Thöming (2024), *Rarefied gas flow in functionalized microchannels*, Scientific Reports 14, 8559. https://www.nature.com/articles/s41598-024-59027-1 ; https://doi.org/10.1038/s41598-024-59027-1 .

저자 공개 원자료: Simon Kunze (2023), *Raw data of rarefied gas flow through plain and functionalized rectangular micro channels*, Zenodo v1, https://zenodo.org/records/10010163 ; https://doi.org/10.5281/zenodo.10010163 . 원자료 rawdata.zip(66.2 MB, 공개 페이지의 MD5 6716aebdccd8c3edf507d1574d9b3eb0). 논문 Methods, Table 1, Figs.3–4, Eq.(14), Appendix A의 실험조건과 함께 사용한다. ZIP 파일 존재 및 공개 링크를 확인했으나 본 조사에서 파일 내부를 내려받아 수치 검증하지 않았다.

| 조건 | IUSTI (두 탱크 평형) | KIT/TRANSFLOW (출구 연속 배기) |
|---|---|---|
| 채널 | 높이 5.21±0.10 μm; 폭 145.22±0.21 μm; 길이 12.07±0.06 mm; 1개 | 높이 48.2±0.3 μm; 폭 1469±6 μm; 길이 12.56±0.06 mm; 20개 병렬 |
| 자유 체적 | V₁=17.6±0.4 cm³, V₂=17.2±0.6 cm³ | V₁=0.606±0.012 m³, V₂=1.2 m³ |
| 가스 | He, CO₂, 명시 순도 99.999% | He |
| 압력·계측 | 10–100000 Pa; CDG 읽기값 0.2%; 실험 동안 온도 변화 3.1 K 이내 | MKS Baratron 690 HA, hot-cathode gauge; 상세 범위는 Methods. 이 장치 압력계의 전체 교정 불확도는 not found |
| 희박 범위 | He Kn=0.03–10, CO₂ Kn=0.01–3 | 별도 정의/조건을 Methods에서 확인하고 run별로 판정 |
| 경계 | 밸브 A,B 닫음; p₁ 하강, p₂ 상승 | A 닫음, B 열림; 출구 TMP 계속 배기 |

출처: 원문 Table 1 및 Methods, https://www.nature.com/articles/s41598-024-59027-1 ; 표의 수치는 논문에 보고된 치수·계측 조건이며 각 ±의 coverage factor는 별도 확인 없이 가정하지 않는다. 작은 채널 원자료에는 time[s], T1,T2[°C], Vin,Vout[V]가 있다. 센서 full-scale[Torr]을 사용해 p[Pa]=전압[V]×full-scale[Torr]×133.32/10[V]로 변환(논문 Eq.14). Appendix A의 별도 누설 자료는 피드백/보정용으로 이용할 수 있다. KIT의 원자료는 헤더를 포함한다고 논문이 명시한다.

이 데이터는 중요한 독립 검증 기회지만 원형 긴 관이 아닌 직사각형 미세채널이다. 동일 지름으로 강제 환산하여 Leybold 원형관 모델을 검증했다고 주장하면 안 된다. 원형 모델과 동일한 질량보존 커널은 검증 가능하고, 직사각형용 closure를 별도 채택할 경우 완전한 압력시간 교차검증을 설계할 수 있다. TRANSFLOW의 독립 TMP S(p) 전체 곡선 및 배관의 전체 기하·교정서까지 공개되었는지는 not found. 따라서 downstream 압력 이력을 입력 경계로 사용하는 경우에는 배관/채널 모델 검증이지 펌프 모델의 독립 검증은 아니다.

### 5.4 추가적으로 매우 유망하나 공개성 미확정인 원형관 자료

Emil Grigorov, Felix Sharipov, Pierre Perrier, Frédéric Topin, Irina Graur (2025), *Measurements of the Poiseuille coefficient in the slip and transitional flow regimes*, Journal of Fluid Mechanics 1025, A13, online 2025-12-12. https://doi.org/10.1017/jfm.2025.10949 ; 출판사 https://www.cambridge.org/core/journals/journal-of-fluid-mechanics/article/abs/measurements-of-the-poiseuille-coefficient-in-the-slip-and-transitional-flow-regimes/28ABB73132A68343536A4F55C40C4437 .

긴 관을 통한 inlet tank 압력 감소를 측정하고 낮은 outlet pressure를 유지한 상태에서 He, Ne, Ar, N₂, Kr, Xe의 Poiseuille 계수 및 slip 계수를 구했다. 검색에서 확인된 본문 인덱스는 §6의 Fig.3, Table 3, Appendix B supplementary material에 원자료 링크가 있다고 설명한다. https://multimediafluids.uam.elogim.com/core/journals/journal-of-fluid-mechanics/article/measurements-of-the-poiseuille-coefficient-in-the-slip-and-transitional-flow-regimes/28ABB73132A68343536A4F55C40C4437 . 그러나 출판사 원문은 접근 제한 화면으로 연결되고 DOI 및 해당 미러의 본문 열기가 실패했다. 실제 다운로드 가능한 파일 URL, 정확한 관 치수, 탱크 체적, 압력계 불확도, 계수의 수치 범위: not found. 따라서 최우선 추가 확보 대상이며 현재 확보된 검증자료로 계산하지 않는다.

### 5.5 데이터 감사 결과

| 자료 | 관측 p(t) | 가스 | 기하 | 독립 펌프 맵 | 계측 불확도 | P101 용도 |
|---|---|---|---|---|---|---|
| Miki 1994 | 그림+일부 시간표 | 확인 | 부분 | 유효 속도는 별도 실측, 입구 맵 불완전 | 응답/한계 확인, 압력 전체 불확도 not found | 전이·시동·기체부하 진단 |
| Fitzpatrick 1987 | 실측표+overlay | 계산 기준 공기, 실측 이력 not found | 명목/계산값 | 명목 및 cut-in | not found | 산업 장치 회귀 |
| Kunze 2024 | 원자료 ZIP 공개 | 확인 | 직사각형, 상세 치수 | 전체 맵 not found | 일부 센서 및 기하 수치 확인 | 공통 상태/채널 검증 |
| Grigorov 2025 | 논문에 측정 및 보충자료 위치 명시 | 확인 | 상세 not found | not found | not found | 원형관 후속 확보 |
| Tison 1993, Marino 2009 | 정상 유량/컨덕턴스, p(t) 아님 | 확인 | 일부 피팅 또는 실측 | 경계 측정 | 유량/센서 일부 확인 | 전이 closure 비교 |

위 표의 각 행은 해당 절의 전체 출처 URL 및 원문 위치를 참조한다. 이번 조사에서 '전이 전후의 실물 원형 배관, 모든 계측 불확도, 전 입력 이력, 독립 펌프곡선과 원시 p(t)'를 동시에 충족하는 완전한 공개 자료는 not found. 미발견을 데이터 부재의 증명으로 해석하지 않는다.

## 6. (e) 독립 검증 설계 — held-out case

### 6.1 사전등록 실험 P101-H1 (새 실험; 아직 실행하지 않음)

목적: 공기 20 °C의 긴 원형관에서 용기 배기가 점성 층류→전이→분자유동으로 바뀔 때 압력-시간 및 목표 도달시간을 예측하는 능력을 검증한다. 아래 숫자는 문헌에서 관측한 값이 아니라 이 연구의 **제안된 시험 설계값**이다. 실측값과 설계값은 데이터베이스에서 구별한다. 검증 절차 근거 NASA-STD-7009B https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; JCGM 100:2008 https://doi.org/10.59161/JCGM100-2008E ; Leybold §1.5.3 위 원문.

| 입력 | 사전 지정 값/이력 |
|---|---|
| 가스 | 건조 공기, 조성과 수분 이력 기록 |
| 초기 상태 | p_c(0)=1000 Pa 설계값, T=293.15 K 설계값; 실제 초기 p_c, p_s, T 및 밸브측 체적 측정값을 입력 |
| 챔버 | 자유 체적 0.010 m³(10 L) 설계값; 기체팽창 또는 독립 체적 계측 |
| 배관 | 내경 D=0.010 m, 길이 L=0.50 m 설계값, L/D=50; 직관, 기하 실측 및 밸브 C 별도 확보 |
| 펌프 | 공기용, 목표 명목 속도 1 L/s급의 적합한 장치 선택; 실제 S_p(p_s), p_b, 배압, rpm 이력은 별도 시험으로 측정; 미측정 구간은 not found/보류 |
| 입력 이력 | 초기압 준비→t=0 실제 밸브 개방→공급 닫힘 유지→펌프 정상 운전 유지→목표압 0.2 Pa 또는 등록한 최대 시험시간까지 |
| 목표압 | 60, 10, 1, 0.2 Pa (제안된 챔버 목표압; 실제 영역은 관 양단 평균압으로 판정) |
| 열·누설 | T_c,T_s,T_w 동기 기록, 별도 격리 압력상승/누설 시험, 표면 건조 준비 이력 |
| 계측 | p_c,p_s,p_back, T, 밸브 실제 위치, rpm, 시간 스탬프; 교정서 및 압력계 중첩 범위 점검 |
| 반복 | 독립 준비 후 3회 이상을 초기 계획으로 등록; 장비·자원에 따라 실제 반복수와 통계적 근거를 결과 개봉 전에 확정 |
| 독립성 | 입력 맵, 누설, 기하, 초기조건만 개발팀에 제공. p_c(t), 검증 대상 p_s(t), 도달시간 및 반복 결과는 데이터 보관자가 모델/판정 규칙 freeze까지 숨김 |

설계값의 범위 확인(계산): Dp̄=0.6 Pa·m와 0.01 Pa·m에서 p̄=60 Pa 및 1 Pa이다. 챔버압과 평균압은 다르므로 목표압 자체를 영역 경계로 사용하지 않는다. 예상된 영역을 실제로 모두 통과하는지 측정된 양단 압력과 모델의 예측 양쪽에서 검사한다. 실제 기저압이나 가스부하로 인해 목표에 도달하지 못하면 실험을 합격 처리하지 않고 미도달/조건 불충족으로 분류한다.

P101-H1은 기존 Miki 등의 곡선과 독립적인 신규 실험이다. 기존 논문의 결과값은 이미 공개되어 있어 완전한 블라인드라 할 수 없다. 이 연구의 수치 합격 결과: not found(아직 시험하지 않음).

### 6.2 즉시 공개자료로 시작할 held-out P101-H0

공개 데이터에서 먼저 공통 커널 검증을 수행할 경우 Kunze et al. 2024 Zenodo v1의 TRANSFLOW plain-He 중 한 실험 run 전체를 데이터 관리자가 파일 단위로 보류한다. 정확한 ZIP 내부 파일명은 이번 조사에서 not found. 파일명을 확인하여 보류 목록과 SHA-256을 결과를 보기 전 등록한다. 다른 실험 run 및 문헌에서 closure를 정한다. 고정 입력은 Table 1의 20개 병렬 직사각형 채널(48.2 μm×1469 μm×12.56 mm), V₁=0.606 m³, He, 실제 초기압/온도, 밸브 A closed/B open, 별도 계측한 또는 기록된 downstream p₂(t) 경계이다. 예측 대상 p₁(t) [Pa], 목표압 통과시간 [s], 비교대상은 보류 run 원자료다. 출구압을 입력으로 제공받으면 p₂ 예측 오차는 평가하지 않는다. 직사각형 closure가 없으면 H0는 실행하지 않고 보류한다. IUSTI 대안은 밸브 A/B 닫힌 두 체적 압력 평형 모델로 p₁,p₂를 동시에 예측한다. 어느 쪽도 원형관 전이 계수 자체의 합격을 증명하지 않는다. https://www.nature.com/articles/s41598-024-59027-1 ; https://zenodo.org/records/10010163 .

원형관 공개 후보 P101-H0R은 Grigorov et al.의 6개 가스 중 N₂의 전체 transition run을 미개봉 보류하는 것이다. 다른 가스/정상 측정에서 모델을 정하고 N₂ 물성은 별도 가져온다. inlet pressure, outlet pressure, volume, tube geometry, gas temperature 및 calibration을 공개 자료에서 확보해야 실행 가능하다. 현재 상세 자료 확보 not found. https://doi.org/10.1017/jfm.2025.10949 .

Miki Fig.7의 0.75/0.075 Torr 중 하나의 곡선을 파일 단위 보류하는 것은 참고 수준의 회귀시험으로 유용하다. Fig.2의 유효 속도를 입력으로 쓰면 전체 배기시스템의 응답 예측이지 배관 C의 독립 검증이 아님을 명시한다. https://ir.soken.ac.jp/record/574/files/%E7%94%B297_%E6%9C%AC%E6%96%87.pdf .

### 6.3 검증 지표, 단위와 분모

측정값 y_j=p_meas(t_j)>0, 예측값 x_j=p_pred(t_j), j=1,…,N. N은 사전등록한 품질 조건 및 유효 압력 범위에 속하는 관측점 수이며, 같은 시간축으로 비교한다. 독립 검증 run에서 모델 파라미터 재조정 금지. 다음 정의는 본 연구의 판정 계약 제안이다.

$$ e_j=x_j-y_j\quad[{\rm Pa}],\qquad
{\rm RMSE}_{p}=\sqrt{\frac1N\sum_{j=1}^N e_j^2}\quad[{\rm Pa}]. $$

$$ r_j=\log_{10}(x_j/y_j)\quad[{\rm decade}],\qquad
{\rm RMSE}_{\log}=\sqrt{\frac1N\sum_j r_j^2}\quad[{\rm decade}]. $$

$$ E_{\log,\max}=\max_j|r_j|,\qquad
E_{\% ,j}=100(x_j-y_j)/y_j\quad[\%]. $$

도달 시간은 최초 목표 하향 통과 시각 t*(p*)로 정의한다(노이즈에 대한 지속시간/hysteresis는 사전등록).

$$ e_t(p_*)=t^*_{\rm pred}-t^*_{\rm meas}\quad[{\rm s}],\qquad
E_{t,\%}=100e_t/t^*_{\rm meas}\quad[\%]. $$

평균값으로 압력 전이 영역이 묻히지 않도록 각 run에서 점성·전이·분자 구간별 RMSE_log와 최대오차를 별도 보고한다. 측정 해상도/범위 아래는 로그 지표를 계산하지 않고 censored 기록한다. 샘플링 속도 차이 때문에 특정 구간이 지표를 독점하지 않도록 등록된 공통 시간격자 또는 압력 decade별 층화 규칙을 쓴다. 실험 반복의 표본 수와 원시 샘플 수를 혼동하지 않는다. 비정상 샘플 제외 기준, 누설 사고, 펌프 보호정지, 목표 미도달 처리도 결과 개봉 전에 확정한다.

수치 검증에서는 고정 S의 해석해, Q=0에서 질량 유지, 반대 방향 유량, 직렬 극한, C_m 및 C_v 극한, 에너지/질량 잔차와 적분 수렴성을 검사한다. 예를 들어 등온 두 노드 보존의 잔차는 Δ(V₁p₁+V₂p₂)−∫Q_external dt [Pa·m³]로 정의한다. 이 테스트는 물리 모델의 실험 정확도와 별개다. 방법론 근거 NASA-STD-7009B, https://standards.nasa.gov/standard/NASA/NASA-STD-7009 .

### 6.4 결과를 보기 전에 허용오차를 정하는 절차

허용오차는 '논문의 오차율' 또는 측정기의 명시 정확도를 그대로 쓰는 것이 아니다. 이 모델의 의도된 사용처, 예를 들어 공정 시작 허용압과 cycle-time 일정오차에 할당한 오차 예산으로 정한다. 현재 사용자 공정에서 허용 가능한 Δp 및 Δt의 수치: not found. 따라서 이 보고서에서는 실제 공정 합격 수치를 발명하지 않는다.

1. 공정 소유자가 목표 압력 허용오차 τ_p(p) [Pa] 또는 허용 로그 오차 τ_log [decade], 허용 배기시간 오차 τ_t [s]를 공정 요구사항/안전 여유/일정의 오차예산에서 지정한다. 비대칭 오차가 중요하면 조기 통과와 지연 통과를 별개로 제한한다.
2. 독립 계측으로 입력 불확도 u_D,u_L,u_V,u_T,u_S, 기저압과 압력계·시각의 불확도를 확보한다. 서로 상관된 교정오차를 독립이라고 가정하지 않는다.
3. 입력 벡터 θ의 공분산 Σ_θ와 예측 관측량 f의 민감도 J로 u_input²≈JΣ_θJᵀ를 구한다. 강한 비선형/영역 전이가 있는 경우 입력분포 샘플링으로 예측 분포를 산출한다. u_num은 step-refinement로 얻고, u_meas는 교정·응답·동기·digitization을 포함한다. 서로 독립일 때의 단순식 u_val²=u_input²+u_num²+u_meas²; 공분산이 있다면 교차항을 더한다.
4. τ가 고정되면 신뢰/coverage 기준과 k를 미리 선택한다. 가령 정당화된 확장불확도 U_val=k u_val에 대해 |e|+U_val≤τ이면 보수적 통과, |e|−U_val>τ이면 불통과, 나머지는 판정보류로 한다. 이는 본 연구가 제안하는 guard-band 규칙이며 NASA/GUM이 정한 보편 합격식은 아니다. 시간, 로그압 모두 같은 단위의 U를 사용한다. 여러 관측점을 동시에 검사할 때 개별 k를 전체 동시 coverage로 오해하지 않는다.
5. 불확도가 요구 허용오차보다 크면 허용오차를 결과에 맞춰 넓히지 말고 실험 해상도/계측 개선 또는 용도 축소를 선택한다. 코드 해시, 입력 해시, 원자료 보류 해시, 허용오차, 구간, 지표 및 수치 solver 설정을 freeze하고 이후 개봉한다. 재보정 후에는 새로운 held-out run이 필요하다.

근거: JCGM 100:2008 §§4–6 및 §1.4(불확도 산정과 용도별 허용오차는 별개), https://doi.org/10.59161/JCGM100-2008E ; JCGM 101:2008 Monte Carlo uncertainty propagation, https://doi.org/10.59161/JCGM101-2008 ; ISO 27893:2026 https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/58/85889.html ; NASA-STD-7009B https://standards.nasa.gov/standard/NASA/NASA-STD-7009 .

내경 민감도는 특히 중요하다. 위 식을 미분하면 층류의 상대 변화 dC_v/C_v≈4dD/D−dL/L−dμ/μ+d p̄/p̄, 분자유동은 dC_m/C_m≈3dD/D−dL/L+0.5dT/T−0.5dM/M. 따라서 동일 압력과 물성에서 내경의 작은 상대 오차가 C의 상대 오차에 각각 4배, 3배의 1차 민감도로 전달된다(식에서 유도한 결과이지 독립 실험 오차율은 아니다). 실제 펌프다운 전체 민감도는 S_eff와 gas load를 포함하여 계산한다.

## 7. 공통 물리 엔진 편입 제안

사용자 제공 엔진은 CAD region/face role, 물리 모델 선택, FMI 연결, 제약 최적화, 저장/복원을 지원하며 압력 목표 연결 및 regime identification이 남은 항목이다. 다음은 기존 구조에 대한 본 보고서의 변경 제안이다.

| 구성 | 구현 계약 |
|---|---|
| Geometry adapter | 자유체적, 포트 face ID, 실제 내경, 중심선 길이, 단면 분류, L/D, 밸브·엘보 연결, 기하 불확도와 출처 |
| Medium | 기체 종/M/μ(T)/λ 정의, 기준 온도, 혼합·응축 여부, 물성 유효 범위 |
| Volume | 상태 n 또는 p, 필요시 T 및 종별 n_i, 경계 gas load; 보존 잔차 |
| Conductance | viscousLaminar, knudsenAir293, molecularTransmission, kineticTable, unsupported 등 선택; 동일 방향/단위 계약; 각 edge의 p̄/Kn/Re/Ma |
| Pump | 독립 map S_p(p_s,gas,rpm,p_back), p_b 정의, 구동/보호 상태, 속도맵 출처, 범위 밖 거부 |
| Solver | 노드 유량 평형, 이벤트/적응 substep, 양수 상태, 잔차·수렴성 검사 |
| Observer | p_c(t), p_s(t), S_eff, C, Q, Kn, p_target crossing, 압력/시간 오차 및 불확도 |
| Validation | source_id, raw_data_hash, calibration/held_out 구분, predeclared tolerance, 실제 input history, 버전, pass/fail/inconclusive |
| Snapshot | n,T, 시간, 밸브 상태, 펌프 상태, 방출 상태, 이벤트 큐, 적분기 필요 상태 및 맵 버전 저장 |

FMI 3.0.2의 canGetAndSetFMUState 및 canSerializeFMUState capability가 활성화된 FMU에서만 해당 상태 API를 사용할 수 있다. 중앙 엔진 snapshot은 FMU의 상태만 저장하고 외부 컨트롤러/이벤트 이력을 누락해서는 안 된다. 같은 초기 상태와 입력에서 재생 시 동일한 이벤트, 결과, 보존 잔차를 확인한다. FMI specification §§2.2, capability flags 및 FMU state functions: https://fmi-standard.org/docs/3.0.2/ .

구현 순서(프로젝트 제안): P101-V0 해석해/차원 검사 → V1 긴 원형관 완전 Knudsen + 독립 pump map → V2 실제 p_s와 다중 체적 → V3 공개 데이터 component replay → H1 사전등록 독립 실험 → 유효 범위 안에서만 pressure-target setpoint 최적화. 외삽 조건을 자동으로 점수에 포함하거나 실패를 숨기지 않는다. 성숙도 점수 및 실험 정확도 승격은 H1 결과와 사전 판정 계약이 확보될 때만 검토한다.

## 8. 조사 한계와 최종 권고

- 일반 웹 검색에서 ISO 전문 일부는 유료이고 Grigorov 2025 보충자료의 실제 파일과 원문 상세 계측 조건을 직접 열지 못했다. 일부 PDF 페이지 이미지 요청 실패는 텍스트 확인으로 대체했으며, Tison 핵심 Eq.2는 원문 페이지 이미지도 확인했다.
- 원형관 전체 입력과 원자료, 계측 불확도가 갖춰진 독립 pump-down 데이터는 not found. 공개 자료의 숫자는 서로 다른 실험이므로 보편 계수 범위로 합치지 않는다.
- Zenodo ZIP의 공개 위치를 확인했지만 파일 내용을 실행하거나 추출하지 않았다. 실제 장치 실험, 파라미터 추정, 예측 RMSE, 합격 결과는 not found. H0/H1은 계획이며 완료된 validation이 아니다.
- 20 °C 건조 공기·긴 원형관·등온을 초기 채택 범위로 정한 것, 노드 모델 선택, 테스트의 설계값 및 guard-band 규칙은 명시적인 사용자 수치 지시 없이 본 보고서에서 선택한 설계안이다. 공정 소유자가 실제 허용오차와 실험 계획을 승인해야 한다.

### 권고-근거 대응표 (최종)

| 우리 경우의 권고 | 이를 뒷받침하는 출처 URL |
|---|---|
| 압력 의존 컨덕턴스와 펌프 입구 상태를 질량보존식으로 연결 | https://www.leybold.com/content/dam/brands/leybold/downloads/gated/fundamentals-of-vacuum-technology-EN.pdf ; https://www.nature.com/articles/s41598-024-59027-1 |
| 긴 원형관 공기 20 °C에서 완전 Knudsen 식 연속 적용, 단순합산은 비교 기준 | https://www.leybold.com/en-us/knowledge/vacuum-fundamentals/fundamental-physics-of-vacuum/how-to-calculate-vacuum-conductance ; https://www.pfeiffer-vacuum.com/api/empolis/resource/environment/project1_p/documents/pfeifferSharepointProd/10256-vacuum-technology-book-ii-part-2.pdf |
| 높은 압력비/복잡 기하에서 kinetic table·실측으로 승격 | https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=920807 ; https://srd.nist.gov/jpcrdreprint/1.556019.pdf ; https://doi.org/10.1007/s10404-008-0311-7 |
| 펌프의 S(p), 기저압, 운전 상태를 독립 시험; 진공계 교정 및 불확도 보존 | https://www.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/07/99/79940.html ; https://www.iso.org/standard/85890.html ; https://committee.iso.org/cms/live/live/en/sites/isoorg/contents/data/standard/08/58/85889.html |
| 공개 압력시간 그림과 표를 회귀용으로 활용하되 독립 실험으로 과장하지 않음 | https://ir.soken.ac.jp/record/574/files/%E7%94%B297_%E6%9C%AC%E6%96%87.pdf ; https://lss.fnal.gov/archive_notes/d0-en/fermilab-d0-en-117.pdf |
| 직사각형 벤치의 raw data로 공통 보존 커널/별도 closure 검증; 원형관 자료 추가 확보 | https://www.nature.com/articles/s41598-024-59027-1 ; https://zenodo.org/records/10010163 ; https://doi.org/10.1017/jfm.2025.10949 |
| 신규 H1에서 입력과 결과 분리, 사용 목적 기반 허용오차·불확도 사전등록 | https://standards.nasa.gov/standard/NASA/NASA-STD-7009 ; https://doi.org/10.59161/JCGM100-2008E ; https://doi.org/10.59161/JCGM101-2008 |
| FMU와 외부 제어 상태의 저장/복원 및 capability 검증 | https://fmi-standard.org/docs/3.0.2/ |
