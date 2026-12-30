# Truncate text to a character budget

`python-basics.strings.6` · Easy · code

The notifications service at Pingwell can show only a fixed number of characters in each message preview. Long messages currently overflow and get chopped mid-word by the phone with no hint that text is missing. The product manager wants long messages to end with `...` so readers know there's more. Write `truncate` to fit any message into the limit.

**You get**
- `text`: the message, a string, e.g. `"Retrieval-augmented generation"`.
- `limit`: the maximum preview length in characters, an integer, e.g. `12`.

**Return** a string:
- if `text` has `limit` characters or fewer, return it unchanged;
- otherwise, return the first `limit - 3` characters of `text` followed by `...`, so the whole result, dots included, is exactly `limit` characters long;
- cut purely by character count (don't look for word boundaries or trim spaces).

**Example**
`truncate("Retrieval-augmented generation", 12)` returns `"Retrieval..."`, because the text is too long for 12 characters, so you keep the first 9 and add `...`. `truncate("short", 10)` returns `"short"` as it is.

**How would you fit any text into the character limit?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-28 | 0.1 ms | 28.9 MB |  |

_Synced by MyTokenFlow._
