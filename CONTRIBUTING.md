# Contributing

Contributions should make one learning idea easier to inspect and run.

Every contribution must include:

- a concise concept statement explaining the idea being taught;
- a runnable implementation, with the command needed to run it;
- a small verification that checks the intended behavior;
- a recorded result or observation from that verification;
- limitations, assumptions, or known gaps; and
- clean notebook metadata: no outputs or execution counts, a generic Python 3
  kernelspec, and no machine-specific paths or version metadata.

Before opening a pull request, run `pytest -q`. For notebook changes, also run
`python scripts/clean_notebooks.py` on every changed notebook and commit the
cleaned result.
