# Invert an index: words to document ids

`python-basics.collections.7` · Medium · code

Before building anything with vectors, the team at Owlbridge wants a basic keyword search over a few hundred internal notes. Scanning every note for every search is too slow. Instead they want an inverted index: a lookup from each word to the notes that contain it, built once up front. Write `inverted_index` to build that lookup.

**You get**
- `docs`: a dict mapping each note id to its text, e.g. `{"d1": "RAG uses retrieval", "d2": "retrieval is search"}`. It may be empty.

**Return** a dict mapping each word to a list of note ids:
- words are separated by whitespace and converted to lowercase, so "RAG" is stored as `"rag"`;
- punctuation is not removed;
- each id is listed once per word, even if the word appears several times in that note;
- each list of ids is sorted in ascending order;
- no notes gives an empty dict `{}`.

**Example**
For `{"d1": "RAG uses retrieval", "d2": "retrieval is search"}` the result is `{"retrieval": ["d1", "d2"], "rag": ["d1"], "uses": ["d1"], "is": ["d2"], "search": ["d2"]}`, because "retrieval" appears in both notes and every other word in just one.

**How would you build a lookup from every word to the ids of the notes that contain it?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2027-01-01 | 0.4 ms | 39.6 MB |  |
| v2 | 2027-01-01 | 0.4 ms | 39.6 MB |  |

_Synced by MyTokenFlow._
