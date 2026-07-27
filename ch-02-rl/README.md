# Chapter 2 — RL core

Reinforcement-learning foundations, worked question-first alongside **CS224R** (Stanford,
Finn / Hausman — both Physical Intelligence co-founders). Policy gradients and value
methods are what modern imitation learning and VLAs descend from.

**Status: active.** All three exercise skeletons are committed, and their
learner TODOs remain open.

| File | What |
|------|------|
| `01_value_iteration.py` | Value iteration on a gridworld — the Bellman update, exactly |
| `02_q_learning.py` | Tabular Q-learning — model-free control from experience |
| `03_reinforce.py` | REINFORCE — the policy gradient at the root of ACT / Diffusion training |

Build each from scratch, then diff against the lecture's reference. Completion of
these exercises and the behavior-cloning work in
[Chapter 3](../ch-03-bridge-to-robotics/) forms the next
[artifact gate](../ROADMAP.md).

## Transition Outcome

This chapter builds on stateful control loops and observable feedback,
introducing reinforcement-learning value methods and policy gradients. Its
artifact gate is: Completed value-iteration, Q-learning, REINFORCE, and
behavior-cloning implementations with executable checks.

[Next guide milestone: M2 — Learn Robot Data and Policies with LeRobot](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m2-lerobot-data-policies.md)

[Previous: Chapter 1 — Transformer](../ch-01-transformer/) ·
[Dependency map](../ROADMAP.md) ·
[Next: Chapter 3 — Bridge to robotics](../ch-03-bridge-to-robotics/) ·
[Third-party notices](../THIRD_PARTY_NOTICES.md)
