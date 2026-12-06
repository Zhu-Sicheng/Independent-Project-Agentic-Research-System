# Frozen-candidate reviewer A/B

Reproduce the accepted-pool precision experiment:

```bash
python tools/frozen_review_ab/build_frozen_pool.py   # freeze candidate pool
python tools/frozen_review_ab/frozen_review_worker.py --shard 0 --shards 14
python tools/frozen_review_ab/frozen_review_analyze.py
```

The pool candidates are drawn from every historical `evaluations.json` with
in-sample and display segments; the worker re-judges each expression with and
without the debater challenge, and the analyser reports accepted-pool
precision with bootstrap CIs and Fisher/McNemar tests.
