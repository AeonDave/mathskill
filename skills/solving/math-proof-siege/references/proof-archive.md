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

Retrieve the candidate and the reviews using `report CANDIDATE_ID`. `latest_by_reviewer` gives the sequence number of each reviewer's latest entry; the full history includes earlier findings. A new review can supersede an earlier one on the same candidate. A revised candidate starts with no reviews. Repeating an unchanged submission or retrying the latest identical review returns its existing ID.

For a handoff, record which candidate IDs address the original claim, what open dependencies each assumes, and who should revisit the disputed inference. The archive index lists every candidate; it makes no selection between competing arguments.
