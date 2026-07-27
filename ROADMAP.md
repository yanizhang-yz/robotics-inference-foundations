# Dependency Map and Artifact Gates

This map orders concepts by prerequisite. It is not a calendar or a project
schedule.

[Backpropagation](ch-00-foundations/) →
[attention/transformers](ch-01-transformer/) →
[RL](ch-02-rl/) and [behavior cloning](ch-03-bridge-to-robotics/) →
[diffusion/ACT](ch-03-bridge-to-robotics/) →
[VLAs](ch-04-vlas/) →
[policy deployment concepts](ch-05-policy-architectures/)

## Artifact gates

A node advances when its observable artifact is committed. Directory creation or
scope notes alone do not pass a gate.

| Node | Chapter directory | Observable completion artifact | Current evidence |
|---|---|---|---|
| Backpropagation | [Chapter 0 — Foundations](ch-00-foundations/) | A from-scratch backward pass and an autograd gradient check, alongside runnable neural-network exercises. | Gate passed: `backprop_from_scratch.py`, `04_autograd.py`, and three training notebooks are committed. |
| Attention/transformers | [Chapter 1 — Transformer](ch-01-transformer/) | A causal self-attention implementation and a trained decoder-only transformer with a recorded result. | Gate passed: `02_attention.py`, `04_transformer.py`, `transformer_sample.txt`, and causal-attention tests are committed. |
| RL and behavior cloning | [Chapter 2 — RL core](ch-02-rl/) and [Chapter 3 — Bridge to robotics](ch-03-bridge-to-robotics/) | Completed value-iteration, Q-learning, REINFORCE, and behavior-cloning implementations with executable checks. | Gate active: the three RL skeletons retain learner TODOs, and behavior cloning has only a scope note. |
| Diffusion/ACT | [Chapter 3 — Bridge to robotics](ch-03-bridge-to-robotics/) | Runnable diffusion-policy and action-chunking exercises that expose their training objectives and inference paths. | Gate planned: only the chapter scope is committed. |
| VLAs | [Chapter 4 — VLAs](ch-04-vlas/) | A worked implementation or trace showing how vision, language, and robot state produce actions. | Gate planned: only the chapter scope is committed. |
| Policy deployment concepts | [Chapter 5 — Policy architectures](ch-05-policy-architectures/) | A runnable or worked end-to-end trace through dataset transforms, normalization, action chunking, and policy evaluation. | Gate planned: only the chapter scope is committed. |

## Transition Guide Mapping

| Chapter | Guide milestone | Observable evidence |
|---|---|---|
| Chapter 0 | [M0](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m0-skill-translation.md), [M1](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m1-model-inference.md) | Manual backward pass, autograd gradient check, runnable network exercises |
| Chapter 1 | [M1](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m1-model-inference.md), [M5](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m5-sglang-serving.md) | Causal attention tests and a decoder-only transformer result |
| Chapter 2 | [M2](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m2-lerobot-data-policies.md) | Value iteration, Q-learning, and REINFORCE checks |
| Chapter 3 | [M2](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m2-lerobot-data-policies.md), [M3](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m3-real-arm-capstone.md) | Behavior cloning, Diffusion Policy, and ACT exercises |
| Chapter 4 | [M5](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m5-sglang-serving.md) | Worked vision-language-action trace |
| Chapter 5 | [M4](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m4-robotics-inference-loop.md), [M5](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m5-sglang-serving.md) | End-to-end policy data-flow and deployment trace |

## Repository boundary

- First-principles model explanations and exercises stay in
  `yanizhang-yz/robotics-inference-foundations`.
- Runnable serving mechanisms live in `yanizhang-yz/robotics-inference-lab`.
- Bounded experiments live in `yanizhang-yz/robotics-experiments`.
- The real-arm project lives in `yanizhang-yz/so-arm101-policy-platform`.
