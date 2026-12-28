> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

# Get the files

Everything in this book that you might want to filter, sort, paste into your own tracker or mangle beyond recognition is a plain file. You can download it straight from this website. No GitHub account, no software, no form to fill in.

The files are served from this site rather than from GitHub, because GitHub is blocked on plenty of work networks and this site usually isn't. If your network blocks this site too, well, you're reading this somehow.

## The whole book as a PDF

<!-- Plain HTML link on purpose: the PDF is made after MkDocs builds the site
     (npm run pdf), so MkDocs can't check it and would otherwise fail the
     strict build. The ../ is because this page is served at get-the-files/. -->
<a class="md-button md-button--primary" href="../files/sbd-minus-smoke-and-mirrors.pdf" download>Download the book (PDF)</a>

Every chapter, worked example and appendix in one file, with the cover, the diagrams and the same disclaimer at the foot of every page. It's built from the same pages as this website each time the site is published, so the two never disagree. If they somehow do, the website wins.

It's a big file (a few megabytes, about 180 pages), mostly because of the diagrams. Links between chapters jump within the PDF; links to downloads go to this website.

## The whole book for Kindle and other e-readers

<!-- Plain HTML link for the same reason as the PDF: tools/epub/build-epub.py
     makes the file after MkDocs builds the site. -->
<a class="md-button md-button--primary" href="../files/sbd-minus-smoke-and-mirrors.epub" download>Download the book (EPUB)</a>

The same words as the website and the PDF, rebuilt with them each time the site is published, and set for a small screen. Wide tables become one entry per row, because a seven-column table on a six-inch screen is a punishment. Wide diagrams are redrawn tall.

To read it on a Kindle, upload the file to Amazon's [Send to Kindle](https://www.amazon.co.uk/sendtokindle) page. Apple Books, Kobo and most other reading apps open it directly. A copy on your e-reader won't update itself, so check the date on its first page now and then, and come back here for a fresh one.

## The quick way: one zip

[Download everything (zip)](files/sbd-minus-smoke-and-mirrors-files.zip){ .md-button .md-button--primary }

It holds the data lists, the lens outputs, the scripts, the manual's text and both licences, in the same folders as the repository. Unzip it and the scripts work from there.

Some mail guards and web proxies take a dim view of zips with scripts inside. If yours eats it, use the single files below. The lists are the useful bit anyway.

## The lists (open in Excel)

| File | What it is | Where it's explained |
|---|---|---|
| [evidence-tests.csv](files/evidence-tests.csv) | The evidence tests. The master copy, the single version of the truth. | [Appendix A](manual/appendix-a-evidence-tests.md) |
| [tests-by-csf-2.0.csv](files/lens-output/tests-by-csf-2.0.csv) | Every CSF 2.0 outcome and the tests that evidence it | [Appendix B, Lens 1](manual/appendix-b-lenses.md) |
| [tests-by-csf-1.1.csv](files/lens-output/tests-by-csf-1.1.csv) | The same for CSF 1.1, for scoring CAAT, whose questions still appear to be based on 1.1 | [Appendix B, Lens 1](manual/appendix-b-lenses.md) |
| [tests-by-caf-3.1.csv](files/lens-output/tests-by-caf-3.1.csv) | CAF v3.1 IDs and the tests to start from, worked out through 05-138. IDs only | [Appendix B, Lens 1](manual/appendix-b-lenses.md) |
| [05-138-controls-and-tests.csv](files/lens-output/05-138-controls-and-tests.csv) | Each Def Stan 05-138 control, its levels, and the tests that line up with it | [Appendix B, Lens 2](manual/appendix-b-lenses.md) |
| [csf-2.0-outcomes-without-a-test.csv](files/lens-output/csf-2.0-outcomes-without-a-test.csv) | CSF 2.0 outcomes with no test, for you to decide whether that's a gap | [Appendix B, Lens 3](manual/appendix-b-lenses.md) |
| [tests-without-a-05-138-link.csv](files/lens-output/tests-without-a-05-138-link.csv) | Tests that no 05-138 control maps to | [Appendix B, Lens 3](manual/appendix-b-lenses.md) |
| [spanner-risks.csv](files/examples/spanner-risks.csv), [spanner-controls.csv](files/examples/spanner-controls.csv) | The notional SPANNER risk register and control list. Copy and rename them to run Lens 4 on your own capability | [Worked example 2](manual/worked-example-lenses.md) |
| [spanner-sro-view.csv](files/lens-output/spanner-sro-view.csv), [spanner-caat-view.csv](files/lens-output/spanner-caat-view.csv), [spanner-supplier-view.csv](files/lens-output/spanner-supplier-view.csv) | Lens 4's three views of SPANNER: per risk for the SRO, per CSF outcome for CAAT, per control for the supplier | [Worked example 2](manual/worked-example-lenses.md) |
| [spanner-golive-controls.csv](files/examples/spanner-golive-controls.csv), [spanner-golive-risks.csv](files/examples/spanner-golive-risks.csv), [spanner-golive-sro-view.csv](files/lens-output/spanner-golive-sro-view.csv), [spanner-golive-caat-view.csv](files/lens-output/spanner-golive-caat-view.csv) | SPANNER at go-live, after the ITHC findings were triaged into the register, with finding IDs in the evidence column, and Lens 4's SRO and CAAT views of it | [Worked example 4](manual/worked-example-remediation.md) |
| [drone-risks.csv](files/examples/drone-risks.csv), [drone-controls.csv](files/examples/drone-controls.csv), [drone-sro-view.csv](files/lens-output/drone-sro-view.csv), [drone-caat-view.csv](files/lens-output/drone-caat-view.csv), [drone-supplier-view.csv](files/lens-output/drone-supplier-view.csv) | The notional witch-powered drone at go-live: its risks and controls, and Lens 4's three views of them | [Worked example 5](manual/worked-example-medium-system.md) |
| [def-stan-05-138-csf.csv](files/def-stan-05-138-csf.csv) | 05-138 control IDs, short names, levels, CSF links and CAF v3.1 links, from MOD's published Issue 4 mapping. No requirement text. | [Appendix A](manual/appendix-a-evidence-tests.md) |

They're CSV: plain text in columns. Excel, LibreOffice and Notepad all open them. If your browser shows the text instead of downloading it, right-click the link and choose *Save link as*.

## The scripts (optional, honestly)

You never have to run a script to use this book. Most of them only exist to rebuild the appendix pages and the lists above after someone changes the tests. The exception is Lens 4, which you can point at your own capability's risks and controls ([worked example 2](manual/worked-example-lenses.md) shows how). They need Python 3 and nothing else: no extra packages, no internet, no admin rights. Each is short and commented, so you or your IT security team can read the lot before running anything.

| Script | What it does |
|---|---|
| [build_all.py](files/lens/build_all.py) | Checks the tests, then rebuilds both appendices and all the lists. The only one you'd normally run. |
| [build_appendix.py](files/lens/build_appendix.py) | Rebuilds Appendix A on its own |
| [lens_framework.py](files/lens/lens_framework.py) | Lens 1: tests by CSF outcome, and by CAF v3.1 |
| [lens_supplier.py](files/lens/lens_supplier.py) | Lens 2: tests by 05-138 control and level |
| [lens_gaps.py](files/lens/lens_gaps.py) | Lens 3: gaps, both ways |
| [lens_capability.py](files/lens/lens_capability.py) | Lens 4: one capability's risks and controls, as SRO, CAAT and supplier views |
| [sbd_data.py](files/lens/sbd_data.py) | Shared helpers: reads the lists, checks CSF and CAF IDs |

The scripts expect the repository's folder layout (`data/`, `lens/`, `docs/manual/`), so the zip is the easier route if you want to run them. From the unzipped folder, type `python lens/build_all.py`.

## The whole book, from GitHub

If you can reach GitHub, the full source lives at [github.com/framey666/sbd-minus-smoke-and-mirrors](https://github.com/framey666/sbd-minus-smoke-and-mirrors). The GitHub link at the top of every page goes there too. From there you can:

- press the green **Code** button, then **Download ZIP**, for everything including this website's source
- clone it, if you're that way inclined: `git clone https://github.com/framey666/sbd-minus-smoke-and-mirrors.git`
- open an issue to tell me what's wrong, out of date or unhelpfully vague

## What you're allowed to do with them

| What | Licence | In short |
|---|---|---|
| The written content and the evidence tests | [CC BY 4.0](files/LICENSE-content-CC-BY-4.0.txt) | Share it, adapt it, use it at work. Say where it came from. |
| The scripts | [MIT](files/LICENSE-code-MIT.txt) | Do what you like. Keep the copyright notice. No warranty. |
| The 05-138 IDs, names, and CSF and CAF links | Crown copyright | From MOD's published mapping, so not covered by CC BY. Included only for cross-reference, and they turn up in the lens lists too. Read the standard itself for the requirements. |

None of this makes the book official, endorsed, or a substitute for your SRO, your contract or your security authorities. See [About](about.md).
