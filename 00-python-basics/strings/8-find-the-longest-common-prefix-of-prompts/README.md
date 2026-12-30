# Find the longest common prefix of prompts

`python-basics.strings.8` · Medium · code

Your model provider at Copperline gives a discount for prompt caching (reusing work on text the model has already seen), but it only applies when prompts start with exactly the same text. Your manager hands you yesterday's prompts and asks: "What's the longest opening that all of them share? That's what we could cache." Checking by eye is slow and error-prone. Write `common_prefix` to answer her question.

**You get**
- `prompts`: a list of strings, e.g. `["You are a tutor. Q1", "You are a tutor. Q2", "You are a coach."]`. The list may be empty.

**Return** a string: the longest beginning that every prompt starts with.
- Compare character by character; case, spaces and punctuation all count, and a trailing space is kept.
- If the prompts share no opening, return `""`.
- An empty list returns `""`; a list with one prompt returns that prompt.

**Example**
For `["You are a tutor. Q1", "You are a tutor. Q2", "You are a coach."]` the result is `"You are a "` (with the trailing space), because all three start that way and the third then says "coach" instead of "tutor".

**How would you find the longest beginning that every prompt shares?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-28 | 0.1 ms | 28.9 MB |  |

_Synced by MyTokenFlow._
