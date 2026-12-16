#let paper-title = [$title$]
#let authors = [$for(author)$$author$$sep$, $endfor$]
#let year = [$year$]
#let col-count = int("$columns$")
#let is-landscape = "$landscape$" == "true"
#let accent-color = rgb("#$accent-color$")
#let panel-fill = rgb("#$panel-fill$")
#let callout-tint = rgb("#$callout-tint$")
#let border-tint = rgb("#$border-tint$")

// Skala tipografi lega agar 4 kolom nyaman dipindai dan tidak dempet
#let body-size = if col-count >= 4 { 7.0pt } else if col-count == 3 { 7.6pt } else { 8.3pt }
#let table-size = if col-count >= 4 { 6.5pt } else if col-count == 3 { 7.1pt } else { 7.8pt }
#let h1-size = if col-count >= 4 { 7.8pt } else if col-count == 3 { 8.5pt } else { 9.3pt }
#let h2-size = if col-count >= 4 { 7.3pt } else if col-count == 3 { 8.0pt } else { 8.8pt }
#let h3-size = if col-count >= 4 { 7.0pt } else if col-count == 3 { 7.6pt } else { 8.3pt }
#let title-size = if col-count >= 4 { 10.2pt } else { 11.5pt }
#let footer-size = if col-count >= 4 { 6.4pt } else { 7.4pt }
#let col-gutter = if col-count >= 4 { 8.5pt } else { 9.5pt }
#let page-margin-x = if col-count >= 4 { 8mm } else { 10mm }
#let page-margin-top = if col-count >= 4 { 8mm } else { 10mm }
#let page-margin-bottom = if col-count >= 4 { 9.5mm } else { 11.5mm }

#set document(title: paper-title)
#set text(
  font: ("New Computer Modern", "Libertinus Serif", "DejaVu Sans Mono"),
  size: body-size,
  fill: rgb("#111827"),
  lang: "$lang$",
)
#set par(justify: false, leading: 0.52em, spacing: 0.50em)
#set list(spacing: 0.36em, indent: 0.25em, body-indent: 0.45em)
#set enum(spacing: 0.36em, indent: 0.25em, body-indent: 0.45em)
#show math.equation.where(block: true): set block(above: 0.42em, below: 0.42em)
#set raw(lang: none)
#show raw: set text(font: "DejaVu Sans Mono", size: 0.86em)
#show raw.where(block: true): set block(
  fill: luma(248),
  stroke: 0.35pt + luma(215),
  radius: 2pt,
  inset: 3.5pt,
  width: 100%,
)
#set table(stroke: 0.4pt + luma(140), inset: (x: 3pt, y: 2.2pt))
#show table.cell: set align(left)
#show table.cell: set text(size: table-size)
#show table.cell.where(y: 0): set text(weight: "bold")
#show figure.where(kind: table): set block(breakable: true, width: 100%, above: 0.42em, below: 0.42em)

// Pita bab tipis netral & garis kiri tegas (tidak membanjiri warna blok)
#show heading.where(level: 1): it => block(
  width: 100%,
  above: 0.72em,
  below: 0.36em,
  fill: panel-fill,
  stroke: (left: 2.2pt + accent-color, rest: 0.3pt + border-tint),
  radius: 2pt,
  inset: (x: 4.5pt, y: 2.5pt),
  text(size: h1-size, weight: "bold", fill: accent-color, it.body),
)
#show heading.where(level: 2): it => block(
  width: 100%,
  above: 0.52em,
  below: 0.26em,
  stroke: (bottom: 0.45pt + border-tint),
  inset: (bottom: 1.5pt),
  text(size: h2-size, weight: "bold", fill: accent-color, it.body),
)
#show heading.where(level: 3): it => block(
  above: 0.38em,
  below: 0.18em,
  text(size: h3-size, weight: "bold", fill: accent-color, it.body),
)

// Kotak contoh/aturan berlatar putih-abu lembut agar nyaman dipindai
#show quote.where(block: true): it => block(
  width: 100%,
  above: 0.44em,
  below: 0.44em,
  fill: callout-tint,
  stroke: (left: 1.6pt + accent-color, rest: 0.3pt + border-tint),
  radius: 2pt,
  inset: (x: 5pt, y: 3.4pt),
  it.body,
)

#set page(
  paper: "a4",
  flipped: is-landscape,
  margin: (x: page-margin-x, top: page-margin-top, bottom: page-margin-bottom),
  footer: context {
    set text(size: footer-size, fill: luma(95))
    line(length: 100%, stroke: 0.35pt + luma(180))
    v(2pt)
    grid(columns: (1fr, auto), authors, counter(page).display("(1/1)", both: true))
  },
)

// Header judul tipis & bersih dengan garis bawah tegas
#block(
  width: 100%,
  fill: panel-fill,
  stroke: (bottom: 1.2pt + accent-color, rest: 0.35pt + border-tint),
  radius: 2.5pt,
  inset: (x: 7pt, y: 3.5pt),
  grid(
    columns: (1fr, auto),
    align: (left + horizon, right + horizon),
    text(size: title-size, weight: "bold", fill: accent-color, paper-title),
    text(size: footer-size + 1pt, weight: "bold", fill: luma(70), year),
  ),
)
#v(4.5pt)

#columns(col-count, gutter: col-gutter)[
  $body$
]
