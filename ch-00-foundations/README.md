# Chapter 0 — Foundations

PyTorch and the fundamentals, from scratch, before the transformer. The groundwork the
[dependency map](../ROADMAP.md) builds on.

**Status: complete.** The three training notebooks, manual backpropagation
implementation, and autograd gradient-check exercise are committed.

| File | What |
|------|------|
| `01_mnist_feedforward.ipynb` | Feedforward net on MNIST — the "hello world" of training loops |
| `02_cifar10_cnn.ipynb` | A CNN on CIFAR-10 — convolutions, pooling, augmentation |
| `03_rnn_char.ipynb` | Character-level RNN on Shakespeare — sequence modeling before attention |
| `backprop_from_scratch.py` | Backprop by hand in NumPy on a 2-layer net (spiral data) |
| `04_autograd.py` | A tiny autograd engine — what `loss.backward()` actually does |

**Why it's Chapter 0:** this is the prerequisite layer for
[attention and transformers](../ch-01-transformer/). The from-scratch
backpropagation and autograd work is the foundation everything else stands on.

## Transition Outcome

This chapter builds on modular programs and reproducible checks, introducing
manual differentiation and autograd for trainable neural networks. Its artifact
gate is: A from-scratch backward pass and an autograd gradient check, alongside
runnable neural-network exercises.

[Next guide milestone: M1 — Execute and Measure a Model](https://github.com/yanizhang-yz/software-to-robotics-inference/blob/main/docs/milestones/m1-model-inference.md)

[Repository overview](../README.md) ·
[Dependency map](../ROADMAP.md) ·
[Next: Chapter 1 — Transformer](../ch-01-transformer/)
