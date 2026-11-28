---
id: L103-webgpt
question_id: L103
domain: dispatch-loading
source: webgpt
title: 고박에 필요한 마찰·가속도 가정
origin: platform_all/factory_automation_mvp_web/claude/lever-catalog-20261102.md — 고박 레버의 물리 근거
---
# L103 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a56b5-3bcc-83ec-aca0-82329e132174](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a56b5-3bcc-83ec-aca0-82329e132174)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# TAKT 물류 시뮬레이터의 적재물 구속(load restraint) 마진을 뒷받침하는 근거

## 범위, 가정, 증거 등급

이 보고서에서 “구속 마진”은 **한 번 적재 상태가 정해진 뒤 해당 상태가 규정된 가속도 하에서 미끄러지거나 전도되지 않을 여유**로 정의한다. 프로젝트 내부 가정으로는 사용자가 제시한 대로 물류 이벤트가 30초 틱으로 진행되더라도, 제동·가속 물리는 그 30초를 그대로 적분하지 않고 **적재·하역 직후와 필요한 운행 사건에서 별도의 정적/준정적 구속 판정**을 수행한다고 둔다. 이 프로젝트 가정은 외부 증거가 아니라 요구사항에서 주어진 전제다.

증거 등급은 다음처럼 구분한다. **확립된 결과(established)** 는 법령·국제 코드·현행 표준 또는 공개 시험에서 직접 확인되는 내용이다. **일반 관행(common practice)** 은 규제기관·산업 가이드가 반복적으로 권고하는 운용 방식이다. **논쟁적(disputed)** 은 표준판·관할권·실험 해석에 따라 서로 다른 입장이 공개적으로 존재하는 경우다. EN 12195-1:2010 + AC:2014는 유럽에서 계산 기준으로 널리 참조되지만 원문은 상용 표준이며, 독일 DIN판 설명은 이 판의 안전계수·마찰 처리·정적 경사시험에 대해 독일 기술위원회의 명시적 비판도 기록한다. ([BSI Knowledge](https://knowledge.bsigroup.com/products/load-restraining-on-road-vehicles-safety-calculation-of-securing-forces); [DIN Media](https://www.dinmedia.de/en/standard/din-en-12195-1/330604735); [DIN Media](https://www.dinmedia.de/en/standard/din-en-12195-1/124936628))  
Source URLs: https://knowledge.bsigroup.com/products/load-restraining-on-road-vehicles-safety-calculation-of-securing-forces ; https://www.dinmedia.de/en/standard/din-en-12195-1/330604735 ; https://www.dinmedia.de/en/standard/din-en-12195-1/124936628

IMO/ILO/UNECE CTU Code는 2014년에 세 기관이 공동 개발·승인한 **비강제적(non-mandatory) 글로벌 실무 코드**이며 육상·해상 복합운송까지 다룬다. 따라서 TAKT의 지역 도로화물에는 “법 그 자체”가 아니라, 관할 법령과 함께 사용하는 물리·검증 기준으로 취급하는 것이 맞다. ([IMO](https://www.imo.org/en/ourwork/safety/pages/ctu-code.aspx); [UNECE](https://unece.org/transport/intermodal-transport/imoilounece-code-practice-packing-cargo-transport-units-ctu-code))  
Source URLs: https://www.imo.org/en/ourwork/safety/pages/ctu-code.aspx ; https://unece.org/transport/intermodal-transport/imoilounece-code-practice-packing-cargo-transport-units-ctu-code

## 판정량, 관측 단위, 의사결정 시점

TAKT에서 가장 재사용성이 높은 판정 단위는 **“stop 후의 freight item × trailer state × restraint direction”** 이다. 즉 한 번의 관측(unit of observation)은 `화물 1개 또는 고정된 화물군 + 현재 트레일러 바닥/앵커/벽 상태 + 현재 조합차량의 가속도 설계조건 + 한 방향(전방·후방·좌·우)`이다. CTU Code도 각 화물 항목에 작용하는 힘은 질량에 비례하고, 종·횡 방향 각각에서 미끄러짐과 전도를 방지해야 하며, 운송 중 구속장치를 재점검·재조정할 수 있다고 규정적 실무 원칙으로 설명한다. ([UNECE](https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf))  
Source URL: https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

**의사결정 시점에 이용 가능한 정보**는 세 소유자 영역으로 분리하는 것이 적절하다. 트레일러는 deck 재질·오염/습윤 상태, 적재면 형상, headboard/sidewall·blocking 강도, lashing point 위치와 허용용량을 소유하고, tractor/combination은 적용할 종·횡 가속도 계수 또는 실측 제동 가속도를 제공하며, freight는 질량 \(m\), CoG 위치, 접촉 재질, 바닥 footprint, 높이와 길이/폭, 사용 가능한 고정부를 제공한다. EU Directive 2014/47/EU도 적재 분포, 차체 구성요소의 강도, locking/blocking/direct lashing/top-over lashing을 별도 요소로 다루며, 전방 0.8중량, 횡방향 0.5중량, 후방 0.5중량에 견뎌야 하고 tipping을 방지해야 한다고 정한다. ([Legislation.gov.uk](https://www.legislation.gov.uk/eudr/2014/47/annex/III/adopted?view=plain))  
Source URL: https://www.legislation.gov.uk/eudr/2014/47/annex/III/adopted?view=plain

권장 핵심 상태량은 두 개다. 미끄럼에 대해
\[
R_{\text{slide},d}=F_{\text{resist},d}-m\,g\,c_d
\]
를 두고, 정규화 마진은
\[
M_{\text{slide},d}=\frac{R_{\text{slide},d}}{m g c_d}
\]
로 둔다. \(d\)는 평가 방향, \(m\)[kg 또는 t]는 해당 화물 질량, \(g=9.81\text{ m/s}^2\), \(c_d\)[무차원]는 \(g\) 단위 설계 가속도 계수, \(F_{\text{resist},d}\)[N 또는 kN]는 마찰·blocking·direct restraint가 그 방향으로 제공하는 합성 저항이다. \(M>0\)이면 정적 힘평형상 여유, \(M=0\)이면 경계, \(M<0\)이면 부족이다. CTU Code의 동등한 기본 부등식은 \(c_{x,y}mg\le\mu c_zmg+F_{\rm sec}\) 이다. ([UNECE](https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf))  
Source URL: https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

전도에는 힘이 아니라 **모멘트 잔차**를 별도로 보관하는 것이 좋다.
\[
R_{\text{tip},d}=m g(c_z b-c_d d)
\]
여기서 \(b\)[m]는 CoG에서 전도축까지의 수평거리, \(d\)[m]는 CoG에서 전도축까지의 수직거리다. CTU Code의 전도 조건은 \(c_{x,y}d>c_zb\) 이므로, 위 잔차가 음수가 되면 무구속 상태에서는 전도 방향이다. ([UNECE](https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf))  
Source URL: https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

**권고:** 매 stop의 collection/delivery 뒤에 freight 집합, 총질량, 개별 CoG, contact pair, lashing/blocking 활성 상태가 달라지므로 \(R_{\text{slide}}\)와 \(R_{\text{tip}}\)을 다시 계산해야 한다. CTU Code는 운송 중 구속 상태가 변할 수 있어 재점검·재조정을 권고하며, 직접 구속은 실제로 약간의 이동을 수반할 수 있다고 설명한다. ([UNECE](https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf))  
Source URL: https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

## 미끄럼, 전도, 방향별 제동을 계산하는 방법

### 미끄럼

**확립된 결과.** CTU Code의 접촉면 마찰력은
\[
F_F=\mu\,c_z\,m\,g
\]
이다. \(F_F\)[kN], \(\mu\)[무차원]는 마찰계수, \(c_z\)[무차원]는 수직 가속도 계수, \(m\)[t], \(g=9.81\text{ m/s}^2\)이다. blocking 또는 friction lashing에서는 표의 static friction 값을 사용할 수 있고, direct securing에서는 lashing이 장력을 발휘하기 위해 약간 늘어나고 화물이 움직이므로 CTU Code는 해당 static 값의 75%를 dynamic friction factor로 사용하도록 한다. ([UNECE](https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf))  
Source URL: https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

top-over/tie-down lashing의 간단한 simulator 힘평형은
\[
N=m g+\sum_i F_{0,i}\sin\alpha_i,
\qquad
R_{\rm slide}=\mu N-m a
\]
로 구현할 수 있다. \(N\)[N]은 총 정상력, \(F_{0,i}\)[N]는 lashing의 해당 측 또는 양측 합산 pretension, \(\alpha_i\)[deg 또는 rad]는 바닥면에 대한 lashing 각, \(a\)[m/s²]는 실제 또는 시험 감속도다. 이것은 EN 원문 수식의 복사가 아니라 기본 힘평형 구현이며, GDV/TIS가 공개한 제동시험의 “정적 마찰 + lashing 수직성분” 해석과 수치적으로 일치한다. ([tis-gdv.de](https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/))  
Source URL: https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/

direct lashing은 lashing 장력을 방향벡터로 투영해
\[
F_{\text{direct},d}=\sum_i T_i\,\max(0,\hat u_i\cdot\hat e_d)
\]
처럼 계산하고, \(F_{\text{resist},d}=F_F+F_{\text{direct},d}+F_{\text{blocking},d}\)로 합산하는 것이 시뮬레이터에 적합하다. 이 벡터식 자체는 본 보고서의 구현 정의이며, CTU Code가 direct securing을 화물에서 CTU로 힘을 직접 전달하는 방식으로 정의하고, sliding 방지용 direct lashing의 수직각을 보통 30°–60°로 두도록 권고한다는 데 근거한다. ([UNECE](https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf))  
Source URL: https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

### 전도

**확립된 결과.** 전도는 미끄럼과 별도 판정해야 한다. CTU Code는
\[
c_{x,y}d>c_zb
\]
일 때 전도 방지가 필요하다고 명시한다. 즉 높은 CoG, 좁은 footprint는 충분한 마찰이 있어도 tipping 실패를 만들 수 있다. direct lashing의 tipping 방지는 전도축에 대해 충분한 lever arm을 갖도록 배치해야 한다. ([UNECE](https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf))  
Source URL: https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

CTU inclination validation은 sliding과 tipping 둘 다 보며, 횡방향 시험에서 \(\mu\)와 \(B/(nH)\) 중 더 엄격한 조건, 종방향에서는 \(\mu\)와 \(L/H\) 중 더 엄격한 조건으로 시험각을 정한다. 여기서 \(B\)[m]는 section 폭, \(L\)[m]는 section 길이, \(H\)[m]는 높이, \(n\)은 횡방향 적재 row 수다. 예를 들어 \(\gamma=0.30\), \(c_y=0.7g\), \(c_z=1.0g\) 조건의 표 시험각은 약 39.2°다. ([wiki.unece.org](https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23102064/Appendix%2B5.%2BPractical%2Binclination%2Btest%2Bfor%2Bdetermination%2Bof%2Bthe%2Befficiency%2Bof%2Bcargo%2Bsecuring%2Barrangements?preview=%2F23102064%2F23331508%2Fimage2014-5-19+13%3A15%3A3.png))  
Source URL: https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23102064/Appendix%2B5.%2BPractical%2Binclination%2Btest%2Bfor%2Bdetermination%2Bof%2Bthe%2Befficiency%2Bof%2Bcargo%2Bsecuring%2Barrangements

### 방향별 가속도

**확립된 EU 도로 기준.** EU Directive 2014/47/EU의 roadside-inspection 원칙은 전방 0.8×중량, 횡 0.5×중량, 후방 0.5×중량이다. CTU Code의 road coefficients도 \(c_x=0.8\) forward, \(0.5\) rearward, \(c_y=0.5\), \(c_z=1.0\)를 제시한다. ([Legislation.gov.uk](https://www.legislation.gov.uk/eudr/2014/47/annex/III/adopted?view=plain); [UNECE Wiki](https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23101848/Chapter%2B5.%2BGeneral%2Btransport%2Bconditions))  
Source URLs: https://www.legislation.gov.uk/eudr/2014/47/annex/III/adopted?view=plain ; https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23101848/Chapter%2B5.%2BGeneral%2Btransport%2Bconditions

따라서 simulator는 “0.8g를 30초 동안 계속 가속”하는 동역학으로 해석하면 안 되고, **규범적 설계 가속도 계수와 실제 시간파형을 분리**해야 한다. 전자는 restraint feasibility envelope이고, 후자는 별도의 vehicle dynamics 입력이다. CTU Code 자체가 위 수치를 운송 중 작용하는 가속도에 대응하는 설계계수로 사용한다. ([UNECE Wiki](https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23101848/Chapter%2B5.%2BGeneral%2Btransport%2Bconditions))  
Source URL: https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23101848/Chapter%2B5.%2BGeneral%2Btransport%2Bconditions

## 수치 범위와 전이 가능 조건

**확립된 규범/규제 범위.** 스웨덴 TSFS 2017:25에 실린 EN 12195-1:2010 계열 friction table은 도로 화물의 예로 plastic pallet–grooved aluminium 및 plastic pallet–stainless steel에 \(\mu=0.15\), planed wood–stainless steel에 0.20, sawn wood–plywood에 0.45, steel crate–plywood에 0.45, rough concrete–sawn timber에 0.70, rubber anti-slip에 0.60을 제시한다. 표에 없는 조합이나 검증되지 않은 경우 스웨덴 규정은 0.20을 쓰도록 한다. ([laglig.se](https://www.laglig.se/foreskrifter/tsfs-2017-25))  
Source URL: https://www.laglig.se/foreskrifter/tsfs-2017-25  
Primary Swedish authority landing page: https://www.transportstyrelsen.se/sv/om-oss/dina-rattigheter-lagar-och-regler/forfattningssamling/ts-foreskrifter-i-nummerordning/2017/details/?RuleNumber=2017%3A25&ruleprefix=TSFS

**공개 실측.** MariTerm의 2007 SIS 의뢰 경사시험은 250회가 넘는 시험을 수행했고 각 material combination을 5회 측정한 뒤 최고·최저를 버리고 중간 3회의 평균으로 static friction을 산출했다. 보고된 평균 실측값의 예는 sawn wood pallet–plywood가 dry 0.58 / wet 0.73, planed wood–plywood가 0.38 / 0.67, plastic pallet–plywood가 0.36 / 0.29, steel crate–plywood가 0.57 / 0.57이다. ([MariTerm](https://en.mariterm.se/wp-content/uploads/2016/08/N-208-SE-Friction-tests.pdf))  
Source URL: https://en.mariterm.se/wp-content/uploads/2016/08/N-208-SE-Friction-tests.pdf

같은 공개 시험보고서의 제안값에는 sawn wood–rubber dry 0.80 / wet 0.65, planed wood–rubber 0.70, plastic pallet–rubber 0.50, steel crate–rubber 0.70, rubber–plywood 0.70, rubber–grooved aluminium 0.65, rubber–stainless steel 0.60이 포함된다. 이 값은 “모든 rubber mat”의 보편 상수가 아니라 해당 시험체·표면에 대한 결과다. ([MariTerm](https://en.mariterm.se/wp-content/uploads/2016/08/N-208-SE-Friction-tests.pdf))  
Source URL: https://en.mariterm.se/wp-content/uploads/2016/08/N-208-SE-Friction-tests.pdf

**전이 조건.** CTU Code의 표 friction은 swept-clean이며 oil, grease, frost, ice, snow가 없는 접촉면에 적용되고, 오염·빙설 조건에서는 값의 하향 조정이 필요하다. CTU Code는 frost/ice/snow가 있으면 달리 더 낮은 표값이 없는 경우 0.20, oil/grease 또는 slip sheet에는 0.10을 사용하라고 명시하며, anti-slip material은 제조자의 인증값이 청결도·평탄도·온습도 조건에 한정될 수 있다고 경고한다. ([UNECE](https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf))  
Source URL: https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

영국 DVSA의 현재 운용 가이드는 특정 조합 시험값이나 인증된 high-friction 값이 없으면 계산 시 \(\mu=0.2\)를 쓰고, high-friction surface를 효과적인 것으로 다룰 때는 적어도 0.6을 요구하며 friction alone에 의존하지 말라고 한다. 이것은 **영국의 운용 관행**이지 EN 표의 모든 경우를 대체하는 세계 공통값은 아니다. ([GOV.UK](https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/4-ways-to-secure-a-load-in-an-hgv-or-goods-vehicle); [GOV.UK](https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics))  
Source URLs: https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/4-ways-to-secure-a-load-in-an-hgv-or-goods-vehicle ; https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics

**논쟁적 사항.** MariTerm VERIFY(2004)는 당시 CEN/VDI의 일부 전제와 IMO/ILO/UNECE 접근을 비교하여 over-top lashing에서 static friction을 사용하는 편이 물리적으로 적합하다고 주장했고, 당시 CEN/VDI의 tipping용 0.7g와 sliding용 0.5g 분리를 비판했다. 반면 독일 DIN 위원회 설명은 EN 12195-1:2010이 동적 효과와 안전계수를 충분히 반영하지 못한다고 비판했다. 따라서 “static vs dynamic friction”은 restraint 방식에 따라 구분해야 하며, 어느 하나를 모든 경우에 보편적으로 적용하는 것은 뒷받침되지 않는다. ([MariTerm](https://en.mariterm.se/wp-content/uploads/2016/08/VERIFY-Report-041022.pdf); [DIN Media](https://www.dinmedia.de/en/standard/din-en-12195-1/124936628))  
Source URLs: https://en.mariterm.se/wp-content/uploads/2016/08/VERIFY-Report-041022.pdf ; https://www.dinmedia.de/en/standard/din-en-12195-1/124936628

## 공개 검증 자료, 접근 조건, 한계

MariTerm의 **Inclination tests to determine the static friction factor**는 공개 PDF로 열람 가능하고, 시험법·개별 경사각·\(\mu\)·dry/wet·anti-slip 여부·material pair가 표로 공개되어 있어 simulator의 contact-friction fixture로 유용하다. 보고서는 \(\mu=\tan\alpha\)로 raw static friction을 계산했고, 조합별 5회 측정·중간 3회 평균을 사용했다. ([MariTerm](https://en.mariterm.se/wp-content/uploads/2016/08/N-208-SE-Friction-tests.pdf))  
Source URL: https://en.mariterm.se/wp-content/uploads/2016/08/N-208-SE-Friction-tests.pdf  
Access terms: 공개 다운로드 가능. 명시적 open-data 라이선스: **not found**. MariTerm 사이트는 일반 저작권 표시를 제공하므로 “공개 열람 가능”을 “오픈 데이터”로 해석하면 안 된다. ([MariTerm](https://en.mariterm.se/publications/rd-reports/reports-cargo-securing/))  
Landing page: https://en.mariterm.se/publications/rd-reports/reports-cargo-securing/

MariTerm **VERIFY 2004**는 paper reel의 실제 tipping/sliding 시험과 lashing pretension을 공개한다. 예를 들어 958 kg의 두 reel sliding 시험에서 plastic corner protector·tensioner high side 조건은 sliding start 34°에서 54 mm, 40°에서 194 mm, 45°에서 244 mm 이동을 기록했고, rubber corner protector·high-side 조건은 sliding start 36°에서 122 mm, 40°에서 155 mm, 45°에서 224 mm를 기록했다. 이 시험은 의도적으로 talc를 쓴 매우 미끄러운 sheet를 사용했으므로 일반 트레일러 바닥으로 직접 전이하면 안 된다. ([MariTerm](https://en.mariterm.se/wp-content/uploads/2016/08/VERIFY-Report-041022.pdf))  
Source URL: https://en.mariterm.se/wp-content/uploads/2016/08/VERIFY-Report-041022.pdf  
Access terms: 공개 PDF. 명시적 재사용 데이터 라이선스: **not found**.

GDV의 Transport Information Service가 공개한 tie-down lashing 제동시험은 600 kg standing paper roll, 사전에 pulling test로 측정한 static friction \(\mu_s=0.54\), lashing angle 58.7°, 6회의 제동시험을 제시한다. Trial 5는 평균 7.14 m/s² 감속, 시험 전 양측 합 pretension 300 daN, no sliding이었고, Trial 6은 7.27 m/s², 250 daN에서 45 mm sliding을 기록했다. 이 자료는 “힘평형 잔차와 실제 movement distance”를 동시에 확인할 수 있는 공개 사례다. ([tis-gdv.de](https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/))  
Source URL: https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/  
Access terms: 웹에서 공개 열람 가능. 데이터셋 다운로드/API: **not found**. 명시적 open-data 라이선스: **not found**.

CTU Code Appendix 5는 secured arrangement의 inclination validation에서 “prescribed angle에서 cargo가 position을 유지하고 movement가 limited”하면 합격으로 본다. 그러나 “limited movement”의 보편적 mm 허용값은 해당 공개 조항에 수치로 제시되지 않는다. 따라서 TAKT가 mm 단위 pass/fail 한계를 외부 표준값이라고 선언할 근거는 **not found**. ([wiki.unece.org](https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23102064/Appendix%2B5.%2BPractical%2Binclination%2Btest%2Bfor%2Bdetermination%2Bof%2Bthe%2Befficiency%2Bof%2Bcargo%2Bsecuring%2Barrangements?preview=%2F23102064%2F23331508%2Fimage2014-5-19+13%3A15%3A3.png))  
Source URL: https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23102064/Appendix%2B5.%2BPractical%2Binclination%2Btest%2Bfor%2Bdetermination%2Bof%2Bthe%2Befficiency%2Bof%2Bcargo%2Bsecuring%2Barrangements

EN 12195-1 원문 전체는 상용 표준 접근이 기본이며 BSI는 디지털/하드카피 구매 및 DRM 조건을 명시한다. 따라서 simulator test fixture에 표준 원문 전체를 재배포하는 것은 공개자료처럼 취급하면 안 된다. ([BSI Knowledge](https://knowledge.bsigroup.com/products/load-restraining-on-road-vehicles-safety-calculation-of-securing-forces))  
Source URL: https://knowledge.bsigroup.com/products/load-restraining-on-road-vehicles-safety-calculation-of-securing-forces

## 재현 가능한 비교와 반증 기준

가장 깨끗한 공개 held-out 비교는 GDV/TIS 제동시험이다. 시험의 측정 입력은 \(m=600\) kg, \(\mu_s=0.54\), \(\alpha=58.7^\circ\)이고, 각 trial마다 \(a\)와 양측 합 pretension \(F_0\)가 공개되어 있다. 결과 변수는 slide/no-slide와 Trial 6의 45 mm 이동이다. ([tis-gdv.de](https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/))  
Source URL: https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/

제안 모델은 다음을 freeze한다.
\[
N=m g+F_0 g\sin\alpha
\]
여기서 공개 표의 pretension이 daN/“kg-force 계열”로 표현되어 있으므로 계산 시 \(F_0 g\)로 N으로 변환한다. 그 다음
\[
R=\mu_sN-ma,\qquad
r=\frac{R}{ma}
\]
를 계산한다. \(R\)[N]은 force-balance residual, \(r\)[무차원]는 inertial demand \(ma\)를 분모로 한 정규화 잔차다. \(R\ge0\)이면 static-friction onset 이전, \(R<0\)이면 sliding onset을 예측한다. 이 부호판정은 TIS가 제시하는 정적마찰 해석과 일치한다. ([tis-gdv.de](https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/))  
Source URL: https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/

**Baseline — Trial 5.** \(m=600\) kg, \(a=7.14\) m/s², \(F_0=300\) daN, \(\alpha=58.7^\circ\), \(\mu_s=0.54\)를 넣으면
\[
R\approx +252\ {\rm N},\qquad r\approx +0.0589.
\]
따라서 “미끄러지지 않음”을 예측하며, 공개 관측도 no sliding이다. 입력과 관측값의 출처는 TIS 시험자료이고, 위 잔차값은 그 공개 입력으로 계산한 값이다. ([tis-gdv.de](https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/))  
Source URL: https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/

**Held-out — Trial 6.** baseline에서 \(\mu_s\), 질량, lashing angle을 다시 조정하지 않고 \(a=7.27\) m/s²와 \(F_0=250\) daN만 해당 held-out trial 값으로 넣으면
\[
R\approx -52\ {\rm N},\qquad r\approx -0.0119.
\]
따라서 slide onset을 예측하며, 실제 공개 결과는 45 mm sliding이다. ([tis-gdv.de](https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/))  
Source URL: https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/

비교용 **dynamic-friction baseline**으로 같은 TIS 페이지가 DIN EN 12195-1:2011 맥락에서 제시하는 표준계수 \(\mu\approx0.4164\)를 그대로 넣으면 Trial 5 잔차는 약 \(-786\) N, 정규화 \(-0.183\)로 계산되어 sliding을 예측하지만 실제 Trial 5는 no sliding이었다. 이 특정 시험에서는 “sliding이 시작되기 전부터 낮은 dynamic friction을 사용하는 단순 baseline”이 관측을 잘못 분류한다. 다만 이것이 direct lashing이나 이미 움직이는 화물에도 static friction을 써야 한다는 뜻은 아니다. TIS와 CTU Code 모두 restraint 방식과 movement 상태에 따라 마찰 처리를 구분한다. ([tis-gdv.de](https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/); [UNECE](https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf))  
Source URLs: https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ ; https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

movement distance는 별도 지표로 보관해야 한다.
\[
D_{\rm move}=\max_t\|\mathbf x_{\rm cargo}(t)-\mathbf x_{\rm cargo}(t_0)\|
\]
단위는 mm 또는 m이다. 정적 residual은 **이동 시작 여부/여유**를 판정하지만, \(D_{\rm move}\)를 정확히 예측하려면 kinetic friction, belt force–elongation curve, slack, contact compliance, vehicle deceleration time history가 필요하다. TIS Trial 6 페이지에서 이 모든 동적 입력의 완전한 시간계열은 **not found**. 따라서 45 mm를 “정적 residual에서 직접 계산된 예측값”이라고 주장하면 안 된다. ([tis-gdv.de](https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/))  
Source URL: https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/

TAKT의 재현성 프로토콜은 다음처럼 고정하는 것이 좋다. baseline configuration에서 \(\mu\), mass, CoG, deck condition, lashing geometry를 freeze하고, held-out은 **다른 시험 번호나 다른 material/contact configuration**으로 분리한다. 먼저 \(R_{\rm slide}\)와 \(R_{\rm tip}\)의 부호를 검증하고, 동적 모듈이 있는 경우에만 \(D_{\rm move}\)를 추가 검증한다. “합격 movement tolerance”의 외부 보편값은 **not found**이므로, 프로젝트가 자체 tolerance를 쓰려면 synthetic/engineering acceptance criterion이라고 명시해야 한다.

제안 방법을 **반증(falsify)** 하는 결과는 명확하다. 동일하게 freeze된 입력과 적절한 표준 가속도 조건에서 반복적으로 \(R_{\rm slide}>0\)인데 공개 시험은 명확한 sliding을 보이거나, \(R_{\rm slide}<0\)인데 충분한 시간/거리의 시험에서 반복적으로 no sliding이면 힘평형 모델 또는 입력 마찰/pretension 해석이 잘못된 것이다. tipping에서도 \(R_{\rm tip}>0\)인데 실제 overturning이 반복되면 CoG·전도축·lashing moment 모델이 틀린 것이다. 마지막으로 static residual의 부호는 맞더라도 movement-distance 예측이 held-out 시험에서 체계적으로 크게 벗어나면, 정적 feasibility는 유지할 수 있어도 동적 이동 모델은 기각해야 한다. CTU Code 자체가 sliding/tipping을 별도로 다루고 direct lashing이 elongation과 movement를 수반함을 인정하므로, 이 두 수준의 검증을 분리하는 것이 근거와 일치한다. ([UNECE](https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf))  
Source URL: https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf

## 권고와 근거 URL 매핑

| 권고 | 증거 수준 | 근거 URL |
|---|---|---|
| 각 load/unload stop 직후 freight×trailer×direction 단위로 sliding/tipping feasibility를 재계산 | 일반 관행 + CTU 원칙 | https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf |
| 도로 기본 설계가속도는 관할 규정이 없을 때 EU/CTU의 전방 0.8g, 횡 0.5g, 후방 0.5g를 별도 direction으로 저장 | 확립된 EU/CTU 기준 | https://www.legislation.gov.uk/eudr/2014/47/annex/III/adopted?view=plain ; https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23101848/Chapter%2B5.%2BGeneral%2Btransport%2Bconditions |
| sliding residual \(R=F_{\rm resist}-mc_dg\)와 tipping moment residual을 별도로 저장 | 확립된 CTU 힘·모멘트 조건에 기반한 구현 권고 | https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf |
| trailer는 deck/contact·anchor·wall/blocking, tractor/combination은 acceleration/braking, freight는 mass·CoG·contact properties를 소유 | EU/CTU 구조에 기반한 모델링 권고 | https://www.legislation.gov.uk/eudr/2014/47/annex/III/adopted?view=plain ; https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf |
| friction 값은 material pair와 dry/wet/clean/oil/ice 조건을 함께 저장하고 “재질명 하나”로 일반화하지 않음 | 확립된 시험·코드 | https://en.mariterm.se/wp-content/uploads/2016/08/N-208-SE-Friction-tests.pdf ; https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf |
| 미확인 road contact는 관할권별 fallback을 사용하고, UK/Sweden 계열에서는 0.20을 보수적 기본값으로 취급 | 관할별 일반 관행/규정 | https://www.gov.uk/guidance/securing-loads-on-hgvs-and-goods-vehicles/2-load-securing-the-basics ; https://www.transportstyrelsen.se/sv/om-oss/dina-rattigheter-lagar-och-regler/forfattningssamling/ts-foreskrifter-i-nummerordning/2017/details/?RuleNumber=2017%3A25&ruleprefix=TSFS |
| direct securing에는 static friction을 무조건 그대로 쓰지 말고 CTU의 75% dynamic-friction 처리를 지원 | 확립된 CTU 기준 | https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf |
| top-over lashing의 onset 판정에는 static friction + pretension 수직성분 모델을 검증 후보로 사용 | 공개 시험이 지지; 적용범위 한정 | https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ |
| baseline/held-out 분할에서 마찰·질량·각도를 freeze하고 force residual 부호와 observed slide/no-slide를 우선 검증 | 공개 TIS 시험으로 재현 가능 | https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ |
| movement distance는 static feasibility와 분리하고 kinetic friction·belt elasticity·deceleration time history가 있는 경우에만 동적 예측으로 주장 | CTU direct-lashing movement 설명 + TIS 측정 사례 | https://unece.org/sites/default/files/2023-09/CTU_Code_English.pdf ; https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ |
| 보편적인 mm 단위 “limited movement” 합격 기준을 표준값으로 넣지 않음 | 수치 근거 **not found** | https://wiki.unece.org/spaces/TransportSustainableCTUCode/pages/23102064/Appendix%2B5.%2BPractical%2Binclination%2Btest%2Bfor%2Bdetermination%2Bof%2Bthe%2Befficiency%2Bof%2Bcargo%2Bsecuring%2Barrangements |
| MariTerm/TIS 공개 자료를 test fixture로 써도 “open data”라고 표기하지 않음 | 접근 조건 확인; 명시적 open-data license **not found** | https://en.mariterm.se/publications/rd-reports/reports-cargo-securing/ ; https://www.tis-gdv.de/tis_e/ls/ls_im_strassenverkehr_die_fakten/kapitel1-html/ |
| EN 12195-1 원문 자체는 라이선스된 상용 표준으로 취급하고 재배포 fixture와 분리 | 확립된 접근 조건 | https://knowledge.bsigroup.com/products/load-restraining-on-road-vehicles-safety-calculation-of-securing-forces |
