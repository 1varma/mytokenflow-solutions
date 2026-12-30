# Count the words in a prompt

`python-basics.strings.1` · Easy · code

You've just started as a junior developer at Brightquill, a small marketing agency that uses AI to draft social posts. Your manager wants to see how long each draft is before it goes to the model. Many drafts are messy, with double spaces, tabs, line breaks, or nothing but spaces. A naive count of spaces gives the wrong number for all of them. Write `word_count` so every draft gets an honest word count.

**You get**
- `text`: a string, e.g. `"Explain RAG in one line"`. It may contain runs of spaces, tabs or newlines, and may be empty.

**Return** an integer: the number of words in `text`.
- A word is any run of non-whitespace characters (whitespace means spaces, tabs and line breaks).
- Several whitespace characters in a row count as one gap, not extra words.
- Whitespace at the start or end doesn't count.
- An empty string, or one with only whitespace, has 0 words.

**Example**
`word_count("Explain RAG in one line")` returns `5`, because there are five words separated by single spaces. `"  Explain   RAG\n in one line "` also returns `5`: the extra spaces and the newline don't create extra words.

**How would you count the number of words in a piece of text?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-06 | 0.1 ms | 21.4 MB |  |

_Synced by MyTokenFlow._
