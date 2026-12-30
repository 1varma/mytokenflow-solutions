# FizzBuzz for token streams

`python-basics.control-flow.6` · Easy · code

The streaming service at Rillstream labels each chunk it sends by its number: `"chunk"` for every 3rd chunk, `"flush"` for every 5th, `"chunk-flush"` when it's both, and the number itself otherwise. A new engineer, Priya, has to check the logs against the expected labels, but nobody wrote the expected list down. Write `stream_labels` to recreate the labels for chunks 1 to `n`.

**You get**
- `n`: the last chunk number, an integer, e.g. `5`.

**Return** a list of `n` strings, one for each chunk number from 1 to `n` in order:
- `"chunk-flush"` if the number is a multiple of both 3 and 5;
- `"chunk"` if it is a multiple of 3 only;
- `"flush"` if it is a multiple of 5 only;
- otherwise the number written as a string, e.g. `"7"`.
- If `n` is 0, return an empty list.

**Example**
`stream_labels(5)` returns `["1", "2", "chunk", "4", "flush"]`, because 3 is a multiple of 3 and 5 is a multiple of 5. With `n` of `15`, the last label is `"chunk-flush"`.

**How would you produce the list of labels for chunks 1 to n?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-30 | 0.3 ms | 24.6 MB |  |

_Synced by MyTokenFlow._
