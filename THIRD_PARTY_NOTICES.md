# Third-Party Notices and Provenance

## kakenhiLaTeX

The inherited layout code identifies Taku Yamanaka as its author. Source comments
record Osaka University affiliations and the kakenhiLaTeX project history.

The following notice is preserved verbatim in `pieces/kakenhi7.tex`:

```text
Fair License

<Copyright Information>

Usage of the works is permitted provided that this
instrument is retained with the works, so that any entity
that uses the works is notified of this instrument.

DISCLAIMER: THE WORKS ARE WITHOUT WARRANTY.

[2004, Fair License: rhid.com/fair]
```

The remaining `pieces/` files retain their original source comments. This
notice is not a claim that every file is covered by that one license.

## Removed Dependencies

The unused `udline.sty` dependency and its package load in
`pieces/form00_header.tex` were removed from this clean package. Underlining is
available through the installed `ulem` package. Bundled legacy header TeX files
were also omitted because they did not match the instruction PDFs actually used.

## English Form Headers

The `subject_headers/` PDF files are inherited English form instructions.
The PDF page boxes in this review package have been cropped to the instruction
blocks, retaining the complete frames with a 2-point safety margin and
excluding the embedded page headers and unused white space. The
instruction text is unchanged. Header inclusion in `pieces/kakenhi7.tex` now
clips these boxes and adds a small paragraph gap, avoiding stale bounding-box
sidecars and overlapping text.
`tools/prepare_headers.py` records this crop procedure; the original full-page
PDFs are needed only when regenerating these assets.
They reproduce application instructions. Their exact upstream provenance and
redistribution terms have not yet been fully verified.

## Packaging

The entry point, neutral placeholders, build configuration, and documentation
were prepared for a local review package on 2026-10-23. No original private Git
history or personal application material is bundled. The original application
files were not modified.
