#let ink = rgb("#163349")
#let teal = rgb("#006e70")
#let slate = rgb("#405e6c")
#set document(title: "Low-frequency magnetoconductivity in two dimensions",
  author: "Frank Kuehnel", date: none)
#set text(font: "Libertinus Serif", lang: "en", size: 12pt, fill: rgb("#162c3a"))
#set page(paper: "a4", margin: (x: 52pt, top: 57pt, bottom: 52pt),
  header: [
    #set text(size: 9.5pt, fill: slate)
    #context if counter(page).get().first() == 1 [
      #smallcaps[Transport in the lowest Landau level]
    ] else [
      #smallcaps[Frank Kuehnel] #h(1fr) December 2026
    ]
    #v(1pt)
    #line(length: 100%, stroke: .65pt + teal)
  ],
  footer: [
    #set text(size: 9.5pt, fill: slate)
    #link("https://github.com/fkuehnel/iqhe-criticality")[github.com/fkuehnel/iqhe-criticality]
    #h(1fr) #context counter(page).display("1 / 1", both: true)
  ])
#set par(justify: true, leading: 0.62em, spacing: 0.9em)
#show link: set text(fill: teal)
#show heading.where(level: 1): it => block(below: 11pt, sticky: true,
  {
    set par(justify: false, leading: 0.3em)
    set text(hyphenate: false, fill: ink, weight: "bold")
    if it.body == [Low-frequency magnetoconductivity in two dimensions] {
      text(size: 25pt, [Low-frequency magnetoconductivity#linebreak() in two dimensions])
    } else {
      text(size: 19.8pt, it.body)
    }
  })
#show heading.where(level: 2): it => block(above: 12pt, below: 6pt, sticky: true,
  text(size: 14pt, fill: teal, weight: "bold", it.body))
#show math.equation.where(block: true): set block(above: 7pt, below: 7pt)
#set image(width: 100%)
#set figure(gap: 6pt)
#show figure.caption: set text(size: 10.2pt, fill: slate)
#show figure.caption: set par(justify: false, leading: .45em)
#show figure: set block(above: 10pt, below: 10pt)
#set table(inset: (x: 10pt, y: 4.5pt), stroke: none,
  fill: (_, row) => if row == 0 { ink } else if calc.odd(row) { rgb("#eff6f5") })
#show table.cell.where(y: 0): set text(white, weight: "bold")
#show table: set text(size: 11pt)
