# Fill a prompt template

`python-basics.strings.7` · Medium · code

The team at Fernway keeps prompts as templates like `Summarise {doc_title} for {audience} in {n_words} words.` and fills them from a dictionary at run time. Last week a typo sent a prompt to the model with `{audeince}` still inside it, and nobody noticed for days. This time a missing value must cause a loud error. Write `render` to fill a template safely.

**You get**
- `template`: a string containing placeholders, e.g. `"Summarise {doc} in {n} words"`. A placeholder is a name made of letters, digits or underscores inside curly braces.
- `values`: a dict mapping placeholder names to values, e.g. `{"doc": "the report", "n": 20}`. Values may be any type.

**Return** the template with every placeholder replaced:
- each `{name}` becomes the text form of `values[name]` (so the number `20` becomes `"20"`);
- a name can appear more than once; every occurrence is filled;
- keys in `values` that the template doesn't use are ignored;
- a template with no placeholders comes back unchanged;
- if a placeholder's name is not in `values`, raise a `KeyError` that names the missing key.

**Example**
`render("Summarise {doc} in {n} words", {"doc": "the report", "n": 20})` returns `"Summarise the report in 20 words"`, because both placeholders are filled and 20 becomes the text `"20"`.

**How would you fill a template from a dictionary and fail clearly when a value is missing?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-28 | 0.1 ms | 28.9 MB |  |

_Synced by MyTokenFlow._
