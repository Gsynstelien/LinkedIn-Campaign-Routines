# ReadyLinks LinkedIn Routines - Quick Start

Content generation runs on GitHub Actions cron. The workflow produces a markdown file of ready-to-post LinkedIn content each month; you copy each post into LinkedIn by hand. Auto-posting via the LinkedIn API is not wired up (the app doesn't yet have Marketing Developer Platform approval).

---

## STEP 1: Add your Anthropic API key

```bash
gh secret set ANTHROPIC_API_KEY --body "<your key>"
```

## STEP 2: Load strategy context into GitHub Variables

Open `readylinks_env_variables.md`. Every entry under "STRATEGY CONTEXT" goes into Settings → Secrets and variables → Actions → **Variables** (not Secrets). Use the variable name as the key, the quoted string as the value (drop the outer quotes).

## STEP 3: Generate your first month

```bash
gh workflow run monthly-content-gen.yml
gh run watch
```

When the run finishes, it commits `output/posts/YYYY-MM-posts.md` back to `main`. Open it and you'll see 8 blocks like:

~~~markdown
## Post 1 — Tuesday, May 6, 9:00am ET
**Pillar:** Industry Trends & G.hn Insights
**Hook type:** Curiosity
**Character count:** 1,247

```
[the full post, ready to copy-paste]
```

**Why this post:** ...
~~~

Select the fenced block, paste into LinkedIn, schedule it for the suggested time.

## STEP 4 (optional): Weekly competitive brief

```bash
gh workflow run competitive-monitor.yml
```

Writes to `output/reports/competitive-YYYY-MM-DD.md`. Pure analysis, no LinkedIn API dependency. Runs automatically every Friday.

---

## Ongoing

- **Monthly (1st of each month):** content gen workflow fires automatically at 13:00 UTC; check the PR/commit for the new `output/posts/YYYY-MM-posts.md`.
- **Weekly (Fridays):** competitive monitor fires automatically.
- **You:** copy posts to LinkedIn manually on the suggested dates. Edit the markdown file freely before posting.

## When auto-posting comes back

When Marketing Developer Platform is approved on the LinkedIn app, we'll re-add `scripts/linkedin_client.py`, `oauth_bootstrap.py`, and a `publish-scheduled.yml` workflow. The content generation format is already compatible — each post has a clear `scheduled` date and a `## Post` header that a future publisher script can parse.
