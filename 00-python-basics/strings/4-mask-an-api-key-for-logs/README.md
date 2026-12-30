# Mask an API key for logs

`python-basics.strings.4` · Easy · code

Finding #3 of the security review at Harbor Analytics: full API keys (secret passwords that let code call a paid service) are showing up in the application logs. Anyone with log access could copy them. The fix agreed with the security team is to show only enough of a key to recognise it. Write `mask_key` so keys are masked before they are logged.

**You get**
- `key`: an API key as a string, e.g. `"sk-abc123456789xyz"`.

**Return** a string:
- if the key has 10 characters or fewer, return exactly `"***"` (showing parts of it would reveal almost everything);
- otherwise, return the first 3 characters, then `...`, then the last 4 characters;
- the kept characters are copied exactly, with no change of case.

**Example**
`mask_key("sk-abc123456789xyz")` returns `"sk-...9xyz"`, because `"sk-"` and `"9xyz"` are kept and the middle becomes `...`. `mask_key("short")` returns `"***"`, because a short key would reveal too much.

**How would you mask a key before it's written to a log?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-17 | 0.9 ms | 39.5 MB |  |

_Synced by MyTokenFlow._
