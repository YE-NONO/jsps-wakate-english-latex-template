# JSPS KAKENHI Wakate: Unofficial English LaTeX Template

A blank English LaTeX template for the uploaded research proposal document
for KAKENHI Early-Career Scientists (Wakate / 若手研究). It independently adapts
the structure and layout of the Japanese application form through an
English-customized kakenhiLaTeX project.

**This is an unofficial, independently prepared template. It is not issued,
approved, or endorsed by JSPS, and it is not an official English translation.**

## Official Forms and Version

JSPS provides official English Word and PDF forms. This repository offers a
LaTeX alternative, not an official form or an official JSPS endorsement.
The form engine derives from the Japanese-form kakenhiLaTeX layout; English
instruction PDFs were inherited from the adapted source project. Their
inclusion does not make this LaTeX package an official JSPS document.

- [Official JSPS application information](https://www.jsps.go.jp/english/e-grants/howtoapply.html)
- [Official call and application forms](https://www.jsps.go.jp/j-grantsinaid/02_koubo/kiban.html)

The inherited source includes a `form02_2026_header.tex` file. It has not been
independently certified against the FY2027 or any later official form. The year
in the original filename is retained as provenance, not a compatibility claim.
Compare the instructions, headings, margins, font rules, and page limits with
the official documents for your application year before submission.

## Contents

- `main.tex`: entry point, placeholder applicant details, and package settings.
- `sections/`: three editable proposal sections and a template notice.
- `pieces/`: inherited form layout and section pagination.
- `subject_headers/`: cropped English instruction headers as PDF.
- `latexmkrc`: pLaTeX + dvipdfmx configuration.
- `preview.pdf`: compiled blank-template preview.
- `THIRD_PARTY_NOTICES.md`: attribution and inherited licensing information.
- `tools/prepare_headers.py`: optional maintenance tool that crops original
  instruction PDFs using both text and frame bounds, retaining all four sides.

No personal proposal text, actual research figures, publication list, data,
reviewer comments, or original Git history are included.

## Local Build

Install a TeX distribution with Japanese language support (tested locally with
TeX Live 2026). From this directory run:

```sh
latexmk -pdfdvi main.tex
```

The output is `main.pdf`. The main document requires pLaTeX and dvipdfmx;
pdfLaTeX, XeLaTeX, and LuaLaTeX are not drop-in replacements for this source.

## Overleaf

Upload the ZIP contents as a new project and set `main.tex` as the main
document. Keep the supplied `latexmkrc`: it specifies the pLaTeX/dvipdfmx build
pipeline. Start with the LaTeX compiler option and a TeX Live version with the
required packages. This cleaned package has been tested locally; its Overleaf
build has not yet been independently tested.

## Editing

1. Replace the project, institution, and applicant placeholders in `main.tex`.
2. Write the proposal in the three files under `sections/`.
3. Use the subsection headings as examples, not mandatory official wording.
4. Insert your own figures and verified references if required.
5. Inspect the complete PDF before submission, including continuation pages.

The distributed preview displays an unofficial-template notice directly below
the `[SUMMARY]` heading. Keep it when sharing the blank template. For an actual
application PDF, after checking the official requirements, change
`\TemplateNoticetrue` to `\TemplateNoticefalse` in `main.tex`. This hides only
the preview notice; it does not change the source comments or README disclaimer.

The inherited layout allocates 4 pages for the research plan, 2 for ability and
environment, and 1 for ethics. It pads unused space to preserve section page
positions, so a short placeholder draft still produces 7 pages. Overflow must
be checked when real content is added.

## Attribution and Reuse

The underlying kakenhiLaTeX code credits Taku Yamanaka. The inherited English
adaptation and the clean packaging should not be represented as authorship of
the underlying engine. Retain the source notices. See `THIRD_PARTY_NOTICES.md`.

A package-wide license has not yet been selected: the included upstream files
do not all carry identical notices. Review this before describing the whole
repository as MIT-licensed or assigning any other blanket license.
