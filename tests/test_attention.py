import importlib.util
from pathlib import Path

import torch


MODULE_PATH = (
    Path(__file__).resolve().parents[1]
    / "ch-01-transformer"
    / "02_attention.py"
)


def load_attention_module():
    spec = importlib.util.spec_from_file_location("attention_lesson", MODULE_PATH)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def test_attention_head_preserves_shape_and_is_causal():
    module = load_attention_module()
    torch.manual_seed(7)
    head = module.Head(head_size=8, n_embd=16, block_size=5)
    original = torch.randn(2, 5, 16)
    changed_future = original.clone()
    changed_future[:, 3:, :] += 100

    first = head(original)
    second = head(changed_future)

    assert first.shape == (2, 5, 8)
    torch.testing.assert_close(first[:, :3], second[:, :3])
