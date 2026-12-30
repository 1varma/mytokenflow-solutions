# Clean up a user message

`python-basics.strings.2` · Easy · code

The support chatbot at Pagecorner, an online bookstore, receives messages like `"   hi!!   my order\n\n is   late  "`. These go into the logs and to the model exactly as typed, which makes the logs hard to search and wastes tokens. The team wants every message tidied first. Write `clean_message` to produce the tidy version.

**You get**
- `text`: a string, e.g. `"  Hello \t\n  world  "`. It may contain spaces, tabs (`\t`) and newlines (`\n`) anywhere.

**Return** a new string where:
- there is no whitespace at the start or the end;
- every gap between words, however long and whatever mix of spaces, tabs and newlines, becomes exactly one space;
- the words themselves are unchanged (same letters, same punctuation, same case);
- text that is already clean comes back unchanged, and text that is empty or only whitespace becomes `""`.

**Example**
`clean_message("  Hello \t\n  world  ")` returns `"Hello world"`, because the tab, newline and extra spaces between the words become one space and the edges are trimmed.

**How would you clean up a message like that?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-06 | 0.1 ms | 21.5 MB |  |

_Synced by MyTokenFlow._
