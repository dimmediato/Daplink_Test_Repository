# Dental Practice Valuation: OCR, RAG and LLM Reporting

This project reads a dental practice's documents, works out what the practice really earns, and uses a language model to write a report and answer questions about it. The calculations are done in code. The model only explains them, and what it writes is checked against its sources.

**All practice data is invented.** The practice, people and figures come from `Build_Demo_Data.ipynb`. `DATA_NOTES.md` shows how each number was calculated.

## What it measures

| Measure | Question it answers | 2022 | 2023 | 2024 |
| --- | --- | ---: | ---: | ---: |
| Net income | What do the books say? | 103,455 | 35,205 | -64,887 |
| Adjusted EBITDA | What is left after paying every dentist market pay? | 180,633 | 105,080 | -12,605 |
| SDE | What could one full-time owner-dentist take? | 372,357 | 297,622 | 180,458 |

SDE is Seller's Discretionary Earnings. An adjustment counts only if the amount is in net income, comes from a ledger entry, has evidence, and would not carry over to a new owner. Adjustments can also lower earnings, for example when the practice pays its owner less than market rent.

## How it works

1. **Read the documents.** `pdftodata_PMS.ipynb` runs OCR on scanned productivity reports. `SDE_Calculation.ipynb` reads P&L detail and scanned tax summaries.
2. **Check and calculate.** `earnings.py` ties the books to the tax return, tests every adjustment, and works out SDE by two routes that must agree. If a check fails, the pipeline stops.
3. **Retrieve the rules.** `RAG/pipeline_rag.py` searches two sets of text: general method rules and this client's own record. One client's record can't be returned for another.
4. **Write and check.** The model gets the figures and the retrieved rules. Code then fails a section if it uses a figure that isn't in the sources, cites something that wasn't retrieved, or gives one provider's figure to another.

It gives a value range only when earnings are positive and the multiple has a named source. Otherwise it says why not.

## Files

| File | What it does |
| --- | --- |
| `Build_Demo_Data.ipynb` | Creates the CSVs, sample PDFs and client record |
| `SDE_Calculation.ipynb` | Works through SDE and Adjusted EBITDA step by step |
| `earnings.py` | The calculation and its checks, shared by both notebooks |
| `pdftodata_PMS.ipynb` | Scanned report to CSV, with an accuracy check |
| `RAG/RAG_Retrieval_Layer.ipynb` | Explains and tests retrieval step by step |
| `RAG/pipeline_rag.py` | The retrieval and checking code the pipeline imports |
| `RAG/Method_Standards.md` | The earnings rules, each marked with what it rests on |
| `RAG_Question_Pipeline.ipynb` | The full report and Q&A |
| `Survey_Sample.ipynb` | Analysis of an anonymous patient survey, shared with permission |

The survey notebook shows its saved results. Its source file isn't included, so it can't be re-run.

## Run it

1. Install the packages with `pip install -r requirements.txt`.
2. For the OCR notebooks, also install [Tesseract](https://github.com/tesseract-ocr/tesseract).
3. Copy `Key.env.example` to `Key.env` and add an [OpenRouter](https://openrouter.ai/) key.
4. Open `RAG_Question_Pipeline.ipynb` and run it from the top.

The first run downloads a small embedding model (about 90 MB). Cells 1 to 9 work without a key. If the default model is busy, cell 6B of the retrieval notebook tests other free ones.

## Known limits

- OCR garbles a few rows in the sample scans. Any row without five clean numbers is left blank and listed for a person to check. A digit misread as another digit can still get through.
- The number check ignores minus signs, so it would not catch a loss described as a profit.
- The checks compare the model's answer with its sources. They can't tell whether a source is itself out of date.
- Market pay and market rent are invented here. Real work needs a salary survey and a rent opinion.

## Sources for the method

- [SDE definition of the International Business Brokers Association](https://businessbrokeragepress.com/?p=738), quoted by Business Brokerage Press
- [IBBA business glossary](https://ibba.org/?p=732)
- [SCORE: EBITDA vs. SDE](https://www.score.org/articles/ebitda-vs-sde/)
- [IRS Instructions for Form 1120-S](https://www.irs.gov/instructions/i1120s)
