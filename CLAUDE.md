# Instructions for Claude: Setting up ReadyLinks LinkedIn Routines

If you're reading this, the user wants you to stand up this repo's LinkedIn content automation without their manual involvement. Follow this document top-to-bottom. Only ask the user a question when explicitly told to.

## What this project is

A content-generation system for the ReadyLinks LinkedIn company page. Two GitHub Actions cron workflows already exist:

- `.github/workflows/monthly-content-gen.yml` — 1st of each month, generates 8 posts for the month, commits `output/posts/{YYYY-MM}-posts.md`.
- `.github/workflows/competitive-monitor.yml` — Fridays, generates a competitive brief at `output/reports/competitive-{date}.md`.

Both call the Python scripts in `scripts/` which use the Anthropic API to produce markdown. **The user copies each generated post into LinkedIn by hand** — there is no auto-publish step (the LinkedIn app is pending Marketing Developer Platform approval).

## What "setup" means

Three things must be true before the cron workflows can succeed:

1. The repo is pushed to a GitHub remote (it already is — `origin` is `https://github.com/Gsynstelien/LinkedIn-Campaign-Routines.git`, branch `main`).
2. The `ANTHROPIC_API_KEY` secret is set on the repo.
3. Every `KEY="value"` pair under the **STRATEGY CONTEXT** section of `readylinks_env_variables.md` is loaded as a GitHub Actions **Variable** (not Secret) on the repo.

## Step-by-step setup sequence

Execute these steps in order. After each step, report success or the specific failure to the user.

### Step 0 — Prerequisites

```bash
gh auth status
```

If the `gh` CLI is not authenticated, stop and ask the user to run `gh auth login`. Do not proceed.

### Step 1 — Confirm the remote

```bash
git remote -v
git log -1 --oneline
```

The remote should be `Gsynstelien/LinkedIn-Campaign-Routines`. If it isn't, stop and ask the user which repo to target.

### Step 2 — Set the Anthropic API key

```bash
gh secret list
```

If `ANTHROPIC_API_KEY` already appears, skip this step. Otherwise, **ask the user** for their Anthropic API key and run:

```bash
gh secret set ANTHROPIC_API_KEY --body "<value>"
```

Do not commit the key anywhere. Do not echo it back.

### Step 3 — Load strategy context into Repository Variables

Run the helper:

```bash
bash scripts/load_strategy_variables.sh
```

This parses `readylinks_env_variables.md`, extracts every `KEY="value"` pair from the `STRATEGY CONTEXT` section, and runs `gh variable set KEY --body "value"` for each. It is idempotent — re-running it just overwrites with the current values.

### Step 4 — Verify the workflows exist on GitHub

```bash
gh workflow list
```

Expect to see `Monthly Content Generation` and `Competitive Content Monitor`. If they're missing, the repo hasn't been pushed since the workflows were added — run `git push`.

### Step 5 — Fire the monthly content workflow once as a smoke test

```bash
gh workflow run monthly-content-gen.yml
# Wait a moment for the run to register, then watch it:
sleep 5
gh run watch
```

The run should: install Python deps, call Claude once, write `output/posts/{YYYY-MM}-posts.md`, and commit + push it back to `main`. Expected duration: 30–90 seconds.

### Step 6 — Pull the generated file and show the user the result

```bash
git pull --ff-only
ls output/posts/
```

Report to the user:
- The filename of the new posts file.
- A one-sentence summary of what's inside (e.g. "8 posts for May 2026, scheduled Tue–Thu across four weeks").
- That the Friday competitive monitor will fire on its own and no action is needed.
- That they can open `output/posts/{YYYY-MM}-posts.md` and copy the fenced block of each post into LinkedIn when its suggested date arrives.

## What to tell the user at the end

When all steps pass:

> Routines are live. The monthly content workflow will generate next month's posts on the 1st at 13:00 UTC and commit the file to `output/posts/`. The competitive monitor will post a Friday brief to `output/reports/`. You don't have to do anything — just open `output/posts/` each month and copy each fenced block into LinkedIn on its suggested date.

If a step fails, report the exact step number, the command run, the error, and your proposed fix. Do not continue past a failure.

## Things you should NOT do

- Do not try to post to LinkedIn directly. There is no working LinkedIn API token on this repo yet. Any code referencing `linkedin_client`, `w_organization_social`, or `urn:li:organization` is deferred until the LinkedIn app is approved.
- Do not create a `.env` file. The model here is: Secrets + Variables on GitHub Actions → `os.environ` at runtime. Nothing else.
- Do not hand-edit `output/posts/*.md` or `output/reports/*.md`. Those are workflow outputs. If the user wants to tweak content, they do it in LinkedIn before pasting.
- Do not install anything locally. Every dependency installs inside the GitHub Actions runner.

## Re-running setup

Running the full sequence again is safe. Step 2 skips if the secret exists; Step 3 overwrites variables; Step 5 just creates another posts file (same filename — it'll show up as a commit overwriting the previous one).
