---
id: S104-webgpt-data
question_id: S104
domain: semiconductor-processes
source: webgpt-data
title: 현상 속도와 패턴 잔막 두께
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — RESIST_DEVELOP 행의 공정 모델·실측 연결 한계
---
# S104 · 웹 GPT 원문 · 시각: 공개 데이터 · 벤치마크 · 오픈소스

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 현상 공정에서 포토레지스트 두께 손실: 공개 데이터 · 벤치마크 · 오픈소스 조사

- 작성 기준일: 2026-11-29 (KST)
- 조사 관점: 재사용 가능한 증거(reusable evidence)만 다룬다. 공개 실측 데이터, 벤치마크 인스턴스, 오픈소스 구현, 재현 패키지, 대회 자료를 각각 어떻게 얻는지, 라이선스와 크기, 검증 가능한 항목, 검증할 수 없는 항목, 알려진 결함을 기록한다.
- 선행 문서: research-loop/results/S104/webgpt.md를 master에서 읽었다. 그 문서의 일반 공정 모델·문헌 조사·기본 계수 설명을 반복하지 않고, 거기서 충분히 다루지 않은 데이터 접근성·재현성·라이선스·검증 가능성을 확장한다. [S0]

## 요약

1. **최소 실용 모델**은 노광/PEB 뒤의 깊이별 용해 상태 \(M(z)\)를 입력으로 하는 4-parameter Mack 용해속도식과, 그 속도로 현상 전면 도달시간을 계산하는 Eikonal/Fast Marching 조합이다. 균일 막의 1D 근사에서는 \(h_{k+1}=\max(0,h_k-r_k\Delta t)\)로 단순화할 수 있다. TorchResist는 이 조합을 공개 코드로 제공하지만, 계수 보정 목표는 실제 두께 시간곡선이 아니라 상용 lithography tool의 이진 wafer image다. [S5][S6][S7]
2. **실측 두께 시간자료의 가장 직접적인 공개 출처**는 박승태(2024) 조선대학교 학위논문이다. AP2205B 양성 레지스트에서 노광·비노광 시간별 두께를 그림으로 제공하고, Mack/Dill 계수를 보고한다. 단, CSV 원자료와 계측 불확도는 찾지 못했다. [S1]
3. **실시간 계측의 좋은 공개 사례**는 Mpazaka et al.(2020)의 WLRS 논문이다. 20 Hz 반사 스펙트럼 계측으로 AR-P 양성 및 AR-N 음성 e-beam 레지스트의 두께-시간 곡선을 제공한다. 그러나 원시 CSV는 찾지 못했고, 보고된 광학 fitting \(R^2\)는 계측 불확도와 같지 않다. [S2]
4. **개발액 농도·젤·린스가 단순 Mack 모델을 깨는 사례**로 Yoshida et al.(1998)의 양성 전착(ED) 레지스트가 있다. Na₂CO₃ 농도 증가에 따라 용해속도가 비단조적으로 변하고, 현상 중 형성된 젤이 린스에서 제거된다. 일반적인 spin-coated DUV CAR의 계수 자료로 쓰면 안 되지만, 농도·표면 억제·린스 경계의 반례로 가치가 있다. 재배포 라이선스는 찾지 못했다. [S3]
5. **공개 벤치마크의 대부분은 막 두께 kinetics가 아니다.** LithoBench와 LithoSim은 mask/source/dose/defocus에서 최종 이진 resist image를 예측하는 데이터이고, LithoBench-PDE는 Eikonal \(R\to T\) 수치해를 검증하는 합성 데이터다. 이들은 광학·형상·전면 전파 코드를 시험할 수 있지만, 개발액 농도·온도별 실제 막 두께 손실이나 독립 측정 계수를 검증하지 못한다. [S9][S13][S17]
6. 조사한 공개 자료 중 **실제 DUV chemically amplified resist(CAR)의 노광·PEB·개발액 농도·온도·시간·두께·계측 불확도를 모두 기계 판독 가능한 형태로 제공하는 공개 데이터셋은 찾지 못했다.** 따라서 현재 공개 자료만으로 DUV CAR의 독립 실험 정확도를 주장하면 안 된다.

## 0. 범위, 가정, 증거 수준

### 0.1 질문의 범위

이 보고서는 양성 레지스트의 현상 중 잔여 막 두께 \(h(t)\)와 제거량 \(\Delta h(t)\)를 검증하는 공개 증거를 우선한다. 음성 레지스트는 노광에 따른 용해도 방향이 다르므로, 별도 자료로 취급한다. e-beam 데이터는 용해 kinetics의 관측 예로는 유용하지만, 광학 DUV의 노광 깊이 분포와 같은 조건으로 간주하지 않는다. [S1][S2]

### 0.2 구분 기준

- **확립된 결과**: 논문이나 데이터 카드에 직접 기록된 실험 조건, 측정 곡선, 수치해, 코드 라이선스.
- **통상적 모델링 관행**: 측정된 \(R_{\min}\), \(R_{\max}\), Mack 곡선 계수를 고정된 레지스트/현상액 조합에 맞추고, 깊이별 용해속도로 현상 전면을 전파하는 접근. [S5]
- **논쟁·제한이 있는 설명**: 계면 전기장에 의한 OH⁻ 고갈, 염석(salting-out) 젤, 표면 반응과 벌크 반응의 상대적 지배성. 재료·개발액·형상에 의존하므로 보편 계수로 간주하지 않는다. [S3][S4]

### 0.3 전제

- 입력은 개발액 접촉 직전의 레지스트 상태다. CAR이면 노광 직후가 아니라 PEB 이후의 산·탈보호 상태를 전달해야 한다. TorchResist의 공정 흐름도 노광 → PEB → 개발 → 최종 형상을 구분한다. [S5]
- 공정 출력은 현상 중의 \(h(t)\), 현상 종료 시점의 \(h_{\mathrm{dev}}\), 린스·건조 뒤의 \(h_{\mathrm{post}}\)를 구분한다. Yoshida et al.은 현상 중 젤과 린스 중 젤 제거가 다르다는 것을 보여준다. [S3]
- 공개 자료의 수치는 해당 재료·파장·현상액·온도에 종속된다. 서로 다른 재료에서 얻은 \(R_{\min}\), \(R_{\max}\), \(n\), \(a\)를 하나의 보편 범위로 합치지 않는다.

## 1. 모델 경계와 입력 계측

### 1.1 최소 공정 경계

권장 경계는 다음과 같다.

\[
\text{노광} \rightarrow
\text{PEB(해당되는 CAR만)} \rightarrow
\text{현상액 접촉} \rightarrow
\text{현상} \rightarrow
\text{린스} \rightarrow
\text{건조/후처리}
\]

현상 모델의 직접 입력은 개발액 접촉 시점의 \(M(x,y,z)\), 막 두께 \(h_0(x,y)\), 현상액 종류·농도·온도, 유동/교반, 현상 시간이다. 광학 노광량만을 현상식에 직접 넣는 것은 충분하지 않다. 노광량은 노광/PEB 모델을 거쳐 \(M\) 또는 탈보호율로 변환되어야 한다. [S5][S4]

### 1.2 입력 항목과 단위

| 입력 | 권장 기록 | 단위·정의 | 공개 근거와 주의점 |
|---|---|---|---|
| 광학 노광량 | 웨이퍼 면에서 적분한 dose, 파장/스펙트럼, 조사 시간 | \(E=\int I(t)\,dt\), mJ/cm² | AP2205B 논문은 363 nm MLT 노광과 dose sweep을 사용한다. 장비 설정값과 웨이퍼 실제 dose를 구분해야 한다. [S1] |
| e-beam 노광 | 가속 전압, dose, beam 조건 | \(\mu\)C/cm² | Mpazaka et al.은 100 keV e-beam dose를 \(\mu\)C/cm²로 보고한다. 광학 mJ/cm²와 직접 비교하지 않는다. [S2] |
| PEB | 온도, 시간, ramp/hold, 냉각 | °C 또는 K, s | CAR에서는 산 확산·탈보호가 현상 직전 상태를 결정한다. PEB 없는 비-CAR 자료와 혼합하지 않는다. [S5] |
| 개발액 | 화학종/제품명, stock lot, 희석비, 활성 농도 | mol/L, N, wt% 또는 명시된 부피비 | AP2205B는 DI water:OPD4262=3:1, Mpazaka의 AR-N은 TMAH 0.16 N, Yoshida는 Na₂CO₃ 0.10–1.00 wt%를 쓴다. 서로 환산 가능한 단위라고 가정하지 않는다. [S1][S2][S3] |
| 온도 | 개발액 욕조 온도와 가능한 경우 웨이퍼 온도 | °C 또는 K, 측정 불확도 포함 | 공개 사례는 24°C, 25.6±0.6°C, 35°C 등 서로 다른 조건을 사용한다. [S1][S2][S3] |
| 시간 | 개발액 최초 접촉을 \(t=0\)으로 하고 린스 시작/종료를 별도 기록 | s | WLRS 사례는 현상 중 실시간 측정을 수행한다. 오프라인 profilometry는 각 시간에 별도 시편을 꺼내 측정하므로 린스·건조 지연이 추가 오차가 된다. [S1][S2] |
| 유동/욕조 | 교반, 유량, 욕조 부피, 시편 면적, developer loading | mL, mm², mL/s 등 | Mpazaka et al.은 개발액 35 mL와 노출 면적 10 mm²를 명시해 개발액 부피 대비 용해량을 작게 유지했다. [S2] |
| 초기 막 두께 | 개발 전 위치별 두께 지도와 시편별 평균 | nm 또는 μm | AP2205B는 약 6 μm, Mpazaka의 AR-P는 약 380 nm, AR-N은 약 770 nm다. [S1][S2] |
| 출력 | 현상 중 \(h(t)\), \(\Delta h=h_0-h(t)\), clear time, 린스 후 두께 | nm 또는 μm, s | 시간곡선과 린스 후 잔여 두께를 혼합하지 않는다. [S1][S2][S3] |

광학 dose \(E\)와 e-beam dose \(Q_e\)는 물리량과 단위가 다르다. 공개 e-beam 자료를 DUV 모델에 연결하려면 각 공정의 흡수 에너지 분포를 별도 모델로 계산해야 한다. Mpazaka et al.은 100 keV 자료에서 20/30 keV로 개발 프로파일을 직접 예측하기 어렵다고 명시한다. [S2]

### 1.3 측정 장비와 데이터 취득

- **실시간 두께**: WLRS(white-light reflectance spectroscopy)는 반사 스펙트럼을 반복 취득하고 광학 적층 모델을 맞춰 두께를 역산한다. Mpazaka et al.은 20 measurements/s, 3648-pixel CCD, 380–1000 nm 영역을 보고한다. 약 1 μm SiO₂ 중간층이 있는 구조에서는 1 nm 수준의 두께 변화를 추적할 수 있다고 설명하며, bare Si 위에서는 실용적인 하한을 약 15 nm로 제시한다. 이는 실험 장치/구조의 측정 가능 범위 설명이지, 실험별 표준불확도 \(u\)가 아니다. [S2]
- **오프라인 두께**: AP2205B 논문은 Wyko NT9800을 사용하고, Yoshida et al.은 Sloan DEKTAK3030 surface profilometer를 사용한다. 별도 시편을 현상 시간별로 측정하는 방식은 시간축의 실제 접촉·린스 지연을 기록해야 한다. [S1][S3]
- **계측 불확도**: 조사한 세 논문/학위논문에서 장비 교정성적서, 측정 반복성의 표준편차, 전체 측정 표준불확도를 확인하지 못했다. Mpazaka의 반사 스펙트럼 fitting \(R^2\approx0.98\)은 회귀 적합도이지 두께 측정의 표준불확도가 아니다. AP2205B의 3개 시편은 반복 시편 수이지 자동으로 계측 불확도를 제공하지 않는다. [S1][S2][S3]
- **표준**: 측정 불확도 산정에는 NIST Technical Note 1297의 합성 표준불확도와 확장불확도 원칙을 사용할 수 있다. 포토레지스트 현상 두께 시간곡선의 공개 원자료 형식·측정 조건·불확도를 한 번에 규정한 공개 SEMI/ASTM 표준은 이번 조사에서 찾지 못했다. [S23]

## 2. 축약 지배식과 기호·단위

이 절은 기존 일반 조사와 겹치는 이론을 최소한으로 적고, 공개 구현·데이터의 입출력과 연결하는 데 필요한 식만 정리한다.

### 2.1 노광 후 상태: Dill형 흡수·표백 모델

TorchResist 논문은 노광에 따른 흡수와 inhibitor 감소를 다음 형태로 쓴다. [S5]

\[
\frac{\partial I(z,t)}{\partial z}
=-I(z,t)\,[A M(z,t)+B]
\]

\[
\frac{\partial M(z,t)}{\partial t}
=-C\,I(z,t)\,M(z,t)
\]

- \(I\): 막 내부 광 강도. \(E=\int I\,dt\)를 mJ/cm²로 쓰면 \(I\)의 단위는 mJ/(cm²·s).
- \(z\): 막 깊이, μm.
- \(M\): 초기 inhibitor 농도로 정규화한 잔존 비율, 무차원. 초기 상태는 1, 완전 표백 상태는 0.
- \(A,B\): 흡수 계수, μm⁻¹.
- \(C\): inhibitor 표백 계수, cm²/mJ.

AP2205B 학위논문은 \(A=0.5248\ \mu\mathrm{m}^{-1}\), \(B=0.1748\ \mu\mathrm{m}^{-1}\), \(C=6.209\times10^{-3}\ \mathrm{cm}^2/\mathrm{mJ}\)를 보고한다. 이 값은 해당 재료와 363 nm 측정 조건에 묶인 값이지 DUV CAR의 기본값이 아니다. [S1]

**구현 주의**: TorchResist 논문의 식 (7) 인쇄본은 두 번째 식의 좌변을 \(\partial I/\partial t\)로 표기하지만, 바로 앞 식 (3)의 inhibitor 감소식과 정의된 \(M\)을 고려하면 \(\partial M/\partial t\)여야 한다. 논문을 그대로 옮기지 말고 원식과 코드의 상태변수를 대조한다. [S5]

### 2.2 벌크 용해: Mack형 4-parameter 속도식

TorchResist가 사용하는 Mack형 속도식은 다음과 같다. [S5]

\[
r_{\mathrm{bulk}}(M)
=
r_{\min}
+
r_{\mathrm{amp}}
\frac{(a+1)(1-M)^n}
{a+(1-M)^n}
\]

\[
a=\frac{n+1}{n-1}(1-m_{\mathrm{TH}})^n
\]

- \(r_{\mathrm{bulk}}\): 국소 현상 속도, nm/s 또는 μm/s.
- \(r_{\min}\): 비노광부의 최소 용해 속도, 길이/시간.
- \(r_{\mathrm{amp}}\): 완전 노광부와 비노광부 사이의 속도 증가분, 길이/시간.
- \(r_{\mathrm{full}}=r_{\min}+r_{\mathrm{amp}}\): 위 식의 \(M=0\)일 때 완전 노광부 속도.
- \(M\): 잔존 inhibitor 비율, 무차원.
- \(a,n,m_{\mathrm{TH}}\): 무차원 곡선 형상 계수. \(m_{\mathrm{TH}}\)는 속도 곡선의 변곡점에 해당하는 \(M\) 값이다.

**구현 시 명명 주의**: TorchResist 논문은 식 (11)에서 \(r_{\max}\)를 완전 노광부 속도로 정의하지만, 식 (15)에서는 \(r_{\max}\) 항에 \(r_{\min}\)을 더한다. 따라서 식 (15)에서 \(r_{\max}\)는 엄밀히 말해 속도 증가분(amplitude)으로 읽어야 \(M=0\)에서 \(r_{\min}+r_{\mathrm{amp}}\)가 된다. 코드와 논문의 변수명을 그대로 복사하지 말고 내부 구현에서는 \(r_{\mathrm{amp}}\)와 \(r_{\mathrm{full}}\)을 분리한다. [S5][S7]

### 2.3 확산·반응 제한을 분리하는 벌크식

TorchResist 논문은 개발액의 표면 공급/확산과 resist 반응을 결합한 식도 제시한다. [S5]

\[
r=\frac{k_D k_R D m_3^n}{k_D+k_Rm_3^n}
\]

여기서 \(D\)는 벌크 개발액 농도, \(m_3\)는 노광 생성물 농도, \(k_D\)는 개발액 공급/확산 계수, \(k_R\)은 반응 계수, \(n\)은 반응 차수다. 논문은 식의 물리적 의미를 설명하지만, 모든 계수에 대해 독립적인 SI 단위 체계를 완전히 고정하지는 않는다. 구현에서는 \(D\)를 기준 농도로 나눈 무차원 농도로 쓰거나, \(k_DD\)와 \(k_Rm_3^n\)가 동일한 속도 단위가 되도록 계수 단위를 명시해야 한다. 공개 논문의 계수 숫자만 복사해서는 안 된다. [S5]

### 2.4 현상 전면과 이산시간 업데이트

속도장 \(r(x,y,z)\)에서 각 점에 현상 전면이 도달하는 시간 \(T\)는 Eikonal 식으로 계산할 수 있다. [S5]

\[
|\nabla T(x,y,z)|=\frac{1}{r(x,y,z)}
\]

수직 1D 근사에서는

\[
T(z)=\int_0^z\frac{dz'}{r(z')}
\]

이고, 현상 시간 \(t_{\mathrm{dev}}\)에서 \(T(z)=t_{\mathrm{dev}}\)인 등시간면이 최종 형상을 정의한다. 균일한 한 층의 국소 속도가 일정하다면 이산시간 업데이트는

\[
\Delta h_k=\min(h_k,r_k\Delta t),\qquad
h_{k+1}=h_k-\Delta h_k
\]

로 충분하다. 속도가 깊이·노광량·농도에 따라 달라지면 \(r\Delta t\)를 막 전체에 일괄 적용하지 말고 전면 도달시간을 적분한다. [S5]

### 2.5 표면 억제: 벌크 농도와 계면 농도는 같지 않을 수 있다

Schmid, Burns, Tsiartas, Willson(2002)은 양성 레지스트 표면의 산성기가 염기 개발액에서 이온화되면서 음전하를 만들고, 이 전하가 계면의 OH⁻를 밀어내 벌크 농도보다 낮은 국소 염기 농도를 만들 수 있음을 Poisson–Boltzmann(PB) 방정식과 Monte Carlo로 분석했다. [S4]

\[
\nabla^2\phi=\kappa^2\sinh\phi,\qquad
\phi=\frac{z_i e\psi}{k_BT}
\]

\[
c_i(\psi)=c_{i,\mathrm{bulk}}
\exp\left(-\frac{z_i e\psi}{k_BT}\right)
\]

\[
\kappa^2=
\frac{e^2 N_A\,1000}{\epsilon_r\epsilon_0 k_BT}
\sum_i z_i^2 C_i
\]

- \(\phi\): 무차원 전위.
- \(\psi\): 전기적 전위, V.
- \(z_i\): 이온 전하수, 무차원.
- \(e\): 기본 전하량, C.
- \(k_B\): Boltzmann 상수, J/K.
- \(T\): 절대온도, K.
- \(c_i\): 국소 이온 농도.
- \(C_i\): 벌크 이온 농도, mol/L. 식의 1000은 mol/L에서 mol/m³로 바꾸는 환산.
- \(\epsilon_r\epsilon_0\): 용액의 유전율, F/m.
- \(\kappa^{-1}\): Debye screening length, m.

Schmid et al.의 계산 예에서는 실온 0.26 M TMAH, 표면 전위 약 77 mV(평면 PHS 표면의 약 35% 이온화에 대응)에서 계면 OH⁻ 농도가 벌크보다 약 20배 낮고, 고갈 효과가 표면에서 1 nm 떨어진 곳까지 유의미했다. 이는 이 조건에서의 계산 결과이지 모든 레지스트의 실측 보정계수가 아니다. [S4]

실용적인 축약은

\[
D_s=D_{\mathrm{bulk}}
\exp\left(-\frac{z_{\mathrm{OH}}e\psi_s}{k_BT}\right),
\qquad
r_{\mathrm{eff}}=r_{\mathrm{Mack}}(M,D_s,T)
\]

처럼 유효 계면 농도 \(D_s\)를 Mack식에 넣는 것이다. 표면 전위 \(\psi_s\) 또는 농도 민감도 계수는 실험으로 정해야 한다. Schmid 논문은 PB 기반 계면 농도 설명을 제공하지만, AP2205B나 특정 DUV CAR에 바로 쓸 수 있는 보편 \(r(D_s)\) 계수를 제공하지 않는다. [S4]

### 2.6 젤/염석 억제는 전기적 계면 억제와 별개다

Yoshida et al.(1998)의 ED resist에서는 개발액 이온강도에 따른 salting-out으로 젤이 형성되고, 젤이 현상 중 막 두께에 남아 있다가 린스에서 제거된다. PB 계면 보정 하나만으로 이 현상을 모두 표현할 수 없다. 필요한 경우 다음과 같은 1-state phenomenological extension을 고려할 수 있다.

\[
\frac{dg}{dt}=k_{\mathrm{form}}(C,T,M)(1-g)-k_{\mathrm{clear}}(C,T)g
\]

\[
r_{\mathrm{eff}}=(1-g)r_{\mathrm{bulk}},\qquad
g_{\mathrm{after\ rinse}}=(1-\eta_{\mathrm{rinse}})g_{\mathrm{before\ rinse}}
\]

여기서 \(g\)는 젤/억제층의 정규화 상태(무차원), \(k_{\mathrm{form}}\)과 \(k_{\mathrm{clear}}\)는 s⁻¹, \(\eta_{\mathrm{rinse}}\)는 린스 제거율(0–1)이다. **이 식은 Yoshida 논문에서 보편적으로 확립한 법칙이 아니라, 해당 데이터에서 젤과 린스 효과가 확인될 때만 시험할 엔지니어링 확장안**이다. 이 계수들의 공개 보편 범위는 not found. [S3]

## 3. 공개된 실측 두께 시간자료

### 3.1 자료 비교

| 자료 | 재료·조건 | 공개 관측값과 위치 | 라이선스·크기 | 검증 가능 | 검증 불가·결함 |
|---|---|---|---|---|---|
| 박승태, 2024, 조선대학교 석사학위논문 [S1] | Fujifilm AP2205B 양성 resist, 초기 약 6 μm, 363 nm 노광, DI water:OPD4262=3:1, 78±1°F(약 25.6±0.6°C), soft bake 115°C 3 min | 그림 3, PDF 21쪽: 비노광 0/40/80/120 s, 완전 노광 0/15/30/45 s. 그림 4·5, PDF 22–23쪽: 0–120 mJ/cm²를 5 mJ/cm² 간격으로 바꾼 dose별 30/60/90/120 s 두께 | CC BY 2.0 Korea. 학위논문 PDF. 바이트 크기 not found. | 비노광·완전 노광의 두께 손실, 노광 dose에 따른 잔여 두께, Mack/Dill 파라미터 적합의 재현 | CSV/원시 측정 파일 not found. Wyko NT9800 계측 불확도 not found. PEB 조건은 보고되지 않음. 린스 시작/지연 상세 not found. 363 nm 조건이므로 DUV CAR 검증이 아님. |
| Mpazaka et al., 2020, Micro and Nano Engineering 9, 100070 [S2] | AR-P 6200.09 양성 e-beam resist와 AR-N 7520.18 음성 e-beam resist, 100 keV, 24°C. AR-P developer amyl acetate; AR-N developer TMAH 0.16 N. | 그림 7, PDF 6쪽: AR-N dose별 두께-시간(0–300 s). 그림 9, PDF 7쪽: AR-P dose별 두께-시간(0–100 s). 그림 3: 반사 스펙트럼 변화. | Open Access CC BY 4.0. 8쪽 논문 PDF. 별도 데이터 파일 크기 not found. | 실시간 두께 계측, 노광량별 용해속도, 양성/음성 톤의 kinetics 차이, 비선형 시간구간 | 원시 CSV/supplementary raw data not found. WLRS fitting \(R^2\approx0.98\)은 측정 불확도가 아님. 100 keV e-beam 결과를 DUV나 20/30 keV에 직접 이식할 수 없음. |
| Yoshida, Kubota, Ishibashi, Ohnishi, Kusumoto, 1998, Journal of The Electrochemical Society 145(4), 1335–1338 [S3] | Sonne EDUV P-100 양성 전착(ED) resist, Na₂CO₃ 0.10–1.00 wt%, 35°C, 300 mJ/cm² 노광, 물 린스 30 s at 25°C | 그림 3, PDF p.1336: 노광부 개발 중 두께. 그림 5, PDF p.1336: 비노광부 개발 중 두께. 그림 4·6: 린스 후 두께 | 논문 PDF 공개 열람 가능. 재배포 라이선스 not found. CSV not found. | 농도 변화, 비노광 억제, 젤 형성, 린스 전후 두께 차이의 정성/곡선 기반 검증 | 전착 PCB resist이므로 wafer spin-coated DUV CAR와 화학이 다름. Sloan DEKTAK3030 계측 불확도 not found. 수치 표 대신 그림. 상업적 재배포 허가 not found. |

### 3.2 AP2205B: 현상 시간·노광 dose를 함께 제공하는 가장 직접적인 기준

박승태(2024)는 AP2205B의 초기 막 두께를 약 6 μm로 만들고, 115°C에서 3분 soft bake한 뒤 363 nm MLT 노광과 현상 실험을 수행한다. dose sweep은 0–120 mJ/cm², 5 mJ/cm² 간격이며, 개발액은 DI water:OPD4262=3:1, 온도는 78±1°F다. 그림 3에는 비노광 및 완전 노광 시편의 시간별 잔여 두께가 각각 제시되고, 그림 4·5에는 30/60/90/120 s에서 dose별 잔여 두께가 제시된다. [S1]

논문이 보고한 계수는 다음과 같다. [S1]

| 파라미터 | 보고값 | 단위 | 해석 |
|---|---:|---|---|
| \(A\) | 0.5248 | μm⁻¹ | Dill 흡수 계수 |
| \(B\) | 0.1748 | μm⁻¹ | Dill 흡수 계수 |
| \(C\) | \(6.209\times10^{-3}\) | cm²/mJ | Dill 표백 계수 |
| \(R_{\min}\) | 0.0052 | μm/s | 비노광부 용해속도 |
| \(R_{\mathrm{amp}}\) | 0.0527 | μm/s | 완전 노광부로의 속도 증가분으로 해석해야 식과 일치 |
| \(R_{\mathrm{full}}\) | 0.0579 | μm/s | \(R_{\min}+R_{\mathrm{amp}}\) |
| \(a\) | 3.10 | 무차원 | Mack 곡선 형상 |
| \(n\) | 1.380 | 무차원 | Mack 곡선 형상 |

표의 \(0.0527+0.0052=0.0579\) 관계를 보면 논문 표의 \(R_{\max}\)는 Mack 식에서 \(R_{\min}\)에 더해지는 amplitude로 취급하는 것이 일관된다. 구현에서는 \(R_{\mathrm{amp}}\)와 \(R_{\mathrm{full}}\)을 분리해야 한다. [S1][S5]

논문은 Mack 모델 적합 RMSE를 약 0.0470 μm로 보고하지만, 본문/표기에서 0.0469 μm와 0.0470 μm 표기가 함께 나타난다. 더 중요한 점은 이 값이 보고된 dose 데이터에 대한 **적합 오차**이며, 독립 held-out 실험의 오차가 아니라는 것이다. 따라서 이 RMSE를 합격 기준으로 재사용하면 안 된다. [S1]

**원자료 위치와 결함**
- 그림 3, PDF 21쪽: 노광/비노광 시간별 두께. 각 조건 3개 시편이 사용되었다고 보고한다.
- 그림 4·5, PDF 22–23쪽: dose별 두께 곡선.
- 수치 CSV, 측정점별 원시 profilometer 파일, 장비 교정성적서, 측정 표준불확도는 not found.
- 363 nm는 DUV가 아니다. 이 자료는 양성 resist의 현상식과 실측 연결을 시험하는 공개 기준이지, DUV CAR의 직접 계수표가 아니다. [S1]

### 3.3 Mpazaka et al. 2020: 실시간 WLRS와 비선형 현상 구간

Mpazaka et al.은 WLRS를 사용해 resist가 녹는 동안 반사 스펙트럼을 20 Hz로 측정하고, 광학 적층 fitting으로 막 두께를 추정한다. 개발액 용기는 35 mL, 노출 면적은 10 mm²로 보고해, 용해된 resist 부피가 개발액 광학 특성을 바꿀 정도로 크지 않다는 가정을 둔다. 스펙트럼 fitting은 \(R^2\approx0.98\)로 보고된다. [S2]

- **AR-P 6200.09 양성 resist**: 초기 두께 약 380 nm, 100 keV e-beam, amyl acetate, 24°C. 그림 9는 75, 100, 125, 175, 200, 225, 250 μC/cm² dose의 두께-시간 곡선을 제공한다. 225 μC/cm² 이상에서는 거의 일정한 속도로 녹지만, 125 μC/cm²에서는 약 0–35 s, 35–43 s, 43–83 s, 83–90 s의 네 구간으로 나뉘는 비선형 곡선이 나타난다. 50/75 μC/cm²에서는 거의 녹지 않고, 비노광부에서도 제거가 검출되지 않았다고 보고한다. 그림 9의 평균 용해속도는 dose 50/75/100/125/175/200/225/250 μC/cm²에서 대략 0/0/0.5/4/6/7.5/14.5/36 nm/s다. 이 수치는 그림에서 읽은 근사값이지 원시 표 값이 아니다. [S2]
- **AR-N 7520.18 음성 resist**: 초기 두께 약 770 nm, 100 keV e-beam, TMAH 0.16 N, 24°C. 그림 7은 50–500 μC/cm² dose별 0–300 s 곡선을 제공한다. 그림에서 읽은 평균 속도는 약 7.1 nm/s(50 μC/cm²)에서 0 nm/s(400–500 μC/cm²)까지 감소한다. 비노광부 용해속도는 가장 낮은 조사 dose보다 높다고 보고한다. [S2]

이 논문은 WLRS가 1 μm 정도의 SiO₂ 중간층을 사용하면 1 nm 수준의 두께 변화를 추적할 수 있고, bare Si 위에서는 약 15 nm가 실용 하한이라고 설명한다. 그러나 이것은 장치/광학 적층의 측정 가능 범위이며, 각 시간점의 표준불확도나 95% 확장불확도를 제공하지 않는다. 그림 9의 비선형 구간은 고정 \(r(M)\)만으로 시간 이력을 모두 설명할 수 있는지 시험하는 좋은 held-out stress case다. [S2]

논문 저자는 100 keV에서 얻은 용해 자료를 20/30 keV로 직접 외삽하기 어렵다고 명시한다. 낮은 e-beam 에너지에서는 전방·후방 산란 및 2차 전자에 의해 깊이별 흡수 에너지 분포가 달라지기 때문이다. 이 자료를 DUV 공정의 계수표로 사용하지 말고, 실시간 두께 계측과 dose-dependent kinetics의 구현 테스트로 사용한다. [S2]

### 3.4 Yoshida et al. 1998: 농도·젤·린스의 경계 사례

Yoshida et al.은 Sonne EDUV P-100 양성 전착 resist를 구리 평판 위에 형성하고, Na₂CO₃ 개발액 농도 0.10–1.00 wt%, 35°C 조건에서 두께 변화를 측정했다. 노광부 그림 3, 비노광부 그림 5가 PDF p.1336에 있다. 노광은 300 mJ/cm²이고, 린스는 물로 30 s at 25°C다. 두께 측정에는 Sloan DEKTAK3030 surface profilometer를 사용했다. [S3]

- 노광부 용해속도는 개발액 농도 약 0.3 wt% 부근에서 최대이고, 더 높은 농도에서는 salting-out으로 감소한다.
- 비노광부 두께는 0.1 wt%에서만 감소하며, 높은 농도에서는 용해가 억제되고 초기에 오히려 두께가 약간 증가할 수 있다. 논문은 이를 개발액 염의 막 내부 혼입으로 설명한다.
- 높은 농도에서는 현상 중 젤이 형성되어 막 두께에 남고, 물 린스에서 젤이 제거되므로 현상 직후와 린스 후 두께가 다르다.
- 이 재료는 PCB용 전착 resist로 일반적인 wafer spin-coated DUV CAR와 화학·막 형성 방식이 다르다. 따라서 수치 계수를 가져오지 말고, 단순 벌크 Mack식이 농도 비단조성·젤·린스 효과를 놓칠 수 있다는 반례로 사용한다. [S3]

논문은 시간-두께 곡선을 그림으로 제공하지만, 기계 판독 CSV, 계측 표준불확도, 공개 재배포 라이선스는 not found. PDF에는 Electrochemical Society 사용 조건과 재배포 제한 안내가 표시되어 있으므로, 그림을 디지털화한 데이터를 별도 라이선스로 재배포하지 않는다. [S3]

## 4. 공개 벤치마크·데이터셋·대회 인스턴스

### 4.1 데이터셋 비교

| 자산 | 취득 방법 | 크기 | 라이선스 | 검증 가능한 항목 | 검증 불가·알려진 결함 |
|---|---|---:|---|---|---|
| LithoBench (Zheng et al., NeurIPS 2023 D&B) [S9][S10] | GitHub README에서 Google Drive 데이터 링크와 코드를 받는다. | 총 133,496 tiles: MetalSet 16,472, ViaSet 116,415, StdMetal 271, StdContact 328. 실제 데이터 바이트 크기는 not found. 코드 저장소 약 14,456 KB. | GitHub 코드 MIT. 데이터 자체 라이선스는 별도 명시를 찾지 못함. | mask/aerial/printed resist image의 패턴·형상, OPC/ILT 패턴, 광학 이미지 파이프라인. | 시간·두께·개발액·온도·현상속도 레이블이 없다. 이미지 기반 최종 결과로 실제 \(h(t)\)나 \(R_{\min}\)을 검증할 수 없다. |
| TorchResist calibration subset [S5][S6] | TorchResist GitHub clone; 데이터는 LithoBench MetalSet에서 별도로 취득. | MetalSet 16,472 tiles 중 20% calibration, 나머지 80% test. 코드 저장소 약 6,187 KB. | 코드 Apache-2.0. 데이터 라이선스는 LithoBench 원본의 별도 확인이 필요. | Mack+Eikonal 구현, 3D developed-depth와 binary contour, GPU 구현, 상용 reference image와의 패턴 차이. | 논문 calibration/target은 상용 tool로 만든 aerial/resist image다. 독립 계측 두께 시간곡선이 아니며, 실제 개발액 농도·온도 kinetics 검증이 아니다. |
| LithoSim (He et al., NeurIPS 2025 D&B) [S13][S14][S15][S16] | Hugging Face dataset grandiflorum/LithoSim; 코드 repo/프로젝트 페이지. | 논문은 4 million 초과 pair, 데이터 페이지 약 136 GB. 데이터 페이지 표는 약 4,087,574 row. 코드 repo 약 142 KB, archived. | 코드 Apache-2.0. 프로젝트 페이지는 데이터 CC BY-NC 4.0, Hugging Face 카드 메타데이터는 AFL-3.0으로 서로 다름. 저자 확인 전에는 더 제한적인 CC BY-NC 4.0으로 취급. | source distribution, mask topology, OPC variants, dose/defocus process window에 따른 최종 resist pattern. | \(h(t)\), developer concentration, developer temperature, dissolution rate가 없다. 데이터 행에 제작자 로컬 절대경로가 남아 있어 재현 경로가 불완전하다. 라이선스 메타데이터 충돌. |
| LithoBench-PDE [S17] | Hugging Face dataset에서 전체 category 또는 Contact_I zip을 부분 다운로드. | README: 3,526 samples, 약 378 GB; 현재 파일 목록 총량은 약 837 GB로 달라짐. 512×512×25 field, 4 nm grid, 100 nm depth. | 데이터 CC BY 4.0, loader/visualization 코드 MIT. | \(R\to T\) Eikonal/Fast Marching 구현, \(h\to m\) PEB reaction-diffusion 구현, OOD geometry에 대한 solver 재현. | 합성 reference simulation이지 실측 wafer 데이터가 아니다. \(R,T\)의 물리 단위 not found. nominal condition은 annular source, 0 nm focus, 20 mJ/cm²로 고정. 전체 원천 solver capsule/DOI는 TBA. |
| ICCAD-2013 mask optimization contest suite [S5][S9] | LithoBench의 MetalSet 및 원 논문에서 유래한 benchmark instance를 통해 접근. | LithoBench MetalSet 16,472 tiles가 ICCAD-13 benchmark에서 생성되었다고 TorchResist 논문이 설명. 원 contest의 개별 instance byte size는 not found. | contest data 라이선스 not found; 코드 라이선스와 데이터 라이선스를 혼동하지 말 것. | mask optimization, printed pattern, OPC/ILT regression. | resist thickness/time, developer chemistry, surface inhibition을 검증하지 못함. |
| NeurIPS 2023/2025 Datasets & Benchmarks tracks [S9][S13] | 논문·데이터셋·코드 공개 페이지. | LithoBench 133,496 tiles, LithoSim 4M+ pairs. | 각 데이터셋의 라이선스 규정 적용. | 공개 벤치마크 split과 image prediction 비교. | 별도의 resist dissolution thickness competition은 이번 조사에서 not found. D&B track 논문은 그 자체로 현상 kinetics 대회가 아니다. |

### 4.2 LithoBench: 패턴 벤치마크이지 현상 두께 벤치마크가 아니다

Zheng, Yang, Zhu, Yu, Wong의 “LithoBench: Benchmarking AI Computational Lithography for Semiconductor Manufacturing”은 NeurIPS 2023 Datasets and Benchmarks Track 논문이다. 총 133,496 tiles를 MetalSet, ViaSet, StdMetal, StdContact로 구분한다. MetalSet은 ICCAD-2013 benchmark에서 생성된 16,472 tiles다. [S9]

취득은 https://github.com/shelljane/lithobench 의 README에서 코드와 Google Drive 데이터 링크를 따라간다. 저장소 코드 라이선스는 MIT지만, README에서 데이터 파일 자체에 별도 데이터 라이선스가 명확히 선언된 것을 찾지 못했다. 코드 MIT를 데이터까지 자동 확장하지 않는다. 실제 데이터의 바이트 크기도 not found. [S10][S11]

LithoBench는 mask/aerial image/printed wafer pattern을 비교하는 데 적합하다. 그러나 시간별 두께, 개발액 농도, 온도, 린스, 잔여 막 두께의 수치 레이블이 없으므로 개발 모델의 실험 검증 데이터로 사용할 수 없다. 특히 이진 resist image를 맞췄다는 결과를 두께 RMSE(nm)로 해석해서는 안 된다. [S9]

**이름이 같은 Hugging Face 저장소 주의**: LithoBench/LithoBench라는 이름의 HF dataset 페이지는 이 조사에서 반도체 LithoBench가 아니라 GeoLithQA 형태의 MCQ 데이터를 표시했다. 공식 lithography benchmark로 오인해 다운로드하지 말고, 원 논문과 shelljane/lithobench 저장소를 기준으로 확인한다. [S12]

### 4.3 TorchResist: 가장 재사용하기 좋은 공개 Mack+Eikonal 코드

Wang, Zhou, Zheng, Yin, Liang, Hu, Chen, Yu의 “TorchResist: Open-Source Differentiable Resist Simulator”는 SPIE Advanced Lithography + Patterning 2025 논문이다. 소스는 Apache-2.0으로 공개되어 있다. [S5][S6][S8]

논문은 LithoBench의 MetalSet 16,472 tiles를 사용하고, 20%를 calibration, 80%를 test로 나눈다. 각 tile은 2048×2048 nm²이며 7 nm/pixel로 처리한다. 다만 논문에서 calibration input/target은 commercial tools로 생성한 aerial image와 binary resist image다. 공개 코드 저장소에 실험 전체를 재현할 상용 reference image 원본, raw metrology thickness-time data, developer concentration/time series가 함께 포함된 것은 확인하지 못했다. [S5][S6]

논문은 test set에서 Pixel Difference 0.22%, EPEmean 0.73 nm, EPEmax 2.87 nm를 보고한다. Pixel Difference의 분모는 전체 pixel 수이고, EPE는 경계 위치 차이다. 이 수치는 상용 tool의 이진 패턴과 비교한 패턴 오차이지, 막 두께 예측 오차가 아니다. [S5]

**재사용 권고**
- Mack rate law와 Eikonal/Fast Marching 연결의 코드 기준으로 사용한다.
- 계수값을 AP2205B나 DUV CAR에 그대로 복사하지 않는다.
- 논문 식 (11)/(15)의 \(r_{\max}\) 정의 불일치와, 논문 본문의 흡수계수 \(\alpha=6.186/\mathrm{nm}\) 표기 대 코드 주석의 0.006186(6.186/μm) 표기 사이의 1000배 단위 차이를 확인한다. 재사용 전에 실제 코드의 좌표 단위와 수치 단위를 정합한다. [S5][S7]
- 논문 실험에서 \(n=5\), 초기 resist thickness 75 nm, boundary sharpness 6을 고정한다. 이들은 해당 image benchmark의 실험 설정이지 AP2205B에서 독립 측정한 물성값이 아니다. [S5]

### 4.4 LithoSim: 광학·공정창 데이터 규모는 크지만 개발 kinetics는 아니다

He, Wang, Wang, Wu, He, Yu, Yu, Geng의 “LithoSim: A Large, Holistic Lithography Simulation Benchmark for AI-Driven Semiconductor Manufacturing”은 NeurIPS 2025 Datasets and Benchmarks Track 논문이다. 4 million 초과 고해상도 input-output pair, 광원 분포, metal/via mask topology, OPC variants, dose/defocus process window를 제공한다. [S13]

프로젝트 페이지는 코드 Apache 2.0, Hugging Face 데이터 CC BY-NC 4.0을 명시한다. 그러나 Hugging Face dataset 카드의 license metadata는 AFL-3.0으로 표시된다. 이 충돌이 해소되기 전에는 데이터 재배포·상업 이용에 CC BY-NC 4.0의 더 제한적인 조건을 적용하고 저자 확인을 받는다. 데이터 페이지는 약 136 GB와 4,087,574 row를 표시한다. 코드 저장소는 약 142 KB이며 archived 상태다. [S14][S15][S16]

데이터 행에 저자 컴퓨터의 절대경로 형태 파일 경로가 포함되어 있어, CSV만으로 다른 환경에서 재현 가능한 경로를 보장하지 않는다. 또 출력은 resist image/pattern이며 두께 시간곡선이 아니다. 따라서 광학 source/mask/dose/defocus 처리와 image benchmark에는 쓸 수 있지만 개발액 농도·온도·시간에 따른 막 손실 모델 검증에는 쓸 수 없다. [S13][S15]

### 4.5 LithoBench-PDE: 개발 전면 수치해의 재현 테스트

AISDL-SNU의 LithoBench-PDE는 공개 HF dataset이며, 이번 조사에서 정식 논문 저자·연도·학회·DOI는 not found, 카드의 citation은 TBA다. 데이터는 CC BY 4.0, loader/visualization 코드는 MIT다. [S17]

README가 정의한 세 PDE task 중 개발에 직접 연결되는 것은 \(R\to T\) Eikonal mapping이다. 각 sample은 25 z-slice의 개발속도장 \(R\)과 개발시간장 \(T\)를 포함하고, reference \(T\)는 Fast Marching Method로 계산되었다. Contact_I 163개와 Contact_T 163개는 out-of-distribution test category다. 전체는 3,526 samples, 약 378 GB라고 README에 적혀 있다. 현재 HF 파일 목록 총량은 약 837 GB로 README 크기와 다르므로 전체 다운로드 전에 필요한 category만 받는다. [S17]

부분 취득 예시는 다음과 같다.

~~~python
from huggingface_hub import hf_hub_download

path = hf_hub_download(
    "AISDL-SNU/LithoBench-PDE",
    "zip/Contact_I.zip",
    repo_type="dataset",
    local_dir="./data",
)
~~~

이 데이터는 \(R\to T\) solver가 reference FMM과 일치하는지 검증하는 데 유용하다. 다만 \(R,T\)의 단위가 README에 명시되지 않아 절대 nm/s 또는 seconds 단위의 물리 검증은 할 수 없다. 또 데이터 전체가 annular source, 0 nm focus, 20 mJ/cm², 4 nm grid라는 고정 nominal condition에서 생성되므로 개발액 농도나 온도 효과를 검증하지 않는다. [S17]

### 4.6 대회와 공개 benchmark의 범위

Banerjee, Li, Nassif의 “ICCAD-2013 CAD Contest in Mask Optimization and Benchmark Suite”는 가장 가까운 공개 대회형 benchmark다. TorchResist 논문은 ICCAD-13 benchmark에서 생성된 MetalSet을 사용한다고 명시한다. 그러나 ICCAD-13은 mask optimization/패턴 벤치마크이지, developer concentration·film thickness·dissolution-time 대회가 아니다. [S5][S9]

NeurIPS 2023 LithoBench와 NeurIPS 2025 LithoSim은 Datasets and Benchmarks Track 논문이다. 공개 benchmark로서 의미가 있지만, resist thickness dissolution을 대상으로 한 별도 공개 리더보드·대회·scoring challenge는 이번 조사에서 not found. [S9][S13]

## 5. 오픈소스 구현·도구·재현 패키지

| 도구 | 코드·라이선스·크기 | 제공 기능 | 이 과제에 쓸 수 있는 범위 | 결함·주의 |
|---|---|---|---|---|
| TorchResist [S5][S6][S7][S8] | Apache-2.0, repo 약 6,187 KB | Dill형 노광, Mack 벌크 용해, Eikonal/Fast Marching, differentiable calibration, depth/binary output | 가장 좋은 공개 구현 기준. Mack rate law와 3D front solver를 공통 엔진에 연결하는 출발점 | calibration은 commercial binary image 기준이며 실측 \(h(t)\) 데이터가 아니다. \(r_{\max}\) 정의와 흡수계수 단위 불일치 확인 필요. |
| Optolithium [S22] | GitHub archive. README는 GPL v2-or-later를 비상업 용도로 한정하고 상업 이용은 별도 협의라고 설명. repo byte size not found. | Mack, Enhanced Mack, Notch 등 레지스트 모델을 포함하는 구형 lithography simulator | 독립적인 구형 Mack 구현과 모델 이름/입력 비교 | Python 2.7/C++11 중심, 2D 제한, archived. 측정 데이터/재현 benchmark는 포함하지 않음. 상업 제품에 바로 포함하지 말 것. |
| OpenLithoHub [S18][S19][S20][S21] | Apache-2.0, repo 약 4,673 KB | 여러 lithography dataset/tool을 모으는 초기 프로젝트. resist physics helper와 unit tests 포함 | 모델·데이터 catalog 후보를 찾는 watchlist | 공개된 resist_physics.py는 deprotected fraction을 sigmoid로 바꾸는 mask형 출력이며 두께·시간·농도·온도 rate law가 아니다. 테스트는 tensor shape/range 중심이지 실측 검증이 아니다. README import 경로와 실제 파일명도 다르다. 데이터 라이선스 문서는 upstream license를 확인하지 못한 상태다. |

### 5.1 Optolithium

Optolithium은 과거 Mack 계열 resist model을 코드로 제공하는 참고 구현이다. 그러나 repository가 archive 상태이고 Python 2.7/C++11 환경을 요구한다. README는 GPL v2-or-later를 비상업 용도로만 제공하며 상업 이용은 별도 라이선스 협의가 필요하다고 설명한다. 공개 측정 데이터나 held-out validation package는 찾지 못했다. 따라서 수식 비교·회귀 테스트용으로만 참고하고, TAKT/common engine에 직접 포함하기 전에 라이선스와 이식 비용을 확인한다. [S22]

### 5.2 OpenLithoHub

OpenLithoHub repository의 물리 resist helper는 acid generation, deprotection 뒤에 sigmoid 기반 development output을 계산한다. 공개 파일은 src/openlithohub/_utils/resist_physics.py이고, test는 결과 tensor의 shape와 값 범위를 확인한다. 이 구현은 패턴용 normalized field를 만들 수 있지만, \(r\)의 단위, \(h(t)\), developer concentration, temperature, rinse를 계산하지 않는다. [S18][S19][S20]

또 README의 import 예시는 resist_physical 이름을 사용하지만 실제 공개 파일은 resist_physics.py로 되어 있다. repository의 DATA-LICENSES 문서는 연결된 LithoBench/LithoSim 데이터 라이선스를 확인하지 못했다고 적고 있다. LithoSim 공식 프로젝트 페이지가 CC BY-NC 4.0을 밝히는 것과 비교하면 aggregator 문서가 최신이 아닐 수 있다. 데이터 mirror의 근거로 삼기보다 코드·라이선스 상태를 확인하는 목록으로 취급한다. [S14][S18][S19][S21]

## 6. 계수 범위와 모델이 실패하는 운영창

### 6.1 공개 자료에서 실제로 보고된 계수·조건

| 재료/출처 | 보고된 값 또는 관측 범위 | 조건 | 해석과 한계 |
|---|---|---|---|
| AP2205B [S1] | \(R_{\min}=0.0052\), \(R_{\mathrm{amp}}=0.0527\), \(R_{\mathrm{full}}=0.0579\) μm/s; \(a=3.10\), \(n=1.380\) | 363 nm, 약 6 μm film, DI:OPD4262=3:1, 78±1°F | 이 재료·개발액·온도에서의 값. \(n,a\)는 같은 dose sweep에 적합된 값이며 독립 validation coefficient가 아니다. |
| AP2205B Dill [S1] | \(A=0.5248\), \(B=0.1748\) μm⁻¹; \(C=6.209\times10^{-3}\) cm²/mJ | 363 nm 노광 | 파장과 레지스트 배합 종속. DUV CAR에 직접 이식하지 않는다. |
| AR-P 6200.09 [S2] | 그림에서 읽은 평균 속도 약 0–36 nm/s; 125 μC/cm² curve는 4개 시간 구간 | 100 keV EBL, amyl acetate, 24°C, 50–250 μC/cm² | 고 dose(≥225 μC/cm²)는 거의 선형이나 125 μC/cm²는 시간에 따라 비선형. 숫자는 그림 근사치. |
| AR-N 7520.18 [S2] | 그림에서 읽은 평균 속도 약 0–7.1 nm/s | 100 keV EBL, TMAH 0.16 N, 24°C, 50–500 μC/cm² | 음성 resist. 양성 resist 계수와 합치지 않는다. |
| Sonne EDUV P-100 [S3] | Na₂CO₃ 0.10–1.00 wt%; 노광부 속도는 약 0.3 wt% 부근에서 최대, 고농도에서 감소 | 전착 resist, 35°C, 300 mJ/cm², water rinse 30 s at 25°C | 염석·젤·린스 영향. 일반 DUV CAR의 Mack 계수 범위로 쓸 수 없다. 정확한 수치 속도 계수는 표로 not found. |
| PHS/TMAH 계면 계산 [S4] | 0.26 M TMAH, 실온, 표면전위 약 77 mV, 약 35% 이온화, 계면 OH⁻ 약 20배 고갈, Debye length 약 6 Å | 평면 PHS 표면 PB/Monte Carlo 계산 | 계면 전기화학의 중요성을 보여주는 계산 사례. 특정 DUV resist의 실측 rate coefficient가 아니다. |

### 6.2 모델이 유효할 것으로 기대되는 범위

- 동일한 resist formulation, developer chemistry, 농도, 온도, agitation, PEB 조건에서 보정된 Mack식은 \(M\)에 따른 벌크 용해속도 곡선을 축약하는 합리적인 출발점이다. AP2205B의 그림 3–5와 TorchResist의 구현이 이 구조를 재현한다. [S1][S5]
- 동일 조건에서 깊이별 \(M(z)\)가 주어지고 국소 속도를 독립적으로 적용할 수 있으면 Eikonal/Fast Marching은 3D front propagation의 재현 가능한 수치 방법이다. LithoBench-PDE는 이 solver 부분의 별도 regression test로 쓸 수 있다. [S5][S17]
- 개발액 농도·온도·유동이 달라지면 \(R_{\min},R_{\mathrm{amp}},a,n\)을 그대로 고정하지 않는다. 공개된 AP2205B 자료는 하나의 희석비와 좁은 온도 범위이고, AR-N 자료도 0.16 N 한 조건이다. 보편 농도 지수나 Arrhenius activation energy는 이 자료에서 not found. [S1][S2]

### 6.3 실패 징후와 확장 필요성

1. **노광 임계부의 시간 비선형성**: AR-P 6200.09의 125 μC/cm² 곡선은 네 구간의 서로 다른 기울기를 보인다. 정적 \(r(M)\) 하나로 예측한 선형 두께 손실이 이 구간을 맞추지 못하면, 개발액 침투/확산 상태나 깊이별 흡수 에너지 상태를 추가해야 한다. [S2]
2. **농도 비단조성과 젤**: Sonne EDUV P-100은 Na₂CO₃ 농도 약 0.3 wt%에서 최대 속도를 보이고 고농도에서 젤이 형성된다. 단순히 \(r\propto C^p\)로 농도 효과를 외삽하면 실패한다. 현상 후 린스도 별도 경계조건으로 둬야 한다. [S3]
3. **계면 OH⁻ 고갈**: PHS/TMAH 계산은 벌크 농도를 계면 농도로 간주하는 가정이 표면 용해속도를 과대평가할 수 있음을 보인다. 특히 1–10 nm 표면 형상/전하 규모에서 geometry dependence가 나타날 수 있다. 단, 논문 결과는 이론 계산이므로 재료별 검증이 필요하다. [S4]
4. **노광 에너지 분포 변화**: 100 keV e-beam의 평균 속도 대 dose를 20/30 keV 또는 DUV에 그대로 옮기지 않는다. 에너지 흡수의 깊이 분포가 달라진다고 원 논문이 경고한다. [S2]
5. **측정 하한/불확도 미확정**: 막이 수십 nm 이하로 얇아지면 장비의 측정 가능 범위와 fitting sensitivity가 중요해진다. WLRS의 1 nm/15 nm 설명은 해당 광학 적층의 측정 가능 범위이지 실험별 \(u_h\)가 아니다. [S2]
6. **실제 DUV CAR의 외삽**: 조사한 실측 데이터는 AP2205B 363 nm, 100 keV e-beam resist, 또는 전착 ED resist다. 이 자료만으로 193/248 nm CAR의 \(R_{\min}\), \(R_{\mathrm{amp}}\), \(a\), \(n\), PEB 영향, surface inhibition 계수를 확정할 수 없다. 해당 계수는 not found.

## 7. Held-out 검증 케이스와 사전 합격 기준

### 7.1 주 검증: AP2205B dose-block holdout

공개 Figure 4·5를 사용한 retrospective holdout을 다음처럼 고정한다. 원 논문은 25 dose level 전체로 Mack 계수를 적합했으므로, 논문이 보고한 \(a=3.10,n=1.380\)과 RMSE 0.0470 μm를 그대로 held-out 결과로 재사용하지 않는다. [S1]

**입력 이력**
- Material: AP2205B positive resist.
- Initial thickness: 약 6 μm.
- Soft bake: 115°C, 3 min.
- Exposure: 363 nm MLT, dose 0–120 mJ/cm², 5 mJ/cm² 간격(25 levels).
- Developer: DI water:OPD4262=3:1.
- Developer temperature: 78±1°F.
- Development time outputs: 30, 60, 90, 120 s.
- PEB, rinse timing, bath agitation, raw per-wafer measurement file: not found. 이 누락은 validation limitation으로 함께 기록한다. [S1]

**사전 분할**
- Figure 3의 비노광·완전 노광 시간곡선으로 \(R_{\min}\), \(R_{\mathrm{amp}}\)를 추정한다.
- Figure 4·5의 0–90 mJ/cm² dose level로 \(a,n\)을 적합한다.
- 95, 100, 105, 110, 115, 120 mJ/cm²의 6개 dose level은 학습에서 제외한다.
- 6 dose × 4 development times = 24개 dose-time 관측점을 held-out set으로 고정한다.
- 모델 코드, 단위, 파라미터, 초기 두께, developer recipe를 holdout을 열기 전에 freeze한다.
- 공개 그림을 이미 열람한 retrospective split이므로 진정한 blind validation은 아니다. 엄격한 blind test는 별도 wafer lot/원시 측정 파일을 보유한 제3자가 결과를 가리고 수행해야 한다. [S1]

**예측 관측량과 오차 단위**

각 dose \(d_i\), 시간 \(t_j\)에서 잔여 두께 \(h(d_i,t_j)\)를 예측한다.

\[
\mathrm{MAE}_h=
\frac{1}{N}\sum_{i=1}^{N}
|h_i^{\mathrm{pred}}-h_i^{\mathrm{obs}}|
\quad [\mu\mathrm{m}]
\]

\[
\mathrm{RMSE}_h=
\sqrt{\frac{1}{N}\sum_{i=1}^{N}
(h_i^{\mathrm{pred}}-h_i^{\mathrm{obs}})^2}
\quad [\mu\mathrm{m}]
\]

분모 \(N\)은 held-out dose-time 관측점 수(평균 곡선을 digitize하면 24)다. 별도 지표로 clear-time 오차를 seconds로 보고한다. 상대 RMSE를 병기할 경우 분모는 \(h_0\)로 명시한다. 그림 digitization으로 만든 관측치는 raw metrology point가 아니므로 digitized-figure로 태그한다.

**결과를 보기 전에 합격 허용오차를 고르는 법**

NIST TN 1297의 불확도 전파 원칙에 따라 다음을 구한다. [S23]

\[
u_c=\sqrt{
u_{\mathrm{inst}}^2+
\frac{s_{\mathrm{rep}}^2}{n_{\mathrm{rep}}}+
u_{\mathrm{dig}}^2
}
,\qquad
U_{95}=k u_c
\]

- \(u_{\mathrm{inst}}\): 장비 교정/측정의 표준불확도, μm.
- \(s_{\mathrm{rep}}\): 반복 시편의 표준편차, μm.
- \(n_{\mathrm{rep}}\): 반복 시편 수. AP2205B Figure 3 조건은 3개 시편으로 보고되므로 평균값을 비교할 때 \(n_{\mathrm{rep}}=3\)을 사용할 수 있다. [S1]
- \(u_{\mathrm{dig}}\): 그림 축 보정, pixel quantization, line thickness에서 온 digitization 표준불확도, μm.
- \(k\): coverage factor. 일반적인 약 95% coverage를 목표로 \(k\approx2\)를 쓸 수 있으나, 유효 자유도/분포 가정에 따라 결정한다. [S23]

사전 합격 허용오차는

\[
T_h=\max(\delta_{\mathrm{process}},U_{95})
\]

로 정의한다. \(\delta_{\mathrm{process}}\)는 후속 식각/패턴 전사에서 허용되는 막 두께 오차 예산이며, \(U_{95}\)는 측정 불확도 바닥이다. 두 값 모두 holdout 결과를 열기 전에 고정한다. AP2205B 논문에는 Wyko NT9800의 실험별 \(u_{\mathrm{inst}}\) 또는 교정성적서가 없고, 프로젝트의 후속 공정 두께 허용오차도 주어지지 않았다. 따라서 이 사례의 **수치 합격 허용오차는 not found**다. 0.0470 μm의 in-sample fit RMSE를 합격 기준으로 삼지 않는다. [S1][S23]

### 7.2 추가 stress test: AR-P 6200.09의 125 μC/cm² 곡선

Mpazaka et al.의 Figure 9에서 75/100/175/200/225/250 μC/cm² 곡선으로 시간-두께 관계를 적합하고, 125 μC/cm² 곡선을 holdout으로 남긴다. 예측 관측량은 0–100 s의 \(h(t)\), 오차 단위는 nm, clear-time 오차는 s다. 125 μC/cm²에서 네 구간의 비선형성이 보고되므로, 고정 Mack 속도식이 이를 통과하지 못하면 해당 운영점은 현재 모델의 적용범위 밖으로 판정하거나 개발액 침투/깊이 상태를 추가한다. WLRS의 실험별 표준불확도는 not found이므로 숫자 허용오차는 별도 교정 자료를 확보한 뒤 사전 등록한다. [S2][S23]

### 7.3 수치 solver holdout: LithoBench-PDE Contact_I

개발 전면 수치해만 따로 검증하려면 LithoBench-PDE의 Contact_I 163개 OOD samples를 사용한다. 입력은 25 z-slice 개발속도장 \(R\), 출력은 reference FMM 개발시간장 \(T\)다. 오차는 \(\mathrm{MAE}_T\), \(\mathrm{RMSE}_T\)로 계산하되 단위는 데이터 카드에 명시되지 않았으므로 “stored T units”로 보고한다. 이 테스트는 Eikonal/FMM 구현 검증이지 실측 \(h(t)\) 검증이 아니다. 물리적 seconds 단위의 합격 허용오차는 not found. [S17]

## 8. 재사용 권고: 우리 모델 라이브러리에 넣을 순서

1. **기본 모델**: \(M(z)\) + Mack \(r_{\min},r_{\mathrm{amp}},a,n\) + Eikonal/FMM. 이 구성을 기준 인터페이스로 둔다. TorchResist 코드를 수치 구현의 비교 기준으로 사용하되, 그 논문/코드의 계수와 단위는 복사하지 않는다. [S5][S6][S7]
2. **공개 실측 regression**: AP2205B Figure 3–5를 digitize해 positive_resist_thickness_time 테스트를 만든다. 원본 PDF, 라이선스, 그림 페이지, digitization script, 축 보정, 불확도를 데이터와 함께 저장한다. CC BY 2.0 Korea 조건과 attribution을 유지한다. [S1]
3. **실시간 kinetics regression**: Mpazaka et al. Figure 7/9를 추가해 실시간 WLRS 곡선과 비선형 dose 구간을 테스트한다. CC BY 4.0 출처를 보존하고, raw CSV가 없는 값은 figure_digitized로 구분한다. [S2]
4. **표면/린스 stress test**: Yoshida et al. Figure 3–6은 농도 비단조성·젤·린스 경계의 개념 검증으로만 사용한다. 라이선스가 확인되지 않았으므로 digitized raw values를 공개 배포하지 않는다. [S3]
5. **수치 solver test**: LithoBench-PDE Contact_I/Contact_T를 Eikonal 및 reaction-diffusion solver의 합성 regression으로 사용한다. 물리 단위가 없는 \(T\)를 seconds라고 표기하지 않는다. [S17]
6. **패턴 benchmark 분리**: LithoBench/LithoSim/TorchResist의 binary contour 결과는 광학·형상·front geometry 검증용 별도 suite에 둔다. 막 두께 kinetics 점수와 합산하지 않는다. [S5][S9][S13]
7. **DUV CAR 실측 확보**: 최종적으로 193/248 nm CAR에 대해 노광·PEB·developer concentration·temperature·agitation·time·rinse·\(h(t)\)를 동시에 기록한 wafer-level 데이터가 필요하다. 이 조건을 만족하는 공개 raw dataset은 not found. 자체 측정 또는 공급사 데이터가 있어야 DUV CAR 정확도를 주장할 수 있다.

권장 dataset schema는 다음을 포함한다: material_id, resist_tone, lot_id, wafer_id, initial_thickness_nm, wavelength_nm 또는 ebeam_keV, dose_mJ_cm2 또는 dose_uC_cm2, PEB_temp_C, PEB_time_s, developer_name, developer_lot, developer_concentration_value, developer_concentration_unit, bath_temp_C, agitation, bath_volume_mL, sample_area_mm2, develop_start, rinse_start, rinse_end, measurement_method, instrument_id, instrument_calibration, u_inst_nm, replicate_id, time_s, thickness_nm, raw_file_uri, license, source_figure_page, digitization_uncertainty_nm.

## 9. 참고문헌과 원자료 URL

**[S0] 선행 일반 조사 문서**
- https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/S104/webgpt.md

**[S1] 박승태, 2024, 조선대학교 석사학위논문**
- PDF: https://oak.chosun.ac.kr/bitstream/2020.oak/18041/2/%ED%8F%AC%ED%86%A0%EB%A0%88%EC%A7%80%EC%8A%A4%ED%8A%B8%20%EB%AA%A8%EB%8D%B8%20%ED%8C%8C%EB%9D%BC%EB%AF%B8%ED%84%B0%20%EC%B8%A1%EC%A0%95%20%EB%B0%8F%20%ED%98%84%EC%83%81%20%EA%B3%B5%EC%A0%95%20%ED%9B%84%20%ED%8F%AC%ED%86%A0%EB%A0%88%EC%A7%80%EC%8A%A4%ED%8A%B8%20%ED%98%95%EC%83%81%20%EC%8B%9C%EB%AE%AC%EB%A0%88%EC%9D%B4%EC%85%98%EC%97%90%20%EA%B4%80%ED%95%9C%20%EC%97%B0%EA%B5%AC.pdf

**[S2] T. Mpazaka et al., 2020, “In-situ characterization of the development step of high-resolution e-beam resists,” Micro and Nano Engineering 9, 100070**
- DOI: https://doi.org/10.1016/j.mne.2020.100070
- PDF: https://www.sciencedirect.com/science/article/pii/S2590007220300253/pdf

**[S3] Yasuhiro Yoshida, Shigeru Kubota, Kenichiro Ishibashi, Shinsuke Ohnishi, Nobuo Kusumoto, 1998, “New Concept of Contrast Enhancement of Resist and Its Application to Positive-Type Resist,” Journal of The Electrochemical Society 145(4), 1335–1338**
- Publicly accessible PDF: https://citeseerx.ist.psu.edu/document?doi=6ea5ca398c2df67cf96b872392c98bada4076a1a&repid=rep1&type=pdf
- ECS terms shown in PDF: https://ecsdl.org/site/terms_use

**[S4] Gerard M. Schmid, Sean D. Burns, Pavlos C. Tsiartas, C. Grant Willson, 2002, “Electrostatic effects during dissolution of positive tone photoresists,” Journal of Vacuum Science & Technology B 20(6), 2913 ff.**
- DOI: https://doi.org/10.1116/1.1521735
- PDF: https://willson.cm.utexas.edu/Research/Sub_Files/Resist_Modeling/Files/Schmid_JVSTB_v20_p2913_2002.pdf

**[S5] Zixiao Wang, Jieya Zhou, Su Zheng, Shuo Yin, Kaichao Liang, Shoubo Hu, Xiao Chen, Bei Yu, 2025, “TorchResist: Open-Source Differentiable Resist Simulator,” Proc. SPIE, Advanced Lithography + Patterning 2025**
- DOI: https://doi.org/10.1117/12.3062763
- PDF: https://www.cse.cuhk.edu.hk/~byu/papers/C249-SPIE2025-TorchResist.pdf

**[S6] TorchResist source repository**
- https://github.com/ShiningSord/TorchResist

**[S7] TorchResist development source**
- https://raw.githubusercontent.com/ShiningSord/TorchResist/main/simulator/resist/resist.py

**[S8] TorchResist code license**
- https://raw.githubusercontent.com/ShiningSord/TorchResist/main/LICENSE

**[S9] Su Zheng, Haoyu Yang, Binwu Zhu, Bei Yu, Martin D. F. Wong, 2023, “LithoBench: Benchmarking AI Computational Lithography for Semiconductor Manufacturing,” NeurIPS 2023 Datasets and Benchmarks Track**
- PDF: https://proceedings.neurips.cc/paper_files/paper/2023/file/604b9fa9e1c16284e6517d923cf9ff20-Paper-Datasets_and_Benchmarks.pdf

**[S10] LithoBench source repository and dataset download instructions**
- https://github.com/shelljane/lithobench
- README: https://raw.githubusercontent.com/shelljane/lithobench/main/README.md

**[S11] LithoBench code license**
- https://raw.githubusercontent.com/shelljane/lithobench/main/LICENSE

**[S12] Same-name HF dataset collision check**
- https://huggingface.co/datasets/LithoBench/LithoBench

**[S13] Hongquan He, Zhen Wang, Jingya Wang, Tao Wu, Xuming He, Bei Yu, Jingyi Yu, Hao Geng, 2025, “LithoSim: A Large, Holistic Lithography Simulation Benchmark for AI-Driven Semiconductor Manufacturing,” NeurIPS 2025 Datasets and Benchmarks Track**
- NeurIPS paper page: https://proceedings.nips.cc/paper_files/paper/2025/hash/e6f1c64aa72e867b6dc54e87d1d196c8-Abstract-Datasets_and_Benchmarks_Track.html
- PDF: https://www.cse.cuhk.edu.hk/~byu/papers/C300-NeurIPS2025-LithoSim.pdf

**[S14] LithoSim project homepage and data/code license statement**
- https://dw-hongquan.github.io/LithoSim/

**[S15] LithoSim Hugging Face dataset**
- https://huggingface.co/datasets/grandiflorum/LithoSim

**[S16] LithoSim code repository**
- https://github.com/dw-hongquan/LithoSim

**[S17] AISDL-SNU LithoBench-PDE dataset card, download instructions, schema, and license**
- https://huggingface.co/datasets/AISDL-SNU/LithoBench-PDE

**[S18] OpenLithoHub source repository**
- https://github.com/OpenLithoHub/OpenLithoHub

**[S19] OpenLithoHub resist helper source**
- https://raw.githubusercontent.com/OpenLithoHub/OpenLithoHub/main/src/openlithohub/_utils/resist_physics.py

**[S20] OpenLithoHub resist helper tests**
- https://raw.githubusercontent.com/OpenLithoHub/OpenLithoHub/main/tests/test_utils/test_resist_physics.py

**[S21] OpenLithoHub dataset license inventory**
- https://raw.githubusercontent.com/OpenLithoHub/OpenLithoHub/main/DATA-LICENSES.md

**[S22] Optolithium source repository and README/license notes**
- https://github.com/xthebat/Optolithium

**[S23] NIST Technical Note 1297, Guidelines for Evaluating and Expressing the Uncertainty of NIST Measurement Results**
- https://www.nist.gov/pml/nist-technical-note-1297

## 10. 최종 표: 이번 관점이 우리 케이스를 바꾸는 것

| 권고 | 우리 모델/검증에 적용할 변화 | 근거 URL |
|---|---|---|
| Mack+Eikonal을 기본 구현으로 사용 | \(M(z)\)에서 \(r_{\min},r_{\mathrm{amp}},a,n\)을 계산하고 Eikonal/FMM으로 전면을 전파한다. TorchResist 코드는 알고리즘 비교 기준으로 쓰되 계수는 재측정한다. | https://www.cse.cuhk.edu.hk/~byu/papers/C249-SPIE2025-TorchResist.pdf · https://github.com/ShiningSord/TorchResist |
| 실측 두께 benchmark를 별도로 만든다 | AP2205B의 그림 3–5를 CC BY 2.0 Korea 조건으로 digitize하고, 원본 PDF·축 보정·반복 시편·불확도를 같이 저장한다. | https://oak.chosun.ac.kr/bitstream/2020.oak/18041/2/%ED%8F%AC%ED%86%A0%EB%A0%88%EC%A7%80%EC%8A%A4%ED%8A%B8%20%EB%AA%A8%EB%8D%B8%20%ED%8C%8C%EB%9D%BC%EB%AF%B8%ED%84%B0%20%EC%B8%A1%EC%A0%95%20%EB%B0%8F%20%ED%98%84%EC%83%81%20%EA%B3%B5%EC%A0%95%20%ED%9B%84%20%ED%8F%AC%ED%86%A0%EB%A0%88%EC%A7%80%EC%8A%A4%ED%8A%B8%20%ED%98%95%EC%83%81%20%EC%8B%9C%EB%AE%AC%EB%A0%88%EC%9D%B4%EC%85%98%EC%97%90%20%EA%B4%80%ED%95%9C%20%EC%97%B0%EA%B5%AC.pdf |
| 실시간·비선형 kinetics를 별도 stress test로 둔다 | AR-P 125 μC/cm² 곡선과 AR-N dose series를 사용해 일정 속도 가정의 실패를 검사한다. 이를 DUV 계수로 재사용하지 않는다. | https://doi.org/10.1016/j.mne.2020.100070 |
| 표면 억제와 벌크 용해를 분리한다 | 기본 Mack 벌크식에 계면 OH⁻ depletion correction을 선택적으로 추가하고, 젤/린스 현상이 보이면 별도 상태변수를 둔다. | https://doi.org/10.1116/1.1521735 · https://citeseerx.ist.psu.edu/document?doi=6ea5ca398c2df67cf96b872392c98bada4076a1a&repid=rep1&type=pdf |
| Eikonal solver의 수치 검증은 합성 데이터로 한다 | LithoBench-PDE Contact_I OOD split을 \(R\to T\) regression으로 사용하되 단위를 seconds로 주장하지 않는다. | https://huggingface.co/datasets/AISDL-SNU/LithoBench-PDE |
| 패턴 benchmark와 두께 benchmark를 분리한다 | LithoBench/LithoSim/TorchResist의 pixel/EPE 성능은 mask-to-pattern 검증에만 사용하고, \(h(t)\) RMSE와 섞지 않는다. | https://proceedings.neurips.cc/paper_files/paper/2023/file/604b9fa9e1c16284e6517d923cf9ff20-Paper-Datasets_and_Benchmarks.pdf · https://proceedings.nips.cc/paper_files/paper/2025/hash/e6f1c64aa72e867b6dc54e87d1d196c8-Abstract-Datasets_and_Benchmarks_Track.html |
| DUV CAR 정확도는 별도 실측 전까지 미검증으로 둔다 | 현재 공개 자료는 363 nm AP2205B, 100 keV e-beam, ED resist에 한정된다. DUV CAR의 독립 정확도는 not found로 기록한다. | https://oak.chosun.ac.kr/bitstream/2020.oak/18041/2/%ED%8F%AC%ED%86%A0%EB%A0%88%EC%A7%80%EC%8A%A4%ED%8A%B8%20%EB%AA%A8%EB%8D%B8%20%ED%8C%8C%EB%9D%BC%EB%AF%B8%ED%84%B0%20%EC%B8%A1%EC%A0%95%20%EB%B0%8F%20%ED%98%84%EC%83%81%20%EA%B3%B5%EC%A0%95%20%ED%9B%84%20%ED%8F%AC%ED%86%A0%EB%A0%88%EC%A7%80%EC%8A%A4%ED%8A%B8%20%ED%98%95%EC%83%81%20%EC%8B%9C%EB%AE%AC%EB%A0%88%EC%9D%B4%EC%85%98%EC%97%90%20%EA%B4%80%ED%95%9C%20%EC%97%B0%EA%B5%AC.pdf · https://doi.org/10.1016/j.mne.2020.100070 |
| 데이터·코드 라이선스를 분리 관리한다 | TorchResist 코드 Apache-2.0, LithoBench 코드 MIT, LithoSim 데이터 CC BY-NC 4.0(메타데이터 충돌 확인 필요), AP2205B CC BY 2.0 Korea를 각각 기록한다. | https://github.com/ShiningSord/TorchResist · https://github.com/shelljane/lithobench · https://dw-hongquan.github.io/LithoSim/ · https://oak.chosun.ac.kr/bitstream/2020.oak/18041/2/%ED%8F%AC%ED%86%A0%EB%A0%88%EC%A7%80%EC%8A%A4%ED%8A%B8%20%EB%AA%A8%EB%8D%B8%20%ED%8C%8C%EB%9D%BC%EB%AF%B8%ED%84%B0%20%EC%B8%A1%EC%A0%95%20%EB%B0%8F%20%ED%98%84%EC%83%81%20%EA%B3%B5%EC%A0%95%20%ED%9B%84%20%ED%8F%AC%ED%86%A0%EB%A0%88%EC%A7%80%EC%8A%A4%ED%8A%B8%20%ED%98%95%EC%83%81%20%EC%8B%9C%EB%AE%AC%EB%A0%88%EC%9D%B4%EC%85%98%EC%97%90%20%EA%B4%80%ED%95%9C%20%EC%97%B0%EA%B5%AC.pdf |
