# Fix the off-by-one in a batch counter

`python-basics.control-flow.5` · Easy · code

A teammate at Vectorly wrote a batch counter for the embedding job, which sends documents to the model in batches. The counter keeps reporting the wrong number, so the job skips the last few documents whenever they don't fill a whole batch. The buggy function is in the starter code: it uses whole-number division, which drops the leftover items. Fix `num_batches` so it returns the right count.

**You get**
- `n_items`: the number of documents, a non-negative integer, e.g. `10`.
- `batch_size`: the most items one batch can hold, a positive integer, e.g. `4`.

**Return** an integer: the smallest number of batches that holds all `n_items` items.
- If there is a leftover that doesn't fill a batch, it still needs its own batch.
- If the items divide evenly, don't add an extra empty batch.
- `0` items need `0` batches.

**Example**
`num_batches(10, 4)` returns `3`, because 10 items in batches of 4 make two full batches plus one with the last 2. `num_batches(8, 4)` returns `2`: they fit exactly, so there is no extra batch.

**Can you find the bug and make the counter return the right number of batches?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-30 | 0.1 ms | 24.5 MB |  |

_Synced by MyTokenFlow._
