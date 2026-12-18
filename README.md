# Patent Evidence Hunter

Patent Evidence Hunter puts the US patent documents cited against a patent into **one** SubQ Savant request and asks for candidate quotes for each element of a claim. A small program then checks every quote against the source text.

![Result of the real run](out/demo.png)

## Measured result

The demo reads claim 1 of US 8,155,672 (location-based event processing) against the 117 US patent documents that Google Patents lists as cited, plus three papers from its public prosecution file. This is one real run from December 18, 2026, saved in [`out/run.json`](out/run.json).

| | |
|---|---|
| Requests | 1 |
| Documents | 120 |
| Prompt tokens, as reported by the API | 1,626,810 |
| Output tokens (reasoning included) | 35,579 |
| Time | 451 s |
| Quotes found word for word in the document the model named | 24 of 28 |
| Quotes that are real but credited to the wrong document | 4 of 28 |
| Quotes not found anywhere in the corpus | 0 of 28 |
| Quotes the model itself rated only a partial match to the claim element | 26 of 28 |

Quote matching ignores case, punctuation and spacing.

## How Savant is used

`hunt.py` sends the full text of all documents to `subq-savant-1.4` in a single Chat Completions request, with a JSON schema for the answer. There is no chunking, embedding, retrieval or second pass.

The request needs the long context because the questions are about the whole set:

- which documents disclose the most elements when each is read as a whole
- which pairs of documents could cover each other's gaps
- what the set does **not** contain

A retriever has to guess the right words first. Here the claim says "derived event stream" and "user agent", while the cited patents describe similar ideas in other words, such as a tag document that makes a phone dial a number. We have not benchmarked this against a retrieval system.

## Why the checker matters

In this run Savant credited four real quotes to the wrong patent. In patent work, that mistake can ruin a claim chart. The checker searches the whole corpus for each quote, flags the wrong citation and names a document that does contain the quote. One of the four quotes appears in 12 documents, so the checker shows the first match only.

## Run it

Python 3.9 or later, with no packages to install.

```bash
python3 fetch_refs.py                # download the 117 cited patents from Google Patents
python3 test_verify.py               # test the quote checker
python3 hunt.py pack                 # show corpus size without sending anything
export SUBQ_API_KEY=...
python3 hunt.py run                  # one request, then out/run.json and out/report.html
python3 hunt.py verify out/run.json  # check a saved run again, no key needed
```

To try another patent, edit `target.json` and `corpus/refs.txt`. `notes.txt` holds the human notes shown in the report, so clear it for a new run.

The three prosecution papers are not in this repository because they name individuals. Without them the request has 117 documents, and the checker cannot confirm the one quote taken from those papers. You can add your own text files in `corpus/record/`.

## Limits

- **A verified quote is not a legal conclusion.** It means the words exist in that document, not that they meet the claim element. This is a research aid, not legal advice.
- **The model made factual mistakes.** It said three references named by the examiner were missing, but all three were in the corpus. [`notes.txt`](notes.txt) lists what we checked by hand.
- **Its "not found" answer is unproven.** Savant found no cited patent that explicitly discloses the last element as claimed. We did not read all 117 patents to confirm that.
- **This is one run on one patent.** Savant samples at temperature 1, so another run will choose different quotes.
- **The corpus has gaps.** The three non-patent references and all drawings are left out. The prosecution papers are OCR text.

## Credits

Built with SubQ Savant for The Contextmaxxing Competition. Claude Code helped write the code and this README. Patent texts come from Google Patents and are not redistributed here. MIT license.
