---
id: L101-webgpt
question_id: L101
domain: dispatch-loading
source: webgpt
title: 부분 하차 뒤 축중이 바뀌는 적재 계획
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 축중·총중량·치수 및 적재 레버
---
# L101 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a5625-72b8-83ee-86ac-939c57cfa18c](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a5625-72b8-83ee-86ac-939c57cfa18c)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 하역 정차점마다의 축하중 타당성 검증에 대한 근거 조사

## 연구 범위와 결론

**가정.** 여기서 “정차점별 축하중 타당성(axle-load feasibility at each unloading stop)”은 각 출발 이벤트 직전에 남아 있는 화물·픽업 화물·차량 자체 중량·트레일러 위치·5륜(kingpin/fifth-wheel) 위치를 이용해 정적 수직반력을 다시 계산하고, 그 결과를 차량의 기술적 허용축하중 및 다음 구간 관할의 법정 축·축군 한도와 별도로 비교하는 판정으로 정의한다. 동적 제동·코너링·노면충격에 따른 순간 축하중은 별도 문제로 취급한다. OIML은 정적 축하중을 차량 질량 중 해당 축을 통해 계량기에 지지되는 부분으로 정의하고, WIM은 움직이는 차량의 동적 타이어 힘을 이용한 측정으로 구분한다. 따라서 TAKT 엔진의 기본 검증량은 **정지·수평 상태의 축 또는 축군 반력**으로 두는 것이 근거가 가장 명확하다. [OIML R 134-1](https://www.oiml.org/en/files/pdf_r/r134-1-e06.pdf), [OIML R 134:2006](https://www.oiml.org/en/publications/recommendations/134/2006/)  
URL: https://www.oiml.org/en/files/pdf_r/r134-1-e06.pdf ; https://www.oiml.org/en/publications/recommendations/134/2006/

핵심 결론은 세 가지다. 첫째, **부분 하역 뒤에도 총중량만 확인해서는 충분하지 않으며 축하중을 다시 확인해야 한다**는 점은 정부 운송지침과 CTU Code에 의해 뒷받침된다. 영국 정부 지침은 drop-off 뒤 화물을 재분배해 축 과부하를 피하도록 명시하고, CTU Code는 도로 차량이 화물 무게중심 위치에 특히 민감하며 허용 화물량이 종방향 CoG 위치의 함수라고 설명한다. [GOV.UK](https://www.gov.uk/government/publications/hgv-overloading-the-basics/hgv-overloading-the-basics), [UNECE](https://wiki.unece.org/plugins/viewsource/viewpagesrc.action?pageId=23102046)  
URL: https://www.gov.uk/government/publications/hgv-overloading-the-basics/hgv-overloading-the-basics ; https://wiki.unece.org/plugins/viewsource/viewpagesrc.action?pageId=23102046

둘째, 트레일러의 **킹핀 반력과 트레일러 축군 반력**, 그리고 트랙터의 **조향축과 구동축군 반력**은 정적 평형과 모멘트 평형으로 재계산할 수 있다. 미국 육군의 M870A3 기술교범은 payload CG와 kingpin–tandem wheelbase를 사용하여 “Axle Load”와 “Kingpin Load”를 직접 계산하는 식을 제시한다. [Liberated Manuals](https://www.liberatedmanuals.com/TM-5-2330-325-14-and-P.pdf)  
URL: https://www.liberatedmanuals.com/TM-5-2330-325-14-and-P.pdf

셋째, 공개 자료 중에서 **동일 차량의 개별 축하중을 부분 하역 직전과 직후에 모두 기록하고, 화물 제거 위치까지 공개한 검증 데이터셋은 찾지 못했다 — not found.** 가장 가까운 공개 근거는 완전 하역 전후의 총중량/공차 계량과 적재 상태의 개별 축하중 측정을 함께 보고한 동료심사 연구, 그리고 대규모 공개 WIM 자료이다. 둘 다 “부분 하역 후의 동일 차량 축별 전후 쌍”이라는 요청 조건은 충족하지 않는다. [MDPI](https://www.mdpi.com/1999-4907/13/12/1992), [Nature](https://www.nature.com/articles/s41597-023-02212-0)  
URL: https://www.mdpi.com/1999-4907/13/12/1992 ; https://www.nature.com/articles/s41597-023-02212-0

## 판정량, 관측 단위와 의사결정 시점

**[확립된 결과]** 정차점 \(s\)에서의 관측 단위는 차량 조합 전체가 아니라 **개별 축 또는 규정상 축군의 지지 질량/반력**이어야 한다. OIML R134는 axle load를 차량 질량 중 해당 축을 통해 지지되는 부분으로, axle-group을 둘 이상의 축과 그 간격으로 정의한다. 또한 국가 규정이 축군 판정 기준을 정할 수 있다고 명시한다. [OIML R 134-1](https://www.oiml.org/en/files/pdf_r/r134-1-e06.pdf)  
URL: https://www.oiml.org/en/files/pdf_r/r134-1-e06.pdf

따라서 엔진의 최소 판정 레코드는 `stop_departure × vehicle_combination × axle_or_group`이다. 각 레코드에서 물리 모델이 출력하는 값은 예측 축질량 \(\hat m_{a,s}\) [kg 또는 t] 또는 수직반력 \(\hat R_{a,s}=g\hat m_{a,s}\) [N 또는 kN]이고, 별도의 비교값으로 차량 제조사의 기술적 축한도와 다음 구간의 법정 축/축군 한도를 저장해야 한다. EU 형식승인 규정은 기술적으로 허용되는 최대 적재질량, 개별 축 질량 \(m_i\), 축군 질량 \(\mu_j\)를 구분하여 각각의 한도를 확인하도록 한다. [EU 법률 웹사이트](https://eur-lex.europa.eu/eli/reg_impl/2021/535/2024-04-11/eng/pdf)  
URL: https://eur-lex.europa.eu/eli/reg_impl/2021/535/2024-04-11/eng/pdf

**의사결정 시점 정보.** 정차점 \(s\)에서 다음 구간으로 출발하기 직전에 알고 있어야 하는 상태는 차량·트레일러 식별자, 트랙터 및 트레일러 tare, 킹핀과 축군의 위치, fifth-wheel 위치, 남은 화물별 질량과 종방향 위치, 해당 정차점에서 제거·추가·재배치한 화물, lift/loadable axle 상태, 그리고 다음 구간의 관련 한도이다. CTU Code는 개별 화물의 질량과 위치로 공동 CoG를 계산하도록 하고, EU 규정은 loadable axle은 정상 주행 구성, lift axle은 내려진 상태에서 질량 분포 계산을 수행하도록 규정한다. [IMO](https://wwwcdn.imo.org/localresources/en/OurWork/Safety/Documents/1497.pdf), [Legislation.gov.uk](https://www.legislation.gov.uk/eur/2012/1230/annexes/2020-12-31/data.xht?view=snippet&wrap=true)  
URL: https://wwwcdn.imo.org/localresources/en/OurWork/Safety/Documents/1497.pdf ; https://www.legislation.gov.uk/eur/2012/1230/annexes/2020-12-31/data.xht?view=snippet&wrap=true

**[일반적 실무]** 영국 정부는 개별 축중량을 가능하면 직접 계량하고, drop-off 후 적재를 재배치하여 축 과부하를 피하도록 권고한다. 호주 Main Roads WA는 개별 축군을 계량하는 weighbridge를 가장 단순하고 신뢰성 높은 loading-control 방법 중 하나로 취급한다. 이는 “첫 출발 때 한 번만 검사”가 아니라 상태가 바뀐 뒤 다시 검사하는 구현이 실무와 정합함을 뒷받침한다. [GOV.UK](https://www.gov.uk/government/publications/hgv-overloading-the-basics/hgv-overloading-the-basics), [Main Roads Western Australia](https://www.mainroads.wa.gov.au/4a1ee7/globalassets/heavy-vehicles/permits-orders-schemes/amms/recognised-loading-control-using-a-weighbridge.pdf)  
URL: https://www.gov.uk/government/publications/hgv-overloading-the-basics/hgv-overloading-the-basics ; https://www.mainroads.wa.gov.au/4a1ee7/globalassets/heavy-vehicles/permits-orders-schemes/amms/recognised-loading-control-using-a-weighbridge.pdf

## 정적 모멘트, 관절 지지와 이동하는 무게중심

**[확립된 결과]** CTU Code의 종방향 공동 무게중심은

\[
x_C=\frac{\sum_j m_j x_j}{\sum_j m_j}
\]

이다. 여기서 \(m_j\)는 화물 \(j\)의 질량 [kg 또는 t], \(x_j\)는 기준점에서 해당 화물 CoG까지의 종방향 거리 [m], \(x_C\)는 합성 화물 CoG 위치 [m]이다. CTU Code는 동일한 형태의 식 \(d=\Sigma(m_n d_n)/\Sigma m_n\)을 제시한다. [IMO](https://wwwcdn.imo.org/localresources/en/OurWork/Safety/Documents/1497.pdf), [UNECE CTU Code Appendix 4](https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23102061/Appendix%2B4.%2BSpecific%2Bpacking%2Band%2Bsecuring%2Bcalculations)  
URL: https://wwwcdn.imo.org/localresources/en/OurWork/Safety/Documents/1497.pdf ; https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23102061/Appendix%2B4.%2BSpecific%2Bpacking%2Band%2Bsecuring%2Bcalculations

세미트레일러를 킹핀과 트레일러 축군 중심이라는 두 지지점을 가진 강체로 놓으면, 킹핀을 \(x=0\), 축군 합력 위치를 \(x=L_T\) [m]라 할 때 트레일러 축군 반력은

\[
R_A=
\frac{
g\,m_{T}x_T+\sum_j g\,m_jx_j
}{L_T},
\]

킹핀의 수직반력은

\[
R_K=g\left(m_T+\sum_jm_j\right)-R_A.
\]

여기서 \(m_T\)는 트레일러 tare 질량 [kg], \(x_T\)는 트레일러 자체 CoG의 킹핀 기준 위치 [m], \(m_j\)와 \(x_j\)는 각 화물의 질량과 위치, \(R_A\)는 트레일러 축군 합력 [N], \(R_K\)는 fifth-wheel/kingpin을 통해 트랙터로 전달되는 수직력 [N], \(g\)는 중력가속도 [m/s²]이다. 이 식은 미 육군 교범의 \((X\times PayloadWeight)/WB+EWR=AxleLoad\) 및 대응하는 kingpin load 식과 같은 정적 모멘트 평형이다. [Liberated Manuals](https://www.liberatedmanuals.com/TM-5-2330-325-14-and-P.pdf)  
URL: https://www.liberatedmanuals.com/TM-5-2330-325-14-and-P.pdf

트랙터도 같은 방식으로 분리해야 한다. 조향축 위치를 \(x=0\), 구동축군 합력점을 \(x=L_R\) [m], 트랙터 tare의 CoG를 \(x_R\), fifth-wheel 위치를 \(x_F\)라 하면,

\[
R_D=
\frac{
g\,m_Rx_R+R_Kx_F
}{L_R},
\]

\[
R_S=g\,m_R+R_K-R_D.
\]

여기서 \(m_R\)는 트랙터 tare 질량 [kg], \(R_D\)는 구동축군 반력 [N], \(R_S\)는 조향축 반력 [N]이다. fifth-wheel의 전후 위치가 조향축과 구동축의 하중 분배를 바꾼다는 점은 제조사 운전자 매뉴얼과 SAE 문헌에서도 명시적으로 다뤄진다. [Titania Delivery](https://www.dtnatechlit.com/portal-public/0000123800-4900-6900-drivers-manual/0000123800.xml/%24/0000118809), [SAE Mobilus](https://saemobilus.sae.org/papers/fifth-wheel-mountings-tractor-semitrailers-480211)  
URL: https://www.dtnatechlit.com/portal-public/0000123800-4900-6900-drivers-manual/0000123800.xml/%24/0000118809 ; https://saemobilus.sae.org/papers/fifth-wheel-mountings-tractor-semitrailers-480211

정차점 \(s\)에서 화물 \(q\)를 내리면 \(m_q\) 항을 제거하고, 픽업하면 새 \(m_q,x_q\)를 추가하며, 남은 화물을 옮기면 해당 \(x_j\)를 변경해야 한다. 이때 전체 질량은 감소해도 반력 하나는 증가할 수 있다. CTU Code는 도로 트럭·트레일러의 허용 payload가 종방향 CoG 위치에 민감하다고 설명하고, 영국 정부 역시 drop-off 후 재분배를 권고한다. [UNECE Wiki](https://wiki.unece.org/plugins/viewsource/viewpagesrc.action?pageId=23102046), [GOV.UK](https://www.gov.uk/government/publications/hgv-overloading-the-basics/hgv-overloading-the-basics)  
URL: https://wiki.unece.org/plugins/viewsource/viewpagesrc.action?pageId=23102046 ; https://www.gov.uk/government/publications/hgv-overloading-the-basics/hgv-overloading-the-basics

**[확립된 한계]** 위 강체 정적 평형은 **축군 전체 합력**까지는 결정하지만 tandem/tridem 내부의 개별 축 분담률을 유일하게 정하지 못한다. 개별 축을 \(k\)라 하면 실용적으로

\[
R_{A,k}=\alpha_kR_A,\qquad \sum_k\alpha_k=1
\]

을 둘 수 있으나 \(\alpha_k\)는 서스펜션 equalization 특성, 마찰, 공기압, 지오메트리 및 노면 높이차에 의존한다. TRRL 연구에서는 공기식 multi-axle bogie가 일부 강판 스프링식보다 하중 균등화가 더 잘 되었고, 강판식에서는 링크·부싱 마찰과 suspension geometry가 축별 분담에 영향을 줬다. 따라서 \(\alpha_k=1/n\)은 **일반적 단순화이지 정역학만으로 확립되는 사실이 아니다.** [TRID — The Equalization of Multi-Axle Bogies](https://trid.trb.org/View/353629), [TRID — Heavy truck properties significant to pavement damage](https://trid.trb.org/View/1168271)  
URL: https://trid.trb.org/View/353629 ; https://trid.trb.org/View/1168271

## 수치 범위와 전이 가능성

**법정 한도는 물리 반력과 분리해야 한다.** EU Directive 96/53/EC의 국제운송 기준 예시에서는 single non-driving axle 10 t, driving axle 11.5 t, trailer/semitrailer tandem은 축간거리 \(d\)에 따라 11–20 t, tridem은 대표적으로 21–24 t 범위를 사용한다. 이 수치는 EU 적용 범위와 특정 축간거리 조건에 속하는 **관할 규정값**이지 차량 역학의 보편 상수가 아니다. [EU 법률 웹사이트](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A01996L0053-20190710)  
URL: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A01996L0053-20190710

**[동료심사 관측치]** 폴란드의 sawmill by-product 운송 연구에서는 약 230건의 운송을 조사했고, five-axle truck–semitrailer 표본 197건에서 개별 축 평균이 6.85, 10.29, 7.70, 7.83, 7.65 t였으며 관측 최소·최대는 축별로 약 4.36–13.87 t 범위까지 나타났다. 전체 차량군에서 평균 개별 축하중은 6.72–10.29 t였고, truck–semitrailer의 drive axle가 가장 높았다. 이 수치는 북부 폴란드의 목재 부산물 운송, 해당 차량 구성, 적재 방식에 대한 경험값이므로 자동차 부품 pallet 운송으로 직접 이전해서는 안 되고 **축 반력 모델의 규모 sanity check** 정도로만 쓰는 것이 타당하다. [MDPI](https://www.mdpi.com/1999-4907/13/12/1992)  
URL: https://www.mdpi.com/1999-4907/13/12/1992

같은 연구에서 truck–semitrailer의 GVW가 트랙터 쪽에 평균 43–44%, trailer/semitrailer 쪽에 56–57% 분배됐다고 보고했지만, 저자들은 roundwood 운송과는 분포가 반대라고 지적했다. 즉 “전형적인 트랙터:트레일러 비율”을 전역 상수로 두는 것은 근거가 약하며, TAKT에서는 차종·tare·fifth-wheel·화물 위치로 매번 계산해야 한다. [MDPI](https://www.mdpi.com/1999-4907/13/12/1992)  
URL: https://www.mdpi.com/1999-4907/13/12/1992

**계량 불확도.** 영국 enforcement weighing code에서는 single-plate weighbridge로 개별 축을 정지 계량할 때 일반적인 accuracy limit을 ±50 kg/axle로 제시하고, multi-plate에서 한 plate에 한 축 또는 축군을 계량할 때 ±100 kg을 제시한다. compensating axles는 경우에 따라 함께 계량하도록 요구한다. 이 수치는 영국의 특정 승인 계량 장비·절차에 대한 값이며 다른 국가 또는 장비에 자동 전이해서는 안 된다. [GOV.UK](https://www.gov.uk/government/publications/weighing-vehicles-for-enforcement-consolidated-code-of-practice/consolidated-code-of-practice-enforcement-weighing-of-vehicles)  
URL: https://www.gov.uk/government/publications/weighing-vehicles-for-enforcement-consolidated-code-of-practice/consolidated-code-of-practice-enforcement-weighing-of-vehicles

공개 A3 이탈리아 WIM 자료는 axle-load 측정이 정적값 대비 10% 이내로 인증된 시스템이라고 설명하지만, 이는 해당 WIM 설비의 성능 조건이며 정지식 weighbridge의 불확도와 동일한 것으로 취급할 수 없다. 해당 자료는 약 3,635만 원시 통과기록에서 품질 필터 후 약 1,700만 통과기록을 분석했고, 각 축하중과 축간거리 정보를 제공한다. [Nature](https://www.nature.com/articles/s41597-023-02212-0), [PubMed Central](https://pmc.ncbi.nlm.nih.gov/articles/PMC10195776/)  
URL: https://www.nature.com/articles/s41597-023-02212-0 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC10195776/

## 공개 검증 자료의 강도와 공백

요청 조건에 가장 가까운 **실측 자료**는 Trzciński & Tymendorf 연구다. 이 연구는 입·출고 시 stationary scale로 GVW와 tare를 얻었고, 별도 portable truck scale로 개별 축하중을 측정했다. 입고 현장에서는 적재차를 계량하고 완전 하역 뒤 빈 차량을 다시 계량했다. portable scale의 표시 정확도는 논문에서 0.01 t로 기술한다. 그러나 논문의 Data Availability Statement는 “Not applicable”이며 원시 행별 데이터는 공개되지 않았다. 논문 본문은 CC BY 4.0으로 재사용 가능하지만, 공개 원자료셋은 제공되지 않는다. [MDPI](https://www.mdpi.com/1999-4907/13/12/1992)  
URL: https://www.mdpi.com/1999-4907/13/12/1992 ; https://creativecommons.org/licenses/by/4.0/

이 자료의 제한은 결정적이다. GVW/tare는 완전 하역 전후 쌍이지만, 공개된 표에는 동일 차량의 **부분 하역 직전/직후 개별 축하중 쌍과 제거 화물의 위치**가 없다. 따라서 “정차점별 재계산 모델이 부분 하역 후 실제 개별 축하중을 맞춘다”는 검증으로 사용할 수 없다. **요청된 직접 검증 데이터: not found.** [MDPI](https://www.mdpi.com/1999-4907/13/12/1992)  
URL: https://www.mdpi.com/1999-4907/13/12/1992

Kistler의 인도네시아 광산 사례는 차량을 하역 전 정적 계량하고 하역 후 다시 계량하여 남아 붙은 석탄량을 확인한다고 설명한다. 차량은 최대 12축, 총중량 약 200 t 규모로 기술되지만, 공개된 페이지는 상업 사례 소개이고 개별 차량의 축별 pre/post 수치, 부분 하역 상태, 화물 CoG, 재사용 가능한 데이터 파일을 제공하지 않는다. 따라서 정차점별 축하중 모델의 검증자료로는 부적합하다. [Weighing Review MarketPlace](https://marketplace.weighingreview.com/en/post/weigh-in-motion-wim-system-for-indonesian-coal-mine)  
URL: https://marketplace.weighingreview.com/en/post/weigh-in-motion-wim-system-for-indonesian-coal-mine

대규모 공개 자료로는 뉴욕시 WIM과 이탈리아 A3 WIM가 있다. 뉴욕시는 axle weight와 GVW를 CSV/JSON/XML로 공개하고 access level을 public로 표시하며, 이탈리아 A3 자료는 axle load·axle spacing·차량 총중량을 포함한다. 그러나 이 자료들은 배송 정차점에서 같은 차량의 “하역 전/부분 하역 후” 상태를 연결하지 않으며 화물의 개별 위치도 제공하지 않는다. 따라서 **분포·측정 파이프라인 검증에는 유용하지만 하역 물리 모델의 직접 검증에는 부적합**하다. [Data.gov](https://catalog.data.gov/dataset/weigh-in-motion-historical), [Nature](https://www.nature.com/articles/s41597-023-02212-0)  
URL: https://catalog.data.gov/dataset/weigh-in-motion-historical ; https://www.nature.com/articles/s41597-023-02212-0

## 재현 가능한 비교와 반증 기준

TAKT의 비교 실험은 **합성 worked example과 실측 held-out case를 분리**해야 한다. 합성 예제는 위 정적 평형식을 코드 단위시험으로 검증하는 데 쓰고, 모델 튜닝에는 사용하지 않는다. 실측 검증에서는 차량 구성·tare·킹핀/축위치·화물 질량/위치를 알고 있는 사례만 학습·보정 세트에 포함하고, 같은 차량의 다른 정차점이나 같은 운행의 다음 상태를 held-out에 섞지 않는 것이 데이터 누수를 피하는 설계 원칙이다. 이 마지막 분할 방식은 이 연구를 위한 **설계 제안**이며 외부 표준은 아니다.

기준선 baseline은 가장 단순하게 **총질량을 축 개수에 균등 분배**하는 모델로 둔다:

\[
\hat m^{(0)}_{a,s}=\frac{M_s}{N_s},
\]

여기서 \(M_s\)는 정차점 \(s\) 출발 시 전체 차량 질량 [kg], \(N_s\)는 지면에 지지 중인 축의 수다. 이 baseline은 실제 fifth-wheel, tare와 화물 위치를 무시하기 때문에 물리적으로 약하지만, 제안 모델이 “기하와 모멘트 정보를 사용함으로써 실제로 개선되는가”를 시험하는 명확한 비교점이다. EU 및 CTU 자료는 실제 하중분포가 axle/coupling 위치와 CoG에 의존함을 보여 주므로 균등분배는 기준선 이상으로 권장되지 않는다. [Legislation.gov.uk](https://www.legislation.gov.uk/eur/2012/1230/annexes/2020-12-31/data.xht?view=snippet&wrap=true), [UNECE Wiki](https://wiki.unece.org/plugins/viewsource/viewpagesrc.action?pageId=23102046)  
URL: https://www.legislation.gov.uk/eur/2012/1230/annexes/2020-12-31/data.xht?view=snippet&wrap=true ; https://wiki.unece.org/plugins/viewsource/viewpagesrc.action?pageId=23102046

제안 모델의 축별 signed residual은

\[
e_{a,s}=\hat m_{a,s}-m^{obs}_{a,s}\quad[\mathrm{kg}]
\]

이고 absolute residual은

\[
|e_{a,s}|=|\hat m_{a,s}-m^{obs}_{a,s}|.
\]

양의 \(e\)는 과대예측, 음의 \(e\)는 과소예측이다. 전체 axle-level MAE는

\[
MAE=\frac{1}{N_{\mathrm{axle}}}
\sum_{s,a}|e_{a,s}|,
\]

여기서 분모 \(N_{\mathrm{axle}}\)은 평가에 포함된 **축 관측값 수**다. stop-level 최대오차는

\[
E^{max}_s=\max_a|e_{a,s}|
\]

로 두는 것이 적합하다. 이는 한 정차점에서 한 축이라도 크게 틀리는 문제를 숨기지 않는다. 측정오차 해석은 사용한 계량기의 인증 허용오차와 함께 보고해야 하며, 예를 들어 영국식 single-plate 측정이라면 ±50 kg/axle이라는 장비·절차 특유의 허용범위를 참고할 수 있다. [GOV.UK](https://www.gov.uk/government/publications/weighing-vehicles-for-enforcement-consolidated-code-of-practice/consolidated-code-of-practice-enforcement-weighing-of-vehicles)  
URL: https://www.gov.uk/government/publications/weighing-vehicles-for-enforcement-consolidated-code-of-practice/consolidated-code-of-practice-enforcement-weighing-of-vehicles

법정 한도 \(L_{a,s}\)에 대한 observed overload indicator와 predicted overload indicator를

\[
y_{a,s}=\mathbf 1[m^{obs}_{a,s}>L_{a,s}],
\qquad
\hat y_{a,s}=\mathbf 1[\hat m_{a,s}>L_{a,s}]
\]

로 정의하면, 축별 과부하 false-negative rate는

\[
FNR=
\frac{
\sum_{a,s}\mathbf 1[y_{a,s}=1\land \hat y_{a,s}=0]
}{
\sum_{a,s}\mathbf 1[y_{a,s}=1]
}.
\]

분모는 **실측상 과부하인 axle-stop 관측 수**다. stop-level failure rate는 “정차점에서 실제 과부하 축이 하나 이상인데 모델이 전부 놓친 경우”의 비율로 별도 보고하는 것이 좋다. 법정 한도는 관할에 따라 다르므로 물리 예측모델 평가와 법규 판정 레이어를 분리해야 한다. [EU 법률 웹사이트](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A01996L0053-20190710), [OIML R 134-1](https://www.oiml.org/en/files/pdf_r/r134-1-e06.pdf)  
URL: https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX%3A01996L0053-20190710 ; https://www.oiml.org/en/files/pdf_r/r134-1-e06.pdf

**held-out case의 최소 조건**은 같은 조합 차량을 “하역 전 상태 A → 일부 화물 제거 또는 픽업/재배치 후 상태 B”로 두 번 계량하고, 각 상태에서 개별 축 또는 축군 질량, 트랙터 tare, 트레일러 tare, fifth-wheel 위치, 제거/추가 화물의 질량과 종방향 위치를 기록하는 것이다. 이 수준의 공개 자료는 **not found**이므로 현재는 TAKT 내부 실험 또는 새 공개 실험 데이터가 필요하다.

**반증 기준.** 아래 기준은 표준이 아니라 명시적 **설계 선택**이다. 예를 들어 held-out의 모든 축을 대상으로 제안 static-moment 모델의 MAE가 균등분배 baseline보다 개선되지 않거나, 과부하 false negative가 baseline 이상이거나, signed residual이 특정 차량/축에서 일관된 방향으로 측정 불확도보다 크게 치우친다면 proposed method를 반증된 것으로 취급한다. 임계값을 수치화해야 한다면 “MAE ≤ 100 kg/axle” 같은 값은 반드시 장비 오차와 위험허용도를 근거로 별도 설정해야 하며, 100 kg 자체를 보편적 과학 임계값으로 주장할 근거는 **not found**. 영국의 ±50 kg/axle 또는 ±100 kg/plate 수치는 특정 enforcement 계량 조건의 허용오차이지 모델 허용오차 표준이 아니다. [GOV.UK](https://www.gov.uk/government/publications/weighing-vehicles-for-enforcement-consolidated-code-of-practice/consolidated-code-of-practice-enforcement-weighing-of-vehicles)  
URL: https://www.gov.uk/government/publications/weighing-vehicles-for-enforcement-consolidated-code-of-practice/consolidated-code-of-practice-enforcement-weighing-of-vehicles

## 권고와 출처 매핑

| 권고 | 근거 수준 | 지원 출처 URL |
|---|---|---|
| 각 배송 정차점의 **출발 직전** axle/group feasibility를 다시 계산한다. | 확립된 원리 + 일반 실무 | https://www.gov.uk/government/publications/hgv-overloading-the-basics/hgv-overloading-the-basics ; https://wiki.unece.org/plugins/viewsource/viewpagesrc.action?pageId=23102046 |
| 총중량과 축하중을 별도 상태량으로 저장하고, 기술 한도와 법정 한도도 별도 레이어로 둔다. | 확립된 규정 구조 | https://eur-lex.europa.eu/eli/reg_impl/2021/535/2024-04-11/eng/pdf ; https://www.oiml.org/en/files/pdf_r/r134-1-e06.pdf |
| 트레일러를 kingpin–axle-group 2지점 강체로 계산하고, kingpin 반력을 다시 트랙터 steer/drive 지지에 전달한다. | 확립된 정적 모멘트 방법 | https://www.liberatedmanuals.com/TM-5-2330-325-14-and-P.pdf ; https://saemobilus.sae.org/papers/fifth-wheel-mountings-tractor-semitrailers-480211 |
| 화물 하역·픽업·재배치 후마다 \(m_j,x_j\)를 갱신해 CoG와 반력을 재계산한다. | 확립된 CoG 계산 + 일반 실무 | https://wwwcdn.imo.org/localresources/en/OurWork/Safety/Documents/1497.pdf ; https://www.gov.uk/government/publications/hgv-overloading-the-basics/hgv-overloading-the-basics |
| tractor tare, trailer tare, fifth-wheel 위치를 명시적으로 분리한다. | 확립된 기하/반력 의존성 | https://www.liberatedmanuals.com/TM-5-2330-325-14-and-P.pdf ; https://www.dtnatechlit.com/portal-public/0000123800-4900-6900-drivers-manual/0000123800.xml/%24/0000118809 |
| tandem/tridem의 개별 축 분담은 정역학만으로 식별하지 말고 suspension-specific \(\alpha_k\) 또는 실측값을 사용한다. | 확립된 한계 | https://trid.trb.org/View/353629 ; https://trid.trb.org/View/1168271 |
| lift/loadable axle 상태를 차량 상태의 일부로 저장한다. | 형식승인 규정에 명시 | https://www.legislation.gov.uk/eur/2012/1230/annexes/2020-12-31/data.xht?view=snippet&wrap=true |
| 실측 검증에서는 축별 signed residual, absolute residual, MAE, overload FNR과 stop-level miss를 모두 보고한다. | 평가 설계 제안; 측정오차 참고 근거 있음 | https://www.gov.uk/government/publications/weighing-vehicles-for-enforcement-consolidated-code-of-practice/consolidated-code-of-practice-enforcement-weighing-of-vehicles |
| 합성 worked example은 코드 검증에만, 성능 주장은 held-out 실측 사례에만 사용한다. | 연구 설계 권고 | 공개 partial-unload paired axle dataset: **not found** |
| 공개 sawmill 연구는 규모 검증·분포 비교에는 사용하되 partial-unload 직접 validation으로 주장하지 않는다. | 동료심사 관측 근거, 직접 검증에는 불충분 | https://www.mdpi.com/1999-4907/13/12/1992 |
| 뉴욕/A3 WIM 데이터는 축하중 분포와 측정 파이프라인 검증에만 사용하고 배송 정차점 검증 자료로 간주하지 않는다. | 공개 데이터이나 목적 불일치 | https://catalog.data.gov/dataset/weigh-in-motion-historical ; https://www.nature.com/articles/s41597-023-02212-0 |
| 최소 한 건의 동일 차량 pre/post **partial-unload** 축별 계량 데이터를 새로 확보해 held-out case로 둔다. | 현재 공개 근거 공백을 메우기 위한 권고 | 공개 조건 충족 자료: **not found** |
