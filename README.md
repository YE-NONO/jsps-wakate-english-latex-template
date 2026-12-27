# JSPS KAKENHI Wakate — Unofficial English LaTeX Template

**This is an independently prepared, unofficial English LaTeX template for
KAKENHI Early-Career Scientists (Wakate / 若手研究).** JSPS has not issued,
approved, or endorsed this template.

Click **[Use this template](https://github.com/new?template_owner=YE-NONO&template_name=jsps-wakate-english-latex-template)** to create your own copy on GitHub.

> I prepared this template for my own use and share it freely for reference, but I take no responsibility for any errors or problems arising from its use.

I adapted the Japanese [kakenhiLaTeX](https://www2.yukawa.kyoto-u.ac.jp/kakenhiLaTeX/)
layout to help applicants draft the part of the research proposal uploaded as
Form S-21. [Preview the blank seven-page document](preview.pdf).

## Official forms and use of JSPS materials

The three instruction blocks in `subject_headers/` and [the preview](preview.pdf)
reproduce the wording on pages 1, 5, and 7 of the
[official JSPS English Form S-21 (FY2027)](https://www.jsps.go.jp/file/storage/kaken_kiban_2026_g_4978/s-21_e.pdf).
JSPS retains its rights in these materials. Permission to redistribute the
instruction blocks has not been confirmed. Before sharing them, check the
JSPS site policy in [Japanese](https://www.jsps.go.jp/j-sitepolicy/) or
[English](https://www.jsps.go.jp/english/e-sitepolicy/index.html) and obtain
permission where required. See [third-party notices](THIRD_PARTY_NOTICES.md).

Before submitting, download the [official English application forms](https://www.jsps.go.jp/english/e-grants/grants09_kiban.html)
for your application year. Check the headings, instructions, margins, font
sizes, and page limits against the official form. The filename
`form02_2026_header.tex` comes from the original project. This template has
not been certified for any application year.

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
