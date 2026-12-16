#let paper-title = [$title$]
#let running-title = [$if(running-title)$$running-title$$else$$title$$endif$]
#let authors = [$for(author)$$author$$sep$, $endfor$]
#let year = [$year$]
#let course-name = [$if(course)$$course$$endif$]
#let duration-txt = [$if(duration)$$duration$$endif$]
#let points-txt = [$if(total-points)$$total-points$$endif$]
#let exam-note = [$if(exam-note)$$exam-note$$endif$]
#let accent-color = rgb("#$accent-color$")
#let panel-fill = rgb("#$panel-fill$")
#let callout-tint = rgb("#$callout-tint$")
#let border-tint = rgb("#$border-tint$")

#set document(title: paper-title)
#set text(
  font: ("New Computer Modern", "Libertinus Serif", "DejaVu Sans Mono"),
  size: 11.5pt,
  lang: "$lang$",
)
#set par(justify: true, leading: 0.72em, spacing: 0.85em)
#set list(spacing: 0.7em)
#set enum(spacing: 0.78em)
#show math.equation.where(block: true): set block(above: 0.85em, below: 0.85em)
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

#show heading.where(level: 1): it => block(
  width: 100%,
  above: 1.15em,
  below: 0.55em,
  fill: callout-tint,
  stroke: (left: 3pt + accent-color, bottom: 0.6pt + border-tint),
  inset: (x: 8pt, y: 5pt),
  text(size: 13pt, weight: "bold", fill: accent-color, it.body),
)
#show quote.where(block: true): it => block(
  width: 100%,
  above: 0.75em,
  below: 0.75em,
  fill: callout-tint,
  stroke: (left: 3pt + accent-color, rest: 0.45pt + border-tint),
  radius: 4pt,
  inset: (x: 10pt, y: 7pt),
  it.body,
)

#set page(
  paper: "a4",
  margin: (x: 23mm, y: 23mm),
  header: context {
    if counter(page).get().first() > 1 {
      set text(size: 9.5pt)
      grid(columns: (1fr, auto), smallcaps(running-title), year)
      v(3pt)
      line(length: 100%, stroke: 0.6pt)
    }
  },
  footer: context {
    set text(size: 9.5pt)
    line(length: 100%, stroke: 0.6pt)
    v(3pt)
    grid(columns: (1fr, auto), authors, counter(page).display("(1/1)", both: true))
  },
)

#block(
  width: 100%,
  fill: panel-fill,
  stroke: 0.85pt + accent-color,
  radius: 5pt,
  inset: (x: 12pt, y: 8pt),
  {
    align(center, text(size: 15.5pt, weight: "bold", paper-title))
    $if(course)$
    v(2pt)
    align(center, text(size: 11pt, weight: "bold", fill: accent-color, course-name))
    $endif$
  },
)

#block(
  width: 100%,
  stroke: 0.6pt + luma(140),
  radius: 4pt,
  inset: (x: 10pt, y: 7pt),
  {
    set text(size: 10.5pt)
    grid(
      columns: (1fr, 1fr),
      row-gutter: 5pt,
      [*Durasi:* $if(duration)$$duration$$else$90 Menit$endif$],
      align(right)[*Total Poin:* $if(total-points)$$total-points$$else$100 Poin$endif$],
    )
    $if(exam-note)$
    v(4pt)
    line(length: 100%, stroke: 0.4pt + luma(190))
    v(4pt)
    [*Petunjuk:* #exam-note]
    $endif$
  },
)
#v(4pt)

$body$
