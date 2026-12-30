# Compute a moving average of latencies

`python-basics.control-flow.7` · Medium · code

The latency chart on the Corvid Systems dashboard jumps up and down so much that nobody can read it. Latency is how long each request took to answer. The on-call engineer, Marco, asks for a smoothed version where each point shows the average of the last few values instead of the raw value. Write `moving_average` to compute that smoothed series.

**You get**
- `values`: a list of numbers, e.g. `[100, 200, 300, 400]`.
- `window`: how many recent values to average, a positive integer, e.g. `2`.

**Return** a list of floats, one per value, in the same order:
- the average at position `i` covers the value at `i` and up to `window - 1` values just before it;
- near the start, when fewer values exist, average only the ones that are there (the first point is just itself);
- a window bigger than the list averages everything so far;
- round each average to 2 decimals;
- an empty list gives an empty list.

**Example**
`moving_average([100, 200, 300, 400], 2)` returns `[100.0, 150.0, 250.0, 350.0]`, because each average covers a value and the one before it, and the first has only itself.

**How would you compute this moving average?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-30 | 0.3 ms | 39.4 MB |  |

_Synced by MyTokenFlow._
