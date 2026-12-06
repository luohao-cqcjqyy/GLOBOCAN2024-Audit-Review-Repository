# 统计核验报告（全部数值由 analysis_master_v3.csv 重算）

生成脚本：`recompute_verification.py`；日期：2026-12-04。

## 1. 关键 p 值复核（问题 1）

- 极高 HDI 层 P1：n=62, ρ=0.877626, Spearman p=8.02813e-21 = **8.03×10⁻²¹**。
- 结论：稿件摘要与 3.3 节的 8.03×10⁻²¹ 一致；修订意见所称“摘要为 8.03×10⁻²”与文件实际内容不符，无需修改该数值。

## 2. 全部主检验与探索性配对核验（问题 2、8）

| Pair | n | rho | 95%CI | beta | SE | beta 95%CI | p | q | FDR |
|---|---:|---:|---|---:|---:|---|---:|---:|---|
| P1 Mesothelioma – GBD asbestos SEV | 177 | 0.620 | 0.496–0.732 | 0.1427 | 0.0173 | 0.1088–0.1767 | 1.84e-16 | 1.66e-15 | Yes |
| P2 Kaposi sarcoma – KSHV/HHV8 PAF | 184 | 0.973 | 0.960–0.979 | 0.3824 | 0.0829 | 0.2199–0.5449 | 3.98e-06 | 1.43e-05 | Yes |
| P3 Nasopharynx – EBV PAF | 184 | 0.684 | 0.593–0.757 | 0.6220 | 0.0642 | 0.4962–0.7478 | 3.37e-22 | 6.07e-21 | Yes |
| P4 Vulva – HPV PAF | 184 | 0.028 | -0.127–0.181 | 0.0742 | 0.0143 | 0.0462–0.1022 | 2.11e-07 | 9.48e-07 | Yes |
| P4 Vagina – HPV PAF | 184 | 0.271 | 0.129–0.411 | 0.0408 | 0.0129 | 0.0155–0.0660 | 0.00157 | 0.00353 | Yes |
| P4 Penis – HPV PAF | 184 | 0.044 | -0.110–0.200 | 0.1153 | 0.0188 | 0.0784–0.1522 | 9.21e-10 | 5.53e-09 | Yes |
| P6 Hodgkin lymphoma – EBV PAF | 184 | -0.032 | -0.192–0.133 | 0.1333 | 0.0747 | -0.0130–0.2797 | 0.0742 | 0.133 | No |
| P2 Kaposi sarcoma – HIV prevalence | 142 | 0.404 | 0.231–0.551 | 0.1828 | 0.0477 | 0.0894–0.2763 | 0.000126 | 0.000324 | Yes |
| P3 Nasopharynx – smoking | 158 | 0.122 | -0.029–0.272 | 0.0245 | 0.0093 | 0.0063–0.0428 | 0.00841 | 0.0168 | Yes |
| P4 Vulva – smoking | 158 | 0.043 | -0.104–0.182 | -0.0075 | 0.0107 | -0.0286–0.0135 | 0.483 | 0.511 | No |
| P4 Vagina – smoking | 158 | -0.206 | -0.365–-0.038 | -0.0078 | 0.0070 | -0.0215–0.0059 | 0.263 | 0.351 | No |
| P4 Penis – smoking | 158 | 0.037 | -0.128–0.190 | 0.0135 | 0.0125 | -0.0110–0.0380 | 0.281 | 0.351 | No |
| P5 Multiple myeloma – obesity | 179 | 0.355 | 0.219–0.475 | 0.0064 | 0.0048 | -0.0030–0.0158 | 0.18 | 0.27 | No |
| P5 Multiple myeloma – diabetes | 179 | 0.166 | 0.007–0.314 | 0.0104 | 0.0103 | -0.0098–0.0307 | 0.312 | 0.351 | No |
| P5 Multiple myeloma – physical inactivity | 178 | 0.282 | 0.149–0.409 | 0.0034 | 0.0033 | -0.0030–0.0098 | 0.302 | 0.351 | No |
| P6 Hodgkin lymphoma – HIV prevalence | 142 | -0.473 | -0.583–-0.345 | -0.0086 | 0.0171 | -0.0420–0.0249 | 0.616 | 0.616 | No |
| P7 Gallbladder – obesity | 179 | 0.205 | 0.046–0.353 | 0.0092 | 0.0069 | -0.0042–0.0227 | 0.179 | 0.27 | No |
| P7 Gallbladder – diabetes | 179 | 0.325 | 0.192–0.448 | 0.0425 | 0.0100 | 0.0229–0.0621 | 2.2e-05 | 6.59e-05 | Yes |
| P4 Vulva – HPV vaccination (exploratory) | 121 | 0.116 | -0.063–0.286 | 0.0048 | 0.0027 | -0.0004–0.0101 | 0.073 | — | No |
| P8 Melanoma – NASA CERES UVI (exploratory) | 180 | -0.615 | -0.705–-0.505 | -1.4264 | 0.1965 | -1.8116–-1.0412 | 3.93e-13 | — | No |

BH-FDR 家族恰为 18 个 primary pairs（含 6 个 PAF 一致性行）；2 个探索性配对不入家族。

## 3. HDI 分层 n、ρ、p（问题 7）

| Pair | Stratum | n | rho | p |
|---|---|---:|---:|---:|
| P1 Mesothelioma – GBD asbestos SEV | Low | 33 | -0.066 | 0.717 |
| P1 Mesothelioma – GBD asbestos SEV | Medium | 37 | 0.064 | 0.705 |
| P1 Mesothelioma – GBD asbestos SEV | High | 42 | 0.177 | 0.263 |
| P1 Mesothelioma – GBD asbestos SEV | Very high | 62 | 0.878 | 8.03e-21 |
| P2 Kaposi sarcoma – KSHV/HHV8 PAF | Low | 33 | 0.985 | 2.81e-25 |
| P2 Kaposi sarcoma – KSHV/HHV8 PAF | Medium | 38 | 0.963 | 5.32e-22 |
| P2 Kaposi sarcoma – KSHV/HHV8 PAF | High | 42 | 0.972 | 9.13e-27 |
| P2 Kaposi sarcoma – KSHV/HHV8 PAF | Very high | 62 | 0.942 | 4.44e-30 |
| P3 Nasopharynx – EBV PAF | Low | 33 | 0.804 | 1.75e-08 |
| P3 Nasopharynx – EBV PAF | Medium | 38 | 0.736 | 1.41e-07 |
| P3 Nasopharynx – EBV PAF | High | 42 | 0.662 | 1.84e-06 |
| P3 Nasopharynx – EBV PAF | Very high | 62 | 0.650 | 1.08e-08 |
| P4 Vulva – HPV PAF | Low | 33 | 0.155 | 0.39 |
| P4 Vulva – HPV PAF | Medium | 38 | 0.535 | 0.000534 |
| P4 Vulva – HPV PAF | High | 42 | 0.019 | 0.905 |
| P4 Vulva – HPV PAF | Very high | 62 | -0.153 | 0.236 |
| P4 Vagina – HPV PAF | Low | 33 | 0.016 | 0.928 |
| P4 Vagina – HPV PAF | Medium | 38 | 0.282 | 0.0869 |
| P4 Vagina – HPV PAF | High | 42 | 0.145 | 0.359 |
| P4 Vagina – HPV PAF | Very high | 62 | 0.311 | 0.0138 |
| P4 Penis – HPV PAF | Low | 33 | 0.499 | 0.00309 |
| P4 Penis – HPV PAF | Medium | 38 | 0.203 | 0.221 |
| P4 Penis – HPV PAF | High | 42 | 0.294 | 0.0586 |
| P4 Penis – HPV PAF | Very high | 62 | 0.291 | 0.0218 |
| P6 Hodgkin lymphoma – EBV PAF | Low | 33 | 0.772 | 1.47e-07 |
| P6 Hodgkin lymphoma – EBV PAF | Medium | 38 | 0.119 | 0.475 |
| P6 Hodgkin lymphoma – EBV PAF | High | 42 | 0.373 | 0.015 |
| P6 Hodgkin lymphoma – EBV PAF | Very high | 62 | 0.002 | 0.986 |
| P2 Kaposi sarcoma – HIV prevalence | Low | 32 | 0.521 | 0.00222 |
| P2 Kaposi sarcoma – HIV prevalence | Medium | 31 | 0.577 | 0.000674 |
| P2 Kaposi sarcoma – HIV prevalence | High | 34 | 0.188 | 0.287 |
| P2 Kaposi sarcoma – HIV prevalence | Very high | 45 | 0.067 | 0.663 |
| P3 Nasopharynx – smoking | Low | 25 | -0.403 | 0.0456 |
| P3 Nasopharynx – smoking | Medium | 30 | 0.310 | 0.0956 |
| P3 Nasopharynx – smoking | High | 42 | 0.290 | 0.0629 |
| P3 Nasopharynx – smoking | Very high | 60 | 0.092 | 0.484 |
| P4 Vulva – smoking | Low | 25 | 0.080 | 0.702 |
| P4 Vulva – smoking | Medium | 30 | -0.257 | 0.17 |
| P4 Vulva – smoking | High | 42 | 0.070 | 0.657 |
| P4 Vulva – smoking | Very high | 60 | 0.117 | 0.373 |
| P4 Vagina – smoking | Low | 25 | -0.149 | 0.476 |
| P4 Vagina – smoking | Medium | 30 | -0.250 | 0.183 |
| P4 Vagina – smoking | High | 42 | 0.151 | 0.341 |
| P4 Vagina – smoking | Very high | 60 | -0.057 | 0.667 |
| P4 Penis – smoking | Low | 25 | 0.138 | 0.511 |
| P4 Penis – smoking | Medium | 30 | -0.197 | 0.297 |
| P4 Penis – smoking | High | 42 | -0.197 | 0.21 |
| P4 Penis – smoking | Very high | 60 | 0.276 | 0.0325 |
| P5 Multiple myeloma – obesity | Low | 33 | 0.134 | 0.458 |
| P5 Multiple myeloma – obesity | Medium | 38 | 0.083 | 0.619 |
| P5 Multiple myeloma – obesity | High | 43 | 0.080 | 0.609 |
| P5 Multiple myeloma – obesity | Very high | 62 | -0.069 | 0.594 |
| P5 Multiple myeloma – diabetes | Low | 33 | 0.011 | 0.95 |
| P5 Multiple myeloma – diabetes | Medium | 38 | -0.016 | 0.923 |
| P5 Multiple myeloma – diabetes | High | 43 | 0.289 | 0.0598 |
| P5 Multiple myeloma – diabetes | Very high | 62 | -0.317 | 0.0121 |
| P5 Multiple myeloma – physical inactivity | Low | 33 | -0.007 | 0.968 |
| P5 Multiple myeloma – physical inactivity | Medium | 38 | 0.298 | 0.0694 |
| P5 Multiple myeloma – physical inactivity | High | 43 | 0.272 | 0.0782 |
| P5 Multiple myeloma – physical inactivity | Very high | 62 | -0.286 | 0.0244 |
| P6 Hodgkin lymphoma – HIV prevalence | Low | 32 | -0.141 | 0.441 |
| P6 Hodgkin lymphoma – HIV prevalence | Medium | 31 | 0.012 | 0.947 |
| P6 Hodgkin lymphoma – HIV prevalence | High | 34 | -0.283 | 0.105 |
| P6 Hodgkin lymphoma – HIV prevalence | Very high | 45 | -0.197 | 0.195 |
| P7 Gallbladder – obesity | Low | 33 | 0.065 | 0.718 |
| P7 Gallbladder – obesity | Medium | 38 | -0.004 | 0.98 |
| P7 Gallbladder – obesity | High | 43 | 0.036 | 0.818 |
| P7 Gallbladder – obesity | Very high | 62 | 0.153 | 0.234 |
| P7 Gallbladder – diabetes | Low | 33 | 0.399 | 0.0215 |
| P7 Gallbladder – diabetes | Medium | 38 | 0.299 | 0.0681 |
| P7 Gallbladder – diabetes | High | 43 | 0.152 | 0.332 |
| P7 Gallbladder – diabetes | Very high | 62 | 0.313 | 0.0133 |
| P4 Vulva – HPV vaccination (exploratory) | Low | 16 | 0.398 | 0.127 |
| P4 Vulva – HPV vaccination (exploratory) | Medium | 21 | 0.106 | 0.646 |
| P4 Vulva – HPV vaccination (exploratory) | High | 30 | 0.037 | 0.848 |
| P4 Vulva – HPV vaccination (exploratory) | Very high | 54 | 0.104 | 0.454 |
| P8 Melanoma – NASA CERES UVI (exploratory) | Low | 33 | -0.219 | 0.221 |
| P8 Melanoma – NASA CERES UVI (exploratory) | Medium | 38 | -0.087 | 0.604 |
| P8 Melanoma – NASA CERES UVI (exploratory) | High | 42 | -0.520 | 0.000417 |
| P8 Melanoma – NASA CERES UVI (exploratory) | Very high | 62 | -0.666 | 3.45e-09 |

## 4. 极高 HDI 层内控制 HDI 的偏相关（问题 10）

- 基于秩的 Spearman 偏相关（控制 hdi_value）：n=62, ρ_partial=0.750, p=3.44e-12。
- 未控制时 ρ=0.878。

## 5. HIV–Kaposi 低/中 HDI 层杠杆敏感性（问题 9）

- HIV 患病率最高 5 国：SWZ, LSO, BWA, ZAF, MOZ；最高 10%（n=15）。
- 原始：Low：n=32, ρ=0.521, p=0.00222；Medium：n=31, ρ=0.577, p=0.000674。
- 剔除 top 5：Low：n=30, ρ=0.443, p=0.0143；Medium：n=30, ρ=0.553, p=0.00152。
- 剔除 top 10%：Low：n=28, ρ=0.344, p=0.0731；Medium：n=22, ρ=0.129, p=0.567。

## 6. 间皮瘤 ASIR 零值与 tie 处理（问题 11）

- 有间皮瘤 ASIR 的国家 n=186；ASIR=0 的国家 52 (28.0%)；回归仅纳入 ASIR>0 的 n=134。
- Low HDI：n=33, ASIR=0 者 15 (45.5%)。
- Medium HDI：n=38, ASIR=0 者 20 (52.6%)。
- High HDI：n=43, ASIR=0 者 8 (18.6%)。
- Very high HDI：n=62, ASIR=0 者 4 (6.5%)。
- Spearman 对并列值使用平均秩，零值因此作为并列最低秩进入相关分析；分层 ρ 不受零值删除影响。

## 7. UN Comtrade 净进口筛选的代表性（问题 5）

- 2000 年有净进口记录的国家 n=93；净进口>0 者 n=93；≤0 者 n=0。

- 敏感性样本同时要求净进口>0 且间皮瘤 ASIR>0，条件筛选会系统性排除净进口≤0（含转口/再出口）国家，代表出口型或未报告贸易的国家，因此 n=72 不能视为全球无偏样本。

