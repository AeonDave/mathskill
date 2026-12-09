---
name: theorem-dissection
description: "Read a theorem and its proof to determine which assumptions a particular inference needs, or whether the argument can be reused."
license: MIT
metadata:
  author: AeonDave
---

# Inspect a theorem at its critical inference

Choose the theorem version actually under discussion. Transcribe the quantifiers, ambient structures and dependencies of constants. Include a theorem number, edition or version when the result comes from a source. Separate hypotheses in the statement from auxiliary choices the proof introduces.

Follow the proof from the desired conclusion to its nearest substantial inference. For that inference, write precisely what is available, what must be shown and which hypothesis or cited lemma supplies the transition. When several arguments prove the theorem, identify the one being analyzed.

Perturb a suspected assumption while preserving the others. If the new instance violates the conclusion, verify it against the full modified statement. If only a step of this proof breaks, name the missing inference and leave necessity of the hypothesis open. To transfer the proof to a different setting, supply a replacement for that inference with its hypotheses checked there.

Return the critical proof fragment and the strongest statement it supports. If the requested output is an exposition, use a small example to make the failing or successful inference visible.
