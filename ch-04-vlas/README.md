# Chapter 4 — Vision-Language-Action models

**Status: planned.** Only this scope is committed; no implementation artifact
has passed the chapter's [artifact gate](../ROADMAP.md).

The current frontier of generalist robot policies:

- **VLAs** — π0 / π0.5, OpenVLA, SmolVLA: language + vision → action.
- **VLA vs world-models** — the core architectural debate: predict the *action* directly,
  vs. predict the *future* and plan through it.

First-principles implementations and notes stay here. Runnable serving mechanisms
live in `yanizhang-yz/robotics-inference-lab`; bounded experiments live in
`yanizhang-yz/robotics-experiments`; the real-arm project lives in
`yanizhang-yz/so-arm101-policy-platform`.

## Transition Outcome

This chapter builds on structured multimodal interfaces, introducing
vision-language-action models that turn vision, language, and robot state into
actions. Its artifact gate is: A worked implementation or trace showing how
vision, language, and robot state produce actions.

[Next guide milestone: M5 — Serve a Modern Language or VLA Model with SGLang](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m5-sglang-serving.md)

[Previous: Chapter 3 — Bridge to robotics](../ch-03-bridge-to-robotics/) ·
[Dependency map](../ROADMAP.md) ·
[Next: Chapter 5 — Policy architectures](../ch-05-policy-architectures/)
