---
id: S101-webgpt
question_id: S101
domain: semiconductor-processes
source: webgpt
title: 웨이퍼 세정에서 입자 제거율과 초순수 소모량
origin: platform_all/factory_automation_mvp_web/docs/factory_scene/COMMON_ENGINE_PROCESS_AUDIT_20261123.md — WAFER_CLEAN 행의 공정 모델·실측 연결 한계
---
# S101 · 웹 GPT 딥리서치 원문

- 채팅: [https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a5891-4b10-83ec-b6c6-4b50bac153eb](https://chatgpt.com/g/g-p-6b0a1a2673f88191b0f851db43fa6a13-yeongu-rupeu-takt-mulryu-gongjang-gongtong-mulri/c/6b0a5891-4b10-83ec-b6c6-4b50bac153eb)
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# (a) 공정 경계 및 입자 측정  
웨이퍼 리니스 단계는 “입력=웨이퍼 표면(입자분포) + 투입수량”과 “출력=씻은 웨이퍼(입자분포) + 배출액”으로 경계 설정한다. 입자 측정은 레이저 산란 스캐너(예: KLA/Tencor 장비)로 수행하며, 특정 크기 이상 입자 수를 웨이퍼 전체 면적으로 나타낸다[【19†L81-L84】](https://www.universitywafer.com/silicon-wafer-particle-count.html#:~:text=Particle%20measurements%20are%20typically%20reported,as%20photolithography%2C%20oxidation%2C%20deposition%2C%20etching)[【30†L92-L100】](https://berkshire.com/particles-on-surfaces-part-8/?srsltid=AY6E963YgE-xUq_ESIgwngtquMC8d-GvJu4-KrH4Z0sAuo1ndYviTapc#:~:text=A%20prime%20wafer%20,baseline%20for%20the%20next%20measurement). 일반적으로 “파티클 개수/웨이퍼”로 보고하며, 웨이퍼를 통과한 물의 부피(리터/웨이퍼)도 함께 기록한다. 실제 장비에서는 용수관 유량계 등을 이용해 웨이퍼당 사용 물량을 측정한다.  

# (b) 해리(detachment)와 재부착(redeposition) 모델  
문헌에서 리니스 중 입자 해리·재부착을 직접 설명한 통일된 방정식은 **발견되지 않았다**. 일반적으로 간이 모형으로 1차 반응식을 가정할 수 있다. 예를 들어 유량 $V$당 단위시간에 해리 계수 $k_d$와 재부착 계수 $k_r$로, 입자 수 $N$에 대하여  
\[
\frac{dN}{dV} = -k_d\,N + k_r\,C_{\rm fluid},
\]  
와 같은 형태를 도입할 수 있다. 여기서 $C_{\rm fluid}$는 세척수 중 부유 입자 농도(입자/부피)이다. 실용적 모델에서는 첫째항(1차 해리)만 고려해 $N_\text{out}=N_\text{in}e^{-k_d V}$로 근사하거나, 혹은 고정 유량 조건에서 $\Delta N = -k_d N + k_r$와 같이 시간 단위별 차분 공식을 사용할 수 있다. (이상의 기호 정의: $N$=웨이퍼당 입자 수, $V$=리니스 동안 투입된 물 부피[L/웨이퍼], $k_d,k_r$=[L$^{-1}$] 등의 해리·재부착 계수.) 독립적인 공인된 계수값이나 재부착 비율은 문헌에서 확인되지 않았다(→ “not found”). (참고로 **청정 효율**(PRE)은 $1-N_{\rm after}/N_{\rm before}$로 정의하며, 정밀 측정시에는 기구적 불확도 등을 고려해야 한다[【56†L106-L113】](https://www.researchgate.net/profile/Nat-Narayanswami/publication/200769649_Scanner_Calibration_for_Particle_Detection_and_Wafer_Cleaning_System_Evaluation/links/074e1c3452a0827356598f4f/Scanner-Calibration-for-Particle-Detection-and-Wafer-Cleaning-System-Evaluation.pdf#:~:text=of%20wafer%20cleaning%20tools,of%20the%20particles%2C%20the%20test).)  

# (c) 계수 및 동작 영역  
Kinoshita et al.에 따르면, 500 nm PSL 입자를 이용한 순수 DIW 스핀 세정 시, 통상적인 고속･고유량 조건에서 PRE가 **50% 미만**으로 매우 낮았으나, 극저속 회전(10 rpm)･저유량(0.2 L/min) 조건에서는 **98% 이상**까지 향상되었다[【58†L51-L54】](https://www.researchgate.net/publication/274880332_Using_Deionized_Water_to_Remove_Polystyrene_Latex_Particles_from_Oxide_Layer_by_Single-Wafer_Spin_Processing#:~:text=rotation%20speed%20and%20the%20medium,The). 즉, $k_d$에 대응하는 제거율 범위는 실험 조건에 따라 대략 “<0.7” ($\exp(-k_d V)\approx0.5$)에서 “>3.9” ($\exp(-3.9)\approx0.02$) 사이로 달라진다. 또한, 같은 연구에서 물만 사용한 경우에도 적절히 조절하면 **90% 이상**까지 PRE를 얻을 수 있음도 보였다[【58†L192-L194】](https://www.researchgate.net/publication/274880332_Using_Deionized_Water_to_Remove_Polystyrene_Latex_Particles_from_Oxide_Layer_by_Single-Wafer_Spin_Processing#:~:text=effect%20of%20substrate,rate%20on%20PRE%2C%20we%20%EF%AC%81nd). 일반적으로 PRE는 입자 크기와 결합력에 민감하며, 저항력(와이퍼 회전수, 유량) 증가에 따라 저하된다. 계수의 측정 조건(입자 종류, 크기, 온도, 부피 등)은 논문마다 상이하며, 대체로 니즈가 높아질수록 모델의 유효 범위가 줄어드는 것으로 보인다. 동작 환경를 벗어나면(예: 과도한 요동이거나 입자 농도가 매우 높거나 초박층 부착) 1차 모형이 맞지 않을 수 있다(→ 관련 참고문헌 “not found”).  

# (d) 공개된 전후 입자 맵  
공개된 전/후 입자 맵 예로는 Atsuki 등(2012)의 Fig.4가 있다. 이 자료에서는 **30 nm 감도**의 레이저 스캐너로 웨이퍼 전면을 맵핑하여 리니스 전후를 비교했다[【5†L472-L474】](https://pubs.aip.org/aip/acp/article-pdf/788/1/33/11467275/33_1_online.pdf#:~:text=FIGURE%204.%20Defect,c). 그림에서 (a) 청소 전, (b) 표준 SC1 청소 후, (c) 후처리 청소 후의 입자 분포를 시각화한다. 실제 스캐너는 0.05~0.1 μm 이상 입자를 검출하며, 개수 오차는 ±수 개 정도로 추정된다. 그러나 많은 논문이 원시 카운트 표나 지도를 공개하지 않아, **완전한 원시 데이터**(pixel별 좌표/개수)는 찾아볼 수 없었다(→ not found). 일반적으로 전후 매핑은 깨끗한 웨이퍼(“챌린지 웨이퍼”) 사용 후 세정 전/후 스캐너로 비교하는 식[【30†L92-L100】](https://berkshire.com/particles-on-surfaces-part-8/?srsltid=AY6E963YgE-xUq_ESIgwngtquMC8d-GvJu4-KrH4Z0sAuo1ndYviTapc#:~:text=A%20prime%20wafer%20,baseline%20for%20the%20next%20measurement)[【56†L106-L113】](https://www.researchgate.net/profile/Nat-Narayanswami/publication/200769649_Scanner_Calibration_for_Particle_Detection_and_Wafer_Cleaning_System_Evaluation/links/074e1c3452a0827356598f4f/Scanner-Calibration-for-Particle-Detection-and-Wafer-Cleaning-System-Evaluation.pdf#:~:text=of%20wafer%20cleaning%20tools,of%20the%20particles%2C%20the%20test)으로 수행한다.  

# (e) 검증용 블라인드 케이스 설계  
검증 예제로, 예를 들어 **500 nm PSL 2.5×10^4개**를 균일 분포시킨 300 mm 웨이퍼를 생각할 수 있다[【58†L212-L216】](https://www.researchgate.net/publication/274880332_Using_Deionized_Water_to_Remove_Polystyrene_Latex_Particles_from_Oxide_Layer_by_Single-Wafer_Spin_Processing#:~:text=procedure%20was%20followed%20throughout%20the,experiments). 여기에 물 0.2 L(웨이퍼당)을 투입해 앞서 모델로 예측한 제거율에 따라 잔여 입자 수를 계산한다. 예측 결과는 PRE 또는 최종 입자 수(N_after)이며, 오차 단위는 개수 또는 백분율로 표현한다. 검증 허용범위(tolerance)는 스캐너의 반복측정 오차와 제조변동을 감안하여 설정한다(예: ±5% 절대 PRE 변화로 시작). 이때 기준은 리니스 전후 **측정 이전에 미리 설정**해야 하며, 실제 데이터와 비교 후 허용치를 넘으면 모델이 부적합으로 판정한다. (참고: Kinoshita 등은 PRE를 구하며 장비 검증을 수행했으며[【56†L106-L113】](https://www.researchgate.net/profile/Nat-Narayanswami/publication/200769649_Scanner_Calibration_for_Particle_Detection_and_Wafer_Cleaning_System_Evaluation/links/074e1c3452a0827356598f4f/Scanner-Calibration-for-Particle-Detection-and-Wafer-Cleaning-System-Evaluation.pdf#:~:text=of%20wafer%20cleaning%20tools,of%20the%20particles%2C%20the%20test), 본 예는 이를 참고로 한 모의 사례이다.)  

각 권고사항별 근거는 아래 표에 정리하였다.

| **권장 사항**                                       | **근거 및 출처**                                                               |
|----------------------------------------------------|-------------------------------------------------------------------------------|
| (a) 레이저 스캐너를 이용해 웨이퍼 전체의 입자 개수를 크기별로 측정[【19†L81-L84】](https://www.universitywafer.com/silicon-wafer-particle-count.html#:~:text=Particle%20measurements%20are%20typically%20reported,as%20photolithography%2C%20oxidation%2C%20deposition%2C%20etching)[【30†L92-L100】](https://berkshire.com/particles-on-surfaces-part-8/?srsltid=AY6E963YgE-xUq_ESIgwngtquMC8d-GvJu4-KrH4Z0sAuo1ndYviTapc#:~:text=A%20prime%20wafer%20,baseline%20for%20the%20next%20measurement)하고, 웨이퍼당 사용한 DIW(또는 유량) 부피를 기록한다. | UniversityWafer: “입자 수는 지정 크기 이상 입자의 수”로 보고[【19†L81-L84】](https://www.universitywafer.com/silicon-wafer-particle-count.html#:~:text=Particle%20measurements%20are%20typically%20reported,as%20photolithography%2C%20oxidation%2C%20deposition%2C%20etching); Berkshire: “레이저 스캔 장비가 맵을 만들고 입자를 카운팅”[【30†L92-L100】](https://berkshire.com/particles-on-surfaces-part-8/?srsltid=AY6E963YgE-xUq_ESIgwngtquMC8d-GvJu4-KrH4Z0sAuo1ndYviTapc#:~:text=A%20prime%20wafer%20,baseline%20for%20the%20next%20measurement). |
| (b) 1차 모형(예: $N_{\text{out}}=N_{\text{in}}e^{-k_dV}$)을 사용한다(재부착 항은 무시하거나 별도로 설정). | 표준 방정식은 문헌에서 확인되지 않음(→ **not found**).                                     |
| (c) 계수 범위로는 **PRE 50% 미만에서 98% 초과**(500 nm PSL, DIW 세정) 등 실험치[【58†L51-L54】](https://www.researchgate.net/publication/274880332_Using_Deionized_Water_to_Remove_Polystyrene_Latex_Particles_from_Oxide_Layer_by_Single-Wafer_Spin_Processing#:~:text=rotation%20speed%20and%20the%20medium,The)를 고려한다. | Kinoshita et al.: 고속조건 PRE<50%, 저속조건 PRE>98%[【58†L51-L54】](https://www.researchgate.net/publication/274880332_Using_Deionized_Water_to_Remove_Polystyrene_Latex_Particles_from_Oxide_Layer_by_Single-Wafer_Spin_Processing#:~:text=rotation%20speed%20and%20the%20medium,The).                          |
| (d) 공개된 입자 맵 예시로 Atsuki et al.의 Fig.4(30 nm 감도)[【5†L472-L474】](https://pubs.aip.org/aip/acp/article-pdf/788/1/33/11467275/33_1_online.pdf#:~:text=FIGURE%204.%20Defect,c)를 참조한다. | Atsuki(2012): “30 nm 감도의 맵: 청소 전(a), SC1 후(b), SCROD 후(c)”[【5†L472-L474】](https://pubs.aip.org/aip/acp/article-pdf/788/1/33/11467275/33_1_online.pdf#:~:text=FIGURE%204.%20Defect,c). 원시 데이터는 공개되지 않음(→ not found). |
| (e) 검증용 사례로 500 nm PSL 2.5×10^4개(웨이퍼당) 투여[【58†L212-L216】](https://www.researchgate.net/publication/274880332_Using_Deionized_Water_to_Remove_Polystyrene_Latex_Particles_from_Oxide_Layer_by_Single-Wafer_Spin_Processing#:~:text=procedure%20was%20followed%20throughout%20the,experiments) 후 리니스를 시뮬레이션하여 잔존 입자 수 및 PRE를 비교 평가한다. | Kinoshita 논문: “약 2.5×10^4개의 500 nm PSL 입자가 균일 분포”[【58†L212-L216】](https://www.researchgate.net/publication/274880332_Using_Deionized_Water_to_Remove_Polystyrene_Latex_Particles_from_Oxide_Layer_by_Single-Wafer_Spin_Processing#:~:text=procedure%20was%20followed%20throughout%20the,experiments). 오차 단위는 PRE(%) 등, 허용범위는 장비 오차(~±5%)를 고려하여 사전 정의. |

