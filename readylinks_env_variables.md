# ReadyLinks LinkedIn Automation - Environment Variables

> **This repo has no `.env` file.** All variables are injected by GitHub Actions at runtime. Sensitive tokens go in **Secrets**, non-sensitive strategy text goes in **Variables**. Scripts read them via `os.environ`.
>
> **Current scope: content generation only.** Posts are generated as markdown and committed to `output/posts/`; you copy-paste into LinkedIn manually. The LinkedIn API auto-posting path is deferred until the developer app gets Marketing Developer Platform approval.

---

## REQUIRED SECRET — GitHub **Secrets** tab

Settings → Secrets and variables → Actions → **Secrets** tab. Never commit.

- `ANTHROPIC_API_KEY` — for content generation via Claude.

That's the only secret this repo currently needs.

---

## STRATEGY CONTEXT — GitHub **Variables** (non-sensitive)

Everything below this line goes under the **Variables** tab (same settings page, different tab). These are visible without rotation and are what the content prompts interpolate.

### CORE COMPANY CONTEXT
READYLINKS_COMPANY_NAME="ReadyLinks"
READYLINKS_PRIMARY_PRODUCT="G.hn Networking Infrastructure"
READYLINKS_TARGET_AUDIENCE="CTOs, VPs of Infrastructure (Enterprise Decision Makers)"
READYLINKS_BRAND_VOICE="Thought Leadership - Industry Trends & Perspectives"
READYLINKS_POSITIONING="Modern G.hn Solution Authority (Position as Old Way vs. New Way, Ubiquiti-style)"

### VERTICALS & MARKETS
READYLINKS_VERTICALS="Casino/Gaming,Hospitality,Telecom,Enterprise"
READYLINKS_VERTICAL_DETAILS="Casino operators with 20+ properties,Regional and national telecom carriers,Hospitality groups,Enterprise with complex network demands"
READYLINKS_MAJOR_COMPETITORS="Cisco/Meraki,Positron,HPE Arista,Ruckus,Aruba,Mist Networks"

### KEY MESSAGING & VALUE
READYLINKS_KEY_METRIC="70% Cost Reduction in Network Hardware Upgrades"
READYLINKS_VALUE_PROPS="Operational Simplification,Lower Infrastructure Costs,Scalability Without Rip-and-Replace,Future-Proof Architecture"
READYLINKS_PAIN_POINTS="Legacy Network Complexity,High Capital Costs,Operational Overhead,Inability to Scale"
READYLINKS_SOLUTION_STORY="Old way: Buy expensive switches, manage individually, replace every 5 years. New way: Converged G.hn infrastructure that scales, simplifies management, improves reliability."

### LINKEDIN STRATEGY
LINKEDIN_POSTING_FREQUENCY="2 posts per week (Tuesday-Thursday)"
LINKEDIN_OPTIMAL_TIMES="8-10am EST or 12-1pm EST"
LINKEDIN_POST_LENGTH="1200-1400 characters"
LINKEDIN_COMPANY_PAGE_URL="https://www.linkedin.com/company/readylinks/"

### CONTENT PILLARS (Percentage Distribution)
CONTENT_PILLAR_1_NAME="Industry Trends & G.hn Insights"
CONTENT_PILLAR_1_PERCENT="35%"
CONTENT_PILLAR_1_TOPICS="G.hn adoption trends,Brownfield deployment challenges,Competitive landscape shifts,Market timing insights"

CONTENT_PILLAR_2_NAME="Business Case / ROI"
CONTENT_PILLAR_2_PERCENT="30%"
CONTENT_PILLAR_2_TOPICS="Cost savings from upgrades,Network simplification ROI,Capital efficiency,Operational cost reduction"

CONTENT_PILLAR_3_NAME="Vertical Deep Dives"
CONTENT_PILLAR_3_PERCENT="20%"
CONTENT_PILLAR_3_TOPICS="Casino/gaming network challenges,Hospitality infrastructure demands,Telecom integration wins,Enterprise reliability"

CONTENT_PILLAR_4_NAME="Product/Solution Education"
CONTENT_PILLAR_4_PERCENT="15%"
CONTENT_PILLAR_4_TOPICS="ReadyView capabilities,G.hn solution architecture,Why G.hn matters,Network simplification benefits"

### HOOK TYPES TO USE
HOOK_TYPE_CURIOSITY="I was wrong about X, Real reason for X isn't what you think, Impressive result in surprising timeframe"
HOOK_TYPE_STORY="Last week X happened, I almost made this mistake, 3 years ago vs today narrative"
HOOK_TYPE_VALUE="How to achieve X without Y, N things that achieve X, Stop doing X, do this instead"
HOOK_TYPE_CONTRARIAN="Unpopular opinion, Common advice is wrong, I stopped doing X and got Y result"

### ENGAGEMENT STRATEGY
LINKEDIN_CTA_FOCUS="Engagement questions directed at CTOs/VPs"
LINKEDIN_HASHTAG_COUNT="4-6 hashtags per post"
LINKEDIN_COMMENT_RESPONSE_TIME="Within 4 hours"
LINKEDIN_ENGAGEMENT_RATE_TARGET="2-4% for B2B thought leadership"

### CUSTOMER REFERENCE STRATEGY
CUSTOMER_ANONYMIZATION="Reference 'major casino operators' 'regional telecom carriers' 'hospitality groups' without naming"
CUSTOMER_REFERENCE_IMPACT="We worked with major casino operators on 20+ property deployments"
CUSTOMER_REFERENCE_TELECOM="Major telecom carriers successfully integrating G.hn last-mile infrastructure"
CUSTOMER_REFERENCE_HOSPITALITY="Hospitality groups consolidating edge infrastructure with G.hn"

### MESSAGING TONE
TONE_AUTHORITY="Expert, knowledgeable, industry-leading perspective"
TONE_ACCESSIBILITY="Professional but approachable (not ivory tower)"
TONE_FOCUS="Business impact and operational benefits, not technical specs"
TONE_AVOID="Salesy language, feature lists, corporate jargon, over-technical details"

### MONTHLY METRICS TO TRACK
METRIC_1="Engagement Rate (target: 2-4%)"
METRIC_2="Reach per post"
METRIC_3="Comments quality (are CTOs/VPs engaging?)"
METRIC_4="Profile visits"
METRIC_5="Follower growth rate"
METRIC_6="Click-through rate (if external links used)"

### QUARTERLY REVIEW FOCUS
QUARTERLY_QUESTION_1="Which content pillar drove most engagement from target audience?"
QUARTERLY_QUESTION_2="Are we reaching CTOs/VPs in target verticals?"
QUARTERLY_QUESTION_3="Which vertical showed highest interest?"
QUARTERLY_QUESTION_4="Did our positioning as Old Way vs New Way authority resonate?"
QUARTERLY_QUESTION_5="What new topics should we explore?"

### WEEKLY DATA INPUTS (You provide these)
WEEKLY_IMPRESSIONS="[Number of impressions this week]"
WEEKLY_ENGAGEMENT_RATE="[Engagement rate %]"
WEEKLY_TOP_POSTS="[Which posts performed best]"
WEEKLY_COMMENT_COUNT="[Total comments]"
WEEKLY_SHARES="[Total shares/reposts]"
WEEKLY_PROFILE_VISITS="[Profile visit count]"
WEEKLY_DM_INQUIRIES="[Count of DM inquiries]"
WEEKLY_FOLLOWER_GROWTH="[New followers this week]"

### MONTHLY DATA INPUTS (You provide after posting)
MONTHLY_ENGAGEMENT_BY_PILLAR="[Which pillar got most engagement]"
MONTHLY_VERTICAL_PERFORMANCE="[Casino vs Telecom vs Hospitality engagement]"
MONTHLY_TARGET_AUDIENCE_ENGAGEMENT="[Were CTOs/VPs engaged?]"
MONTHLY_TOP_PERFORMERS="[Your top 3-4 posts]"
MONTHLY_LOW_PERFORMERS="[Posts that underperformed]"
MONTHLY_COMPETITOR_ACTIVITY="[Notable competitor content]"

### QUARTERLY DATA INPUTS (You provide at end of quarter)
QUARTERLY_TOTAL_IMPRESSIONS="[Total impressions for quarter]"
QUARTERLY_AVERAGE_ENGAGEMENT_RATE="[Average engagement rate]"
QUARTERLY_FOLLOWER_GROWTH="[Total new followers]"
QUARTERLY_LEADS_ATTRIBUTED="[LinkedIn leads to CRM]"
QUARTERLY_VERTICAL_BREAKDOWN="[Engagement by vertical]"
QUARTERLY_TOP_TOPICS="[Which topics dominated]"
QUARTERLY_PROFILE_VISIT_GROWTH="[Profile visit growth %]"

### COMPETITIVE MONITORING INPUTS
COMPETITOR_1_NAME="Cisco/Meraki"
COMPETITOR_1_MESSAGING="[Key messages they use]"
COMPETITOR_2_NAME="Positron"
COMPETITOR_2_MESSAGING="[Key messages they use]"
COMPETITOR_3_NAME="HPE/Arista"
COMPETITOR_3_MESSAGING="[Key messages they use]"

### READYLINKS CUSTOMER REFERENCE (Anonymous but specific)
CUSTOMER_CASINO_SCALE="6 major casino properties with ~1,991 slot banks"
CUSTOMER_CASINO_BENEFIT="70% switch count reduction, simplified management"
CUSTOMER_TELECOM_DESCRIPTION="Major telecom operator with last-mile integration"
CUSTOMER_HOSPITALITY_DESCRIPTION="Multi-property hospitality group with 20+ locations"

---

## INSTRUCTIONS FOR SETUP

1. `gh secret set ANTHROPIC_API_KEY --body "<your key>"`
2. Paste every variable in this file's STRATEGY CONTEXT section into Settings → Secrets and variables → Actions → **Variables** tab (one at a time, using the variable name as the key and the quoted string as the value — drop the outer quotes).
3. `gh workflow run monthly-content-gen.yml` — generates the first month of posts and commits them to `output/posts/`.
4. Open the generated file and copy each fenced block into LinkedIn by hand.

---

## QUICK REFERENCE: WHICH VARIABLES TO UPDATE

**Before first run:**
- [ ] READYLINKS_COMPANY_NAME (confirm "ReadyLinks")
- [ ] LINKEDIN_COMPANY_PAGE_URL (update with actual LinkedIn company page)

**Weekly (as you get engagement data):**
- [ ] WEEKLY_IMPRESSIONS
- [ ] WEEKLY_ENGAGEMENT_RATE
- [ ] WEEKLY_TOP_POSTS
- [ ] WEEKLY_PROFILE_VISITS
- [ ] WEEKLY_FOLLOWER_GROWTH

**Monthly (after first month of posting):**
- [ ] MONTHLY_ENGAGEMENT_BY_PILLAR
- [ ] MONTHLY_VERTICAL_PERFORMANCE
- [ ] MONTHLY_TOP_PERFORMERS

**Quarterly (end of each quarter):**
- [ ] QUARTERLY_TOTAL_IMPRESSIONS
- [ ] QUARTERLY_AVERAGE_ENGAGEMENT_RATE
- [ ] QUARTERLY_FOLLOWER_GROWTH

---

## VALIDATION CHECKLIST

After pasting variables, verify:
- [ ] All variable names start with READYLINKS_, LINKEDIN_, CONTENT_, CUSTOMER_, etc.
- [ ] All values are in quotes ("value")
- [ ] No special characters that break YAML
- [ ] URLs include https://
- [ ] Percentages add up to 100% (35+30+20+15=100%)
- [ ] All required fields have values

You're ready to create routines!
