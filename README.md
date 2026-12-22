# DQN-Based Adaptive Traffic Management in Istio

Research showcase | Ajou University | October 2026

## Publication

Ainaz Ibrahim, Jehad Ali, Junghyun Lim, Byeong-hee Roh, and Myungchul Yoon. **DQN-Based Adaptive Selection of Predefined Traffic-Policies in Istio Service Meshes.** Journal of the Korean Institute of Next Generation Computing, October 2026.

## Research overview

A closed-loop deep reinforcement learning controller adapts predefined Istio traffic policies using runtime telemetry from a Kubernetes Bookinfo deployment. The controller selects load balancing, connection pooling and circuit breaking configurations across four services. Each service has 27 candidate policy combinations. Service-specific Q-values are combined and workload-aware action masking restricts infeasible choices.

## Proposed method (Reward V3)

The reward is the negative of a weighted performance cost combining normalized P95 latency, throughput, error rate and resource utilization, with respective weights 0.75, 0.15, 0.05 and 0.05. Throughput contributes negatively to cost.

## Published results (Table 4)

| Metric | Static Istio | Rule-Based | Proposed DQN |
|---|---:|---:|---:|
| P50 latency (ms) | 1.1027 | 1.0762 | 1.0634 |
| P95 latency (ms) | 2.7003 | 2.8003 | 2.9671 |
| Request rate (req/s) | 23.81 | 24.67 | 26.53 |
| Performance cost | 0.0032 | 0.0032 | -0.0096 |
| Average reward | -0.0032 | -0.0032 | 0.0096 |

Compared with Static Istio, the proposed controller reduced median latency by 3.56% and increased request rate by 11.42%, while P95 latency increased by 9.88%. This reflects a multi-objective trade-off, not an improvement in every metric.

## Published figures

The original paper presents Figure 3 (average P50 and P95 latency), Figure 4 (request rate and performance cost), and Figure 5 (average reward). Original figures are not reproduced here pending confirmation of reuse rights.

## Technologies

Python, deep Q-learning, Kubernetes, Istio, Prometheus, Bookinfo.

## Source availability

The original research source code, model weights and raw experimental data are not publicly available due to ongoing research. Any existing synthetic demonstration in this repository is separate from the published implementation and does not reproduce the reported results.

[Research portfolio](https://ainaz2021.github.io/)
