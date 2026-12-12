# Resume a proof review

Run the commands below from the Mathskill checkout root or the root of the exported skill. A Markdown-only installation can use the [project's archive helper](https://github.com/AeonDave/mathskill/blob/main/script/proof_archive.py) at `script/proof_archive.py`. Use Python 3.10+ and keep a database per statement on a filesystem that supports SQLite locking. Input files are UTF-8. Their line endings are normalized when stored.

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

## What the archive can settle

Read `report` without an ID for the newest candidate. `SETTLED` requires two distinct supporting reviewers of that exact ID, no outstanding defect and no detected cycle. A nonempty `conditional_on` still limits the result to an implication. The helper checks review history and the recorded dependencies. It cannot test the reasoning, detect an omitted edge or recognize equivalent statements written differently. [Implementation, `verdict` and `support`](https://github.com/AeonDave/mathskill/blob/main/script/proof_archive.py) · [review ledger inspiration](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/math-proof/skills/siege/scripts/ledger.py)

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

- `depends` records B's statement hash and path. It rejects a self-edge or a visible cycle and rolls back that change. If a necessary edge is refused, the recorded graph is incomplete. Keep the claim open.
- `report` and `impact` recheck the reachable graph. A restored file can close a cycle. `dependency_cycle` then supplies one closed chain of statements in “uses” order and the verdict is `OPEN`. For example, “every positive integer k is even” follows from “every positive integer k has even square” and conversely. Both implications survive review. Neither supplies a starting fact, as k = 1 shows. For mutual induction, state one joint lemma with its base and strict decrease.
- `depends_on` gives each reachable archive's path relative to the queried archive where possible. A missing file or changed target gives `UNREACHABLE`. Copies with identical statements can have different reviews. Check all of them. `conditional_on` lists each unresolved premise once, including all branches blocked by cycles even when only one cycle is displayed. A premise proved independently and merely used by a cycle remains usable.
- `impact` finds **possible** consumers by statement hash among the files supplied. Include intermediate archives. A chain in `via` can join two different copies of the same statement. If B₁ uses A and C uses an independent proof B₂, `impact` can still flag C. Check C's `report` before invalidating it. Read against a stable set of files, as each archive is queried separately.
- Rerunning `depends` with the **same statement** updates its path. A revised statement B′ adds a separate edge. Edges apply to the whole archive, across candidate revisions. If A's proof now uses B′ instead of B, give A a fresh archive with its actual edges, submit the revised argument and review it again. Keep the old archive as evidence of what the old reviews covered.

Real run on the session above, with the theorem settled and the lemma not yet reviewed: `report` on `thm.sqlite` gave `"verdict": "SETTLED"` with `"conditional_on": ["Lemma: for real t, t^2 >= 0.\n"]`, and `impact` from `lemma.sqlite` gave `"verdict": "OPEN"` with dependent `thm.sqlite`, `"via": []`.

Use `report CANDIDATE_ID` for the text and full review history. `latest_by_reviewer` gives the last sequence number per case-folded reviewer under their last spelling. A later support entry can coexist with an earlier unwithdrawn defect. Use the overall report for that check. Repeating the latest identical review returns its existing ID.
