# Layered CLAUDE.md

One big `CLAUDE.md` spends context on rules that do not apply to the task at hand. Claude Code already loads instruction files by folder: the root file when the session opens, a subfolder's file only when Claude works with a file in it. This topic shows how to split the rules to use that, and where instructions stop being enough.

| File | What it is |
|---|---|
| [article.pt-BR.md](article.pt-BR.md) | Full article (Portuguese) |
| [prompts.pt-BR.md](prompts.pt-BR.md) | Three prompts: list the current rules, split them, add a new folder (Portuguese) |
| [example.pt-BR/](example.pt-BR/) | A minimal project to copy, with deny rules and a hook that logs which files were loaded |

The example repeats its `settings.json` deny rules in each subfolder on purpose: Claude Code does not inherit that file from parent folders. Deny rules match the command forms you wrote, so treat them as one layer and not as a guarantee.

The hook writes local file paths to `.claude/instructions.log`. If you copy only `settings.json`, add that log to your `.gitignore` too.

Official docs: [How Claude remembers your project](https://code.claude.com/docs/en/memory) and [Layer CLAUDE.md files by directory](https://code.claude.com/docs/en/large-codebases).
