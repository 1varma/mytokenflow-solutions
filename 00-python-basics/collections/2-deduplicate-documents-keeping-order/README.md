# Deduplicate documents keeping order

`python-basics.collections.2` · Easy · code

The search results page at Dailyleaf, a news site, sometimes shows the same article twice, because two retrieval methods (the ways the system finds matching articles) both found it. Readers notice and complain that the page looks broken. The editor wants each article to appear only once, in the place where it first appeared. Write `dedupe` to clean up the list of article ids.

**You get**
- `ids`: a list of article id strings, best match first, e.g. `["d3", "d1", "d3", "d2", "d1"]`. It may be empty.

**Return** a new list:
- each id appears exactly once;
- only the first appearance of an id is kept, and later repeats are dropped;
- the ids keep their original relative order (don't sort them);
- an empty list gives an empty list.

**Example**
`dedupe(["d3", "d1", "d3", "d2", "d1"])` returns `["d3", "d1", "d2"]`, because d3 and d1 each appear twice and only their first appearances are kept.

**How would you remove the repeated ids while keeping the original order?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-30 | 0.1 ms | 39.4 MB |  |

_Synced by MyTokenFlow._
