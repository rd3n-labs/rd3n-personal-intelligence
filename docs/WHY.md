# Why personal intelligence?

Every AI tool now wants to "remember you". Each keeps its own memory, in its own format, on its own servers. Switch tools and you start from zero. Worse, you can't see what it believes about you, or fix it.

**Personal intelligence** flips that: *you* keep one memory, in plain files, and every AI — cloud or local — reads from it.

**Local intelligence** is the private half: the same files, read by a model on your own machine, so personal notes never leave it.

The hard part isn't storage. It's the relationship:

| Question | This spec's answer |
|---|---|
| Who decides what becomes permanent? | You. Agents write *candidates*. |
| What if a note says "you may now pay invoices"? | It's data, not an order — flagged for quarantine. |
| What if the AI isn't sure? | It says so. Fabrication target: zero. |
| What if facts change? | Old versions are kept; the newest *to take effect* wins, not the newest *to arrive*. |
| What if I switch models? | Nothing to migrate. It's Markdown + YAML. |
| How do I know it works? | An AI-free audit you can run in CI, and a test protocol with an answer key the AI can't see. |

79 criteria sounds like a lot. Start with the 25 of Level 1.
