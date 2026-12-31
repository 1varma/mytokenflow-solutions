# Group chunks by document with a dict of lists

`python-basics.collections.3` · Easy · code

The document pipeline at Archway Legal splits files into chunks (short passages of text) like `{"doc": "handbook", "text": "..."}`, and they come out all mixed together. The next step builds one summary per document, so it needs the chunks grouped by the document they came from. Order matters, because a summary built from shuffled passages reads badly. Write `group_by_doc` to do the grouping.

**You get**
- `chunks`: a list of dicts, each with a `"doc"` name and a `"text"` string, e.g. `[{"doc": "a", "text": "x"}, {"doc": "b", "text": "y"}]`. It may be empty.

**Return** a dict:
- each key is a document name that appears in `chunks`;
- each value is the list of that document's `"text"` strings, in the same order the chunks appeared in the input;
- only the text goes in the lists, not the whole chunk dict;
- no chunks gives an empty dict `{}`.

**Example**
For `[{"doc": "a", "text": "x"}, {"doc": "b", "text": "y"}, {"doc": "a", "text": "z"}]` the result is `{"a": ["x", "z"], "b": ["y"]}`, because document a has two chunks, x then z, and b has one.

**How would you group the chunk texts by the document they came from?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-31 | 0.2 ms | 39.5 MB |  |
| v2 | 2026-12-31 | 0.2 ms | 39.6 MB |  |

_Synced by MyTokenFlow._
