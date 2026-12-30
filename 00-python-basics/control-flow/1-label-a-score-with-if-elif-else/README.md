# Label a score with if/elif/else

`python-basics.control-flow.1` · Easy · code

At Quillmate, an automated checker scores every chatbot answer between 0 and 1. The QA lead reads hundreds of these scores a day and wants a plain label next to each one, so reviewers know at a glance which answers need a human. Today people eyeball the numbers and disagree about the borderline cases. Write `grade` to turn a score into its label.

**You get**
- `score`: a number between 0 and 1, e.g. `0.8`.

**Return** one of three strings:
- `"pass"` if `score` is 0.8 or more;
- `"review"` if `score` is at least 0.5 but below 0.8;
- `"fail"` if `score` is below 0.5.
- The boundaries are inclusive: exactly 0.8 is a pass, and exactly 0.5 is a review.

**Example**
`grade(0.8)` returns `"pass"`, because exactly 0.8 counts as a pass. `grade(0.79)` returns `"review"`, because it is just under 0.8 but still at least 0.5.

**How would you turn a score into its label?**

## Versions

| Version | Date | Runtime | Memory | Notes |
|---|---|---|---|---|
| v1 | 2026-12-30 | 0.1 ms | 24.2 MB |  |

_Synced by MyTokenFlow._
