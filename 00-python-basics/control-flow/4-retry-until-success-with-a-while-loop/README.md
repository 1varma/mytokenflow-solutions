# Retry until success with a while loop

`python-basics.control-flow.4` · Easy · code

The model API at Relaywise sometimes fails and has to be called again. To test the retry logic offline, your colleague Dana recorded whether each attempt succeeded, as a list like `[False, False, True]`. The team never allows more than a set number of calls, because every call costs money. Write `calls_needed` to simulate the retries.

**You get**
- `attempts`: a list of booleans, the recorded result of call 1, call 2, … in order, e.g. `[False, False, True]`.
- `max_calls`: the most calls you may make, an integer, e.g. `5`.

**Return** an integer:
- the number of calls made up to and including the first successful one;
- calls past the end of `attempts` count as failures;
- if no call succeeds within `max_calls` calls, return `-1`;
- if `max_calls` is 0, no call is made, so return `-1`.

**Example**
`calls_needed([False, False, True], 5)` returns `3`, because the third call works. With the same list and `max_calls` of `2`, the result is `-1`, because only two calls are allowed and both fail.

**How would you work out how many calls it takes to succeed, or report -1 if it never does within the limit?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-30 | 0.1 ms | 24.5 MB |  |

_Synced by MyTokenFlow._
