# Format a cost line with an f-string

`python-basics.strings.3` · Easy · code

Your team lead at Lumen Labs pastes a line from the cost dashboard into chat: `gpt-mini: 1,500 tokens = $0.0030`. "Every model call should log a line exactly like this," she says, because the finance script parses these lines and breaks when the format drifts. Right now each developer formats them differently. Write `cost_line` so every call logs the same format.

**You get**
- `model`: the model name as a string, e.g. `"gpt-mini"`.
- `tokens`: the number of tokens used, an integer, e.g. `1500`.
- `price_per_1k`: the price in dollars per 1,000 tokens, a float, e.g. `0.002`.

**Return** a string in the form `<model>: <tokens> tokens = $<cost>` where:
- `<tokens>` has a comma every three digits (e.g. `1,234,567`);
- `<cost>` is `tokens ÷ 1000 × price_per_1k`, rounded and always shown with exactly 4 decimal places;
- the spacing and punctuation match the example exactly.

**Example**
`cost_line("gpt-mini", 1500, 0.002)` returns `"gpt-mini: 1,500 tokens = $0.0030"`, because 1,500 tokens at $0.002 per thousand cost $0.003, written with 4 decimals.

**How would you build that cost line for any call?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-17 | 0.1 ms | 39.4 MB |  |

_Synced by MyTokenFlow._
