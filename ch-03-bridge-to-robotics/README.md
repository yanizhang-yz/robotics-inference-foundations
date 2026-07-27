# Chapter 3 — Bridge to robotics

**Status: planned.** Only this scope is committed; no implementation artifact
has passed the chapter's [artifact gates](../ROADMAP.md).

Where the dependency map meets robot policies:

- **Behavior cloning** — supervised learning from demonstrations.
- **Diffusion Policy** — action prediction as denoising.
- **ACT** (Action Chunking Transformer) — the SO-101 starter policy; structurally the
  [Chapter 1](../ch-01-transformer/) transformer with image/state tokens and a
  next-*action* objective.

First-principles implementations stay here. Runnable serving mechanisms live in
`yanizhang-yz/robotics-inference-lab`; bounded experiments live in
`yanizhang-yz/robotics-experiments`; the real-arm project lives in
`yanizhang-yz/so-arm101-policy-platform`.

## Transition Outcome

This chapter builds on data contracts between producers and consumers,
introducing behavior cloning, Diffusion Policy, and Action Chunking
Transformers. Its artifact gates are: Completed value-iteration, Q-learning,
REINFORCE, and behavior-cloning implementations with executable checks; and
Runnable diffusion-policy and action-chunking exercises that expose their
training objectives and inference paths.

[Next guide milestone: M3 — Optional Real-Arm Capstone](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m3-real-arm-capstone.md)

[Previous: Chapter 2 — RL core](../ch-02-rl/) ·
[Dependency map](../ROADMAP.md) ·
[Next: Chapter 4 — VLAs](../ch-04-vlas/)
