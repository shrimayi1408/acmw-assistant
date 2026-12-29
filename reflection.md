# Reflection

Ideas I learned while building the ACM-W assistant, and where I saw each one.

**Context**: what Claude can see when it answers.
Where I saw it: Sending all docs made it faster and more accurate, until the Archive made it too big.

**Retrieval vs. full context**: search for what's needed, or send everything.
Where I saw it: 44–69 sec searching vs. about 20 sec sending everything. Now I do both: current docs sent, Archive searched.

**Data preparation**: shaping files for the AI.
Where I saw it: `.docx` → `.txt`. Grep found 0 of 28 LeetCode files before.

**Evals**: test questions with known answers.
Where I saw it: Guest speakers "1" vs. "2", and the prizes question giving different answers.

**Prompting with rules**: skills written from real mistakes.
Where I saw it: "Last week = happened", "potential = still a plan".

**Non-determinism**: same question, different steps.
Where I saw it: 10 vs. 18 steps on the LinkedIn question.

**Sessions**: memory between questions.
Where I saw it: `session_id` and `--resume`, so follow-ups work.

**Environment and `PATH`**: how programs find each other.
Where I saw it: "claude not found".

**OAuth**: logging an app in for you.
Where I saw it: Personal account owns the app, SCU account logs in, read-only scope.
