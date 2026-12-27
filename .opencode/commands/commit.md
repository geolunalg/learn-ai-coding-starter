---
description: Review changes, commit them with the given message, and rebase onto origin/main
---

Review the current diff with `git status` and `git diff` (including staged changes) to make sure you understand what is being committed.

Then stage all project changes with `git add -A` and commit them using the message: $ARGUMENTS

Use the message as the commit message, for example: `git commit -m "$ARGUMENTS"`

Finally, run:

```bash
git pull --rebase origin main
```
