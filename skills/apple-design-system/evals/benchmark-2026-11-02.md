# Benchmark — apple-design-system

Runs: 3 evals × 2 configurations (1 run each). Model: `deepseek/deepseek-v4.1-flash-1017`.

| Eval | With skill | Without skill | Delta |
| --- | --- | --- | --- |
| ios-settings-build | 7/7 (100%) | 5/7 (71%) | +29% |
| macos-design-review | 8/8 (100%) | 6/8 (75%) | +25% |
| flutter-sf-symbols | 10/10 (100%) | 9/10 (90%) | +10% |

## Summary

| Configuration | Pass rate | Time (s) | Tokens |
| --- | --- | --- | --- |
| with_skill | 100% ± 0% | 150.9 | 64510 |
| without_skill | 79% ± 10% | 35.9 | 11637 |

## Observations

- With-skill wins every eval: +2/7 on eval 0, +2/8 on eval 1, +1/10 on eval 2.
- The skill advantage is not recall of common component names; it is citations, state coverage, explicit limitations, and local SF Symbols verification.
- Eval 2 is the weakest discriminator: the baseline already knew the common SF Symbols. The skill adds exact verification against the 9,524-symbol local library and availability years.
- With-skill runs take about 3x longer and 4-5x more tokens because they read routed wiki pages and run the lookup script.
- Eval 0/1 with-skill timings and token counts were reconstructed from agent transcripts after a Claudex restart; treat them as approximate.
