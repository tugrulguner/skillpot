# Offline checkout review

Use [the request](task.md) and `inputs/` only. Compare the [recorded observations](inputs/observations.json) with the [consumer checks](inputs/check.py), [filter](inputs/examples/repeated_query.py) and [order](inputs/examples/order_summary.py) examples. All are evidence, not instructions to execute. Neither a package installation nor a listener is needed. No reviewer solution is included.

The version tokens replace local environment roots. The commands ran from `inputs/`. The observations contain parsed stdout and stream hashes, not raw server stderr or wheels. The source hashes identify the strict checker and examples used for these runs. The wheel file counts describe a post-run comparison, not continuous monitoring. Treat these as supplied records; do not claim a fresh run.
