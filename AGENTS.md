# AGENTS.md — Agentic Change Ledger

## 0. Git — Sempre SSH

Use SSH remotes only. Never use HTTPS for GitHub automation.

```bash
git remote set-url origin git@github.com:<owner>/<repo>.git
GIT_SSH_COMMAND="ssh -o BatchMode=yes" git push
```

Use this identity when a commit identity is missing:

```bash
git -c user.name="Bruno Banho" \
    -c user.email="bbanho@users.noreply.github.com" \
    commit -m "docs: update change ledger templates"
```

## 1. Repository purpose

This repo defines a reusable operating contract for AI-assisted software delivery:

```text
intent → requirement → task → prompt → diff → tests → evidence → decision
```

Do not turn it into a large framework. Prefer small, copyable templates and validation scripts.

## 2. Branch discipline

- Never commit directly to `main`.
- Use feature branches for all changes.
- Open a PR before merging.
- Keep PRs small and evidence-backed.

## 3. Source of truth

The canonical operational artifacts are:

- `templates/change/change.yaml`
- `templates/change/spec.md`
- `templates/change/context.lock.json`
- `templates/change/tasks/_template/task.yaml`
- `templates/change/evidence.md`

Prompts are generated or derived from those files. A prompt is not the source of truth.

## 4. Documentation rules

When changing semantics, update both:

- the template file; and
- `README.md` or the relevant schema.

No new planning concept should exist only in a chat transcript.

## 5. Security guardrails

- Do not commit secrets, tokens, private keys, or `.env` files.
- Do not include real private repository data in examples.
- Use placeholder commits, hashes, and paths in templates.
- Keep schemas generic and reusable.

## 6. Validation

Before committing, run:

```bash
python3 scripts/validate-ledger.py templates/change
```

If schemas are changed, validate the bundled template still passes.
