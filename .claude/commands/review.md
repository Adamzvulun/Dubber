---
description: Reviewer agent checks everything changed since the last commit
---
Run the `reviewer` agent on everything changed since a base sha: `HEAD` while the work is uncommitted, else the commit before the work. Pass it that sha (it reviews `git diff <sha>`, which a commit during the review doesn't empty) and the changed and untracked files, not their contents. Relay its verdict and findings briefly. Fix nothing until Adam says so.
