THESIS PROPOSAL

Build from this repository directory with a TeX distribution that includes
latexmk, pdfLaTeX and BibTeX (for example, MacTeX or TeX Live):

    latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build proposal.tex

The complete proposal is written to build/proposal.pdf. latexmk runs BibTeX
and repeats LaTeX as needed to resolve citations and cross-references.

For the proposed-research chapter alone:

    latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build proposed-research-standalone.tex

The chapter review copy is written to build/proposed-research-standalone.pdf.

Edit proposal.tex for the document structure and title page, chapters/*.tex
for chapter text, and bibs/proposed-research.bib for the proposed-research
references. The title page uses assets/cmu-seal-r.png. The two paper chapters
are embedded PDFs in assets/.

For Overleaf, upload proposal.tex, proposed-research-standalone.tex,
chapters/, bibs/ and assets/. Select proposal.tex as the main document and
pdfLaTeX as the compiler. No files outside this repository are needed.
