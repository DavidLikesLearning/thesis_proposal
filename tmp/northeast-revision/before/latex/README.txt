THESIS PROPOSAL LATEX — ANNA'S EPP TEMPLATE

Build from this directory:
    latexmk -pdf -outdir=build proposal.tex

For XeLaTeX:
    latexmk -xelatex -outdir=build-xetex proposal.tex

Main file: proposal.tex
Compiled document: build/proposal.pdf (also copied to proposal.pdf).

FORMAT
Adapted from ../Anna_EPP_Proposal_Template/main.tex: 12-point report,
A4 paper, 160 mm text width, 25 mm top/bottom margins, Computer Modern-style
fonts, standard report chapter headings, CMU seal title page, committee page,
numbered introduction, research chapters and a final completion timeline.
The template's unused example chapters, acknowledgments, appendices and empty
bibliography files are omitted. Existing references remain with their chapters.
Anna's original template folder is unchanged.

STRUCTURE
Front matter: chapters/committee.tex. Joseph F. DeCarolis is chair; M. Granger Morgan
and Paulina Jaramillo are members. An external member remains to be selected;
three tentative candidates are listed in small text. The title retains the source draft date.
Chapter 1: chapters/introduction.tex, adapted from the existing proposal overview.
Chapter 2: chapters/hvdc.tex, converted from the HVDC Word draft. Text,
citations, tables and embedded images are retained; image equations and the
source figure/table numbers are preserved. Figures fit the template text width;
the project inventory uses 9-point type on one landscape page.
Chapter 3: assets/three-pillars.pdf, the original three-pillars paper draft,
included with pdfpages. It retains its journal layout. Original bottom page
numbers are hidden by a crop, with continuous proposal page numbers added.
To update it, edit the paper's source and replace the PDF. Its main sections
are linked in the contents via addtotoc entries in proposal.tex. If source
pagination changes, update those PDF page numbers (currently 1, 2, 8, 8, 8).
Chapter 4: assets/grid-expansion-ai.pdf, rebuilt December 6, 2026 from
../_Energy_and_AI__TEP_and_OTS_wit_AI/main.tex, Sections/, references.bib,
and the accompanying Elsevier class/style files. The updated 13-page paper
retains its journal layout, highlights, results tables, and references.
Its Introduction, Methodology, Results, and References are linked in the
contents from source PDF pages 2, 4, 9, and 10. The source footer is cropped
and continuous proposal page numbers are supplied. Update these mappings
if replacing the paper PDF. The upstream folder is unchanged; the local
source snapshot and build are under tmp/gridai-refresh/source/.
Chapter 5: chapters/proposed-research.tex. Revised December 6 around BAAJA,
economic/ecological/health objectives, zonal-to-nodal siting, required DC
validation/expansion, and optional AC validation/repair. Its bibliography is
bibs/proposed-research.bib; citations are built with BibTeX and natbib.
Chapter 6: chapters/timeline.tex, the existing staged work plan and candidate
papers moved from proposed research. Calendar dates and the defense date
remain to be agreed; study years are not completion dates.

CHAPTER-ONLY REVIEW COPY
    latexmk -pdf -outdir=build proposed-research-standalone.tex
The standalone file inputs the same chapter and bibliography as the thesis.
PROPOSAL.md is a readable mirror, generated from the chapter with pandoc:
    pandoc latex/chapters/proposed-research.tex -f latex -t gfm --standalone --citeproc --bibliography=latex/bibs/proposed-research.bib -o PROPOSAL.md
Run that command from the repository root. Edit the LaTeX chapter first.

SOURCE REGENERATION
Optional: python3 prepare_sources.py regenerates only hvdc.tex from the
historical HVDC Word draft. The proposed-research chapter and timeline are
manually authored sources and are deliberately preserved. The old proposal
Word file remains historical and is not synchronized by this revision.
Backups of the prior chapter, timeline, and Markdown are in tmp/baaja-revision/.

OVERLEAF
This folder is self-contained. Upload proposal.tex, chapters/, bibs/, and assets/;
select proposal.tex as the main document and pdfLaTeX or XeLaTeX as compiler.
The root-level thesis-proposal-latex.zip contains this upload-ready project.
