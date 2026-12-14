#let paper-title = [$title$]
#let running-title = [$if(running-title)$$running-title$$else$$title$$endif$]
#let authors = [$for(author)$$author$$sep$, $endfor$]
#let year = [$year$]
#let shadow = rgb("#8293a0")

#set document(title: paper-title)
#set text(font: "New Computer Modern", size: 12pt, lang: "$lang$")
#set par(justify: true, leading: 0.75em, spacing: 0.9em)
#set list(spacing: 0.85em)
#set enum(spacing: 0.85em)
#show math.equation.where(block: true): set block(above: 0.95em, below: 0.95em)
#set raw(lang: none)
#show raw: set text(font: "DejaVu Sans Mono", size: 0.86em)
#show raw.where(block: true): set block(fill: luma(246), inset: 5pt, width: 100%)
#set table(stroke: 0.5pt + black, inset: (x: 4pt, y: 3pt))
#show table.cell: set align(left)
#show table.cell: set par(justify: false)
#show table.cell.where(y: 0): set text(weight: "bold")
#show quote.where(block: true): it => block(above: 0.65em, below: 0.65em, it.body)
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
  inset: (y: 4pt),
  radius: 5pt,
  fill: fill,
  stroke: stroke,
  body,
)
#place(dx: 2pt, dy: 2pt, title-panel(shadow, none, hide(title-text)))
#title-panel(rgb("#cae2f4"), 0.8pt + rgb("#225482"), title-text)

#block(width: 100%, stroke: 0.75pt, radius: 5pt, inset: 8pt, {
  set text(size: 11.5pt)
  set par(justify: false)
  outline(title: [Daftar Isi], depth: 2)
})

$body$
