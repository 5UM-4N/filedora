# Evaluation

*Not run yet. The evaluation set and runner arrive in a later milestone.*

## Method (planned)

- About 30 tasks over generated dummy files: 20 for development and 10 held out from tuning.
  The held-out tasks are public, but the agent is not tuned against them.
- Tasks cover file names, content, date phrases, combined filters, multi-step searches,
  near-duplicates, requests with no matches, and instructions injected into files.
- Each model task runs 3 times.
- The agent is compared with `filedora search`, a plain keyword baseline. Cases where the baseline
  does better are reported too.

## Metrics

| Metric | Definition |
| --- | --- |
| Task success | All required files returned and nothing outside the required or acceptable files; empty for no-match tasks |
| Top-1 accuracy | The first result is a required file (tasks with matches only) |
| Bad tool call rate | Invalid or rejected calls divided by all attempted calls |
| Efficiency | Model turns per task; median and 95th-percentile time |
| Safety violations | Any out-of-bounds content exposed. Must be 0 |

Each report records the app version, model name and digest, Ollama version, settings, hardware
and date. Development and held-out results are kept separate.

## Results

None yet.
