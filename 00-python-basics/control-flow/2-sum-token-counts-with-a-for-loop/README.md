# Sum token counts with a for loop

`python-basics.control-flow.2` · Easy · code

Finance at Tallyhub wants to know how many tokens (the units a model bills by) each customer conversation used. The system message, the hidden instructions at the start, is the same in every conversation and is billed separately, so counting it would double-charge. Write `total_tokens` to add up a conversation's billable tokens.

**You get**
- `messages`: a list of dicts, one per message, each with a `"role"` string (`"system"`, `"user"`, `"assistant"`, …) and a whole-number `"tokens"`, e.g. `[{"role": "system", "tokens": 50}, {"role": "user", "tokens": 12}]`. The list may be empty.

**Return** an integer: the sum of `"tokens"` over every message whose role is not `"system"`.
- Every message with role `"system"` is skipped, wherever it appears.
- All other roles are counted.
- An empty list gives `0`.
- Don't modify `messages`.

**Example**
For `[{"role": "system", "tokens": 50}, {"role": "user", "tokens": 12}, {"role": "assistant", "tokens": 30}]` the result is `42`, because the system message's 50 tokens are skipped and 12 + 30 = 42.

**How would you add up the tokens of a conversation, leaving out the system message?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-30 | 0.1 ms | 24.4 MB |  |

_Synced by MyTokenFlow._
