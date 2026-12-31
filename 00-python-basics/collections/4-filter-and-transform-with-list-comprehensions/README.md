# Filter and transform with list comprehensions

`python-basics.collections.4` · Easy · code

The editor of the Northlight blog wants a list of long article titles for the homepage banner, because short titles look lost in the big banner space. Only titles with at least a minimum number of words qualify, and the banner shows them in capital letters. Your lead asks you to write it as a one-line list comprehension (a compact way to build a list from another). Write `long_titles` to pick and transform the titles.

**You get**
- `docs`: a list of dicts, each with a `"title"` string, e.g. `[{"title": "Intro"}, {"title": "Vector search basics"}]`. It may be empty.
- `min_words`: the minimum number of words a title needs, an integer, e.g. `2`.

**Return** a list of strings:
- include a title only if it has at least `min_words` words (words are separated by whitespace);
- each included title is converted to all uppercase;
- titles stay in their original order;
- no documents, or none long enough, gives an empty list.

**Example**
`long_titles([{"title": "Intro"}, {"title": "Vector search basics"}], 2)` returns `["VECTOR SEARCH BASICS"]`, because "Intro" has only one word while "Vector search basics" has three.

**How would you pick out and transform those titles?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-31 | 0.1 ms | 39.6 MB |  |

_Synced by MyTokenFlow._
