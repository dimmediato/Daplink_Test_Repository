# Dental Practice Valuation: OCR, RAG and LLM Reporting

What does a dental practice really earn once you strip out the owner's personal costs, one-time bills and unusual pay? This project works that out from the practice's books, then uses a language model to explain the result in a written report and answer questions about it.

**The math is done in code, never by the model.** The model gets finished figures and the rules behind them. Every figure it writes must come from the practice's data or a cited passage. Text that breaks that rule is withheld.

**All practice data is invented**, including the people. `Build_Demo_Data.ipynb` creates it, and `DATA_NOTES.md` shows how each number was calculated.

## The result

| Measure | Question it answers | 2022 | 2023 | 2024 |
| --- | --- | ---: | ---: | ---: |
| Net income | What do the books say? | 103,455 | 35,205 | -64,887 |
| Adjusted EBITDA | What is left after paying every owner market pay? | 180,633 | 105,080 | -12,605 |
| Seller's Discretionary Earnings (SDE) | What could one full-time owner-dentist take? | 372,357 | 297,622 | 180,458 |

In 2024 the same practice still paid off for a dentist who would work in it, but lost money for a group that would have to hire one. That is why the two measures are kept apart.

## How it works

```mermaid
flowchart LR
    A[Books, tax return,<br>productivity data] --> B{Do the books<br>pass every check?}
    B -- no --> X[Stop]
    B -- yes --> C[Calculate SDE and<br>Adjusted EBITDA]
    C --> E[Language model<br>writes the text]
    D[Method rules and<br>client record] --> R[Find the relevant<br>passages] --> E
    E --> F{Every figure<br>and citation<br>checks out?}
    F -- yes --> G[Report and answers]
    F -- no, up to 2 retries --> E
    F -- still no --> W[Text withheld,<br>calculated facts shown]
```

### 1. Check the books

`earnings.py` stops the run if anything is wrong. It checks that:

- the books match the tax return, to within a dollar
- each adjustment is to an account in that year's P&L, for no more than was charged to it
- each adjustment has evidence listed, and nothing is counted twice
- SDE comes out the same by two separate routes

Adjustments can lower earnings too. This practice pays its owner less than market rent, so its earnings are reduced by the difference.

### 2. Find the relevant rules

`RAG/pipeline_rag.py` splits two documents into 33 short passages: the general method rules and this client's own record. It searches them by meaning, using a small embedding model that runs on your computer. Each question gets four passages, at least two from each document, so the client's details can't crowd out the rules.

A client's passages are blocked from any search made for a different client.

### 3. Write and check

The model is told to quote figures exactly and to cite a passage for every rule. Its text is then checked before anyone sees it:

| Check | What it catches |
| --- | --- |
| Unsupported figure | A number that isn't in the data or in a passage cited in the same paragraph. This covers small counts, percentages, and numbers written as words. |
| Wrong sign | A loss written as a profit, or the reverse |
| Wrong label | One year's or one measure's result given to another |
| Wrong provider | One dentist's production credited to another |
| Bad citation | A source that wasn't retrieved, or doesn't exist |
| Missing citation | A report section, or an answer to a "why" question, that cites nothing |
| Leaky refusal | "I can't answer that" followed by figures anyway |

If a check fails, the model gets two more tries and is told what was wrong. If it still fails, its text is withheld and the reader sees the calculated facts instead. The notebook plants ten mistakes every time it runs, and stops if any of them gets through.

The report gives a value range only if earnings are positive and someone has supplied a multiple with a named source. None is supplied here, so it explains why there is no range.

## The other notebooks

These stand on their own. The report reads the demo CSVs, not their output.

- **`SDE_Calculation.ipynb`** walks through the earnings calculation one step at a time. It reads the sample P&L files and scanned tax summaries, and confirms they match the CSVs. It also makes five mistakes on purpose to show they get caught.
- **`pdftodata_PMS.ipynb`** turns scanned productivity reports into tables with OCR. A row without five clean numbers is left blank and listed for a person to check.
- **`RAG/RAG_Retrieval_Layer.ipynb`** builds the search step by step and explains each choice.
- **`SQL/`** holds the Postgres queries behind an earlier Retool dashboard. They run on the demo CSVs once those are loaded as tables. The `{{ }}` parts are Retool dropdown values.
- **`Survey_Sample.ipynb`** analyzes an anonymous patient survey, shared with permission. It shows saved results only, because the source file isn't included.

## Run it

1. Run `pip install -r requirements.txt`.
2. Copy `Key.env.example` to `Key.env` and add an [OpenRouter](https://openrouter.ai/) key.
3. Open `RAG_Question_Pipeline.ipynb` and run it from the top. It saves the report as `Demo_Report.md`.

The first run downloads the embedding model, about 90 MB. Cells 1 to 9 work without a key. A full run makes 12 to 36 model calls, depending on retries, so check your daily limit. If the default model is busy, cell 6B of the retrieval notebook tests other free ones.

`SDE_Calculation.ipynb` and `pdftodata_PMS.ipynb` also need [Tesseract](https://github.com/tesseract-ocr/tesseract).

## Known limits

- The code checks that evidence is listed for an adjustment. A person still has to judge whether it is good enough.
- A real figure can still be attached to the wrong claim. The checks for that cover year, measure and dentist, and only when a sentence names just one of them.
- The checks cover figures and citations. They don't judge whether the reasoning is sound.
- The checks can't tell whether a source is itself wrong or out of date.
- OCR can still misread one digit as another without being flagged.
- Market pay and market rent are invented. Real work needs a salary survey and a rent opinion, and an accountant should review the method.

## Sources for the method

- [SDE definition of the International Business Brokers Association](https://businessbrokeragepress.com/?p=738), quoted by Business Brokerage Press
- [IBBA business glossary](https://ibba.org/?p=732)
- [SCORE: EBITDA vs. SDE](https://www.score.org/articles/ebitda-vs-sde/)
- [IRS Instructions for Form 1120-S](https://www.irs.gov/instructions/i1120s)
