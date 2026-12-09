# Historical sources and documented eponym errors

URLs and calls checked on 2026-12-09; services change, so re-test a call before relying on it.

## Sources and how to query them

| Source | What it gives | Query | Pitfalls |
|---|---|---|---|
| Miller, *Earliest Known Uses of Some of the Words of Mathematics* | First-use entries with quotations and the secondary source they came from | Hosted by MacTutor: letter pages `https://mathshistory.st-andrews.ac.uk/Miller/mathword/p/` (one page per initial letter, entries in capitals such as `PELL'S EQUATION`); symbols at `.../Miller/mathsym/` | Self-declared not definitive; companion essay by John Aldrich linked from the index page via the Wayback Machine |
| MacTutor History of Mathematics | Biographies, history topics, references lists | `https://mathshistory.st-andrews.ac.uk/` | Secondary; follow its reference list |
| Oxford English Dictionary | Dated English quotations for a word sense | `https://www.oed.com` (subscription) | Not exercised here; covers English usage only, so a French or German coinage predates its entry |
| zbMATH Open with the Jahrbuch (JFM, 1868–1942) | Reviews of nearly all mathematical publications since 1868 | API, see below; JFM identifiers look like `12.0129.05` (volume.page.number) | Titles in English translation; reviews of the period are short and in German; the API answered `HTTP 502 Proxy Error` intermittently on 2026-12-09, so retry |
| Numdam | French journals and the Séminaire Bourbaki back volumes | `https://archive.numdam.org/issues/SB_1948-1951__1_` (volume pages are said to carry BibTeX) | Not exercised: on 2026-12-09 `archive.numdam.org` served the certificate of `www.numdam.org` (TLS hostname mismatch, `curl` exit 60) and `www.numdam.org` did not answer in 25 s. Recent Bourbaki exposés appear in Astérisque and often on arXiv |
| EuDML | European digital mathematics library, links to the hosting archive | `https://eudml.org` | Search page is script-driven; fetching it returned only the shell |
| Gallica (BnF) | Comptes Rendus, Journal de Liouville, Œuvres of French authors | `https://gallica.bnf.fr`; the documented SRU endpoint `https://gallica.bnf.fr/SRU?operation=searchRetrieve&version=1.2&query=...` | Scripted requests got HTTP 403 (Cloudflare) on 2026-12-09: use a browser |
| Göttinger Digitalisierungszentrum (GDZ) | Crelle's Journal, Mathematische Annalen and other early volumes, collected works | `https://gdz.sub.uni-goettingen.de/` | Fraktur OCR is unreliable for full-text search |
| Internet Archive | Scanned books by edition | `advancedsearch.php`, see below | `date` is the scanned edition's date; many duplicates of one edition |
| ICM Proceedings 1893–2022 | Plenary and invited lectures, often the first survey under a new name | `https://www.mathunion.org/icm/proceedings` | Free PDFs; 2022 volumes published by EMS Press |

Jahrbuch search through the zbMATH Open API (no key):

```python fragment
import json, urllib.parse, urllib.request, time
q = urllib.parse.quote('ti:Ideal & py:1871-1882')
u = f'https://api.zbmath.org/v1/document/_search?search_string={q}&results_per_page=5&page=0'
for attempt in range(4):                    # the API answers HTTP 502 intermittently
    try:
        res = json.load(urllib.request.urlopen(u, timeout=25))['result']; break
    except OSError:
        time.sleep(3)
for r in res:
    au = ', '.join(a['name'] for a in r['contributors']['authors'])
    print(r['year'], r['identifier'], au, '|', r['title']['title'][:44], '|', r['title']['original'])
# 1880 12.0129.05 Dedekind, R. | On the theory of complex ideal numbers. | Sur la théorie des nombres complexes idéaux. (Extrait d'une lettre adressée à M. Hermite)
# 1877 09.0130.01 Dedekind, R. | On the number of ideal classes in various or | Ueber die Anzahl der Idealklassen in den verschiedenen Ordnungen eines endlichen Körpers.
```

Both hits are Dedekind's; the 1877 one is the Gauss Festschrift memoir (Vieweg, pp. 1–55). The index holds the translated and the original title: `ti:Idealklassen` and `ti:Anzahl` return the 1877 record too, so search in both languages.

Internet Archive by title and date range:

```python fragment
import json, urllib.request
u = ('https://archive.org/advancedsearch.php?q=title%3A%28Vorlesungen+%C3%BCber+Zahlentheorie%29'
     '+AND+date%3A%5B1860-01-01+TO+1900-12-31%5D&fl%5B%5D=identifier&fl%5B%5D=title&fl%5B%5D=date'
     '&rows=5&output=json')
print([(d['date'][:4], d['identifier']) for d in json.load(urllib.request.urlopen(u, timeout=20))['response']['docs']])
# [('1894', 'vorlesungenber00lejeuoft'), ('1863', 'bub_gb_OvcGAAAAcAAJ'), ('1863', '10081672bsb'), ('1863', 'vorlesungenberz03dedegoog')]
```

Open a scan at `https://archive.org/details/<identifier>`; record that identifier and the printed page, not the viewer page number. The same four records return on each call in a varying order; the 1894 record names Dirichlet and Dedekind as creators, the 1863 Google record only Dirichlet.

## Documented misattributions in mathematics

Each row: the name in use, what the cited source establishes, and that source. Cite the source, not this table.

| Name in use | What the source establishes | Source |
|---|---|---|
| Pell equation | Pell "has nothing to do with the equation"; Euler attributed to Pell a method found by Brouncker in answer to Fermat's challenge | [Lenstra, Notices AMS 49 (2002), p. 182](https://www.ams.org/notices/200202/fea-lenstra.pdf); Miller's entry dates Euler's naming to a paper of 1732–33 and quotes Heath on Fermat's 1657 letter to Frénicle |
| Cramer's rule | Given by Cramer in *Introduction à l'analyse des lignes courbes algébriques* (1750); Katz notes Maclaurin's posthumous *Treatise of Algebra* (1748) describes the method | Miller, entry CRAMER'S RULE (reported, citing Katz and Muir) |
| Burnside's lemma | Not Burnside's: Neumann's paper is the standard history of the name | [Neumann, "A lemma that is not Burnside's", Math. Scientist 4 (1979) 133–141](https://zbmath.org/?q=an:0409.20001); Cauchy (1845) and Frobenius (1887) are named as predecessors by [MathWorld](https://mathworld.wolfram.com/Cauchy-FrobeniusLemma.html) (secondary) |
| Stokes' theorem | First stated in a letter from William Thomson (Kelvin) to Stokes, 2 July 1850; first printed as question 8 of Stokes's Smith's Prize examination, February 1854; first published proof by Hankel, 1861 | [Katz, "The history of Stokes' theorem", Math. Mag. 52 (1979) 146–156](https://www.jstor.org/stable/2690275) |
| Gaussian elimination | Described in Newton's notes; Legendre called it "ordinary", Gauss "common"; Gauss's name attached through his least-squares notation, adopted by professional computers | [Grcar, Historia Math. 38 (2011) 163–218](https://doi.org/10.1016/j.hm.2010.06.003), preprint [arXiv:0907.2397](https://arxiv.org/abs/0907.2397) |
| Stigler's law | Stigler names Merton as its originator | [Stigler, Trans. N.Y. Acad. Sci. (1980)](https://doi.org/10.1111/j.2164-0947.1980.tb02775.x) |

Other eponyms frequently challenged (l'Hôpital's rule, the Cantor–Bernstein theorem, Zorn's lemma) need the same treatment: find a historical study, then the originals, before writing a correction.

## Citing an attribution

- Attested: "The equation x² − Ay² = 1 is posed in Fermat's letter to Frénicle of February 1657 (Œuvres II, pp. 333–334) [reported by Heath, quoted by Miller; original not inspected]." The bracket records exactly how far the chain was followed.
- Eponym kept, history corrected: "Stokes' theorem, first stated by Thomson in 1850 [Katz 1979]."
- Negative or "earliest" claims carry their scope: "earliest use found in JFM titles 1868–1942 and the Internet Archive full text, German and French spellings".
- Do not upgrade a secondary report to attested because several secondary sources agree: they often copy one another. Name the shared source when you can see it.
