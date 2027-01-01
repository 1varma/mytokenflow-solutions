# Flatten nested chunk lists

`python-basics.collections.6` · Easy · code

The text splitter at Glintworks returns one list of chunks (short text passages) per document, like `[["a1", "a2"], ["b1"], []]`. The embedding step, which turns each chunk into numbers, expects one flat list of all chunks instead. Passing it the nested lists makes the job crash. Your reviewer asks for a nested list comprehension. Write `flatten` to turn the lists into one.

**You get**
- `nested`: a list of lists of strings, one inner list per document, e.g. `[["a1", "a2"], [], ["b1"]]`. Inner lists may be empty, and the outer list may be empty.

**Return** a single flat list of strings:
- all chunks of the first document come first, then all chunks of the second, and so on;
- within each document, chunks keep their original order;
- empty inner lists add nothing;
- an empty outer list gives an empty list.

**Example**
`flatten([["a1", "a2"], [], ["b1"]])` returns `["a1", "a2", "b1"]`, because the documents are joined in order and the empty middle list adds nothing.

**How would you flatten the lists into one?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2027-01-01 | 0.1 ms | 39.6 MB |  |

_Synced by MyTokenFlow._
