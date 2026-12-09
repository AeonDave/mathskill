# Resume a proof review

Run the commands below from the Mathskill checkout root or the root of the exported skill. A Markdown-only installation can use the [project's archive helper](https://github.com/AeonDave/mathskill/blob/main/script/proof_archive.py) at `script/proof_archive.py`. Use Python 3 and keep a database per statement on a filesystem that supports SQLite locking. Input files are UTF-8. Their line endings are normalized when stored.

```sh
python script/proof_archive.py work.sqlite init statement.md
python script/proof_archive.py work.sqlite submit argument.md
```

The second command prints a full candidate ID. Give it to the reviewer along with the exact submitted text. Replace `CANDIDATE_ID` below with the returned value. A different target or a change to the argument produces a different ID.

```sh
python script/proof_archive.py work.sqlite report CANDIDATE_ID
python script/proof_archive.py work.sqlite review CANDIDATE_ID referee-A defect finding.md
python script/proof_archive.py work.sqlite report
```

Use `supported` for a completed reconstruction, `defect` for a located invalid inference, `open` when a step still needs work, and `withdrawn` to retract an earlier review. The finding should identify the exact passage and supply the derivation or counterexample. An archive entry establishes what the reviewer reported. The supervisor must assess its mathematical content.

End every finding file with the line `END OF REVIEW` after its text. A file without it is treated as truncated (a reviewer cut off by a context or output limit) and refused, with exit status 1:

```text
$ python script/proof_archive.py thm.sqlite review $ID referee-A supported cut.md
proof archive: cut.md does not end with the line 'END OF REVIEW' after its text; a truncated review is not recorded
```

## The settle gate

`report` without an ID carries `verdict`, `reason` and `newest`. The verdict is `SETTLED` only when the newest submitted candidate has `supported` reviews of that exact ID from at least two distinct reviewers and no unwithdrawn `defect`; otherwise it is `OPEN` and `reason` says what is missing. Stop a siege on this field, not on your own reading of the history. The rule follows the idea of a script-decided conclusion in [the math-proof plugin's `ledger.py`](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/math-proof/skills/siege/scripts/ledger.py) (Apache-2.0; reimplemented).

- **Newest** means the latest new text submitted. Resubmitting an older text returns its old ID and does not make it newest; a repair starts at zero reviews, so reviews of the parent never carry over.
- **Distinct** compares reviewer names after trimming and case folding: `referee-A` and `Referee-A ` are one reviewer. Two runs of the same reviewer configuration under different names defeat this check; give the names to genuinely independent readers.
- **A defect stays open until its own author files `withdrawn`.** A later `supported` from the same reviewer does not clear it, and nobody else can withdraw it. `withdrawn` also cancels that reviewer's earlier support; `open` cancels support only.
- Reviews stored before the sentinel rule still display, but a `supported` entry without the sentinel does not count; `reason` reports how many were ignored. A `defect` always counts.

Real run (2026-12-09): referee-A files twice under two spellings, then referee-B files once (verdict and reason lines of the two `report` calls).

```text
"verdict": "OPEN",
"reason": "1 distinct supporting reviewer(s) of newest candidate 8b1bb306f1ff; two are required",
"verdict": "SETTLED",
"reason": "supported by Referee-A, referee-B; no unwithdrawn defect",
```

## Dependencies between statements

One archive holds one statement. When statement A's proof uses statement B, record the edge in A's archive and query its consumers before revising B. The edge and impact query are modelled on the claim ledger of [mathbox `research-state`](https://github.com/nidrissi/mathbox/tree/main/skills/research-state) (MIT; reimplemented).

```sh
python script/proof_archive.py thm.sqlite depends lemma.sqlite
python script/proof_archive.py lemma.sqlite impact thm.sqlite cor.sqlite other.sqlite
```

- `depends` stores B's statement hash and B's path relative to A's archive; a self-edge or a non-archive is refused.
- `report` on A lists `depends_on`, each with that archive's current verdict, followed transitively, and `conditional_on`: every reachable statement not `SETTLED`. A moved archive or one whose statement changed appears as `UNREACHABLE`. **A `SETTLED` verdict with a non-empty `conditional_on` means only "settled conditional on" those statements**: report it in those words.
- `impact` matches by statement hash, so a moved archive is still found, but it only searches the archives you list. Its output is B's verdict and every listed statement that uses B directly or through others (`via` gives the chain). All of them lose unconditional support while B is `OPEN`. A revised statement B' needs a new archive (an archive refuses a second statement): re-point each listed consumer with `depends` and have its proof re-reviewed against B'.

Real run on the session above, with the theorem settled and the lemma not yet reviewed: `report` on `thm.sqlite` gave `"verdict": "SETTLED"` with `"conditional_on": ["Lemma: for real t, t^2 >= 0.\n"]`, and `impact` from `lemma.sqlite` gave `"verdict": "OPEN"` with dependent `thm.sqlite`, `"via": []`.

Retrieve the candidate and the reviews using `report CANDIDATE_ID`. `latest_by_reviewer` gives the sequence number of each reviewer's latest entry; the full history includes earlier findings. A new review can supersede an earlier one on the same candidate. A revised candidate starts with no reviews. Repeating an unchanged submission or retrying the latest identical review returns its existing ID.

For a handoff, record which candidate IDs address the original claim, what open dependencies each assumes, and who should revisit the disputed inference. The archive index lists every candidate; it makes no selection between competing arguments.
