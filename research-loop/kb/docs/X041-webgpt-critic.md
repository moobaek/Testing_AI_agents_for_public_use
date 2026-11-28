---
id: X041-webgpt-critic
question_id: X041
domain: semiconductor-processes
source: webgpt-critic
title: 세정 후 자연산화와 공정 지연
origin: 웹 GPT 탐색 scout/20261128-webgpt-gaps.json #18 — 공정 사이 대기가 표면 상태를 변화시키므로 세정 완료 여부만으로 후속 공정 적합성을 판단할 수 없다. (무백 2026-11-28 17:59 "그록은 약하고 웹지피티 채팅 으러")
---
# X041 · 웹 GPT 원문 · 시각: 반대 증거 · 실패 사례

- 방식: 일반 채팅 + 웹 검색
- 올림: 웹 GPT 가 GitHub 플러그인으로 직접 커밋

---

# X041 반대 증거·실패 사례 — 세정 후 Si 웨이퍼의 시간 의존 표면 상태 모델은 어디에서 틀리는가

조사일: 2026-11-28. 연구 대상: 제조 시뮬레이터의 세정·린스·건조 이후 보관 및 다음 공정 인계. 기존 일반 조사와 중복하지 않고 그 결론에 대한 반증, 영효과, 전이 실패, 계측 오차와 모델 식별성만 집중 조사한다. 일반 채팅의 웹 검색 및 수치 계산을 사용했으며 Deep Research는 사용하지 않았다.

## 0. 결론 — 상태 구조에는 찬성, 보편 산화 법칙에는 반대

기존 보고서 https://github.com/moobaek/Testing_AI_agents_for_public_use/blob/master/research-loop/results/X041/webgpt.md (master, blob d90aa19ca7d3c83a8c06956b4a155999e1c4ba51)를 GitHub 플러그인으로 읽었다. 기존 보고서의 M0(환경 독립 로그), M0e(수분에 비례하는 유효시간 로그), M1(H 종단 소실 후 산화되는 순차 반응) 및 Morita의 건조 분위기 끝점 검사를 다시 소개하는 대신, 그 설계를 공격하는 새로운 문헌을 우선한다.

**반대 측 최종 판정: 웨이퍼가 시간에 따라 변화하는 물리 상태를 소유하는 것은 채택한다. 그러나 기존 M1을 초기 공기 노화의 유일한 모델로 채택하는 것, M0e의 건조 끝점 통과를 환경 전이 검증으로 승격하는 것, 표면 노화가 항상 불량을 늘린다고 가정하는 것은 반대한다.**

| 주장 | 반대 증거 / 판정 |
|---|---|
| HF 종료 직후는 언제나 산화막 0 nm이고 타원측정값은 실제 막 높이다 | 기각. 갓 에칭한 Si의 광학 두께에는 흡착 불순물이 섞일 수 있다. Raider et al. (1975), https://doi.org/10.1149/1.2134225 |
| 물이 많을수록 항상 더 빠르게 산화한다 | 조건부. 서로 다른 연구에서 정체 DI-water와 공기의 순성장 방향이 다르다. Raider et al. (1975), https://doi.org/10.1149/1.2134225 ; Kubota & Kawai (2007), https://doi.org/10.2494/photopolymer.20.823 |
| 단순 H 소실이 모든 산화의 필수 선행조건이다 | 보편 주장 기각. 원자 산소 및 Si–Si backbond 반응, 산화된 Si–H 종의 공존을 구별해야 한다. Ikeda et al. (1996), https://doi.org/10.1016/S0169-4332(96)00170-5 ; Miura et al. (1996), https://doi.org/10.1063/1.362670 |
| 포화와 로그 중 잘 맞는 하나가 실제 기구를 증명한다 | 기각. 미시 기구 식별과 경험적 곡선 적합은 별개이다. Ghez (2003), https://research.ibm.com/publications/on-the-mott-cabrera-oxidation-rate-equation-and-the-inverse-logarithmic-law |
| 같은 두께면 같은 다음 공정 품질이다 | 보류/반대. 노화 환경에 따라 표면층 구조·수분 흡착·부착력의 관계가 달라진다. Chen et al. (2019), https://doi.org/10.1039/C9CP04776J ; Xiao et al. (2020), https://doi.org/10.1021/acs.langmuir.0c00205 |
| 대기시간이 길수록 무조건 불량, 짧을수록 무조건 개선 | 기각할 범용 규칙. 특정 열산화 연구에서는 선행 대기가 길수록 더 낮은 oxide charge 값이 관측되었다. PhiliDossian (1992), https://doi.org/10.1149/1.2069015 |
| 0.1 nm 오차를 만족하면 물리 검증 완료 | 기각할 보편 기준. 독립 계측 비교에서 관측법·오프셋의 영향을 먼저 분리해야 한다. Seah et al. (2004), https://doi.org/10.1002/sia.1909 ; Seah et al. (2009), https://eprintspublications.npl.co.uk/4360/ |

직접 수치 반증도 수행했다. Kubota & Kawai의 공개 Fig. 2에서 공기 조건만 적합한 포화·로그 모델을 DI-water와 메탄올에 그대로 적용하면 두 모델 모두 환경 전이에 실패한다. 원 논문과 이번 보고서의 계산을 구분하고, 원시 데이터가 없어 반증의 정량적 강도에는 제한이 있음을 명시한다.

## 1. 조사 범위, 근거 분류와 접근 한계

### 1.1 가정

- 노출 단결정 Si 표면의 HF-last 또는 이미 산화된 초기 상태를 대상으로 한다. 금속, SiN, SiGe, 레지스트, 패키지 표면으로 아래 수치를 옮기지 않는다.
- 물리 시각의 단위는 초(s), 적합 실험은 분(min)으로 하고, 산화막 등가두께는 nm로 통일한다(1 Å = 0.1 nm). 액체/기체/진공 노출, 준비법, 관측법이 다르면 독립 조건으로 보며 단일 표준 속도로 합치지 않는다.
- 반증의 기준은 기존 보고서의 구조적 제안과 경험적 가설이다. 원 논문 저자가 주장하지 않은 보편 법칙을 해당 저자의 주장이라고 간주하지 않는다.
- **확립/직접 관측**: 특정 조건에서 논문이 직접 관측한 비교 또는 수학적으로 유도되는 성질. **일반적 관행**: 계측·공정 관리상의 방법으로서 개별 제품의 효과까지 검증한 것은 아님. **논쟁/조건부**: 반응 기구, 전이 가능성, 다른 조건에서 부호가 바뀌는 결과. **설계 제안**: 이번 연구가 제시하는 테스트·수식·인터페이스이며 출판된 물성 상수나 산업 규격이 아니다. **not found**: 이번 검색에서 해당 원시 데이터 또는 근거를 확인하지 못함. 존재하지 않는다고 단정하지 않는다.

### 1.2 지정 시드 재확인 — 기존 조사 결론에 대한 반증 위치

| 시드 | 확인 수준 | 반대 관점 |
|---|---|---|
| Yasaka, Takakura, Sawara, Uenaga, Yasutake, Miyazaki, Hirose (1992), IEICE Transactions on Electronics E75-C(7), 764–769 | 공식 초록 열람, 전문 not found. https://www.ieice.org/publications/search/summary.php?id=e75-c_7_764&lang=en&tbl=info_eng ; https://globals.ieice.org/en_transactions/electronics/10.1587/e75-c_7_764/_p | 순수 물에서 결정면 및 도핑에 따른 차이와 산 첨가에 의한 억제를 보고. 초록의 HCl 농도 범위가 문자 결합 오류처럼 보이므로 수치화하지 않는다. |
| Henrion, Rebien, Angermann, Röseler (2002), Applied Surface Science 202, 199–205 | 출판사 인덱스의 초록/일부 내용 열람, 직접 URL 403. https://www.sciencedirect.com/science/article/pii/S0169433202009236 ; https://doi.org/10.1016/S0169-4332(02)00923-6 | 준비법에 따른 미세거칠기와 계면 상태 밀도의 영향이 강하다는 결론. 이를 무시한 단일 초기값 모델에 반대. |
| Miura, Niwano, Shoji, Miyamoto (1996), Journal of Applied Physics 79, 4373–4380 | 대학 PDF 직접 요청 429; 검색 인덱스 및 저자 공개 전문 텍스트로 본문 IV절과 Fig. 9–10 설명 재확인. https://tohoku.repo.nii.ac.jp/record/47715/files/JApplPhys_79_4373.pdf ; https://www.researchgate.net/publication/224486407_Kinetics_of_oxidation_on_hydrogen-terminated_Si100_and_111_surfaces_stored_in_air ; https://doi.org/10.1063/1.362670 | 저자 스스로 초기 저노출 시간대 불일치 및 Si(100) 고습 조건에서 다른 반응 양상 가능성을 밝힘. |

### 1.3 새로 확보한 문헌 중심의 증거 지도

아래 핵심 추가 출처는 기존 보고서의 문헌 목록에 없던 것이다. 전문·초록·공개 보고서를 구분한다.

| ID | 저자, 연도, 학술지/기관 | 열람 수준과 URL |
|---|---|---|
| C1 | S. I. Raider, R. Flitsch, M. J. Palmer, 1975, Journal of the Electrochemical Society 122(3), 413–418, Oxide Growth on Etched Silicon in Air at Room Temperature | 미국 특허청 공개 증거문서의 원 논문 6쪽 텍스트·표 열람. 화면 캡처 요청 cache miss. https://doi.org/10.1149/1.2134225 ; https://ptacts.uspto.gov/ptacts/public-informations/petitions/1557765/download-documents?artifactId=QoPiMudr35xIXRccCqmQzjvMwuB8-Q82buOHh3iSEJS4oZVH8dEAXjI |
| C2 | H. Kubota, A. Kawai, 2007, Journal of Photopolymer Science and Technology 20(6), 823–824 | J-STAGE 공개 원문 2쪽 화면과 Fig. 1–3 직접 확인. https://doi.org/10.2494/photopolymer.20.823 ; https://www.jstage.jst.go.jp/article/photopolymer/20/6/20_6_823/_pdf/-char/en |
| C3 | S. P. Downes, 2001, NPL Report CMAM 64, Interim report on the fabrication and characterisation of the surface of silicon artefacts used in the Avogadro project | NPL 원문 §5.5/Table 5-2 텍스트 확인. 화면 요청 cache miss. https://eprintspublications.npl.co.uk/1944/1/CMAM64.pdf |
| C4 | M. P. Seah, S. J. Spencer et al., 2004, Surface and Interface Analysis 36(9), 1269–1303, CCQM pilot study | 출판사 초록·NIST 서지 확인. https://doi.org/10.1002/sia.1909 ; https://www.nist.gov/publications/critical-review-current-status-thickness-measurements-ultrathin-sio2-si-part-v-results |
| C5 | M. P. Seah, W. E. S. Unger et al., 2009, Surface and Interface Analysis 41(5), 430–439, Ultra thin SiO2 on Si IX | NPL 공식 초록, 전체 비교 보고서의 저장소 항목도 확인. https://eprintspublications.npl.co.uk/4360/ ; https://eprintspublications.npl.co.uk/4204/ (Seah, 2008, NPL Report AS 27) |
| C6 | H. Ikeda, K. Hotta, S. Furuta, S. Zaima, Y. Yasuda, 1996, Applied Surface Science 104/105, 354–358 | 출판사 초록. https://www.sciencedirect.com/science/article/pii/S0169433296001705 ; https://doi.org/10.1016/S0169-4332(96)00170-5 |
| C7 | G. F. Cerofolini, L. Meda, 1997, Journal of Non-Crystalline Solids 216, 140–147 | 출판사 초록. https://doi.org/10.1016/S0022-3093(97)00180-4 ; https://www.sciencedirect.com/science/article/pii/S0022309397001804 |
| C8 | T. Hattori, T. Aiba, E. Iijima, Y. Okube, H. Nohira, N. Tate, M. Katayama, 1996, Applied Surface Science 104/105, 323–328 | 출판사 초록. https://doi.org/10.1016/S0169-4332(96)00165-1 ; https://www.sciencedirect.com/science/article/abs/pii/S0169433296001651 |
| C9 | L. Chen, D. Ngo, J. Luo, Y. Gong, C. Xiao, X. He, B. Yu, L. Qian, S. H. Kim, 2019, Physical Chemistry Chemical Physics 21, 26041–26048 | RSC 공식 초록. 부록 링크는 확인했으나 PDF 404. https://doi.org/10.1039/C9CP04776J ; https://pubs.rsc.org/en/content/articlelanding/2019/cp/c9cp04776j/unauth |
| C10 | C. Xiao, C. Chen, Y. Yao, H. Liu, L. Chen, L. Qian, S. H. Kim, 2020, Langmuir 36, 5483–5491 | 출판사 인덱스/저자 소속기관 초록, 공개 SI 항목 확인. 직접 출판사 페이지 403. https://doi.org/10.1021/acs.langmuir.0c00205 ; https://pure.psu.edu/en/publications/nanoasperity-adhesion-of-the-silicon-surface-in-humid-air-the-rol/ |
| C11 | A. PhiliDossian, 1992, Journal of the Electrochemical Society 139(10), 2956–2961 | 저자 소속기관 공식 초록. https://doi.org/10.1149/1.2069015 ; https://experts.azregents.edu/en/publications/the-activity-of-hfhsub2subo-treated-silicon-surfaces-in-ambient-a/ |
| C12 | M. Y. Bashouti, K. Sardashti, J. Ristein, S. H. Christiansen, 2012, Physical Chemistry Chemical Physics 14, 11877–11881 | RSC 공식 초록, 부록 링크 존재. https://doi.org/10.1039/C2CP41709J ; https://pubs.rsc.org/en/content/articlelanding/2012/cp/c2cp41709j/unauth |
| C13 | R. Ghez, 2003(IBM 공개 레코드의 게시일), The Journal of Chemical Physics, On the Mott-Cabrera oxidation rate equation and the inverse-logarithmic law | IBM Research 논문 초록. 원 논문의 최초 인쇄 연도는 별도 확인하지 못했으므로 IBM 게시일을 역사적 최초 발표연도로 해석하지 않는다. https://research.ibm.com/publications/on-the-mott-cabrera-oxidation-rate-equation-and-the-inverse-logarithmic-law |
| C14 | M. Egawa, H. Ikoma, 1994, Japanese Journal of Applied Physics 33(2), 943–949 | EPA HERO 서지·초록. https://hero.epa.gov/reference/5452517/ |
| C15 | A. Chin, B. C. Lin, W. J. Chen, Y. B. Lin, C. Tsai, 1998, IEEE Electron Device Letters 19(11), 426–428 | 대학 저장소 원문 검색 인덱스 초록 확인. https://doi.org/10.1109/55.728901 ; https://ir.lib.nycu.edu.tw/bitstream/11536/31785/1/000076720600010.pdf |

검색 경로: native oxide silicon HF surface impurity adsorption, ESCA ellipsometry discrepancy, negative growth induction period, room-temperature silicon oxidation backbond, silicon oxide thickness CCQM interlaboratory, liquid environment methanol storage, native oxide wettability history, queue time gate oxide, activation energy nanowire versus planar, inverse logarithmic law, raw data/code GitHub/Zenodo/figshare. 이 검색은 체계적 리뷰의 모든 데이터베이스를 전수 조사한 것이 아니다. 정식 재현성 실패 논문과 원시 파일을 찾기 위한 검색을 했으나, 동일 레시피·환경·관측기를 고정하고 Miura를 제3기관이 복제하여 불일치 판정한 공개 연구는 not found.

## 2. 가장 먼저 공격할 부분: 관측된 두께가 물리적 두께인가?

### 2.1 반대 증거 C1 — 갓 세정한 표면의 두께 신호가 산화막이 아닐 수 있음

Raider, Flitsch, Palmer (1975, JES)의 연구에서는 HF 에칭 직후 기판에서 탄소를 포함한 흡착 불순물 층이 빠르게 생겼으며, ESCA(XPS의 당시 명칭)로 불순물 흡착과 Si 산화를 구별하였다. 에칭 표면의 초기 광학 막과 성장률을 산화막으로만 해석하는 것은 과대평가를 낳는다고 보고했다. 특정 갓 에칭·DI-water 린스 시편에서 SiO2 신호의 검출 한계가 약 0.1 monolayer였으며, 실제 산화막이 그보다 작을 가능성을 지적했다. 이때 산소 신호 자체도 산화된 흡착물에서 올 수 있다. https://doi.org/10.1149/1.2134225 ; https://ptacts.uspto.gov/ptacts/public-informations/petitions/1557765/download-documents?artifactId=QoPiMudr35xIXRccCqmQzjvMwuB8-Q82buOHh3iSEJS4oZVH8dEAXjI (Summary)

같은 논문의 Table III는 UV 2537 Å(253.7 nm) 또는 암조건, 25°C, 3주 노출을 비교한다. 표에 기록된 값을 nm로 환산한다.

| 환경 | 타원측정 총막 두께 nm | ESCA 추정 산화막 nm | 총막-산화막 nm (계산) |
|---|---:|---:|---:|
| UV | 4.45 | 1.5–1.6 | 2.85–2.95 |
| Dark | 1.78 | 1.1 | 0.68 |
| UV-Dark 차이 | 2.67 | 0.4–0.5 | — |

원 표: https://ptacts.uspto.gov/ptacts/public-informations/petitions/1557765/download-documents?artifactId=QoPiMudr35xIXRccCqmQzjvMwuB8-Q82buOHh3iSEJS4oZVH8dEAXjI ; DOI https://doi.org/10.1149/1.2134225 . 차이 열은 자체 계산이며 물리적 오염층 두께와 동일하다고 단정할 수 없다.

**관측 오판의 실제 위험:** 총막 두께만 학습하면 UV에 의한 순산화 증가량을 2.67 nm로 추정하게 되지만 ESCA 산화막의 차이는 0.4–0.5 nm이다. 비율 2.67/(0.4~0.5)=약 5.3–6.7배(이 표의 차이량 비율, 다른 장비의 일반 보정계수가 아니다). 같은 논문은 UV가 탄소질 오염에도 영향을 주므로 UV 그 자체의 산화 촉진과 불순물 존재하의 효과를 구별하지 못했다고 밝혔다. 근거는 위 원문 Table III 및 Discussion이다.

### 2.2 반대 증거 C3–C5 — 계측기관 간 차이와 보정의 범위

| 연구/조건 | 직접 보고한 비교 수치 | 해석의 금지선 |
|---|---|---|
| Downes (2001), NPL CMAM 64, 연마한 Si 계측용 시편, §5.5 | RBS/XPS 0.8–1.5 nm 수준에 대해 VASE 2.9–4.6 nm 수준. RBS-XPS 평균 절대 차이 0.43 nm, 최대 0.89 nm. https://eprintspublications.npl.co.uk/1944/1/CMAM64.pdf | Avogadro 계측용 표면 사례이며 HF-last 생산 웨이퍼의 일반 오차 분포가 아니다. |
| Seah et al. (2004), CCQM 파일럿, 1.5–8 nm 열산화막, 45 측정 세트 및 10 분석 방법 | XPS의 참조 감쇠길이에 대해 0.986 ± 0.009 스케일 보정(확장계수 2)을 도출. https://doi.org/10.1002/sia.1909 | 교정되지 않은 계측법의 스케일/오프셋을 무시하지 말 것. 해당 스케일을 모든 자연산화막에 복사하지 말 것. |
| Seah et al. (2009), CCQM K32/P84, 1.5–8 nm 열산화막 | 비교 기준값의 95% 불확실도 0.09–0.27 nm; 시편 간 오차 가정 변경 시 0.05–0.25 nm, 우수 결과의 상대 표준불확실도 약 1%. https://eprintspublications.npl.co.uk/4360/ | 95% 구간과 표준불확실도 혼동 금지. 0.1 nm 미만 초기 자연산화막에 같은 상대오차 적용 금지. |

Downes의 결과를 현대 XPS와 타원측정의 보편적인 재현 실패라고 부르는 것은 부당하다. 특수 연마 시편과 당시의 광학층 가정에서 나타난 오차이다. CCQM은 오히려 표준화와 보정으로 일치도를 개선할 수 있다는 반대 방향의 증거이다. 그럼에도 공통 물리 엔진이 관측법 ID 없이 서로 다른 숫자를 같은 참값으로 비교하는 구조는 잘못이다. 위 C3–C5가 이 판단의 근거다.

### 2.3 관측 방정식에 대한 최소 반증 계약 (설계 제안)

물리 상태 x와 관측값 y_m을 분리한다.

$$y_m(t)=a_m x_{\rm eq}(t)+b_m+g_m(c_{\rm ads}(t),w(t),r(t),s(t))+\epsilon_m(t)$$

- x_eq: 정의된 SiO2 등가두께, nm; m: 측정법 및 설정 ID.
- a_m: 무차원 스케일, b_m: nm 오프셋, g_m: 흡착 오염 c_ads, 물층 w, 거칠기 r, 화학상태 s에 의한 관측 편향의 nm 환산값. 실제 관측 모델은 비선형일 수 있으므로 위 식은 국소 선형화된 계약이다.
- epsilon_m: 반복측정 오차, nm. b_m과 g_m의 독립 교정이 없으면 하나의 두께 곡선에서 x와 오프셋을 동시에 추정할 때 식별성이 부족하다.
- c_ads의 원시 단위는 예컨대 질량/면적, w와 r은 nm, s는 화학상태 벡터이며 g_m이 단위를 맞춘다. 계수의 독립 실측값: not found.

또 다른 반례는 면적 분포다. 동일 XPS 면적 평균에서 두께 d의 균일한 막과 면적분율 f의 패치가 다르게 관측될 수 있다. 단일 감쇠길이 L(nm)의 이상화된 기판 신호 정규화 모델은 다음과 같다(자체 유도; XPS의 감쇠 기반 관측 원리는 C1과 기존 시드 Miura 참조).

$$I_{\rm Si}/I_{\rm Si,0}=(1-f)+f\exp(-d/L)$$

$$x_{\rm XPS,app}=-L\ln[(1-f)+f\exp(-d/L)]$$

분율 f는 해당 표면의 피복 면적/전체 측정 면적, 무차원; d는 패치의 국소 막두께 nm. 실제 면적평균 fd와 위의 겉보기 균일막 두께는 일반적으로 같지 않다. 예시로 임의의 f=0.5, d=1 nm, L=1 nm를 넣으면 fd=0.5 nm이나 x_app≈0.380 nm이다(설명용 가정, Si의 측정 감쇠길이 값이라는 주장이 아니다). 평균 x가 맞아도 국소 무막 영역의 비율을 맞춘 것은 아니다. 면적분율이 중요한 후속 공정에서 동일 x를 동일 상태로 취급하지 않는다. 측정법과 상태 정의에 대한 출처: https://doi.org/10.1149/1.2134225 ; https://doi.org/10.1063/1.362670 ; https://doi.org/10.1002/sia.1909 .

검출되지 않았다는 표기는 0이라는 뜻이 아니다. 검출 한계 LOD_m(nm)가 명시된 경우 0≤x<LOD_m처럼 구간으로 보존하며, 원 논문의 검출 한계가 없으면 unknown을 유지한다. 기존 보고서의 x=0.19 nm처럼 숫자 하나를 단위와 방법 없이 재사용하면 물리학 대신 계측 모델을 학습하는 셈이다.

## 3. 표준 반응식이 실패하는 경로

### 3.1 M1 순차 반응의 논문 자체 한계 및 반대 기구

기존 M1의 핵심은 미반응 상태 h, 중간 상태 1-h-q, 산화 면적 q의 순차 전환이다. 다음은 기존 제안을 반증하기 위한 최소 식(논문 모델을 상태 표기로 변환)이다.

$$\dot h=-k_1 h,\qquad \dot q=k_2(1-h-q)$$

$$x=x_b+(x_s-x_b)q$$

t: h(시간 단위), k1,k2: h^-1, h와 q: 무차원, x_b,x_s: nm. 모든 반응 상태를 상호 배타적인 면적분율로 볼 경우 0≤q≤1-h를 만족한다. h(0)=1, q(0)=0일 때 x'(0)=0이고 x 증가분은 초기 t²에 비례한다. 따라서 실제 초기 성장 기울기가 0이 아니거나 수소 종단과 산화 영역이 동일 위치에 공존하면 이 해석 자체를 검증해야 한다.

**논문의 직접 실패 사례:** Miura et al.은 Si(100) 공기 RH 10%, 20%에서 순차 모형이 비교적 잘 맞았지만 초기 짧은 노출에서 맞지 않았다고 밝혔다. RH 40%에서는 다른 모형으로 설명될 가능성을 제시했다. 같은 논문의 Si(111)에서는 10%·20%의 급격한 성장에 단일단계 모형이 잘 맞지 않았다. Si(100)의 초기 10 h 미만에서도 약 0.2 nm 막이 관찰된 반면, Si(111) 10% RH에서는 50 h 미만에 SiO2 피크를 식별하기 어려웠다. Si(100) 10% RH의 산화된 Si–H 계열 신호 SiH(O3)는 약 1000 h 노출에도 감소하지 않았다고 보고했다. 원문 IV절 및 III절: https://www.researchgate.net/publication/224486407_Kinetics_of_oxidation_on_hydrogen-terminated_Si100_and_111_surfaces_stored_in_air ; https://doi.org/10.1063/1.362670 .

주의: Miura의 순차 면적 모델은 산화 경로의 근사이다. h를 비산화 hydride 밴드의 정규화 세기로 정의할 때와 전체 Si–H 결합의 잔존율로 정의할 때는 같은 변수가 아니다. 따라서 위 결과는 Miura의 저습 경험식을 즉시 전부 기각한다는 뜻이 아니라, 그 모델의 h에 전체 수소 커버리지의 보편적 의미를 부여하는 것을 기각한다.

추가 독립 연구:
- Ikeda et al. (1996, Applied Surface Science)은 실온 원자 산소에 노출한 Si(100) dihydride 표면에서 산소의 Si–Si backbond 흡착을 HREELS로 관찰했다. 이는 Si–H의 존재가 산소 삽입을 절대 금지하지 않는다는 직접 증거이다. 일반 공기의 분자 O2와 원자 O의 동일시 금지. https://doi.org/10.1016/S0169-4332(96)00170-5 .
- Cerofolini & Meda (1997, Journal of Non-Crystalline Solids)는 실온 건조/습윤 공기에서 부분 산화된 Si의 backbond를 물이 보조해 공격하는 경로 및 전자전달 속도제한 모형을 제안했다. 이론적 경쟁 설명이며 모든 환경에서 기존 순차 모형이 틀렸다는 독립 실험 증명은 아니다. https://doi.org/10.1016/S0022-3093(97)00180-4 .
- Hattori et al. (1996, Applied Surface Science)은 300°C, 건조 O2, 1 Torr에서 Si(111)의 국소 layer-by-layer 해석과 달리 Si(100) 계면에서는 그 반응 양상이 성립하지 않는다고 보고했다. 실온 자연산화의 직접 반증은 아니지만 결정면 및 고온 산화로의 전이를 금지하는 반례다. https://doi.org/10.1016/S0169-4332(96)00165-1 .

### 3.2 단순 상호배타 상태 대신 보존해야 할 후보

제안: h와 b를 서로 배타적이지 않은 관측 기반 상태로 구분한다. h는 기준 hydride 신호 또는 별도 교정된 H 면밀도 비율, b는 산소 삽입/산화 상태의 무차원 분율, x는 nm 등가두께. H 소실과 산화 성장의 결합을 검증할 최소 경쟁 모형은 다음과 같다.

$$\dot h=-k_H(e)h,\quad
\dot b=[k_{B,H}(e)h+k_{B,0}(e)(1-h)](1-b)$$

$$\dot x=G(e,h,b,x)-D(e,h,b,x)$$

e는 분위기 벡터, k들은 s^-1, G,D는 nm/s. k_B,H>0인 경우 h가 남아도 b가 증가할 수 있으며, 기체의 특정 조건에서 D=0으로 제한하거나 액상 제거가 계측된 경우 D≥0을 추가할 수 있다. h,b∈[0,1], x≥0이다. G-D는 순성장률이며 각각의 생성·제거율을 두께의 차분만으로 독립 식별할 수 없다. 개별 G,D가 검증된 보편 수치: not found. 기존 Morita의 UPW 동반 Si 용해 결과와 원자 산소 backbond 관측이 이러한 경쟁 모드의 근거지만 위 수식의 계수까지 제공하는 것은 아니다. https://doi.org/10.1063/1.347181 ; https://doi.org/10.1016/S0169-4332(96)00170-5 .

이는 채택할 모델이 아니라 반증용 모델이다. FTIR/XPS의 산화된 hydride와 비산화 hydride가 분리 계측되는지 먼저 확인하고, 자료가 없으면 모델의 자유도를 늘리기보다 h의 의미를 좁혀야 한다.

### 3.3 두께만 맞추어도 반응계수의 이름을 알아낼 수 없다 — 구조적 비식별성

순차 반응 초기조건 h=1,q=0에서 (k1≠k2) 해는 다음과 같다.

$$q(t)=1-\frac{k_2e^{-k_1t}-k_1e^{-k_2t}}{k_2-k_1}$$

k1=k2=k이면 q(t)=1-(1+kt)e^(-kt). 위 식은 k1과 k2를 서로 교환해도 완전히 동일하다. h(t)=exp(-k1 t)는 교환 시 변한다. 따라서 완전무오차 두께-시간 데이터가 있어도 두께만으로 어느 속도가 H 소실인지 지정할 수 없다. 초기 시간에서 q≈k1 k2 t²/2이므로 제한된 짧은 구간에서는 계수의 곱만 주로 관측된다.

이것은 수학적 반례(자체 유도)로, 기존 M1의 논문 근거는 https://doi.org/10.1063/1.362670 . 적합된 k1,k2를 독립 측정한 물리 상수라고 분류해서는 안 된다. h(t) 계측, 종별 FTIR 신호의 보정 및 별도 초기 두께를 확보할 때에만 이름이 있는 물리 파라미터로 승인한다.

### 3.4 로그·포화 적합이 반응 기구를 증명하지 않는다

비교 대상:

$$x_L(t)=x_0+A\ln(1+t/\tau),\qquad
\dot x_L=\frac{A}{\tau+t}$$

$$x_S(t)=x_0+B(1-e^{-t/\tau_s}),\qquad
\dot x_S=\frac{B}{\tau_s}e^{-t/\tau_s}$$

A,B: nm, tau,tau_s: min(또는 일관된 시간 단위). 로그 모델은 A>0이면 유한한 진짜 상한이 없다. 포화 모델은 장시간 x0+B로 수렴한다. 둘 다 초기에는 선형이므로 제한된 초기 시간에서 A/tau=B/tau_s이면 비슷한 기울기를 갖는다. 로그식 자체에서 특정 포화점이 증명되지 않는다.

Ghez의 IBM Research 공개 논문 요약은 통상 인용되는 inverse-logarithmic 법칙 1/x∝-log(t)가 Mott–Cabrera 속도식의 올바른 점근해가 아니라고 지적한다. 그 결과를 Ta에 적용했으며 Si-H 실온 산화계수의 독립 실험은 아니다. 여기서 배울 점은 log 또는 inverse-log 직선 적합이 곧 전기장 기반 기구의 확인이 아니라는 것이다. https://research.ibm.com/publications/on-the-mott-cabrera-oxidation-rate-equation-and-the-inverse-logarithmic-law . 직접 로그·역로그·포화식의 명칭과 식을 구분하며, Ghez의 금속 계수를 Si에 가져오지 않는다.

실제 사례: Raider et al.의 특정 암조건 상한 관찰과 Kubota & Kawai의 5 h 공기 곡선은 장시간에 계속 로그 성장할 것이라고 단정하는 데 제약을 준다. 그러나 유한시간에서 성장의 검출 실패를 무한시간 진짜 포화로 승격할 수 없다. https://doi.org/10.1149/1.2134225 ; https://doi.org/10.2494/photopolymer.20.823 .

## 4. 같은 환경 이름, 반대 결과 — 준비·습도·온도·화학의 숨은 조건

### 4.1 물이 많을수록 더 빨리 산화한다는 주장에 대한 반례

Raider et al. (1975)은 실온에서 갓 에칭한 Si를 정체 DI-water에 넣으면 공기보다 산화가 늦어지는 경향을 보고했다. 밀폐 용기에서 6–10 h 동안 광학 막두께 변화가 관측되지 않는 경우도 있었고, 교반 또는 N2/O2 기포 주입 시 물 속 산화가 빨라졌다. 저자는 흡착 불순물의 장벽 작용을 설명으로 제시했다. 해당 불순물 해석을 현대 고순도 HF-last에 일반화하지 않는다. https://doi.org/10.1149/1.2134225 ; https://ptacts.uspto.gov/ptacts/public-informations/petitions/1557765/download-documents?artifactId=QoPiMudr35xIXRccCqmQzjvMwuB8-Q82buOHh3iSEJS4oZVH8dEAXjI .

반면 Kubota & Kawai (2007)는 p-Si(100), 용제 세정, 5% HF 5 min, DI-water 10 s 후의 비교에서 DI-water가 22°C, 50% RH 공기보다 더 크게 산화하는 결과를 보고했다. 5 h DI-water의 두께는 약 1.3 nm로, 메탄올에서의 성장은 매우 작았다. 두 연구는 서로 다른 준비·시대·관측법으로 엄격한 동일조건 복제 실패라고 부를 수 없다. 다만 '물 속 > 공기'의 고정 부호를 모든 레시피에 부여하는 것은 허용되지 않는다. https://www.jstage.jst.go.jp/article/photopolymer/20/6/20_6_823/_pdf/-char/en .

Egawa & Ikoma (1994, JJAP)의 별도 XPS 연구도 HF 후 다양한 용제 중 아세톤에서 산화 정도가 가장 크고 DI-water, 에탄올이 그 다음이었다고 보고했다. 화학적으로 다른 액상을 단순히 같은 물 함량 혹은 RH로 변환하는 방법의 한계를 보여준다. 전체 원문 수치와 용제별 정량 속도: not found. https://hero.epa.gov/reference/5452517/ .

### 4.2 서로 양립하지 않는 단순 순위, 미확인 교란변수

| 변수 | 근거와 반대 증거 | 엔진에서 금지할 일반화 |
|---|---|---|
| 결정면 | Raider (1975): 공기에서 (111)이 (100)보다 빠른 결과. Yasaka (1992): 순수 물에서 (100)이 (110)/(111)보다 빠른 결과. https://doi.org/10.1149/1.2134225 ; https://www.ieice.org/publications/search/summary.php?id=e75-c_7_764&lang=en&tbl=info_eng | 결정면 보정계수의 순위가 매질과 무관하다고 가정 금지. |
| 도핑 | Raider의 연구는 약 10^19 cm^-3 이상 도핑에서 공기 성장 증가를 보고. 매우 높은 도핑(~10^20 cm^-3) 시편의 초기 광학막 0.85–1.0 nm, ESCA 추정 산화막 0.2–0.4 nm. Yasaka의 순수 물에서는 heavily doped n이 p보다 빠르다. https://doi.org/10.1149/1.2134225 ; https://globals.ieice.org/en_transactions/electronics/10.1587/e75-c_7_764/_p | n/p라는 문자열만으로 보정 금지, 도핑 농도·측정법 구분. |
| 거칠기 | Niwano et al. (1994, JAP 76, 2157–2163) 초록은 미시 거칠기의 효과가 크지 않다는 해석. Henrion et al. (2002)은 준비에 따른 미세거칠기와 계면 상태 밀도에 강하게 의존한다고 보고. https://doi.org/10.1063/1.357627 ; https://doi.org/10.1016/S0169-4332(02)00923-6 | 직접 동일 거칠기 정의·준비법을 갖춘 복제 실패는 not found. 거칠기 단독의 범용 계수 또는 무관 선언 모두 보류. |
| 산소 종류 | Ikeda의 실온 원자 O에서는 H 종단에도 backbond 산화 가능. Miura의 공기 실험은 수분이 H 소실에 중요하다고 해석. https://doi.org/10.1016/S0169-4332(96)00170-5 ; https://doi.org/10.1063/1.362670 | 건조 분자 O2, 플라즈마 원자 O, 오존을 동일 pO2 모델로 계산 금지. |
| 온도 | Bashouti et al. (2012, PCCP) XPS 비교에서 H-terminated Si nanowire와 planar Si(100)의 활성화에너지는 200°C 미만 구간에서 다르고 200°C 이상에서는 유사해졌다고 보고. https://doi.org/10.1039/C2CP41709J | nanowire의 상수나 200°C 경계 자체를 실온 평판의 보편 물성으로 복사 금지. |
| 물의 형태 및 노출 순서 | Chen (2019) 및 Xiao (2020)의 흡착·접착 측정은 액상 물에서 노화된 표면과 공기에서 노화된 표면의 구조 차이를 보여준다. https://doi.org/10.1039/C9CP04776J ; https://doi.org/10.1021/acs.langmuir.0c00205 | 현재 RH 및 산화막 두께만으로 모든 노화 이력을 소거 금지. |

### 4.3 온도-습도 계수의 구조적 한계 (수학적 반증)

설계 가설을 다음과 같이 쓸 수 있다.

$$k(T,p_w,p_o)=k_{\rm ref}
\exp[-E_a/R(1/T-1/T_{\rm ref})]
(p_w/p_{w,\rm ref})^m (p_o/p_{o,\rm ref})^n$$

k_ref: s^-1, E_a: J/mol, R: J/(mol K), T와 T_ref: K, p_w와 p_o: 각각 수증기·산소 분압 Pa, m,n: 무차원 반응차수. RH를 분율 r_H로 정의할 때 p_w=r_H p_sat(T); p_sat(T)는 해당 온도의 물 포화증기압이다. 실제 센서값을 기준으로 압력과 온도를 통제해야 한다. 이 식은 일반적 경험적 후보이지 새로 찾은 실험 법칙이 아니다.

한 조건에서 k_ref 하나를 측정해도 E_a,m,n은 식별되지 않는다. 일정 RH에서 온도를 바꾸면 p_w도 변하므로 T와 p_w를 분리하지 않으면 겉보기 활성화에너지에 습도 효과가 섞일 수 있다. 이는 위 식의 로그를 취하면 즉시 드러나는 수학적 결과이다. p_o=0에서 n=0, 음의 n 등 경계 처리도 별도 정의해야 하며, 액상 DO를 기상 분압으로 무비판적으로 대입할 수 없다.

실온 HF-last planar Si에서 표면준비별로 독립 계측한 E_a, m,n 및 공분산, 같은 조건의 T 스윕 원시곡선: **not found**. Bashouti의 비교 결과는 온도와 형상이 반응 기구/유효 에너지에 영향을 미칠 수 있음을 보여주는 외삽 경고일 뿐이며, 이 함수의 보편 파라미터를 제공하지 않는다. https://doi.org/10.1039/C2CP41709J .

## 5. 공개 그림에서 실제 수치 반증: 공기에서 학습 → 다른 매질에서 실패

### 5.1 실험 원문과 독립성

Kubota & Kawai (2007, Journal of Photopolymer Science and Technology 20, 823–824), Fig. 2의 세 조건을 사용한다. 출판사의 공개 PDF 두 페이지를 화면으로 열어 Fig. 1의 준비 과정 및 Fig. 2의 마커·축을 확인하였다. 저자 원시 데이터가 아니라 이번 보고서에서 화면을 보고 약 0.01–0.05 nm 수준으로 읽은 근사 좌표이다. 점의 정확도가 소수 둘째 자리라는 뜻은 아니다. 그림에 오차막대는 존재하지만 그 정의, 시편별 원자료 및 반복수의 완전한 메타데이터는 확보하지 못했다. 출처: https://www.jstage.jst.go.jp/article/photopolymer/20/6/20_6_823/_pdf/-char/en ; https://doi.org/10.2494/photopolymer.20.823 .

| t (min) | 공기 (nm), 학습 | DI-water (nm), 평가 | 메탄올 (nm), 평가 |
|---:|---:|---:|---:|
| 0 | 0.44 | 0.34 | 0.65 |
| 30 | 0.75 | 0.85 | 0.70 |
| 60 | 1.08 | 1.05 | 0.62 |
| 120 | 1.05 | 1.08 | 0.68 |
| 300 | 1.02 | 1.35 | 0.64 |

특히 t=0에서 세 곡선의 시작점이 다르다. 이를 동일 두께로 강제하면 결과를 왜곡할 수 있다. 이번 계산에서는 각 환경의 0분 관측값만 초기상태 x0로 제공하고 그 이후 두께는 공기 적합에 사용하지 않는다. 0분 값을 주는 것은 출발 상태를 알려주는 것이므로 엄격한 '모든 다른 환경 데이터 블라인드'는 아니다. 논문을 읽어 매질 방향을 이미 알았기 때문에 사전등록 실험이라고 주장하지 않는다. 파라미터 수치 적합 자체에는 공기 이외의 미래값이 들어가지 않는다.

### 5.2 두 가지 환경 독립 후보 적합

3.4절의 포화 S와 로그 L을 사용한다. 공기 0분의 0.44 nm를 고정하고, 비가중 최소제곱으로 양의 계수를 추정한다. 각 환경 e에 대해 학습한 공기 함수를 그대로 이식한다.

$$\widehat x_e(t)=x_{e,0}+f(t;\widehat{\theta}_{air})$$

S의 추정치 B=0.621737 nm, tau_s=30.53555 min. L의 추정치 A=0.095856 nm, tau=0.339379 min. 두 수치는 아래 코드를 실제 실행한 결과이고 원 저자 보고 물성이 아니다.

| 모델 | 조건 | t=30 | t=60 | t=120 | t=300 | RMSE nm (N=4) | 최대 절대오차 nm |
|---|---|---:|---:|---:|---:|---:|---:|
| S | 공기 학습 | 0.829 | 0.975 | 1.050 | 1.062 | 0.069 | 0.105 |
| S | DI-water 평가 | 0.729 | 0.875 | 0.950 | 0.962 | 0.231 | 0.388 |
| S | 메탄올 평가 | 1.039 | 1.185 | 1.260 | 1.272 | 0.540 | 0.632 |
| L | 공기 학습 | 0.871 | 0.937 | 1.003 | 1.090 | 0.103 | 0.143 |
| L | DI-water 평가 | 0.771 | 0.837 | 0.903 | 0.990 | 0.231 | 0.360 |
| L | 메탄올 평가 | 1.081 | 1.147 | 1.213 | 1.300 | 0.534 | 0.660 |

RMSE는 각 조건에서 초기값을 제외한 4개 시점의 sqrt(sum((예측-관측)^2)/4)이며 단위 nm. 최대 절대오차 역시 4점 기준이다. 입력 관측은 Fig. 2 근사값, 나머지 숫자는 본 보고서의 수치 적합 및 전이 예측이다. 출처: https://www.jstage.jst.go.jp/article/photopolymer/20/6/20_6_823/_pdf/-char/en .

**검사 1: 두께 오차.** 공기에서 상대적으로 작은 잔차를 갖는 S도 외부 매질에서는 크게 빗나간다. 기존 일반 보고서의 탐색용 0.10 nm 기준은 산업 규격이 아니지만, 그 기준을 재사용하면 S와 L 모두 엄격한 최대오차 기준에서 공기 학습부터 완전 통과하지 못한다. 더 중요한 것은 다른 환경의 RMSE가 공기보다 커진다는 사실이다. 그래프 근사 오차를 감안하더라도 메탄올 끝점의 약 0.63–0.66 nm 과대예측을 같은 법칙으로 정당화하기 어렵다. 오차막대 정의 미확인 때문에 정식 p-value나 유의수준을 계산하지 않는다.

**검사 2: 분위기 방향.** 초기값이 다르므로 끝점 절대두께 비교만 하면 잘못 판단할 수 있다. 다음의 누적 순성장량과 차이를 계산한다.

$$\Delta x_e=x_e(300)-x_e(0),\qquad
D_{e,air}=\Delta x_e-\Delta x_{air}$$

| 조건 | 관측 순성장 nm | 관측 D(e,air) nm | S/L 예측 D(e,air) |
|---|---:|---:|---:|
| 공기 | 0.58 | 0 | 0 |
| DI-water | 1.01 | +0.43 | 0 |
| 메탄올 | -0.01 | -0.59 | 0 |

메탄올 -0.01 nm는 실제 막이 제거되었다는 증거가 아니라 Fig. 2 판독오차 내에서 순성장이 거의 없다는 관측이다. 공기 대비 메탄올의 성장 억제를 재현하지 못하는 환경 독립 모형을 기각한다. DI-water 끝점에는 비교적 큰 오차막대가 있으므로 +0.43 nm 차이를 통계적으로 유의하다고 주장하지 않는다. 원 저자가 보고한 방향과 그림의 명목값을 비교하는 스크리닝일 뿐이다.

**기각의 적용 범위:** 이번 계산은 공기에서 적합한 형태와 계수를 다른 액상에 그대로 적용한 가설만 기각한다. 기존 M0e가 별도 액상 모델을 요구한 취지와 일치하며, 공기 안에서의 M0e 또는 M1 전체를 이 계산 하나로 기각할 수 없다. 대신 시뮬레이터가 매질 미지의 경우 공기 곡선을 기본값으로 넣는 설계에 대한 명확한 실패 사례다. 동일 조건의 진정한 제3자 독립 복제 및 원시 데이터 기반 검증은 not found.

### 5.3 재현 코드 (직접 작성 및 실제 실행; Python + NumPy + SciPy)

~~~python
import numpy as np
from scipy.optimize import least_squares

# Manual approximate read-off, Kubota & Kawai 2007 Fig. 2.
# Not an author-supplied dataset.
# https://www.jstage.jst.go.jp/article/photopolymer/20/6/20_6_823/_pdf/-char/en
t = np.array([0, 30, 60, 120, 300.])
air = np.array([.44, .75, 1.08, 1.05, 1.02])
di = np.array([.34, .85, 1.05, 1.08, 1.35])
meth = np.array([.65, .70, .62, .68, .64])

def sat(p, t):
    B, tau = p
    return B * (-np.expm1(-t / tau))

def log(p, t):
    A, tau = p
    return A * np.log1p(t / tau)

for name, f in [('sat', sat), ('log', log)]:
    fit = least_squares(
        lambda p: f(p, t) - (air - air[0]),
        [0.6, 25.0],
        bounds=([0., .001], [10., 1e6])
    )
    p = fit.x
    print(name, p)
    for label, y in [('air', air), ('DI', di), ('methanol', meth)]:
        # Only initial thickness is supplied from held-out conditions.
        pred = y[0] + f(p, t)
        err = pred[1:] - y[1:]
        print(label, np.round(pred, 3),
              'rmse_nm', np.sqrt(np.mean(err**2)),
              'max_abs_nm', max(abs(err)),
              'endpoint_error_nm', err[-1])
        print('direction_difference_nm',
              (pred[-1] - pred[0]) - f(p, t)[-1],
              'observed', (y[-1] - y[0]) - (air[-1] - air[0]))
~~~

실험 한계: 수치 판독을 정밀 도구로 반복한 것이 아니며, 각 매질의 DO·잔류수분과 계측 시점의 공기 노출이 통제되었는지 원시 데이터로 재검증할 수 없었다. 모형 선택, 계수 초기값 및 최적화 경계는 이번 연구자가 정한 것이다. 이 코드의 수치 재현은 가능하지만, 독립 물성값과 데이터 불확실성을 갖춘 물리 인증은 아니다.

## 6. 한 개의 유효 노출시간이 노출 순서를 잊어버리는 문제

기존 M0e의 가설 u=∫g(e(t))dt, x=f(u)는 같은 누적 u를 가지는 모든 환경 이력을 같은 x로 압축한다. 이 접근은 환경이 성장 속도를 하나의 스칼라 g로만 바꾸고 동일한 상태 경로를 따라가게 한다는 가정 아래에서만 성립한다.

반례로 기존 두 단계 모델에서 k1,k2가 각 환경에서 독립적으로 달라질 수 있는 경우를 구성한다(다음 숫자는 검증된 물성값이 아닌 수학적 단위 시험의 인공 입력). 시간 단위 h, 환경 A: k1=1,k2=0 h^-1; 환경 B: k1=0,k2=1 h^-1; 각 1 h, h0=1,q0=0.

- A→B: A 후 h=e^-1,q=0. B 후 h=e^-1,q=(1-e^-1)^2≈0.3996.
- B→A: B 후 h=1,q=0. A 후 h=e^-1,q=0.

노출량과 총시간은 같고 최종 h마저 같지만 q는 다르다. 선형계의 구간 연산자가 일반적으로 교환되지 않는 예이다. 두 반응속도가 모든 환경에서 항상 같은 배수로 바뀌면 이 반례가 사라질 수 있다. 즉 유효 시계가 성립할 충분조건의 하나는 환경별 전체 상태 방정식이 같은 벡터장에 스칼라를 곱한 형태인 것이다. 원 논문의 두 상태와 습도별 계수 차이는 https://doi.org/10.1063/1.362670 . 이 인공 반례는 실제 웨이퍼에서 이런 크기의 순서효과가 측정됐다는 뜻은 아니다.

**새로운 직접 관측의 근거:** Chen et al. (2019)은 서로 다르게 노화시킨 HF 에칭 Si의 접촉각 약 0–83° 범위에서 RH별 물 흡착을 조사했다. 액상 물에서 산화된 표면이 완전 hydroxylated native oxide보다 더 큰 접촉각을 가졌는데도 습윤 공기에서 물을 더 많이 흡착하는 결과를 보고하였다. Xiao et al. (2020)은 물속 노화 표면의 나노 접착력이 최외층 접촉각과 수소결합만 사용하는 모형의 예측을 크게 넘었다고 보고했다. 젤과 비슷한 산화층 구조와 팽윤은 저자의 기구 설명이다. 이는 동일 x,h인 두 시편에서 미래 산화막 성장률이 다름을 정량 증명한 것은 아니지만, 단순 표면 분류·접촉각으로 과거 노출을 지워버리는 위험의 실험 근거다. https://doi.org/10.1039/C9CP04776J ; https://doi.org/10.1021/acs.langmuir.0c00205 .

A→B와 B→A의 실제 native oxide 두께-시간 및 hydride 동시 공개 데이터: not found. 공통 물리 엔진은 이 이력을 먼저 저장하고, 그 이력을 축약할 수 있다는 실험이 통과한 뒤에만 상태를 줄인다.

## 7. 대기가 무조건 품질에 나쁜가? — 후속 공정의 반대 방향과 영효과

### 7.1 직접 비교에서 반대 방향이 나타난 경우

PhiliDossian (1992, JES 139, 2956–2961)은 액상 HF/H2O 및 증기 HF/H2O 준비 후 공기 노출을 비교했다. 최대 10,000 min까지 세 가지 변화 구간을 보고하고, 증기 HF 준비의 표면이 더 높은 활동성을 보였다고 설명했다. 열산화 이후 산화막 두께·전하·접촉각은 시간에 대해 안정적인 결과를 보였다. 열산화 후 oxide charge와 접촉각에서는 준비법 간 차이가 검출되지 않았으며, 열산화 전에 공기 대기가 길어지면 더 낮은 oxide charge 값이 관측되었다고 보고한다. https://doi.org/10.1149/1.2069015 ; https://experts.azregents.edu/en/publications/the-activity-of-hfhsub2subo-treated-silicon-surfaces-in-ambient-a/ .

이를 '대기가 길어질수록 수율이 개선된다'로 바꾸면 또 다른 과잉 일반화다. charge의 부호, 분포, 제품 규격, 실제 수율 및 다른 신뢰성 지표의 수치는 전문에서 확인하지 못했으며 not found. 다만 모든 품질 지표에 동일한 증가형 페널티를 주는 가정은 이 결과만으로도 검토해야 한다.

반대 방향으로 Chin et al. (1998, IEEE EDL)은 in-situ HF-vapor 처리와 H2 bake를 결합해 native oxide를 제거한 뒤 박막 게이트 산화에서 누설 전류와 계면 품질을 개선했다고 보고했다. 이 결과는 특정 공정의 개선 근거이며 복합 처리이므로 자연산화막 두께 하나의 독립적인 인과효과나 DUV 레지스트 코팅의 효과로 환산할 수 없다. https://doi.org/10.1109/55.728901 ; https://ir.lib.nycu.edu.tw/bitstream/11536/31785/1/000076720600010.pdf .

### 7.2 품질 함수의 반증 규칙 (설계 제안)

$$Y_j=F_j(x,h,b,c_{\rm ads},w,r,\text{recipe}_j,\text{other inputs})+\epsilon_j$$

Y_j는 다음 공정 j의 직접 품질 지표. 예를 들어 두께 균일도 nm, 접착력 N, 전기적 누설 전류 A 또는 전류밀도 A/cm², 불량률(불량 제품 수/검사 대상 수, 무차원). 위 값은 각각 별도 실험으로 정의하며 서로 대체하지 않는다. F_j가 x에 대해 증가/감소하는지는 독립적으로 검증하고, 오히려 산화막이 있는 레시피가 정상일 때의 기준상태도 인정한다. 근거: https://doi.org/10.1149/1.2069015 ; https://doi.org/10.1109/55.728901 ; https://doi.org/10.1021/acs.langmuir.0c00205 .

특히 C2는 lithography의 resist adhesion을 배경으로 제시했지만 Fig. 2의 산화막과 Fig. 3의 sheet resistance를 측정한 연구이다. 실제 DUV 노광 수율 대 x의 보편 함수나 임계값을 직접 제공하지 않는다. https://doi.org/10.2494/photopolymer.20.823 . 따라서 게임의 clean→resist coat 흐름에 무조건적인 산화막 두께 기반 scrap 규칙이나 재세정 자동명령을 넣지 않는다. 공정별 허용 x,h, 산화막-결함 기울기, 메탄올 보관의 생산 적용 안전·적합성: not found. 메탄올 실험은 반례 데이터로만 사용한다.

## 8. 디스패치와 계측: 최소 상태보다 중요한 실패 상태 표현

다음은 기존 상태 스키마를 복제하는 것이 아니라, 회의적 검토에서 추가·강제할 항목이다. 실제 필드명은 설계 제안이며, 사용자가 승인한 데이터 모델이 아니다.

| 추가 또는 구분할 항목 | 단위/의미 | 누락 시 생기는 실패 |
|---|---|---|
| measurand_id, method_id, calibration_id, uncertainty, LOD | 등가막 정의, 기법 및 교정 버전, nm 또는 신호 단위 | XPS와 SE 두께 차이를 산화 반응으로 잘못 적합 |
| x_oxide, y_optical, coverage/oxidation_species, hydride_signal_kind | nm, nm, 면적 분율/피크 분율, 종별 IR 신호 정의 | 수소 종단 존재와 산화막 공존 표현 불가 |
| prep_route, rinse_water_class, drying_class, phase_history | 레시피·환경 이력 | 매질 전이, 서로 다른 초기값·흡착 구조 상실 |
| T_K, RH_fraction, pH2O_Pa, pO2_Pa, DO_mg_L, exposure chemistry, flow/agitation class | 구간마다 실제 알려진 환경; 모르는 값은 unknown | 기상과 액상을 같은 환경계수에 결합 |
| t_last_physical_event, t_sample, t_measurement_end, t_dispatch, t_planned_start, t_actual_start | 초, 단조 증가 물리 시각 또는 명시적 wall clock | 미래 시작시각이 이미 관측된 상태로 혼입; 이송 및 측정 중의 노화 누락 |
| profile_valid_domain, state_estimate_interval, known_missing, fallback_status | 적용 범위·불확실성·미지 입력·대체 계산 상태 | 미검증 모형을 정밀 물성처럼 반환 |

근거: C1의 오염·계측 편향 https://doi.org/10.1149/1.2134225 ; C2의 서로 다른 매질 https://doi.org/10.2494/photopolymer.20.823 ; C9/C10의 이력 및 구조 효과 https://doi.org/10.1039/C9CP04776J ; https://doi.org/10.1021/acs.langmuir.0c00205 . 시간 관리 방식 자체는 엔진 설계 제안이다.

디스패치 시 실제 측정/기록으로 알려진 상태와 아직 발생하지 않은 미래 노출을 구분한다. 시간 구간의 경계조건이 빠졌을 때는 0% RH, 0 성장률, 기존 평균 RH 등의 대체값을 참값으로 저장하지 않는다. 해당 레시피에서 교정된 구간과 불확실도만 조건부로 사용하고, 근거가 없으면 예측 보류 또는 명시적 민감도 시나리오로 보낸다.

재세정은 측정된 새 표면 준비 상태의 변화이며 x,h 및 오염값이 모두 자동으로 0/1로 리셋된다는 전제가 아니다. clean Boolean은 작업 이력 또는 관리 상태만 나타내고 물리 상태는 별개로 보존한다. 반증 근거: https://doi.org/10.1149/1.2134225 ; https://doi.org/10.1063/1.362670 .

**검증되지 않은 경우의 fallback:** 시간과 환경 이력은 계속 축적하되 x의 정량 추정은 unknown/unsupported로 표시한다. 승인된 물리 상태 범위가 있다면 x_low,x_high를 보존할 수 있으나 계측 불확실도와 모델 구조 불확실도를 분리한다. 디스패치 판단에는 별도로 승인된 보관 제한이 있는 경우에만 적용한다. 건조 보관 조건에서 계측으로 영효과가 확인된 경우 정해진 검증 시간 동안 constant 상태 후보를 유지하는 것도 허용한다. 영구적으로 깨끗하다는 선언은 아니다.

## 9. 공개 자료 및 독립 실험의 결손 목록

| 자료 | 확보한 내용 | 없는 것 / 사용 제한 |
|---|---|---|
| Kubota & Kawai (2007) | Fig. 1 준비, Fig. 2 공기/DI-water/메탄올 두께–시간, Fig. 3 저항–시간. 두 쪽 화면 확인. https://www.jstage.jst.go.jp/article/photopolymer/20/6/20_6_823/_pdf/-char/en | 원시 CSV, 시편별 반복치·오차막대 정의, 원 저자 코드: not found |
| Raider et al. (1975) | 원 논문 텍스트, Fig. 4 설명, Table III 계측 비교, 정체/교반 물과 암/UV 관측. https://ptacts.uspto.gov/ptacts/public-informations/petitions/1557765/download-documents?artifactId=QoPiMudr35xIXRccCqmQzjvMwuB8-Q82buOHh3iSEJS4oZVH8dEAXjI | PDF 화면 캡처 실패, 각 시편의 원시 스펙트럼·좌표: not found |
| Downes (2001) 및 CCQM (2004/2008/2009) | 계측법 비교 표 및 정량 불확실도, 열산화 표준 비교. https://eprintspublications.npl.co.uk/1944/1/CMAM64.pdf ; https://doi.org/10.1002/sia.1909 ; https://eprintspublications.npl.co.uk/4204/ ; https://eprintspublications.npl.co.uk/4360/ | 이 자료는 노화 동역학 시계열이 아님. 같은 조건의 sub-nm native oxide 시간별 기관 비교는 not found |
| Miura (1996) | 저자 공개 본문, Fig. 9–10 설명과 적합 실패 부분. https://www.researchgate.net/publication/224486407_Kinetics_of_oxidation_on_hydrogen-terminated_Si100_and_111_surfaces_stored_in_air | 대학 PDF 직접 접근 제한; 원시 hydride·두께 paired CSV 및 저자 코드: not found |
| Chen (2019), Xiao (2020) | 공식 초록, Chen의 SI 링크, Xiao의 공개 SI 항목 안내(접촉각/XPS/ATR-IR/AFM 등). https://doi.org/10.1039/C9CP04776J ; https://doi.org/10.1021/acs.langmuir.0c00205 | Chen SI 직접 요청 404, Xiao 전문 403. 실제 SI 원시 파일과 연속 산화막 시간표: not found |
| PhiliDossian (1992) | 저자 소속기관의 공식 초록, 대기와 oxide charge의 반대 방향 및 후속 영효과. https://doi.org/10.1149/1.2069015 | 제품별 전하의 절대 수치, 결함률 함수, 독립 재현 자료: not found |

추가 미확보: 조건별 독립 E_a/반응차수, 산화막 상태변수의 공동 확률분포, 실제 FOUP 내 수분·산소의 구간 기록과 웨이퍼 단위 thickness-time 쌍, 물→공기와 공기→물의 노출 순서 검증, 레시피별 온도 스윕의 원시 관측, GitHub/Zenodo/figshare 등에 있는 저자 공개 원시 데이터+재현 코드, DUV 코팅의 실제 수율·접착력과 x,h의 정량 함수: **not found**. 공개 그래프가 있다는 사실과 독립 계측을 확보했다는 사실을 혼동하지 않는다.

## 10. 다음 연구 루프에 필요한 기각 중심 판정 계약

### 10.1 경쟁 가설과 실험 분리

아래는 실험 설계 제안이며 문헌에서 확인된 범용 허용값이 아니다. 설계 근거: 초기 광학막과 XPS 차이 https://doi.org/10.1149/1.2134225 ; 습도별 H/oxide 곡선 및 저노출 실패 https://doi.org/10.1063/1.362670 ; 매질 전이 실패 https://doi.org/10.2494/photopolymer.20.823 ; 이력 효과 https://doi.org/10.1039/C9CP04776J .

| 검증 팔 | 학습에 쓰지 않을 시험 | 기각 조건 |
|---|---|---|
| Mnull: 일정 x 또는 검출한계 내 유지 | 충분히 긴 습윤 공기, 독립 H 종단 변화 | 불확실도를 넘어서는 변화 또는 실제 다음 공정 차이를 놓침 |
| M0/L: 로그 | 초기 짧은 구간, 장시간 근포화, 다른 RH | 명시적 시간 범위에서 크기·성장 방향 위반 |
| MS: 지수 포화 | 높은 RH 또는 장시간의 2차 성장 구간 | 검증된 이후 성장/상한 초과를 막아버림 |
| M0e: 유효 노출시간 | 같은 누적 노출의 A→B와 B→A | 환경의 순서효과가 검출 한계를 넘고 모형은 동일하다고 예측 |
| M1: 순차 H→산화 | 초기 동시 H/backbond 관측, RH 40% 또는 다른 결정면 | 서로 다른 hydride 종을 혼동, q의 의미가 무너짐 또는 두께/FTIR 예측 실패 |
| MB: 평행 backbond 후보 | 학습 외 hydride 신호, 건조와 습윤 분위기 | 추가 자유도가 있어도 외부 예측 개선 없음 또는 물리량 불일치 |
| 후속공정 품질 연결 | 해당 제품·실제 레시피의 동일 조건 두께별 비교 | 측정된 성능의 방향 또는 실용 허용차 위반 |

Mnull을 반드시 둔다. 영효과 데이터에서 복잡한 모델의 작은 수치 성장률을 유의한 물리라고 선언하는 오류를 막기 위해서다. 조건별 독립 측정 오차 및 downstream 허용 기준은 아직 미확정이므로 기각/채택 외에 미판정 상태가 필요하다.

### 10.2 독립 홀드아웃 및 계측 불확실성

공기 한 조건에서 모형 형태와 파라미터를 적합한 후 **전체 환경 그룹을 동결 홀드아웃**으로 분리한다. 가능한 독립 시험은 새 로트, 새 날짜, 독립 측정법, 새 RH 또는 산소 분압, 온도 조건, 액상/기상 전환 이력이다. 시간점 무작위 분할은 같은 시편의 시계열 정보가 들어갈 수 있어 이번 목적의 외부 검증 대체물이 아니다. 모델 선택에 홀드아웃을 사용했으면 다시 별도의 외부 테스트를 둔다.

측정 오차를 고려한 잔차(설계 정의):

$$e_i=\hat x_i-y_i,\quad {\rm RMSE}=\sqrt{\sum_{i=1}^{N}e_i^2/N},\quad
{\rm Bias}=\sum_i e_i/N$$

N: 평가 조건의 실제 측정점 수, 각 잔차는 nm. 같은 wafer에서 여러 번 측정하면 독립 wafer 수와 N을 분리 보고한다. 분산 추정치가 있는 경우, 독립 예측오차·측정오차의 단순 가정을 두면

$$z_i=\frac{\hat x_i-y_i}{\sqrt{\sigma_{{\rm pred},i}^2+\sigma_{{\rm meas},i}^2}}$$

이며 공통 교정오차나 예측-측정 상관이 있으면 공분산 항을 포함해 분모를 수정한다. z는 무차원. 불확실성 없는 자료로 z를 계산한 척하지 않는다. 불확실성 자체가 큰 모델이 쉽게 통과하지 않도록 별도 제품 공차 epsilon_product(nm) 및 최대 허용 예측구간 폭을 설정한다. 공차 값은 생산 계측에서 결정: not found. 계측 보정 필요성의 근거는 https://doi.org/10.1002/sia.1909 ; https://eprintspublications.npl.co.uk/4360/ .

환경 효과의 방향은 x의 초기차를 제외하고 비교한다.

$$D=(x_A(t)-x_A(0))-(x_B(t)-x_B(0))$$

$$u_D^2=\mathbf c^T\Sigma \mathbf c,\qquad \mathbf c=(1,-1,-1,1)^T$$

Sigma는 순서 [x_A(t),x_A(0),x_B(t),x_B(0)]의 관측 공분산 행렬(nm²), u_D는 nm. 동일한 관측법과 계측 교정인 경우에도 공통 오프셋·상관을 반영한다. 사전 지정한 검출 한계와 실용적 차이 문턱을 넘으면 관측과 예측의 부호 일치 및 효과량 공차를 요구한다. 차이가 불확실도 이내이면 방향 미판정이다. 유의하지 않은 결과를 효과 없음으로 확정하지 않는다.

다음 중 하나면 해당 프로파일을 기각: (a) 제품 허용오차 또는 사전등록된 스크리닝 공차 위반, (b) 검출 가능한 환경 의존 방향을 반대로 또는 0으로 예측, (c) 주장한 hydride/coverage 등 별도 관측의 실패, (d) 단계 경계 밖에서 상태를 강제로 clamp하여 실패를 숨김. (e) 범위 밖 또는 원시 계측 부족이면 기각과 구분한 unsupported/미판정. 합격한 경우에도 검증된 조건 밖으로 외삽하지 않는다.

### 10.3 공통 엔진에서 물리 수식과 수치 실행의 분리 검증

이 항목은 소프트웨어 계약이다. 구간 경계가 바뀌지 않을 때 tick 분할 및 save/restore로 인한 수치 차이가 없어야 한다는 단위 시험을 먼저 수행한다. 그러나 이 불변식은 물리 정답을 보증하지 않는다. 정확히 적분한 잘못된 물리식도 틀릴 수 있다.

| 소프트웨어 실패 테스트 | 기대 판정 |
|---|---|
| H-rich이면서 산화된 hydride의 관측 또는 backbond 산화 상태를 입력 | 모델이 지원하지 않으면 unsupported; h+q>1을 무조건 1로 잘라 숨기지 않음 |
| HF 종료부터 건조까지 시간 미기록 | clean timestamp만으로 x0=0 확정 금지 |
| 30 s 단위 변경, 동일 노출의 연속/분할 및 checkpoint | 수치 동일성 확인; 물리 검증 판정은 별도 유지 |
| 물→공기·공기→물, 같은 누적 dose | 물리적으로 같은지 독립 시험 전에는 원 이력 보존 |
| 측정기 또는 교정 버전 변경 | 상태 비교 기준 변경 알림, 무교정 값의 직접 합산 금지 |
| 실험 결과가 영효과 또는 방향 미판정 | 성장량·신뢰도 구간 및 미판정으로 표현; 제조 품질 페널티 자동 증가 금지 |
| 다음 공정이 표면을 다시 변화시킴 | 그 공정에서 검증된 전이 함수로 처리; 이전 노화의 수율 페널티 이중 계산 금지 |

## 11. 조사 한계·결정 기록

- 기존 파일의 일반 조사와 중복하지 않도록 새 출처를 우선했으며, 세 시드 및 기존 모델은 반증과 범위 확인에만 사용했다.
- Kubota & Kawai 원문 2쪽은 화면을 직접 확인하고 새로운 공기 학습→액상 평가 계산을 수행했다. Raider와 Downes는 원문 텍스트·표를 확인했지만 PDF 화면 요청이 실패했다. 그 밖의 여러 연구는 공식 초록 범위의 주장만 사용했다. 특히 출판사 403/429, 부록 404가 있었다.
- 원 논문의 동일조건 실험을 독립 기관에서 다시 수행한 공식 replication failure: not found. 서로 다른 조건에서의 반대 결과를 같은 조건의 재현 실패라고 부르지 않았다. 관측기의 비교 실패는 조건과 계측 대상을 명시했다.
- 적합 코드와 결과는 실제 실행했으나 원시 측정값이 없어서 그래프 수동 근사 및 비가중 피팅을 사용했다. 매질과 결론을 이미 알고 있었으므로 사전 블라인드 실험이 아니다. 실제 반도체 제품이나 공통 물리 엔진 코드는 실행·수정하지 않았다.
- 경쟁 모형의 추가 상태, 관측 방정식, 환경 전이 금지, 기각 테스트, 제품 공차의 별도 관리 등은 연구자 제안으로서 사용자의 승인을 받지 않았다. 원 자료에 없는 물성값은 임의로 채우지 않았다.
- 이번 반대 시각의 판정은 **시간 이력 구조 유지, 계측-물리 상태 분리 채택 제안, M1 및 M0e의 적용 범위 축소, 환경 전이·계측 검증 없는 운영 모델 보류, 품질 페널티 자동 단조화 기각**이다.

## 12. 이 관점에서 우리 사례에 바뀌는 결정 → 출처 (최종)

| 우리 사례에서 바꿀 것 | 판정 | 지원 근거 URL |
|---|---|---|
| clean Boolean 대신 물리 시각·초기 준비·노출 이력을 유지하되 미지 상태 허용 | 채택 제안 | https://doi.org/10.1149/1.2134225 ; https://doi.org/10.1063/1.362670 |
| SE/XPS/흡착물 관측을 분리하고 초기 두께에 LOD·교정 정보 포함 | 채택 제안 | https://doi.org/10.1149/1.2134225 ; https://eprintspublications.npl.co.uk/1944/1/CMAM64.pdf ; https://doi.org/10.1002/sia.1909 |
| h를 전체 수소 종단으로 무조건 해석하지 않고 산화 hydride/backbond 경쟁 가설 검사 | M1 적용 범위 제한 | https://doi.org/10.1063/1.362670 ; https://doi.org/10.1016/S0169-4332(96)00170-5 ; https://doi.org/10.1016/S0022-3093(97)00180-4 |
| 공기 계수의 액상 전이 금지, 정체 DI-water/교반/용제 별도 처리 | 환경 독립 전이 기각 | https://doi.org/10.1149/1.2134225 ; https://doi.org/10.2494/photopolymer.20.823 ; https://hero.epa.gov/reference/5452517/ |
| 로그/포화 적합을 기구 확인으로 기록하지 말고 반응계수 독립 측정 | 물성 승격 보류 | https://doi.org/10.1063/1.362670 ; https://research.ibm.com/publications/on-the-mott-cabrera-oxidation-rate-equation-and-the-inverse-logarithmic-law |
| 형상·온도 범위·결정면을 모델 키로, 타 조건 상수 복사 금지 | 범위 제한 | https://doi.org/10.1039/C2CP41709J ; https://doi.org/10.1016/S0169-4332(96)00165-1 |
| 액상 노화 이력을 삭제하지 않고 순서 교환 실험 후 유효 시계 채택 여부 결정 | 추가 검증 | https://doi.org/10.1039/C9CP04776J ; https://doi.org/10.1021/acs.langmuir.0c00205 |
| 대기시간 단독 불량 페널티 금지, 실제 다음 공정별 품질 함수 검증 | 제품 연결 보류 | https://doi.org/10.1149/1.2069015 ; https://doi.org/10.1109/55.728901 ; https://doi.org/10.2494/photopolymer.20.823 |
| 그래프 기반 코드 재현과 독립 실측 검증을 별도 상태로 기록 | 공기→액상 수치 반증 추가 | https://www.jstage.jst.go.jp/article/photopolymer/20/6/20_6_823/_pdf/-char/en |
| 공차·검출한계·환경 방향·영효과를 사전등록, 실패와 미판정을 분리 | 검증 계약 강화 | https://eprintspublications.npl.co.uk/4360/ ; https://doi.org/10.1002/sia.1909 ; https://doi.org/10.2494/photopolymer.20.823 |
