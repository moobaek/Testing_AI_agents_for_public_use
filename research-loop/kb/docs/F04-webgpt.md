---
id: F04-webgpt
question_id: F04
domain: factory-sim
source: webgpt
title: 짧게 끝나는 사건(사람 · 사고 · 차량 오염) — 무엇으로 줄이고 어떻게 재나
origin: AMS 정조준 시험 — 사람 4 · 사고 3 · 차량 2 건은 지금 레버로 활성 시간이 안 줄어듦
---
# F04 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c24-1d3c-83ee-93b8-b55121c8a9ad](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a1c24-1d3c-83ee-93b8-b55121c8a9ad)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# 반도체 팹의 단기·자기종료 오염 이벤트를 어떻게 제어·측정하고, 시뮬레이터에서는 무엇을 점수화해야 하는가

## 결론 요약

TAKT의 사람 통과, 사고·스필, 운반차 통과처럼 **몇 틱 안에 스스로 끝나는 이벤트는 “얼마나 빨리 원인이 사라졌는가”로 평가하면 안 됩니다.** 실제 클린룸 관리에서 중요한 것은 사건 자체의 지속시간보다, 사건이 만든 **공기 중 입자 농도의 상승, 농도 회복의 꼬리(tail), 취약 표면에 실제로 침착된 입자, 그리고 웨이퍼가 그 오염장에 노출된 시간**입니다. ISO 14644-3은 오염원 제거 뒤의 입자 농도 감소를 회복 성능으로 시험하고, ISO 14644-17은 취약 표면에 대한 입자 침착률을 별도 속성으로 다룹니다. 즉, “사건 발생 → 방출 → 공기 중 잔류·회복 → 표면 침착 → 웨이퍼 노출”은 서로 다른 물리 단계입니다. <https://www.iso.org/standard/14644-3>; <https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-17%3Aed-1%3Av1%3Aen>

따라서 TAKT에는 두 종류의 레버가 필요합니다. **예방 레버**는 사건 발생률이나 오염원 세기를 줄이는 레버이고, **완화 레버**는 같은 사건이 발생했을 때 웨이퍼가 받는 노출·침착량을 줄이는 레버입니다. 가운·동작속도·동선 제한은 주로 예방 및 source-strength 저감, 국부 FFU/공기유량·격리는 주로 완화, FOUP/미니환경은 웨이퍼와 주변 공기를 분리하는 보호 레버입니다. 반면 스필은 입자 이벤트와 동일한 모델로 취급해서는 안 되며, 액상 확산·증발/화학노출·표면 잔류·구역 격리로 별도 처리해야 합니다. ISO 14644-1은 공기 중 입자 농도 등급을 다루지만 입자의 화학적 성격을 분류하지 않으며, OSHA의 반도체 지침도 화학물질 사고에서는 환기·밀폐·비상설비·적절한 오염 제어를 별도로 요구합니다. <https://www.iso.org/cms/%20render/live/en/sites/isoorg/contents/data/standard/05/33/53394.html>; <https://www.osha.gov/semiconductors/silicon/device-fabrication>

TAKT의 현재 내부 시험처럼 사람·사고·차량 이벤트가 “몇 틱 후 저절로 끝나는” 구조에서는, **resolved = event ended**라는 판정은 거의 정보를 주지 못합니다. 권고하는 1차 결과지표는 동일 seed의 no-action 대조군에 대한 **웨이퍼 노출 적분의 감소율**이고, 2차 지표는 **예방된 이벤트 수, 표면 침착량 감소, 예상 killer-defect 감소, 비용·에너지·throughput penalty**입니다. 같은 난수 스트림을 사용하는 paired/common-random-number 비교는 대안 간 차이의 분산을 줄이는 전형적인 시뮬레이션 비교 기법입니다. Kleijnen, 1988, *Management Science* 34(1):65–74, https://doi.org/10.1287/mnsc.34.1.65. <https://pubsonline.informs.org/doi/10.1287/mnsc.34.1.65>

## 실제 팹에서 측정되는 사람·가운·동작·운반장비의 입자 발생

**확립된 사실:** 사람은 클린룸 내부의 주요 입자 발생원이고, 발생률은 가운 시스템과 활동 강도에 크게 의존합니다. 다만 ISO 14644 자체는 “사람 한 명이 분당 몇 개를 낸다”는 표준 방출계수를 규정하지 않습니다. ISO 14644-1은 주로 0.1–5 µm 범위의 공기 중 입자 농도를 기준으로 청정도를 분류하고, ISO 14644-14:2026은 기계·운반장비를 포함한 장비가 청정공간에서 사용하기에 적합한지를 공기 중 입자 농도로 평가하는 방법을 제공합니다. 즉, **방출계수는 실험값이고, ISO는 등급·시험 프레임을 제공합니다.** <https://www.iso.org/cms/%20render/live/en/sites/isoorg/contents/data/standard/05/33/53394.html>; <https://www.iso.org/standard/91615.html>; <https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-14%3Aed-2%3Av1%3Aen>

가운 효과에 대한 비교적 직접적인 측정은 Whyte & Hejab의 55명 시험입니다. 일반 실내복에서 평균 방출량은 ≥0.5 µm 입자 **2.13×10⁶ particles/person/min**, ≥5 µm **3.32×10⁵ particles/person/min**였고, 클린룸 가운 착용 시 각각 **1.02×10⁶** 및 **3.73×10⁴ particles/person/min**로 감소했습니다. 이는 같은 연구 조건에서 약 **52%와 89% 감소**에 해당합니다. 미생물 운반 입자(MCP)도 2,400에서 177 particles/person/min로 약 93% 줄었습니다. W. Whyte & M. Hejab, 2007, *European Journal of Parenteral and Pharmaceutical Sciences* 12(2):39–46. 원문: https://eprints.gla.ac.uk/84357/ <https://eprints.gla.ac.uk/84357/>; <https://eprints.gla.ac.uk/84357/1/84357.pdf>

다른 실험들의 절대값은 상당히 넓습니다. Ramstorp 등의 cleanroom-garment 실험을 정리한 Romano, Milani & Joppolo는 ≥0.53 µm에서 **앉아 있을 때 약 4.0×10⁴ particles/person/min, 제자리 걷기 때 약 1.8×10⁵ particles/person/min**을 보고했고, 자신들의 7가지 garment-system 비교에서는 멸균 합성계 단회용 시스템이 일부 큰 동작 조건에서 비멸균 혼합계 시스템보다 **10–30배 낮은 입자 방출률**을 보였습니다. Francesco Romano, Samanta Milani & Cesare M. Joppolo, 2020, *Building and Environment* 180:106967, https://doi.org/10.1016/j.buildenv.2020.106967. 연구 간 절대값이 다른 이유는 가운·속옷·샘플 위치·챔버·동작 프로토콜이 다르기 때문이며, 저자들도 직접 비교에 주의를 줍니다. <https://doi.org/10.1016/j.buildenv.2020.106967>

클린룸 전용 가운이 아닌 일반 실내 환경의 통제 챔버 실험에서도 동작 세기의 효과는 명확합니다. Licina, Tian & Nazaroff는 1–10 µm 범위에서 앉아 있는 사람이 약 **8×10⁶ particles/h**를 방출한다고 추정했고, 걷기와 상체 동작 강화 시 방출이 증가했습니다. 이 수치는 반도체 팹의 가운 착용 인원에 직접 이식해서는 안 되지만, “동작 강도 증가 → 방출 증가”의 물리적 방향성을 독립적으로 뒷받침합니다. D. Licina, Y. Tian & W.W. Nazaroff, 2017, *Indoor Air* 27:791–802, https://doi.org/10.1111/ina.12365. <https://onlinelibrary.wiley.com/doi/10.1111/ina.12365>; <https://pubmed.ncbi.nlm.nih.gov/28009455/>

동작속도에 대해 반도체 조건에 더 가까운 수치도 있습니다. Chengxi Yao, Seungjae Lee, Dongbin Huh & Taesung Kim의 반도체 클린룸 수치해석에서는 작업자 최대속도가 **0.5, 1.0, 1.5 m/s**일 때 측면 장비의 누적 입자 수(NPA)가 **4,404, 8,241, 9,384**, 중앙 장비에서는 **28,464, 35,849, 43,681**로 증가했습니다. 1.5→0.5 m/s로 낮추면 측면 및 중앙 장비의 NPA가 각각 **53.08%, 34.84% 감소**했습니다. 이는 CFD/수치모델 결과이지 현장 계측치가 아니므로 TAKT의 보정값으로 바로 쓰기보다 속도 레버의 방향성과 민감도 priors로 쓰는 것이 적절합니다. Yao et al., 2024, *Journal of Building Engineering* 96:110409, https://doi.org/10.1016/j.jobe.2024.110409. <https://pure.skku.edu/en/publications/numerical-modelling-on-dispersion-behavior-of-particulate-contami/>; <https://www.sciencedirect.com/science/article/pii/S2352710224019776>

실험적으로도 문을 통과하는 사람의 이동속도가 오염 유입에 영향을 줍니다. 실물 크기 클린룸/에어록 실험에서 0.5–1.0 µm 입자를 대상으로, 문 통과속도 **0.5 m/s**와 **1.0 m/s**에서 cleanroom/airlock 농도비가 각각 **1.47%와 2.75%**였고, 1.0 m/s 조건에서 doorway airflow를 **210 L/s에서 400 L/s**로 높이자 농도비가 **0.49%**까지 낮아졌습니다. 이 연구는 제약용 mock-up이므로 반도체 팹에 절대값을 옮겨서는 안 되지만, “빠른 통과는 wake 유입을 키우고, 충분한 교차유량은 이를 줄인다”는 정량 근거입니다. <https://www.sciencedirect.com/science/article/abs/pii/S0360132320305771>

운반차·AMHS에 대해서는 상황이 다릅니다. **공개된 peer-reviewed 연구 중 실제 반도체 OHT/AMHS의 “particles/vehicle/min” 형태의 일반화 가능한 방출계수는 이번 조사에서 not found입니다.** ISO 14644-14:2026은 운반 및 handling equipment를 명시적으로 equipment의 예로 들고, 입자 방출 적합성을 시험하게 하지만 보편적인 emission factor를 제공하지 않습니다. OHT 관련 학술 연구는 FOUP 진동이 내부 입자를 재비산시킬 수 있다는 점 등을 다루지만 차량 자체의 표준 source-strength를 제시하지 않습니다. <https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-14%3Aed-2%3Av1%3Aen>; <https://www.mdpi.com/2075-1702/11/2/125/xml>

비학술적인 제조사 시험에는 크기감이 있습니다. MISUMI의 clean-environment caster 시험은 Class 10 clean booth, 23°C, 40% RH, **2 km/h** 주행, ≥0.3 µm 측정에서 일반 캐스터가 대략 **800–1,200 particles/ft³** 범위인 반면 cleanroom용 저발진 캐스터는 그래프상 거의 0 근처를 유지했습니다. 이것은 **캐스터 시험장 농도**이지 OHT 한 대의 방출률도, 반도체 생산팹의 노출량도 아니므로 simulator calibration 데이터로는 부적합하고, “wheel/rolling-contact 재질이 강한 레버일 수 있다”는 참고 수준으로만 써야 합니다. <https://uk.misumi-ec.com/pdf/fa/2014/P2_1095-1096_F47_EN_001.pdf>

또 하나 중요한 분리는 **airborne concentration과 surface deposition**입니다. ISO 14644-17은 >5 µm의 큰 입자가 사람·기계 활동과 강하게 연관되며, 큰 입자는 공기 중 계수만으로 놓칠 수 있다고 설명합니다. 표준은 >10 µm 입자의 상당 부분, >40 µm 입자의 대부분이 표면 침착으로 제거되는 경향을 설명하고, 취약 표면에서는 particle deposition rate(PDR)를 직접 보라고 권고합니다. 따라서 차량 바퀴나 보행으로 생긴 큰 입자를 공기 중 OPC 한 개 지표로만 점수화하면 위험을 과소평가할 수 있습니다. <https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-17%3Aed-1%3Av1%3Aen>

## 실제 제어 레버와 효과

**가운과 gowning protocol은 확립된 레버**입니다. IEST-RP-CC003.5는 가운 선택·사양·세탁·유지관리·성능시험을, IEST-RP-CC027.2는 인원 행동과 교육을 다룹니다. 이들은 “특정 가운이면 몇 % 개선” 같은 하나의 보편적 수치를 제시하는 규격이 아니라, 사람 유래 오염을 제품에 도달하지 않도록 제어하는 운영 프레임입니다. 위 Whyte–Hejab 실험과 Romano et al. 실험이 실제 효과 크기에 대한 측정 근거입니다. <https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC003/BKctl/ViewDetails>; <https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC027>; <https://eprints.gla.ac.uk/84357/>

**이동속도 제한은 효과가 있지만 숫자는 시설조건 의존적**입니다. 반도체 CFD에서는 1.5→0.5 m/s로 낮출 때 장비 누적입자가 수십 % 줄었고, doorway 실험에서는 1.0→0.5 m/s가 유입 농도비를 2.75%→1.47%로 줄였습니다. 따라서 TAKT에서 “사람 속도”를 이산 on/off 레버로 만들기보다, walking-speed setpoint가 source strength와 wake transport를 동시에 바꾸게 하는 편이 물리적으로 더 맞습니다. <https://pure.skku.edu/en/publications/numerical-modelling-on-dispersion-behavior-of-particulate-contami/>; <https://www.sciencedirect.com/science/article/abs/pii/S0360132320305771>

**traffic routing·restricted zone은 표준적으로 정당화되지만 공개된 범용 %효과는 not found입니다.** ISO 14644-4 계열의 설계 원칙은 사람과 물류 흐름이 청정구역 간 오염 전달을 일으킬 수 있기 때문에 동선·격리를 고려하도록 하고, 단방향류에서는 사람을 오염 민감 공정보다 하류에 두는 원칙을 제시합니다. 실제 감소량은 레이아웃·FFU 배열·문·압력차·작업자 속도에 따라 달라지므로 “restricted zone = 40% 감소” 같은 상수는 근거가 없습니다. <https://www.iteh.us/catalog/standards/cen/0973ce8d-1ea1-43cd-8c27-6550097b127f/en-iso-14644-4-2001>

**국부 airflow/FFU 제어는 명확한 완화 레버**입니다. 반도체 fab을 대상으로 한 CFD 연구는 사람이 있는 구역 상부 FFU를 **0.35 m/s**, 멀리 떨어진 곳을 **0.15 m/s**로 운전했을 때 전체를 0.35 m/s로 돌리는 기준안과 같은 청정도를 유지하면서 총 공기량을 **42–55.3% 감소**시킬 수 있다고 보고했습니다. 이는 에너지-청정도 tradeoff를 직접 모델링할 수 있음을 보여주는 좋은 사례입니다. Y. 연구진, 2022, *Building and Environment*, “Control strategy of fan filter units based on personnel position in semiconductor fabs.” <https://www.sciencedirect.com/science/article/pii/S0360132322006527>

**FOUP와 mini-environment는 사건 자체를 줄이기보다 웨이퍼를 주변 cleanroom으로부터 분리하는 레버**입니다. ISO 14644-7은 separative devices에 clean-air hoods, gloveboxes, isolators, mini-environments를 포함하고, ISO 14644-14도 clean zone이 separative device로 형성될 수 있음을 명시합니다. FOUP/LPU 연구에서는 외부 cleanroom 대비 mini-environment의 양압이 너무 작으면 외부 입자 침입을 막지 못했으며, 연구 조건에서 **최소 0.59 Pa의 양압차가 필요**했다고 보고했습니다. 이 수치를 모든 FOUP에 적용해서는 안 되지만, TAKT에서는 “FOUP closed/protected” 상태를 대기오염과 wafer exposure 사이의 전달계수로 모델링할 근거가 됩니다. <https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-14%3Aed-2%3Av1%3Aen>; <https://www.tandfonline.com/doi/full/10.1080/027868290920115>

FOUP는 완전한 무오염 공간도 아닙니다. Lee & Yook은 닫힌 FOUP 내부에 이미 입자가 존재하면 가열된 wafer가 만드는 자연대류에 의해 그 입자가 이동·침착할 수 있고, 가장 위쪽 wafer가 특히 취약해질 수 있음을 실험·수치적으로 보였습니다. 따라서 “FOUP closed = exposure zero”로 만드는 것은 과도한 단순화입니다. Moonkyu Lee & Se-Jin Yook, 2015, *Journal of Aerosol Science* 88:148–158, https://doi.org/10.1016/j.jaerosci.2015.06.005. <https://www.sciencedirect.com/science/article/pii/S0021850215001019>

**스필의 레버는 입자 청정도 레버와 별도입니다.** OSHA의 semiconductor fabrication 지침은 화학물질을 정상 및 비상상황 모두에서 containment할 수 있도록 특수 handling/storage equipment를 사용하고, 적절한 환기와 비상설비를 갖추도록 권고합니다. HAZWOPER는 spill containment program, 오염구역 통제, absorbent 등 대응장비를 요구합니다. EPA의 release-mitigation 지침은 secondary containment가 액체의 퍼짐을 제한하고, 특히 휘발성 물질에서는 퍼진 면적을 줄여 증기 발생을 낮추는 역할을 설명합니다. <https://www.osha.gov/semiconductors/silicon/device-fabrication>; <https://www.osha.gov/emergency-preparedness/hazardous-waste-operations/preparedness>; <https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=94009246.TXT>

다만 **반도체 cleanroom spill에서 “대응을 30초 빨리 하면 wafer contamination이 X% 감소한다”와 같은 공개된 보편적 측정치는 not found입니다.** 따라서 spill response time을 공개자료에서 임의 상수로 가져오지 말고, TAKT에서는 액체 확산·증발/AMC·표면 접촉·구역 격리 모델의 입력으로 두고 향후 현장 또는 독립실험으로 보정해야 합니다. OSHA와 ACS 지침은 빠른 containment·흡수·격리의 필요성을 뒷받침하지만, 단일 정량 효율을 제공하지 않습니다. <https://www.osha.gov/emergency-preparedness/hazardous-waste-operations/preparedness>; <https://www.acs.org/about/governance/committees/chemical-safety/publications-resources/guide-for-chemical-spill-response.html>

## 회복시간을 사건 후 노출량으로 바꾸는 모델

ISO 14644-3:2019의 recovery test는 오염 농도를 인위적으로 높인 뒤, 농도가 목표수준으로 떨어지는 과정을 기록합니다. 표준은 **10:1 또는 100:1 recovery time**과 **cleanliness recovery rate**를 사용합니다. 100:1 recovery time은 농도가 100배에서 목표값으로, 즉 초기의 1/100까지 떨어지는 데 걸리는 시간입니다. ISO 14644-3의 2019판은 회복곡선의 준직선 semi-log 구간에서 recovery rate \(r\)를 다음처럼 정의합니다. <https://mdcpp.com/doc/materialDownload/ISO%2014644-3%202019%20%E6%B4%81%E5%87%80%E5%AE%A4%E5%92%8C%E7%9B%B8%E5%85%B3%E5%8F%97%E6%8E%A7%E7%8E%AF%E5%A2%83-%E7%AC%AC3%E9%83%A8%E5%88%86%EF%BC%9A%E6%B5%8B%E8%AF%95%E6%96%B9%E6%B3%95.pdf>; <https://www.iso.org/standard/14644-3>

\[
r=-\frac{2.3}{t_1-t_0}
\log_{10}\left(\frac{C_1}{C_0}\right)
\]

여기서 \(C_0,C_1\)은 두 시점의 입자 농도이며 \(r\)의 단위는 사용한 시간단위의 역수입니다. 완전혼합 조건에서는 전체 cleanroom recovery rate가 공기교환률과 같아진다고 ISO 14644-3이 설명하지만, 실제 팹의 국부 vortex·장비 장애물·단방향류에서는 이 동일성이 깨질 수 있습니다. 따라서 TAKT에서는 “ACH = local removal constant”를 검증되지 않은 사실로 두어서는 안 됩니다. <https://mdcpp.com/doc/materialDownload/ISO%2014644-3%202019%20%E6%B4%81%E5%87%80%E5%AE%A4%E5%92%8C%E7%9B%B8%E5%85%B3%E5%8F%97%E6%8E%A7%E7%8E%AF%E5%A2%83-%E7%AC%AC3%E9%83%A8%E5%88%86%EF%BC%9A%E6%B5%8B%E8%AF%95%E6%96%B9%E6%B3%95.pdf>

가장 단순한 완전혼합 1차 모델은

\[
C(t)=C_\infty+[C(0)-C_\infty]e^{-kt}
\]

이며 이상적인 HEPA 공급, negligible background라면 \(C_\infty\approx0\)이고

\[
C(t)=C_0e^{-kt}.
\]

완전혼합이고 제거가 환기에 지배되면 \(k=Q/V\), 즉 air-change rate가 됩니다. ISO 14644-3의 recovery-rate 식도 이 지수감쇠와 같은 형태이며, 100:1 감소에 필요한 시간은

\[
t_{100:1}=\frac{\ln 100}{k}=\frac{4.605}{k}.
\]

ISO 14644-3:2005의 공개본도 \(n=4.6/t_{0.01}\) 관계를 제시하며, 2019판은 완전혼합 조건에서 recovery rate와 air-change rate의 관계를 명시합니다. <https://www.terrauniversal.com/media/asset-library/c/l/cleanroom-international-standard-iso-14644-3-2005.pdf>; <https://mdcpp.com/doc/materialDownload/ISO%2014644-3%202019%20%E6%B4%81%E5%87%80%E5%AE%A4%E5%92%8C%E7%9B%B8%E5%85%B3%E5%8F%97%E6%8E%A7%E7%8E%AF%E5%A2%83-%E7%AC%AC3%E9%83%A8%E5%88%86%EF%BC%9A%E6%B5%8B%E8%AF%95%E6%96%B9%E6%B3%95.pdf>

이 모델을 transient event에 적용할 때는 **발생시간과 회복시간을 분리**해야 합니다. 제안하는 simulator 정의는 입자 크기 bin \(d\), 위치 \(x\), wafer \(w\)에 대해 excess concentration을

\[
\Delta C_d(x,t)=\max[C_d(x,t)-C_{d,\mathrm{baseline}}(x,t),0]
\]

로 두고, wafer의 airborne exposure integral을

\[
E_{w,d}=\int_{t_\mathrm{event}}^{t_\mathrm{event}+T_\mathrm{tail}}
I_w(t)\,\Delta C_d(x_w(t),t)\,dt
\]

로 정의하는 것입니다. 단위는 예를 들어 particles·s/m³입니다. \(I_w(t)\)는 wafer가 그 공기에 노출돼 있으면 1, FOUP/챔버로 격리돼 있으면 전달계수 \(0\le I_w\le1\)을 쓰는 것이 더 현실적입니다. 이 식은 **TAKT용 제안 정의**이지 ISO 표준식은 아닙니다. ISO는 recovery와 deposition을 별도 측정합니다. <https://www.iso.org/standard/14644-3>; <https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-17%3Aed-1%3Av1%3Aen>

표면 위험을 직접 모델링할 수 있다면 airborne integral보다 deposition이 더 직접적입니다. ISO 14644-17의 particle deposition rate는

\[
R_D=
\frac{C_{s,f,D}-C_{s,i,D}}
{t_f-t_i}
\]

형태로, 단위는 particles·m\(^{-2}\)·h\(^{-1}\)입니다. 취약 표면 면적 \(A\)와 노출시간 \(t\)가 주어지면

\[
N_D=R_D A t
\]

로 해당 크기 이상 입자의 예상 침착수를 얻을 수 있습니다. ISO 14644-17은 바로 이 이유 때문에 PDR을 취약 surface의 risk metric으로 사용합니다. <https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-17%3Aed-1%3Av1%3Aen>

TAKT에 아직 검증된 contamination model이 없다는 내부 조건에서는, 첫 버전은 **airborne exposure integral을 observable surrogate로 사용하고 deposition은 별도 검증 후 활성화**하는 것이 안전합니다. 즉, 현재 common physics engine의 정확도 수준에서 \(v_{\rm dep}\) 같은 deposition velocity를 외부 문헌의 임의 상수로 박아 넣는 것은 피해야 합니다. 공개문헌도 particle size, airflow, electrostatics, surface orientation에 따라 deposition이 달라짐을 전제로 합니다. <https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-17%3Aed-1%3Av1%3Aen>

## 짧고 드문 이벤트의 점수화

“time until cleared”가 나쁜 지표인 가장 큰 이유는 **원인이 자기종료하면 개입과 무개입이 같은 종료시간을 가질 수 있기 때문**입니다. 예를 들어 사람이 3틱 뒤에 원래 동선을 끝내는 상황에서, 개입이 wafer exposure를 절반으로 줄여도 사건 객체가 3틱 뒤 사라지는 것은 같습니다. 반대로 사건이 사라져도 공기 중 농도는 recovery tail 동안 지속될 수 있습니다. ISO recovery test 자체가 source가 중지된 뒤의 decay를 별도로 측정한다는 점이 바로 이 구분을 뒷받침합니다. <https://mdcpp.com/doc/materialDownload/ISO%2014644-3%202019%20%E6%B4%81%E5%87%80%E5%AE%A4%E5%92%8C%E7%9B%B8%E5%85%B3%E5%8F%97%E6%8E%A7%E7%8E%AF%E5%A2%83-%E7%AC%AC3%E9%83%A8%E5%88%86%EF%BC%9A%E6%B5%8B%E8%AF%95%E6%96%B9%E6%B3%95.pdf>; <https://www.iso.org/standard/14644-3>

TAKT에서는 이벤트마다 최소한 네 시간을 별도로 기록해야 합니다. 이것들은 **제안 simulator 정의**입니다.

\[
t_{\mathrm{occ}}
=\text{event occurrence time}
\]

\[
T_{\mathrm{emit}}
=t_{\mathrm{source\,off}}-t_{\mathrm{source\,on}}
\]

\[
T_{\mathrm{recovery}}
=t_{C\le C_{\mathrm{target}}}-t_{\mathrm{source\,off}}
\]

\[
T_{\mathrm{wafer\,exposure}}
=\int I_w(t)\mathbf{1}\{\Delta C(t)>0\}\,dt .
\]

이렇게 하면 “사람이 방에서 나감”과 “공기가 깨끗해짐”, “wafer가 보호됨”을 서로 혼동하지 않습니다. ISO 14644-3은 recovery를, ISO 14644-17은 surface deposition을 각각 독립 속성으로 취급하므로 이러한 분해는 표준의 사고방식과도 일치합니다. <https://www.iso.org/standard/14644-3>; <https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-17%3Aed-1%3Av1%3Aen>

이벤트 발생률은

\[
\lambda_e=
\frac{N_{\mathrm{events}}}{T_{\mathrm{fab}}}
\]

또는 생산 관점에서

\[
\lambda_{e,\mathrm{wp}}
=
\frac{N_{\mathrm{events}}}{N_{\mathrm{wafer\ passes}}}
\]

로 정의할 수 있습니다. prevention lever는 이 \(\lambda\)를 줄이고, mitigation lever는 이벤트가 발생했다는 조건에서 \(E_{w,d}\), \(N_D\), 혹은 yield-risk를 줄이는 것으로 분리해야 합니다. 이 구분은 특히 “restricted zone”처럼 아예 사람 통과를 없애는 레버와 “FFU boost”처럼 같은 통과를 덜 해롭게 만드는 레버를 공정하게 비교하는 데 필요합니다.

paired-seed 평가에서는 같은 사건·같은 wafer 위치·같은 배치·같은 stochastic draw를 no-action과 intervention에 재생하고,

\[
\Delta E_{w,d}
=
E_{w,d}^{\mathrm{no\ action}}
-
E_{w,d}^{\mathrm{intervention}}
\]

\[
\eta_E
=
1-
\frac{E^{\mathrm{intervention}}}
{E^{\mathrm{no\ action}}}
\]

를 기록하는 방식을 권합니다. common random numbers는 비교 대상에 동일 난수입력을 사용해 차이 추정의 분산을 줄이는 전형적인 시뮬레이션 기법입니다. 다만 항상 분산이 줄어드는 것은 아니므로 seed별 paired difference 자체를 보존하고 신뢰구간을 산출해야 합니다. Kleijnen, 1988, *Management Science*; Yang & Nelson, 1991, *Operations Research* 39(4):583–591, https://doi.org/10.1287/opre.39.4.583. <https://pubsonline.informs.org/doi/10.1287/mnsc.34.1.65>; <https://pubsonline.informs.org/doi/pdf/10.1287/opre.39.4.583>; <https://pubsonline.informs.org/doi/abs/10.1287/mnsc.25.7.649?journalCode=mnsc>

경제 점수는 “모든 seed에서 손실이 0이어야 resolved” 같은 boolean보다,

\[
\Delta U
=
V_{\rm avoided\ defects}
-
C_{\rm energy}
-
C_{\rm throughput}
-
C_{\rm intervention}
\]

의 분포로 두는 편이 낫습니다. 그 뒤 제품 요구에 따라 \(P(\Delta U>0)\), expected \(\Delta U\), downside quantile를 별도 표시할 수 있습니다. 이것은 **TAKT용 의사결정 정의**이며 외부 청정실 표준은 아닙니다. 현재처럼 물리적으로 오염을 줄였어도 한 seed에서 비용이 들면 “미해결”로 만드는 판정은 예방·완화 레버를 실제보다 과소평가할 가능성이 큽니다.

추천하는 event-level score는

\[
S_e=
w_1\,\eta_{\rm occurrence}
+w_2\,\eta_E
+w_3\,\eta_{\rm dep}
+w_4\,\eta_{\rm killer}
-w_5\,\Delta C_{\rm energy}
-w_6\,\Delta C_{\rm throughput},
\]

처럼 다목적으로 두되, **가중합 하나만 저장하지 말고 각 항목 원값을 함께 남겨야 합니다.** 특히 owner's “adjustable recommendation, energy/cost tradeoff” 요구에 맞춰 AMS가 Pareto 후보를 제시할 수 있게 하는 것이 적절합니다.

## 오염 노출을 수율과 연결하는 방법

반도체의 고전적인 random-defect yield 모델에서 가장 단순한 Poisson 모델은

\[
Y=\exp(-D_0A_c)
\]

입니다. 여기서 \(D_0\)는 killer defect density, \(A_c\)는 critical area입니다. 결함이 clustering될 경우 Poisson이 맞지 않을 수 있고, gamma-mixture를 쓰면 negative-binomial 계열 모델이 됩니다. Stapper의 연구는 defect density, clustering, critical area를 반도체 yield modeling의 핵심으로 정립했습니다. C.H. Stapper, 1973, *IEEE Transactions on Electron Devices* 20(7):655–657, https://doi.org/10.1109/T-ED.1973.17719; C.H. Stapper, 1986, *IBM Journal of Research and Development* 30(3), https://doi.org/10.1147/rd.303.0326. <https://www.scienceopen.com/document?vid=bd51019b-b9a2-4933-a997-6c7dd5160431>; <https://openalex.org/works/W1973239387>

크기별 particle risk를 더 직접적으로 쓰려면 critical-area 적분을 사용할 수 있습니다.

\[
\Lambda_{\rm killer}
=
\int A_c(d)\,D(d)\,dd,
\qquad
Y=\exp(-\Lambda_{\rm killer}).
\]

여기서 \(D(d)\)는 크기별 defect-density distribution이고 \(A_c(d)\)는 그 크기의 particle이 circuit failure를 일으킬 수 있는 layout 영역입니다. critical area는 particle size와 layer/layout에 따라 달라지며, 단일 “0.1 µm particle은 3% kill” 같은 보편값은 존재하지 않습니다. IEEE/SEMI ASMC 연구도 inline defect 크기분포와 critical area를 결합해 random-defect yield를 예측합니다. <https://ieeexplore.ieee.org/abstract/document/1001579>; <https://paperzz.com/doc/7595358/11sm04-shindo.pdf>

“kill ratio”는 문헌에서 보통 **특정 크기·특정 inspection step의 defect가 device failure를 일으킬 확률**로 정의됩니다. Bell Labs 연구도 kill ratio를 “given size, given inspection step에서 특정 particle이 device failure를 일으킬 확률”로 설명합니다. 따라서 \(K_R(d,\ell,p)\)처럼 particle size \(d\), layer/process step \(\ell\), product/layout \(p\)에 종속시켜야 합니다. 1999 Bell Labs, “A mathematical model for defect impact based on in-line vs test data correlations.” <https://www.nokia.com/bell-labs/publications-and-media/publications/a-mathematical-model-for-defect-impact-based-on-in-line-vs-test-data-correlations/>

ITRS 2003 자료에는 예시로

\[
Y=\exp[-D_pR_pA_{\rm eff}]
\]

를 사용하며, \(R_p\)를 particle kill factor로 정의합니다. 과거 roadmap 예시에서는 critical size보다 큰 particle에 **\(R_p=0.2\)**를 가정한 적이 있으나, 문서 자체가 이 값이 **보편적으로 타당하지 않으며 계산 예시일 뿐**이라고 명시합니다. 따라서 TAKT의 default kill ratio로 0.2를 채택해서는 안 됩니다. <https://ewh.ieee.org/r5/denver/sscs/References/ITRS_FEP2003.pdf>

실제 공정에서 particle contamination과 yield loss가 관찰된 사례는 있습니다. UPW particle contamination과 defect density를 연계한 연구에서는 조사한 IC 생산 조건에서 particle contamination 관련 yield impact가 **4–6%**로 관찰됐습니다. 하지만 이는 UPW 입자라는 특정 경로이며 사람 통과나 OHT 이벤트로 전이할 수 없습니다. 해당 연구가 유용한 점은 contamination → deposited/inline defect → yield라는 연결이 실제 제조 데이터로 통계적으로 검증될 수 있음을 보여준다는 것입니다. *Microelectronic Engineering* 86 (2009) 140–144, https://doi.org/10.1016/j.mee.2008.09.046. <https://www.sciencedirect.com/science/article/pii/S0167931708004383>

따라서 TAKT의 첫 yield-linked metric은 검증 전에는 실제 yield-loss라고 부르기보다 **expected killer-defect proxy**라고 부르는 것이 안전합니다.

\[
K_w
=
\sum_d
N_{{\rm dep},w,d}\,
K_R(d,\ell,p)
\]

또는 critical-area 모델을 쓸 수 있다면

\[
K_w=
\sum_d
D_w(d)\,A_c(d,\ell,p).
\]

그 뒤

\[
Y_{\rm random}=\exp(-K_w)
\]

로 연결할 수 있습니다. 단, 현재 프로젝트에 독립 검증된 contamination model이 없으므로 \(K_R\), deposition, critical area를 검증하기 전에는 이 값을 “예측 수율”로 표시해서는 안 됩니다.

## TAKT에 권고하는 구현과 한계

현재 구조에 가장 적합한 최소 lever set은 **personnel/gowning quality, personnel speed cap, route/restricted-zone policy, local FFU boost, wafer/FOUP protection state, vehicle speed/route/cleanliness class, spill isolate/contain/ventilate/cleanup response**입니다. 이 중 사람·차량의 사건 객체 자체를 “빨리 삭제”할 필요는 없습니다. 대신 source strength, transport, wafer-coupling, recovery constant를 변화시키면 됩니다. 사람의 source-strength와 속도 효과에는 공개 정량 근거가 있고, vehicle에는 시험 프레임은 있으나 일반 source-strength가 없으며, spill에는 containment 원칙은 있지만 semiconductor wafer-risk에 대한 범용 시간효율 수치는 없습니다. <https://eprints.gla.ac.uk/84357/>; <https://pure.skku.edu/en/publications/numerical-modelling-on-dispersion-behavior-of-particulate-contami/>; <https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-14%3Aed-2%3Av1%3Aen>; <https://www.osha.gov/semiconductors/silicon/device-fabrication>

권장 최소 상태변수는 \(event\_active\), \(source\_rate_d(t)\), \(C_d(x,t)\), \(recovery\_tail\), \(wafer\_protection\), \(wafer\_exposure_d\), \(surface\_deposition_d\), \(energy\), \(throughput\)입니다. 사고가 끝난 뒤에도 \(C_d\)가 baseline으로 회복될 때까지 event tail을 유지해야 하며, FOUP가 닫혀 있으면 wafer-coupling을 낮추되 0으로 고정하지 않는 구조가 문헌과 가장 잘 맞습니다. <https://mdcpp.com/doc/materialDownload/ISO%2014644-3%202019%20%E6%B4%81%E5%87%80%E5%AE%A4%E5%92%8C%E7%9B%B8%E5%85%B3%E5%8F%97%E6%8E%A7%E7%8E%AF%E5%A2%83-%E7%AC%AC3%E9%83%A8%E5%88%86%EF%BC%9A%E6%B5%8B%E8%AF%95%E6%96%B9%E6%B3%95.pdf>; <https://www.sciencedirect.com/science/article/pii/S0021850215001019>

차량의 정량 emission factor, restricted-zone의 범용 감소율, semiconductor chemical-spill response-time의 wafer-yield 효과, 그리고 특정 TAKT 공정에 대한 particle-size별 kill ratio는 **not found**입니다. 이 네 항목은 외부 문헌 숫자를 억지로 이식하지 말고, 현재 physics engine의 exact restore/replay 기능을 이용해 독립 실험 또는 현장 calibration 대상으로 두는 것이 맞습니다.

IEST-RP-CC003과 CC018의 최신 전문은 유료 접근이어서 공개 웹에서 전체 수치·세부 절차를 검증할 수 없었습니다. 확인 가능한 공식 IEST 페이지는 CC003.5가 gowning system의 선택·유지·시험을, CC018.6이 cleanroom cleaning/sanitization과 unplanned disruption recovery plan을 다룬다는 범위까지입니다. 따라서 본 보고서에서 IEST 세부 수치라고 제시한 값은 없으며, 정량값은 공개된 논문·ISO 공개본문·시험자료에 한정했습니다. <https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC003/BKctl/ViewDetails>; <https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC018>

| TAKT 권고 | 가장 직접적인 근거 |
|---|---|
| 사람 이벤트는 종료시간이 아니라 paired-seed **exposure integral 감소율**로 평가 | ISO 14644-3 recovery test; Kleijnen 1988 CRN <https://www.iso.org/standard/14644-3>; <https://pubsonline.informs.org/doi/10.1287/mnsc.34.1.65> |
| 가운 품질을 source-strength 레버로 구현 | Whyte & Hejab: ≥0.5 µm 2.13×10⁶→1.02×10⁶ particles/person/min; ≥5 µm 3.32×10⁵→3.73×10⁴ <https://eprints.gla.ac.uk/84357/> |
| walking-speed setpoint를 source + wake transport에 연결 | Yao et al. 2024: 1.5→0.5 m/s에서 장비 NPA 최대 53.08% 감소; doorway 실험 2.75%→1.47% <https://pure.skku.edu/en/publications/numerical-modelling-on-dispersion-behavior-of-particulate-contami/>; <https://www.sciencedirect.com/science/article/abs/pii/S0360132320305771> |
| restricted route는 **event-rate prevention**, FFU boost는 **conditional mitigation**으로 분리 | ISO 14644-4 동선·격리 원칙; semiconductor FFU 연구 <https://www.iteh.us/catalog/standards/cen/0973ce8d-1ea1-43cd-8c27-6550097b127f/en-iso-14644-4-2001>; <https://www.sciencedirect.com/science/article/pii/S0360132322006527> |
| FOUP/mini-environment를 wafer-coupling 계수로 모델링 | FOUP/LPU minienvironment 연구 및 ISO 14644-14 <https://www.tandfonline.com/doi/full/10.1080/027868290920115>; <https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-14%3Aed-2%3Av1%3Aen> |
| event 종료 후 \(C=C_0e^{-kt}\) recovery tail 유지 | ISO 14644-3 recovery-rate 및 100:1 정의 <https://www.terrauniversal.com/media/asset-library/c/l/cleanroom-international-standard-iso-14644-3-2005.pdf>; <https://mdcpp.com/doc/materialDownload/ISO%2014644-3%202019%20%E6%B4%81%E5%87%80%E5%AE%A4%E5%92%8C%E7%9B%B8%E5%85%B3%E5%8F%97%E6%8E%A7%E7%8E%AF%E5%A2%83-%E7%AC%AC3%E9%83%A8%E5%88%86%EF%BC%9A%E6%B5%8B%E8%AF%95%E6%96%B9%E6%B3%95.pdf> |
| 큰 입자는 airborne count와 별도로 surface deposition 점수 추가 | ISO 14644-17 PDR, \(N_D=R_DAt\) <https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-17%3Aed-1%3Av1%3Aen> |
| 스필은 particle event와 분리하여 containment·isolation·ventilation·cleanup으로 모델링 | OSHA semiconductor/HAZWOPER, EPA secondary containment <https://www.osha.gov/semiconductors/silicon/device-fabrication>; <https://www.osha.gov/emergency-preparedness/hazardous-waste-operations/preparedness>; <https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=94009246.TXT> |
| yield 연결은 검증 전 **killer-defect proxy**로 표시하고 \(Y=e^{-DA_c}\) 또는 size-dependent critical area 사용 | Stapper yield/critical-area 문헌; de Vries kill-ratio 문헌 <https://www.scienceopen.com/document?vid=bd51019b-b9a2-4933-a997-6c7dd5160431>; <https://www.researchgate.net/publication/3284183_Methods_to_quantify_the_detection_probability_of_killing_defects> |

## 출처 목록

1. ISO 14644-3:2019 - Cleanrooms and associated controlled environments — Part 3: Test methods — <https://www.iso.org/standard/14644-3>
2. ISO 14644-17:2021(en), Cleanrooms and associated controlled environments — Part 17: Particle deposition rate applications — <https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-17%3Aed-1%3Av1%3Aen>
3. ISO 14644-1:2015 - Cleanrooms and associated controlled environments — Part 1: Classification of air cleanliness by particle concentration — <https://www.iso.org/cms/%20render/live/en/sites/isoorg/contents/data/standard/05/33/53394.html>
4. Semiconductors - Device Fabrication | Occupational Safety and Health Administration — <https://www.osha.gov/semiconductors/silicon/device-fabrication>
5. Analyzing Simulation Experiments with Common Random Numbers — <https://pubsonline.informs.org/doi/10.1287/mnsc.34.1.65>
6. ISO 14644-14:2026 - Cleanrooms and associated controlled environments — Part 14: Assessment of suitability for use of equipment by airborne particle concentration — <https://www.iso.org/standard/91615.html>
7. ISO 14644-14:2026(en), Cleanrooms and associated controlled environments — Part 14: Assessment of suitability for use of equipment by airborne particle concentration — <https://www.iso.org/obp/ui?_escaped_fragment_=iso%3Astd%3Aiso%3A14644%3A-14%3Aed-2%3Av1%3Aen>
8. Particle and microbial airborne dispersion from people — <https://eprints.gla.ac.uk/84357/>
9. Whyte, W., and Hejab, M. (2007) Particle and microbial airborne dispersion from people. European Journal of Parenteral and Pharmaceutical Sciences, 12 (2). pp. 39-46. — <https://eprints.gla.ac.uk/84357/1/84357.pdf>
10. Airborne particle and microbiological human emission rate investigation for cleanroom clothing combinations — <https://doi.org/10.1016/j.buildenv.2020.106967>
11. Emission rates and the personal cloud effect associated with particle release from the perihuman environment — <https://onlinelibrary.wiley.com/doi/10.1111/ina.12365>
12. Emission rates and the personal cloud effect associated with particle release from the perihuman environment (PubMed) — <https://pubmed.ncbi.nlm.nih.gov/28009455/>
13. Numerical modelling on dispersion behavior of particulate contamination induced by a moving operator in a semiconductor cleanroom: A eulerian-eulerian method — <https://pure.skku.edu/en/publications/numerical-modelling-on-dispersion-behavior-of-particulate-contami/>
14. Numerical modelling on dispersion behavior of particulate contamination induced by a moving operator in a semiconductor cleanroom: A eulerian-eulerian method (ScienceDirect) — <https://www.sciencedirect.com/science/article/pii/S2352710224019776>
15. Experimental study of airborne particle transmission through the doorway of a cleanroom due to the movement of a person — <https://www.sciencedirect.com/science/article/abs/pii/S0360132320305771>
16. Disturbance Rejection Control for Active Vibration Suppression of Overhead Hoist Transport Vehicles in Semiconductor Fabs — <https://www.mdpi.com/2075-1702/11/2/125/xml>
17. Vibration Damping Casters / Casters for Clean Environment — <https://uk.misumi-ec.com/pdf/fa/2014/P2_1095-1096_F47_EN_001.pdf>
18. IEST-RP-CC003: Garment System Considerations for Cleanrooms and Other Controlled Environments — <https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC003/BKctl/ViewDetails>
19. IEST-RP-CC027: Personnel Practices and Procedures in Cleanrooms and Controlled Environments — <https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC027>
20. EN ISO 14644-4:2001 - Cleanrooms and associated controlled environments — <https://www.iteh.us/catalog/standards/cen/0973ce8d-1ea1-43cd-8c27-6550097b127f/en-iso-14644-4-2001>
21. Control strategy of fan filter units based on personnel position in semiconductor fabs — <https://www.sciencedirect.com/science/article/pii/S0360132322006527>
22. Particle Dynamics in a Front-Opening Unified Pod/Load Port Unit Minienvironment in the Presence of a 300 mm Wafer in Various Positions — <https://www.tandfonline.com/doi/full/10.1080/027868290920115>
23. Investigation of particulate contamination of heated wafers contained in a closed environment — <https://www.sciencedirect.com/science/article/pii/S0021850215001019>
24. Hazardous Waste Operations and Emergency Response (HAZWOPER) - Preparedness | Occupational Safety and Health Administration — <https://www.osha.gov/emergency-preparedness/hazardous-waste-operations/preparedness>
25. Prevention Reference Manual: Control Technologies Post-Release Mitigation Measures For Controlling Accidental Releases Of Air Toxics — <https://nepis.epa.gov/Exe/ZyPURL.cgi?Dockey=94009246.TXT>
26. Guide for Chemical Spill Response — <https://www.acs.org/about/governance/committees/chemical-safety/publications-resources/guide-for-chemical-spill-response.html>
27. ISO 14644-3:2019 — <https://mdcpp.com/doc/materialDownload/ISO%2014644-3%202019%20%E6%B4%81%E5%87%80%E5%AE%A4%E5%92%8C%E7%9B%B8%E5%85%B3%E5%8F%97%E6%8E%A7%E7%8E%AF%E5%A2%83-%E7%AC%AC3%E9%83%A8%E5%88%86%EF%BC%9A%E6%B5%8B%E8%AF%95%E6%96%B9%E6%B3%95.pdf>
28. ISO 14644-3:2005 (Microsoft Word - C037261e.doc) — <https://www.terrauniversal.com/media/asset-library/c/l/cleanroom-international-standard-iso-14644-3-2005.pdf>
29. Using Common Random Numbers and Control Variates in Multiple-Comparison Procedures — <https://pubsonline.informs.org/doi/pdf/10.1287/opre.39.4.583>
30. On the Effectiveness of Common Random Numbers — <https://pubsonline.informs.org/doi/abs/10.1287/mnsc.25.7.649?journalCode=mnsc>
31. Defect density distribution for LSI yield calculations — <https://www.scienceopen.com/document?vid=bd51019b-b9a2-4933-a997-6c7dd5160431>
32. On yield, fault distributions, and clustering of particles — <https://openalex.org/works/W1973239387>
33. Yield prediction using critical area analysis with inline defect data | IEEE Conference Publication | IEEE Xplore — <https://ieeexplore.ieee.org/abstract/document/1001579>
34. 11sm04-shindo.pdf — <https://paperzz.com/doc/7595358/11sm04-shindo.pdf>
35. A mathematical model for defect impact based on in-line vs test data correlations | Nokia.com — <https://www.nokia.com/bell-labs/publications-and-media/publications/a-mathematical-model-for-defect-impact-based-on-in-line-vs-test-data-correlations/>
36. Microsoft Word - 2003_ FEP_DRAFT_8.1_POSTdistill8.doc — <https://ewh.ieee.org/r5/denver/sscs/References/ITRS_FEP2003.pdf>
37. Impact of particles in ultra pure water on random yield loss in IC production — <https://www.sciencedirect.com/science/article/pii/S0167931708004383>
38. IEST-RP-CC018: Cleanroom Housekeeping: Operating and Monitoring Procedures — <https://www.iest.org/Standards-RPs/Recommended-Practices/IEST-RP-CC018>
39. Methods to quantify the detection probability of killing defects — <https://www.researchgate.net/publication/3284183_Methods_to_quantify_the_detection_probability_of_killing_defects>
