# Count word frequencies with a dict

`python-basics.collections.1` · Easy · code

Rosa, a content writer at Inkfield, suspects she overuses certain words in her AI-assisted drafts but can't spot them by reading. She wants a tally of every word so the repeats stand out. "The" and "the" should count as the same word, but she doesn't care about punctuation, so "ready." and "ready" can stay different. Write `word_freq` to build that tally.

**You get**
- `text`: a string, e.g. `"The cat saw the dog"`. It may be empty.

**Return** a dict mapping each word to how many times it appears:
- words are separated by any whitespace (spaces, tabs, line breaks), and runs of whitespace count as one gap;
- each word is converted to lowercase before counting, and the keys are the lowercase words;
- punctuation is not removed: `"ready."` and `"ready"` are different keys;
- empty or whitespace-only text gives an empty dict `{}`.

**Example**
`word_freq("The cat saw the dog")` returns `{"the": 2, "cat": 1, "saw": 1, "dog": 1}`, because "The" and "the" both become `"the"`, which appears twice.

**How would you count how often each word appears in a text?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-30 | 0.3 ms | 39.4 MB |  |

_Synced by MyTokenFlow._
