# Chapter 5 — Policy architectures + the LeRobot stack

**Status: planned.** Only this scope is committed; no implementation artifact
has passed the chapter's [artifact gate](../ROADMAP.md).

How the pieces fit together for real deployment: dataset format, normalization
processors, action chunking, the policy zoo (ACT / Diffusion / VLA), and how LeRobot
wires them into record → train → eval.

First-principles architecture explanations stay here. Runnable serving mechanisms
live in `yanizhang-yz/robotics-inference-lab`; bounded experiments live in
`yanizhang-yz/robotics-experiments`; the real-arm project lives in
`yanizhang-yz/so-arm101-policy-platform`.

## Transition Outcome

This chapter builds on end-to-end data flow, normalization, and deployment
observability, introducing policy architecture and evaluation concepts. Its
artifact gate is: A runnable or worked end-to-end trace through dataset
transforms, normalization, action chunking, and policy evaluation.

[Next guide milestone: M4 — Build the Robotics Inference Loop](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m4-robotics-inference-loop.md)

[Previous: Chapter 4 — VLAs](../ch-04-vlas/) ·
[Dependency map](../ROADMAP.md) ·
[Repository overview](../README.md)
