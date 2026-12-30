# Find the first message over a limit

`python-basics.control-flow.3` · Easy · code

The upload tool at Docklift accepts a batch of messages but must reject the first one that is too long and tell the user exactly which one it was. Today it just says "something is too long", and users have to guess. You have the length of every message and the limit. Write `first_over` to find the offending message.

**You get**
- `lengths`: a list of integers, the length of each message in order, e.g. `[10, 80, 200, 300]`.
- `limit`: the maximum allowed length, an integer, e.g. `100`.

**Return** an integer:
- the position (0-based index, so the first message is position 0) of the first length that is strictly greater than `limit`;
- a length equal to `limit` still fits;
- if no length is over the limit, or the list is empty, return `-1`.

**Example**
`first_over([10, 80, 200, 300], 100)` returns `2`, because 200 is the first value over 100 and it sits at position 2. `first_over([1, 2, 3], 10)` returns `-1`, because nothing is over 10.

**How would you find the position of the first message that is over the limit?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-30 | 0.1 ms | 24.5 MB |  |

_Synced by MyTokenFlow._
