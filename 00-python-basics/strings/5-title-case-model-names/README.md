# Title-case model names

`python-basics.strings.5` · Easy · code

The model picker in Chatterbox, your company's chat app, shows raw ids such as `gpt-4o-mini` and `llama_3_70b`. Users find these confusing, and the designer wants readable names instead. Some ids are sloppy and contain doubled separators such as `--`. Write `display_name` to turn any id into a display name.

**You get**
- `slug`: a model id as a string, e.g. `"gpt-4o-mini"`. Parts are separated by hyphens `-` and/or underscores `_`.

**Return** a string where:
- the id is split into parts at every `-` and every `_`;
- empty parts (from doubled separators like `--`, or a separator at the start or end) are dropped;
- each part's first character is made uppercase and the rest of the part is left exactly as it was (so `70b` stays `70b`, and a part starting with a digit is unchanged);
- the parts are joined with single spaces, in their original order.

**Example**
`display_name("gpt-4o-mini")` returns `"Gpt 4o Mini"`, because each part gets a capital first letter. `display_name("llama_3_70b")` returns `"Llama 3 70b"`: underscores split too.

**How would you turn a model id into a display name?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-28 | 0.1 ms | 28.9 MB |  |

_Synced by MyTokenFlow._
