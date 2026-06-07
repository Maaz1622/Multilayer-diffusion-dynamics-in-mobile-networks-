# Results — Multi-Layer Diffusion Dynamics in Mobile Networks

**Author:** Muhammad Mahaz Khan · Master's Student in Applied Physics, University of Bologna
**Data:** SocioPatterns High School 2013 dataset (Lycée Thiers, Marseille)

This file contains the actual computed outputs, tables, and charts produced by running
[`notebooks/MultiLayer_Diffusion_Analysis.ipynb`](../notebooks/MultiLayer_Diffusion_Analysis.ipynb)
against the raw data in [`data/`](../data/). Every number and figure below was generated
by executing the notebook end-to-end — nothing here is hand-typed or estimated.

---

## 1. Data Summary

| Source file | Content | Size |
|---|---|---|
| `HighSchool2013_proximity_net_csv.gz` | Face-to-face contact events (20s resolution) | 188,508 events |
| `HighSchool2013_friendship_network_csv.gz` | Self-reported directed friendship ties | 668 directed ties |
| `HighSchool2013_facebook_known_pairs_csv.gz` | Facebook-friend pairs | 4,515 pairs |
| `HighSchool2013_contactdiaries_network_csv.gz` | Contact diary entries | — |

- 327 unique students across 9 classes (2BIO1–3, MP, MP\*1, MP\*2, PC, PC\*, PSI\*)
- Measurement window: **101.0 hours** over the school week of Dec 2–6, 2013

---

## 2. Contact vs. Friendship Network — Structural Metrics

| Metric | Contact Network | Friendship Network |
|---|---:|---:|
| Nodes | 327 | 134 |
| Edges | 5,818 | 406 |
| Density | 0.1092 | 0.0456 |
| Avg. Degree | 35.58 | 6.06 |
| Max Degree | 87 | 17 |
| Clustering Coefficient | 0.5035 | 0.5383 |
| Transitivity | 0.4444 | 0.4754 |
| Diameter (GCC) | 4 | 10 |
| Avg. Path Length (GCC) | 2.16 | 4.02 |
| GCC fraction | — | 95.5% |
| Modularity | 0.6491 | 0.6644 |

### Figure 1 — Degree Distributions
![Degree distributions](figures/fig01_degree_distributions.png)

### Figure 2 — Log-Log Degree Distribution
![Log-log degree](figures/fig02_loglog_degree.png)

### Figure 3 — Class Structure
![Class structure](figures/fig03_class_structure.png)

---

## 3. Centrality Analysis

**Table 1 — Top-5 Contact Network nodes by betweenness centrality**

| Student ID | Degree C. | Betweenness C. | Closeness C. | Eigenvector C. |
|---|---:|---:|---:|---:|
| 1518 | 0.2577 | 0.0302 | 0.5670 | 0.1113 |
| 106 | 0.2669 | 0.0263 | 0.5497 | 0.1259 |
| 1332 | 0.2362 | 0.0255 | 0.5601 | 0.0975 |
| 605 | 0.2209 | 0.0214 | 0.5507 | 0.0909 |
| 9 | 0.2117 | 0.0210 | 0.5415 | 0.1171 |

**Table 2 — Top-5 Friendship Network nodes by betweenness centrality**

| Student ID | Degree C. | Betweenness C. | Closeness C. | Eigenvector C. |
|---|---:|---:|---:|---:|
| 691 | 0.1053 | 0.1637 | 0.3055 | 0.1138 |
| 883 | 0.1128 | 0.1146 | 0.3086 | 0.3280 |
| 125 | 0.0827 | 0.1034 | 0.2625 | 0.0083 |
| 452 | 0.0827 | 0.1012 | 0.3002 | 0.0468 |
| 85 | 0.0677 | 0.0967 | 0.3017 | 0.0184 |

### Figure 4 — Centrality Correlations
![Centrality correlations](figures/fig04_centrality_correlations.png)

### Figure 5 — Centrality Pairplots
![Centrality pairplots](figures/fig05_centrality_pairplots.png)

---

## 4. Layer Overlap Analysis

| Statistic | Value |
|---|---:|
| Common nodes (both layers) | 134 |
| Contact edges (restricted to common nodes) | 1,235 |
| Friendship edges | 406 |
| Edges present in **both** layers | 348 |
| Edges only in contact | 887 |
| Edges only in friendship | 58 |
| Overlap fraction | **85.7%** of friendship edges are backed by measured contact |

### Figure 6 — Edge Overlap Between Layers
![Layer overlap](figures/fig06_layer_overlap.png)

### Figure 7 — Contact Duration: Friends vs. Non-Friends
![Duration friends vs non-friends](figures/fig07_duration_friends_vs_nonfriends.png)

---

## 5. Community Detection

Greedy modularity optimization:

| Network | Communities | Modularity Q |
|---|---:|---:|
| Contact | 3 | 0.649 |
| Friendship | 10 | 0.664 |

### Figure 8 — Detected Communities
![Community detection](figures/fig08_community_detection.png)

---

## 6. SIR Epidemic Simulation

μ = 0.1, 300 runs per β/μ value, epidemic threshold = 20% of population infected.

| β/μ | Contact: % large epidemics | Friendship: % large epidemics |
|---:|---:|---:|
| 50 | 85.3% | 25.7% |
| 100 | 86.7% | 50.3% |
| 200 | 90.3% | 68.3% |
| 500 | 88.7% | 77.7% |
| 1000 | 89.0% | 79.0% |
| 1500 | 89.0% | 81.0% |
| 2000 | 89.7% | 82.3% |

At every tested value of β/μ, the **contact network consistently produces higher epidemic risk** than the friendship network — confirming that friendship-survey data systematically underestimates outbreak potential.

### Figure 9 — SIR Epidemic Outcomes
![SIR outcomes](figures/fig09_sir_epidemic_outcomes.png)

### Figure 10 — Epidemic Size Distributions
![Epidemic size distributions](figures/fig10_epidemic_size_distributions.png)

---

## 7. Robustness / Resilience Analysis

Sequential node removal (random vs. targeted-by-degree), tracking the largest connected component (GCC) fraction.

- **Contact network**: more robust to random failures, more vulnerable to targeted hub attacks (heterogeneous degree distribution).
- **Friendship network**: fragments faster under random removal but shows a smaller random-vs-targeted gap (more homogeneous degree distribution).

### Figure 11 — Network Robustness
![Robustness](figures/fig11_robustness.png)

---

## 8. Extended Analysis: Temporal Stability

Daily community structure (Monday–Friday), computed independently per day:

| Day | Communities | Modularity Q |
|---|---:|---:|
| Monday | 3 | 0.631 |
| Tuesday | 4 | 0.663 |
| Wednesday | 4 | 0.661 |
| Thursday | 5 | 0.693 |
| Friday | 9 | 0.787 |

Community overlap between consecutive days (Jaccard-type similarity):

| Transition | Overlap |
|---|---:|
| Monday → Tuesday | 0.243 |
| Tuesday → Wednesday | **0.783** |
| Wednesday → Thursday | 0.105 |
| Thursday → Friday | 0.133 |

Community structure is far from static — overlap swings from 0.10 to 0.78 depending on the day pair, with Friday showing a sharp increase in fragmentation (9 communities vs. 3–5 on other days).

### Figure 12 — Centrality Across Days
![Temporal centrality](figures/fig12_temporal_centrality.png)

### Figure 13 — Community Stability
![Community stability](figures/fig13_community_stability.png)

---

## 9. Extended Analysis: Friendship Direction vs. Contact Duration

| Friendship type | Contact edges | Median contact duration |
|---|---:|---:|
| Mutual (both named each other) | 245 | **820 s** |
| One-sided (only one named the other) | 103 | 280 s |
| Non-friend | 5,470 | 60 s |

**Mann-Whitney U tests:**
- Mutual > one-sided: p < 0.000001 (highly significant)
- One-sided > non-friend: p < 0.000001 (highly significant)

**Duration ratios:** mutual/one-sided = 2.93×, one-sided/non-friend = 4.67×, mutual/non-friend = **13.67×**

Reciprocated friendships correspond to substantially longer real-world contact than one-sided nominations, which in turn are longer than non-friend contacts — a clear dose-response relationship between social-tie strength and physical proximity time.

### Figure 14 — Contact Duration by Friendship Type
![Duration by friendship type](figures/fig14_duration_by_friendship_type.png)

### Figure 15 — Contact Strength vs. Mutual Friendship Count
![Contact strength vs mutual friends](figures/fig15_contact_strength_vs_mutual_friends.png)

(Pearson correlation between total contact strength and mutual-friend count: r = 0.143 — weak positive association.)

---

## Summary Table

| Metric | Contact Network | Friendship Network |
|---|---:|---:|
| Nodes | 327 | 134 |
| Edges | 5,818 | 406 |
| Density | 0.1092 | 0.0456 |
| Avg. Degree | 35.58 | 6.06 |
| Max Degree | 87 | 17 |
| Clustering Coeff. | 0.5035 | 0.5383 |
| Transitivity | 0.4444 | 0.4754 |
| Diameter (GCC) | 4 | 10 |
| Avg. Path Length | 2.16 | 4.02 |
| Modularity | 0.6491 | 0.6644 |
| Epidemic Risk (β/μ=1000) | High (89.0%) | Low (79.0%) |
| Resilience (random) | High | Moderate |
| Resilience (targeted) | Moderate | Moderate |

---

*All results reproducible by running the notebook top-to-bottom with the data files in `data/` present in the working directory.*
