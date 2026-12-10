# AGENTS.md

Rules for coding agents in this project.

## Read CONTRIBUTING.md first

[CONTRIBUTING.md](CONTRIBUTING.md) is the development guide that developers and agents share: the
commands, the documentation rules, and the commit message style. Read it before you change code or
write or suggest a commit message, and follow it.

This file holds only the rules for agents. Put rules for everyone in CONTRIBUTING.md, and keep this
file short, as CONTRIBUTING.md's "Editing this guide" describes.

## Suggesting commits

When you suggest commit messages instead of committing yourself, list under each
message the files that belong in it. When one file holds changes for two
commits, name the parts to stage separately (e.g. with `git add -p`). Point out
files that should be left out, such as unrelated changes already in the working
tree.

```
fix(utils): correct the values of the error code enum
```

`src/qctss_client/utils/http.py`
