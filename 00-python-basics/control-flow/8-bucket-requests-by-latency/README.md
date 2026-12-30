# Bucket requests by latency

`python-basics.control-flow.8` · Medium · code

Your manager at Swiftgate wants a weekly report on how fast the API responds. Instead of a long list of raw response times, she wants counts in four buckets so the trend is obvious. Each bucket must appear in the report even when it is empty, because the report template expects all four. Write `latency_buckets` to count the requests in each bucket.

**You get**
- `latencies_ms`: a list of response times in milliseconds, e.g. `[120, 450, 1200, 9000, 199]`. The list may be empty.

**Return** a dict with exactly the keys `"fast"`, `"ok"`, `"slow"` and `"timeout"`, each mapped to a count:
- `"fast"`: under 200 ms;
- `"ok"`: 200 ms up to but not including 1000 ms;
- `"slow"`: 1000 ms up to but not including 5000 ms;
- `"timeout"`: 5000 ms or more.
- Every key is present even when its count is 0.

**Example**
`latency_buckets([120, 450, 1200, 9000, 199])` returns `{"fast": 2, "ok": 1, "slow": 1, "timeout": 1}`, because 120 and 199 are fast, 450 is ok, 1200 is slow and 9000 is a timeout.

**How would you count the requests in each bucket?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-30 | 0.3 ms | 39.4 MB |  |

_Synced by MyTokenFlow._
