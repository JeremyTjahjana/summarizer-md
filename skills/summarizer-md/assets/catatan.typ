#let paper-title = [$title$]
#let running-title = [$if(running-title)$$running-title$$else$$title$$endif$]
#let authors = [$for(author)$$author$$sep$, $endfor$]
#let year = [$year$]
#let accent-color = rgb("#$accent-color$")
#let panel-fill = rgb("#$panel-fill$")
#let callout-tint = rgb("#$callout-tint$")
#let border-tint = rgb("#$border-tint$")
#let shadow = rgb("#$shadow-color$")

#set document(title: paper-title)
#set text(
  font: ("New Computer Modern", "Libertinus Serif", "DejaVu Sans Mono"),
  size: 12pt,
  lang: "$lang$",
)
#set par(justify: true, leading: 0.75em, spacing: 0.9em)
#set list(spacing: 0.85em)
#set enum(spacing: 0.85em)
#show math.equation.where(block: true): set block(above: 0.95em, below: 0.95em)
#set raw(lang: none)
#show raw: set text(font: "DejaVu Sans Mono", size: 0.86em)
#show raw.where(block: true): set block(
  fill: luma(247),
  stroke: 0.5pt + luma(215),
  radius: 4pt,
  inset: 7pt,
  width: 100%,
)
#set table(stroke: 0.5pt + luma(70), inset: (x: 6pt, y: 4.5pt))
#show table.cell: set align(left)
#show table.cell: set par(justify: false)
#show table.cell.where(y: 0): set text(weight: "bold")
#show quote.where(block: true): it => block(
  width: 100%,
  above: 0.8em,
  below: 0.8em,
  fill: callout-tint,
  stroke: (
    left: 3pt + accent-color,
    top: 0.45pt + border-tint,
    right: 0.45pt + border-tint,
    bottom: 0.45pt + border-tint,
  ),
  radius: (right: 4pt, left: 1.5pt),
  inset: (left: 10pt, right: 10pt, y: 7pt),
  it.body,
)
#show outline.entry.where(level: 1): set text(weight: "bold")

#set page(
  paper: "a4",
  margin: (x: 25mm, y: 25mm),
  header: context {
    if counter(page).get().first() > 1 {
      set text(size: 10pt)
      grid(columns: (1fr, auto), smallcaps(running-title), year)
      v(3pt)
      line(length: 100%, stroke: 0.65pt)
    }
  },
  footer: context {
    set text(size: 10pt)
    line(length: 100%, stroke: 0.65pt)
    v(3pt)
    grid(columns: (1fr, auto), authors, counter(page).display("(1/1)", both: true))
  },
)

#let title-text = align(center, text(size: 16pt, weight: "bold", paper-title))
#let title-panel(fill, stroke, body) = block(
  width: 100%,
  inset: (y: 4pt, x: 8pt),
  radius: 5pt,
  fill: fill,
  stroke: stroke,
  body,
)
#place(dx: 2pt, dy: 2pt, title-panel(shadow, none, hide(title-text)))
#title-panel(panel-fill, 0.8pt + accent-color, title-text)

#block(width: 100%, stroke: 0.75pt, radius: 5pt, inset: 8pt, {
  set text(size: 11.5pt)
  set par(justify: false)
  outline(title: [Daftar Isi], depth: 2)
})

$body$
