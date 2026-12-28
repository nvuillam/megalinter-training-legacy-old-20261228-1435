# reviewer-stats

> **Fictional story and code.** The practice project of the free
> [MegaLinter training](https://oxsecurity.github.io/megalinter-training/), Level 3.

reviewer-stats computes, every night, how long each pull request waited for its first review.
It was written years before Patchwork and nobody wants to rewrite it. Patchwork reads its numbers.
## How it runs
1. `scripts/nightly.sh` exports the pull requests
2. `stats/compute.py` computes the waiting times
3. `reports/*.sql` fill the dashboards
* Owner: the platform team

## Git hooks

MegaLinter can check your work on your machine, without Docker, before each commit and push. Install the hooks once per clone:

```bash
npx mega-linter-runner@beta --install-hooks pre-commit pre-push
```

- On commit, the linters of `NATIVE_LINTERS` (in `.mega-linter.yml`) check the staged files and apply their fixes.
- On push, they check the whole repository.
- An error blocks the commit or the push. CI still runs every linter.
- Requirements: Node.js and `uv`, plus Git Bash on Windows.
- Some linters can run the code of the repository, so the hooks skip them until you approve the repository. Review the configuration, then run `npx mega-linter-runner@beta --approve-repo` in your terminal. The hooks name the skipped linters after `Not run:`.
- If a hook already exists, the installer asks you to add `--force`. Your own hook is kept, and `--uninstall-hooks` puts it back.
