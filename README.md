# Secure by Design, Minus the Smoke and Mirrors

![Secure by Design, Minus the Smoke and Mirrors. Unofficial, not MOD or NCSC endorsed.](assets/cover/banner.png)

> **Unofficial. Not MOD or NCSC endorsed.** All examples are notional. Any resemblance to a real programme would be deeply alarming.

A no-nonsense field manual for UK Secure by Design, written for Delivery Team Security Leads, supplier assurance managers, and anyone who has been handed a 4,000-row spreadsheet and told "it's all in there".

## What this is

- A plain-English walk through the MOD SbD lifecycle, mapped to CADMID/T and the Cabinet Office principles
- Worked, clearly fictional example artefacts, starting with threat assessments and risk registers
- Simple Python "lenses" that look at one set of evidence tests through NIST CSF, Def Stan 05-138 and NCSC CAF

## The rules of the house

1. **Map once, comply many.** One version of the truth. Frameworks are just lenses.
2. **No requirement, no threat, no control.** If it can't be traced, it's waste.
3. **If it's difficult, it won't get done.**
4. **Complexity is the enemy of the truth.** Beware anyone who disagrees with a pivot table.
5. **Spreadsheets are outputs, not masters.**
6. **Question the official story.** Then bring something better.

## Meet the case studies

| Size | Programme |
|---|---|
| Large | A solar-powered nanocarbon trebuchet |
| Medium | A telepathic, witch-powered drone system |
| Small | A satellite gateway that streams brass band music to the regimental mascot |

## About the scripts (you probably don't need them)

Some parts of this book, like the evidence test set in Appendix A and the lenses in Appendix B, come with small Python scripts. If the word "script" makes you want to close the tab, don't worry: **you never have to run one to use the book.** Everything the scripts produce is already here, ready to read.

The scripts are there for one job: keeping a page tidy and consistent when someone changes the data behind it. Think of them as the mail merge, not the letter.

**If you just want to read or use the tests**, open the appendix in the manual. Done.

**If you want to adapt the tests for your own programme**, open `data/evidence-tests.csv` in Excel, LibreOffice or Notepad. It's a plain list. Add a row, change the wording, delete what you don't need. That file is the real thing; the appendix page is just a nicer view of it.

**If you want to rebuild the appendix pages after changing the list**, you'll need Python 3. That's all:

- No extra software to install, no add-ons, no internet connection.
- No administrator rights.
- They read the lists in the `data` folder and write a few pages in the `docs` folder and some lists in `lens/output`. They don't touch anything else on your machine.
- Each script is short, plain and commented, so you (or your IT security team) can read the whole thing in a few minutes before running it.

To run it, open a command prompt in the book's folder and type:

```
python lens/build_all.py
```

If it finds a mistake in the list, such as a CSF reference that doesn't exist, it tells you in plain words and changes nothing.

The big principles and steps pictures, and the crosswalk in Appendix C, come from scripts in `tools/figures`, same rules as above. To redraw them after editing a script, run `python tools/figures/build_figures.py`.

**On a locked-down work machine?** Many MOD and supplier desktops don't have Python, or don't allow new programs. That's normal and not a problem: edit the list in Excel, and rebuild the page on any machine you're allowed to use, or ask whoever looks after your copy of the book to do it. Please don't raise a software request on our account.

## Reading it

Start at [docs/index.md](docs/index.md), or the [Introduction](docs/manual/00-introduction.md). A website version can be built with MkDocs; see [About](docs/about.md) for who wrote this and the full disclaimer.

**Building the website.** The diagrams are written as Mermaid text in the chapters and drawn to plain SVG pictures at build time, so the finished site runs no diagram script and makes no outside requests. That makes it fine on locked-down networks, and the diagrams print. You need Python 3 and Node.js 22:

```
pip install -r requirements-docs.txt
npm ci
npm run diagrams
mkdocs build --strict
```

If you edit a diagram and forget `npm run diagrams`, the build stops and tells you which page needs it.

## Licence

Text: [CC BY 4.0](LICENSE-CONTENT.md). Code: [MIT](LICENSE). The Def Stan 05-138 mapping data remains Crown copyright and is included only for cross-reference.

## Status

Draft, chapter by chapter. Corrections from people doing the job are very welcome: open an issue.
