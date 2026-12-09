---
name: math-term-origins
description: "Trace the provenance of a mathematical term, symbol, eponym or definition to what a dated original source actually attests, and cite the attribution honestly."
license: MIT
metadata:
  author: AeonDave
---

# Trace mathematical terminology

Fix which historical event is asked about; they have different dates and authors:

| Event | Typical answer | First place to look |
|---|---|---|
| First use of the word in its mathematical sense | A dated quotation with page | Miller's *Earliest Known Uses*, then the cited original; the OED for English words |
| First use of a symbol | A dated page image | Miller's *Earliest Uses of Various Mathematical Symbols*; Cajori, *A History of Mathematical Notations* (1928–29, scans on the Internet Archive) |
| First statement or proof of the result | A theorem in an original work, often under another name | Historical studies (below), then the original via zbMATH/JFM and a digital library |
| Who attached the eponym, and when | The paper or book that first used "X's theorem" | Miller, then the original |
| When the term became standard | Textbook and review usage over time | zbMATH title and review search by year range |

## Triage by situation

- **Eponym looks too convenient.** Assume a Stigler case until checked ([Stigler 1980](https://doi.org/10.1111/j.2164-0947.1980.tb02775.x): no scientific discovery is named after its original discoverer; Stigler credits the observation to Merton). The documented mathematical cases and their sources are in the reference.
- **A secondary source gives a date.** Miller's site states that a citation "should not be assumed to be the earliest use unless it is indicated as such" ([MacTutor host page](https://mathshistory.st-andrews.ac.uk/Miller/mathword/)); its entries often quote Heath, Burton, Katz or Muir. Follow the chain to the original before repeating a date.
- **The original is pre-1943.** Search the Jahrbuch über die Fortschritte der Mathematik (1868–1942), now inside zbMATH Open, by year range; then open the scan in a digital library.
- **Searching full text of old scans.** Try period spellings (Koerper/Körper/Corpus, ideale Zahl, Zahlkörper), the original language, and OCR variants (long s read as f, Fraktur ligatures). Search for the defining phrase, not the modern word.

## Trust flags

- MacTutor biographies and Miller's entries are secondary compilations: a lead, not an attestation.
- JFM records in zbMATH list English-translated titles, and the search index holds the original title as well: Dedekind's 1880 Comptes Rendus note is listed as "On the theory of complex ideal numbers" (JFM 12.0129.05; original "Sur la théorie des nombres complexes idéaux"). Search in English and in the original language, and read the original title on the scan.
- A digitization or catalogue date is the date of that edition or printing: the Internet Archive lists Dirichlet–Dedekind *Vorlesungen über Zahlentheorie* under 1863 and 1894; Dedekind's ideal theory appears in three versions, in the supplements to the 1871, 1879 and 1894 editions ([Avigad, introduction](https://www.andrew.cmu.edu/user/avigad/Papers/ideals71.pdf)), so cite the edition you read.
- A posthumous, translated or collected-works edition can postdate the event by decades and may silently modernize notation. Quote the first edition's page when the symbol is at issue.
- A historical study that names the "real" discoverer can itself rest on one secondary source; check its footnote.

## Report format

For each event: the wording or symbol as printed, its meaning there, the bibliographic locator (author, title, year, volume, page or article number), the link to the scan, and one of **attested** (seen in the original), **reported by S** (a named secondary source), or **unresolved**. State the search scope behind any "earliest" claim (sources and languages searched, date range). Keep the conventional name in running text and attribute in a footnote, as in "Burnside's lemma (Cauchy–Frobenius; see Neumann 1979)".

- Load [sources-and-eponyms.md](references/sources-and-eponyms.md) when querying a historical database or digital library (tested URLs and API calls with their pitfalls), or when an eponym needs checking against the documented misattributions in mathematics.
- `math-research-conduct` (source-check reference) owns zbMATH, arXiv and Semantic Scholar query syntax for modern literature; `math-research-paper` owns bibliography entries.
