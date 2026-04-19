# ReadyLinks LinkedIn Automation Routines

This system automates the entire LinkedIn content generation, scheduling, and performance tracking pipeline for ReadyLinks brand awareness and thought leadership.

## HOW THE ROUTINES EXECUTE

These routines run as **GitHub Actions cron workflows** against the Python scripts in `scripts/`. Variables are injected from GitHub Secrets (just `ANTHROPIC_API_KEY`) and GitHub Variables (all the strategy text) — **there is no `.env` file**, and this is not a "Claude Routines" product. See `readylinks_quick_start.md` for the short setup.

**Current state: content generation only.** The monthly content workflow produces a markdown file of ready-to-post content each month; you copy each post into LinkedIn by hand. Automated publishing, analytics, and post-performance routines are deferred until the LinkedIn app gets Marketing Developer Platform approval.

| Routine | Workflow | Script | Prompt file | Status |
|---------|----------|--------|-------------|--------|
| 1. Monthly Content Generation | `.github/workflows/monthly-content-gen.yml` | `scripts/generate_monthly_posts.py` | `scripts/prompts/monthly_content_generation.md` | Active |
| 6. Competitive Content Monitor | `.github/workflows/competitive-monitor.yml` | `scripts/competitive_monitor.py` | `scripts/prompts/competitive_content_monitor.md` | Active |
| Publish scheduled posts | — | — | — | Deferred (needs `w_organization_social`) |
| 3. Weekly Engagement Tracker | — | — | `scripts/prompts/weekly_engagement_tracker.md` (reference only) | Deferred (needs `r_organization_social`) |
| Routines 4, 5, 7, 8, 9, 10 | — | — | — | Not wired; prompts below are reference copies |

The prompts shown in the routine sections below are **authoritative human-readable copies**. The active executable versions live in `scripts/prompts/` with `{{VAR}}` interpolation already in place.

---

## ROUTINE 1: Monthly Content Generation
**Trigger:** 1st of each month at 8:00 AM  
**Output:** 8 LinkedIn posts for the upcoming month  
**Time to run:** 5-10 minutes

### What This Routine Does:
1. Pulls content strategy parameters (audience, verticals, tone)
2. Generates 8 unique LinkedIn posts following your 4-pillar content strategy
3. Assigns each post to optimal posting days/times (Tue-Thu, 8-10am or 12-1pm EST)
4. Exports posts in a structured format ready for Buffer/LinkedIn scheduler
5. Sends you an approval notification

### Routine Prompt:

```
You are the LinkedIn content strategist for ReadyLinks, a networking technology company specializing in G.hn solutions.

COMPANY CONTEXT:
- Company: ReadyLinks
- Primary product: G.hn networking infrastructure (brownfield deployments)
- Target audience: CTOs, VPs of Infrastructure (enterprise decision makers)
- Key verticals: Casino/gaming, hospitality, telecom, enterprise
- Brand positioning: Thought leadership authority on modern infrastructure (position as "old way vs. new way," similar to Ubiquiti)
- Brand voice: Industry trends & perspectives (not salesy)

CONTENT STRATEGY:
Create 8 LinkedIn posts for {{MONTH}} following this pillar distribution:
- Industry Trends & G.hn Insights: 3 posts (35%)
- Business Case / ROI: 2 posts (30%)
- Vertical Deep Dives: 2 posts (20%)
- Product/Solution Education: 1 post (15%)

KEY MESSAGING:
- All posts should position G.hn infrastructure as the modern alternative to legacy networking
- Highlight 70% cost reduction in network hardware upgrades
- Reference "big casino customers" and "major telecom operators" anonymously
- Focus on business impact (operational simplification, ROI, scalability) not just technology features
- Drive engagement through hooks, questions, and relatable pain points

POSTING SCHEDULE:
- Post 1 (Mon/Tue): Industry Trend hook
- Post 2 (Thu): Vertical Deep Dive story
- Post 3 (Tue): Business Case/ROI data
- Post 4 (Fri): Industry Trend contrarian take
- Post 5 (Mon): Vertical Deep Dive behind-the-scenes
- Post 6 (Thu): Product/Solution Education explainer
- Post 7 (Wed): Business Case simplification narrative
- Post 8 (Fri): Industry Trend market analysis

CONTENT REQUIREMENTS:
- Length: 1,200-1,400 characters per post (LinkedIn optimal)
- Format: Native text posts (no external links in body)
- CTA: Include 1 engagement CTA per post
- Hashtags: 4-6 relevant hashtags
- Hook: Start with curiosity, story, value, or contrarian angle

OUTPUT FORMAT:
For each post, provide:
1. Pillar (category)
2. Hook type (Curiosity/Story/Value/Contrarian)
3. Posting day recommendation (Tue, Thu, etc.)
4. Full post copy (with character count)
5. CTA
6. Hashtags
7. Engagement note

Generate 8 complete posts now.
```

---

## ROUTINE 2: Content Calendar Export
**Trigger:** Manual (run after Monthly Generation routine)  
**Output:** Spreadsheet-ready format for Buffer/LinkedIn scheduler  
**Time to run:** 2 minutes

### What This Routine Does:
1. Takes the 8 posts from Monthly Generation
2. Formats them into a spreadsheet for Buffer import
3. Assigns optimal posting times (Tue-Thu, 8-10am EST or 12-1pm EST)
4. Adds scheduling metadata (pillar, engagement notes, hashtags)
5. Exports as CSV/Excel format

### Routine Prompt:

```
You are a LinkedIn scheduling coordinator for ReadyLinks.

PREVIOUS OUTPUT:
Use the 8 posts generated from the Monthly Content Generation routine.

SCHEDULING REQUIREMENTS:
- Posting frequency: 2 posts per week (1-2 times/week)
- Optimal times: Tuesday-Thursday, 8-10am EST OR 12-1pm EST
- Spread posts across 4 weeks
- Never post same pillar twice in one week

CALENDAR STRUCTURE:
Week 1:
- Mon/Tue: Industry Trend post #1
- Thu: Vertical Deep Dive post #1

Week 2:
- Tue: Business Case post #1
- Fri: Industry Trend post #2

Week 3:
- Mon: Vertical Deep Dive post #2
- Thu: Product/Solution Education post

Week 4:
- Wed: Business Case post #2
- Fri: Industry Trend post #3

OUTPUT FORMAT (CSV ready for Buffer):
Post Date,Post Time,Post Copy,CTA,Hashtags,Content Pillar,Notes

Create the complete 4-week calendar with dates, times, and full post copy.
```

---

## ROUTINE 3: Weekly Engagement Tracker
**Trigger:** Every Monday at 9:00 AM  
**Output:** Weekly engagement summary + optimization recommendations  
**Time to run:** 5 minutes

### What This Routine Does:
1. Pulls engagement data from previous week's posts (requires manual input of metrics)
2. Analyzes which content pillar performed best
3. Identifies top-performing hooks and CTAs
4. Provides optimization recommendations for next week
5. Tracks trending topics in your verticals

### Routine Prompt:

```
You are the LinkedIn analytics manager for ReadyLinks.

ENGAGEMENT TRACKING:
Review the previous week's LinkedIn posts and track:
- Engagement rate (likes + comments + shares / impressions)
- Comment count and quality (are CTOs/VPs engaging?)
- Top performing post (pillar, hook, topic)
- Underperforming post (what didn't work?)

INPUT METRICS (user provides):
{{WEEKLY_ENGAGEMENT_DATA}}

ANALYSIS FRAMEWORK:
1. Which pillar drove most engagement? (Trends, Business Case, Vertical, Product Ed)
2. Which hook type worked best? (Curiosity, Story, Value, Contrarian)
3. What topics sparked the most CTO/VP comments?
4. Any patterns in best posting times?
5. Which hashtags drove profile visits?

OUTPUT:
Provide a weekly summary:
- Top post of the week (why it performed)
- Lowest performing post (lessons learned)
- Audience insights (who's engaging, what they care about)
- Next week optimization (adjust topics, hooks, posting times)
- Trending opportunities (industry news to reference)

Generate this weekly analysis report.
```

---

## ROUTINE 4: Quarterly Content Strategy Review
**Trigger:** 1st day of Q2, Q3, Q4 at 9:00 AM  
**Output:** Updated content strategy + recommendations for next quarter  
**Time to run:** 10 minutes

### What This Routine Does:
1. Analyzes 3 months of engagement data
2. Identifies which content pillars drove the most awareness/leads
3. Recommends adjustments to content mix
4. Identifies emerging topics/trends in your verticals
5. Updates messaging based on market shifts
6. Provides revised pillar distribution for next quarter

### Routine Prompt:

```
You are the strategic content director for ReadyLinks.

QUARTERLY REVIEW ({{QUARTER}})
Review 3 months of LinkedIn content performance:

INPUT METRICS (user provides):
{{QUARTERLY_PERFORMANCE_DATA}}

ANALYSIS FRAMEWORK:
1. Content pillar performance:
   - Which pillar drove most engagement?
   - Which drove most profile visits?
   - Which attracted target audience (CTOs/VPs)?
   
2. Topic trends:
   - What topics got most comments?
   - What industry shifts are happening?
   - What competitors are talking about?
   
3. Audience insights:
   - Are we reaching CTOs/VPs?
   - Are we building authority in our verticals?
   - What verticals engaged most? (Casino, Hospitality, Telecom)

4. Message effectiveness:
   - "Old way vs. new way" narrative resonance?
   - ROI messaging effectiveness?
   - G.hn education resonance?

RECOMMENDATIONS:
1. Content pillar mix adjustment (% distribution)
2. New topics to explore
3. Verticals to double down on
4. Messaging refinements
5. New content formats to test

OUTPUT:
Provide a comprehensive quarterly strategy review with:
- Performance summary
- Top 5 insights from quarter
- Recommended pillar mix for next quarter
- 3-5 new topics to explore
- Specific content recommendations

Generate this quarterly strategy review.
```

---

## ROUTINE 5: Post Performance Deep Dive
**Trigger:** Manual (run weekly or as needed)  
**Output:** Detailed analytics on specific posts  
**Time to run:** 3 minutes

### What This Routine Does:
1. Analyzes a specific post's performance
2. Breaks down engagement by interaction type
3. Identifies what worked (hook, CTA, topic, hashtags)
4. Provides recommendations for similar future posts
5. Suggests follow-up content ideas

### Routine Prompt:

```
You are a LinkedIn content analyst for ReadyLinks.

POST ANALYSIS:
Analyze the following post performance:

Post copy:
{{POST_COPY}}

Performance metrics (user provides):
- Impressions: {{IMPRESSIONS}}
- Engagement rate: {{ENGAGEMENT_RATE}}
- Comments: {{COMMENTS}}
- Shares: {{SHARES}}
- Profile visits: {{PROFILE_VISITS}}
- Save rate: {{SAVES}}

ANALYSIS QUESTIONS:
1. Why did this post perform? (Hook? Topic? CTA?)
2. Who engaged? (CTOs/VPs or other audience?)
3. What topics in comments?
4. What hashtags drove profile visits?
5. What could improve performance?

OUTPUT:
Provide a detailed analysis:
- What worked (specific elements)
- What didn't work
- Why this audience engaged
- 3 similar posts to create next
- Specific improvements for next time

Generate this performance analysis.
```

---

## ROUTINE 6: Competitive Content Monitor
**Trigger:** Every Friday at 10:00 AM  
**Output:** Competitive landscape summary + content ideas  
**Time to run:** 5 minutes

### What This Routine Does:
1. Monitors competitor LinkedIn activity (Cisco, Positron, HPE, Aruba, Ruckus)
2. Identifies messaging patterns and trends
3. Finds content gaps ReadyLinks can exploit
4. Recommends contrarian positioning opportunities
5. Suggests content ideas based on competitive landscape

### Routine Prompt:

```
You are the competitive strategist for ReadyLinks.

COMPETITIVE MONITORING:
Track LinkedIn activity from enterprise networking competitors:
- Cisco/Meraki
- Positron
- HPE Arista
- Ruckus
- Aruba
- Mist Networks

USER PROVIDES (optional):
{{COMPETITOR_CONTENT_NOTES}}

ANALYSIS:
1. What messaging are competitors using?
2. What content are they creating?
3. What gaps do we see?
4. What messaging are they missing?
5. What can we position differently?

OPPORTUNITIES:
- Contrarian positions vs. competitors
- Content gaps we can fill
- Messaging we can own
- Verticals they're ignoring (Casino? Hospitality?)

OUTPUT:
Provide a competitive summary:
- Competitor messaging trends
- 3-5 content gaps we can fill
- 3-5 contrarian position ideas
- Specific content recommendations
- Which competitors to monitor closely

Generate this competitive analysis.
```

---

## ROUTINE 7: Lead Generation Tracking
**Trigger:** Weekly (every Tuesday at 2:00 PM)  
**Output:** LinkedIn-to-CRM attribution report  
**Time to run:** 5 minutes

### What This Routine Does:
1. Tracks LinkedIn profile visits and engagement
2. Correlates with CRM/sales pipeline data
3. Identifies which posts drove interest from target accounts
4. Measures LinkedIn's impact on lead generation
5. Provides ROI calculation on content investment

### Routine Prompt:

```
You are the revenue operations manager for ReadyLinks.

LEAD ATTRIBUTION TRACKING:
Connect LinkedIn engagement to sales pipeline.

INPUTS (user provides):
- LinkedIn profile visits (weekly)
- LinkedIn DM inquiries (count + topics)
- Posts that drove engagement from target accounts
- CRM data (new leads this week, source = LinkedIn)

ANALYSIS:
1. Which posts drove profile visits?
2. Which posts led to DM inquiries?
3. From which verticals? (Casino, Telecom, Hospitality)
4. Which account types engaged? (CTOs, VPs, Engineers)
5. Any leads from LinkedIn to CRM pipeline?

ATTRIBUTION:
Connect engagement to business outcomes:
- Top post for lead generation
- Target account engagement tracking
- Vertical performance
- Content pillar ROI

OUTPUT:
Provide a weekly lead attribution report:
- Profile visits and source posts
- DM inquiries by topic
- Target account engagement
- New leads attributed to LinkedIn
- Top performing content for lead gen
- ROI estimate (impressions → engagement → leads)

Generate this lead attribution report.
```

---

## ROUTINE 8: Content Repurposing Plan
**Trigger:** Monthly (5th of month)  
**Output:** Repurposing strategy for monthly posts  
**Time to run:** 5 minutes

### What This Routine Does:
1. Takes your 8 LinkedIn posts from the month
2. Identifies high-performing posts worth expanding
3. Recommends repurposing ideas (case studies, videos, docs, etc.)
4. Creates a repurposing roadmap
5. Suggests follow-up content sequences

### Routine Prompt:

```
You are the content repurposing strategist for ReadyLinks.

MONTHLY POSTS (from Monthly Generation routine):
{{MONTHLY_POSTS}}

ENGAGEMENT DATA:
{{MONTHLY_PERFORMANCE_DATA}}

REPURPOSING STRATEGY:
For top 3-4 performing posts:
1. Identify core ideas worth expanding
2. Recommend repurposing formats:
   - Blog post (600+ words)
   - Case study (detailed)
   - Video script (3-5 min)
   - Email sequence (3-5 emails)
   - Webinar outline
   - Infographic/visual
   - Podcast episode
   - eBook section

3. Create follow-up content sequences
4. Map to sales funnel (awareness → consideration → decision)

OUTPUT:
Provide a repurposing plan:
- Top 3-4 posts to expand
- Recommended formats for each
- Content sequence timeline
- Specific repurposing ideas
- Which sales stage each targets
- Resource requirements

Generate this monthly repurposing strategy.
```

---

## ROUTINE 9: Audience Growth Analysis
**Trigger:** Monthly (15th of month)  
**Output:** Follower growth analysis + acquisition strategy  
**Time to run:** 5 minutes

### What This Routine Does:
1. Analyzes follower growth and engagement trends
2. Identifies which content types attract followers
3. Compares growth rate to similar companies
4. Recommends strategies to accelerate growth
5. Identifies high-value follower segments

### Routine Prompt:

```
You are the audience growth strategist for ReadyLinks.

GROWTH METRICS (user provides):
- Follower count this month: {{FOLLOWERS}}
- Follower growth rate: {{GROWTH_RATE}}%
- Engagement rate: {{ENGAGEMENT_RATE}}%
- Profile visit growth: {{PROFILE_VISITS_GROWTH}}

ANALYSIS:
1. Growth trend (accelerating, stable, declining?)
2. Which content pillar attracts most followers?
3. Which posts converted most viewers to followers?
4. Target audience composition (CTOs, VPs, Engineers, etc.)
5. Vertical breakdown (Casino, Telecom, Hospitality engagement)

BENCHMARKING:
- vs. similar enterprise tech companies
- vs. networking vendors
- vs. your industry verticals

OPPORTUNITIES:
1. High-growth content to double down on
2. Untapped verticals to pursue
3. Follower quality assessment (target audience vs. others)
4. Engagement opportunities (engagement drives growth)

OUTPUT:
Provide a growth analysis:
- Current growth trajectory
- Which content drives followers
- Top performing CTAs for growth
- Vertical breakdown
- 3-5 strategies to accelerate growth
- Target for next month

Generate this audience growth analysis.
```

---

## ROUTINE 10: Crisis/Rapid Response Posting
**Trigger:** Manual (when needed)  
**Output:** Real-time industry news/trend response posts  
**Time to run:** 2 minutes

### What This Routine Does:
1. Takes industry news/trend you provide
2. Generates real-time response post in ReadyLinks voice
3. Positions ReadyLinks as timely authority
4. Leverages trending topics for visibility
5. Drives timely engagement

### Routine Prompt:

```
You are the real-time content strategist for ReadyLinks.

INDUSTRY NEWS/TREND:
{{INDUSTRY_NEWS}}

REAL-TIME POST REQUIREMENTS:
1. Respond within hours (while trending)
2. Position ReadyLinks as authority on topic
3. Connect to G.hn infrastructure solution
4. Show relevance to our verticals (Casino, Telecom, Hospitality)
5. Drive engagement and awareness

OUTPUT:
Provide a ready-to-post response:
- Post copy (1,200-1,400 characters)
- Hook (why this matters to CTOs/VPs)
- CTA (engagement question)
- Hashtags (#trending + relevant)
- Publishing timing recommendation
- Why this matters for ReadyLinks

Generate this real-time response post.
```

---

## REQUIRED ENVIRONMENT VARIABLES

These are the variables you'll need to set up in Claude Routines for the system to work:

### Core Company Context
```
READYLINKS_COMPANY_NAME="ReadyLinks"
READYLINKS_PRIMARY_PRODUCT="G.hn Networking Infrastructure"
READYLINKS_TARGET_AUDIENCE="CTOs, VPs of Infrastructure (Enterprise)"
READYLINKS_BRAND_VOICE="Thought Leadership (Industry Trends & Perspectives)"
READYLINKS_POSITIONING="Modern G.hn Solution Authority (Old Way vs. New Way, Ubiquiti-style)"
```

### Verticals & Markets
```
READYLINKS_VERTICALS="Casino/Gaming,Hospitality,Telecom,Enterprise"
READYLINKS_KEY_VERTICALS_EXPANDED="Major casino operators,Regional and national telecom carriers,Hospitality groups with 20+ properties,Enterprise with complex network demands"
READYLINKS_COMPETITOR_LANDSCAPE="Cisco/Meraki,Positron,HPE Arista,Ruckus,Aruba,Mist Networks"
```

### Key Messaging
```
READYLINKS_KEY_METRIC="70% Cost Reduction in Network Hardware Upgrades"
READYLINKS_MESSAGING_PILLARS="Industry Trends & G.hn Insights (35%),Business Case / ROI (30%),Vertical Deep Dives (20%),Product/Solution Education (15%)"
READYLINKS_VALUE_PROPS="Operational Simplification,Lower Infrastructure Costs,Scalability Without Rip-and-Replace,Future-Proof Architecture"
READYLINKS_PAIN_POINTS_ADDRESSED="Legacy Network Complexity,High Capital Costs,Operational Overhead,Inability to Scale Efficiently"
```

### LinkedIn Strategy
```
LINKEDIN_POSTING_FREQUENCY="2 posts per week (1-2 times/week)"
LINKEDIN_OPTIMAL_POSTING_DAYS="Tuesday-Thursday"
LINKEDIN_OPTIMAL_POSTING_TIMES="8-10am EST, 12-1pm EST"
LINKEDIN_POST_CHARACTER_RANGE="1200-1400 characters"
LINKEDIN_CONTENT_PILLARS_DISTRIBUTION="Industry Trends: 35%, Business Case: 30%, Vertical Dives: 20%, Product Education: 15%"
LINKEDIN_COMPANY_PAGE_URL="https://www.linkedin.com/company/readylinks/" # Update with actual URL
LINKEDIN_CONTENT_TONE="Professional, Authoritative, Educational, Thought Leadership (Not Salesy)"
```

### Engagement Strategy
```
LINKEDIN_CTA_FOCUS="Drive comments and discussion from CTOs/VPs"
LINKEDIN_HASHTAG_STRATEGY="4-6 relevant hashtags per post"
LINKEDIN_HOOK_TYPES="Curiosity,Story,Value,Contrarian"
LINKEDIN_ENGAGEMENT_RESPONSE_TIME="4 hours max"
```

### Monthly Review Metrics
```
MONTHLY_METRICS_TRACK="Engagement Rate,Reach,Comments (quality),Profile Visits,Follower Growth"
ENGAGEMENT_RATE_TARGET="2-4% for B2B Thought Leadership"
SUCCESS_METRIC="CTOs/VPs engaging in comments + increasing brand awareness in target verticals"
```

### Data Input Variables (User Provides Weekly/Monthly)
```
WEEKLY_ENGAGEMENT_DATA="Impressions, Engagement Rate, Top Posts, Comment Quality"
MONTHLY_PERFORMANCE_DATA="Post Performance by Pillar, Vertical Performance, Audience Breakdown"
QUARTERLY_PERFORMANCE_DATA="3-Month Trends, Pillar Performance, Target Account Engagement, Lead Attribution"
COMPETITOR_CONTENT_NOTES="Competitor Posts, Messaging Trends, Content Gaps"
MONTHLY_POSTS="Generated Posts from Monthly Generation Routine"
```

### LinkedIn Metrics (Track Weekly)
```
LINKEDIN_WEEKLY_PROFILE_VISITS="Number of profile visits this week"
LINKEDIN_WEEKLY_DM_INQUIRIES="Count of DM inquiries + topics"
LINKEDIN_WEEKLY_FOLLOWER_COUNT="Current follower count"
LINKEDIN_WEEKLY_ENGAGEMENT_RATE="Weekly engagement rate %"
LINKEDIN_WEEKLY_TOP_POST="Which post performed best"
```

---

## HOW TO SET UP IN CLAUDE ROUTINES

### Step 1: Create Environment Variables
In Claude Routines settings, add all the variables above. You'll paste them into the "Environment Variables" section.

### Step 2: Create Each Routine
For each routine (1-10 above), create a new Claude Routine with:
- **Name:** (e.g., "ReadyLinks - Monthly Content Generation")
- **Trigger:** (e.g., "1st of each month at 8:00 AM")
- **Prompt:** (copy the prompt from this guide)
- **Environment Variables:** Enable all {{VARIABLE}} references

### Step 3: Connect Output Stages
- Routine 1 (Monthly Generation) → feeds into Routine 2 (Calendar Export)
- Routine 2 → You copy/paste into Buffer or LinkedIn scheduler
- Routine 3 (Weekly Engagement) → feeds into Routine 4 (Quarterly Review)
- Routine 5-10 → Manual triggers as needed

### Step 4: Weekly Workflow
1. **Every Monday:** Routine 3 runs (Weekly Engagement Tracker)
2. **Every Tuesday:** Routine 7 runs (Lead Generation Tracking)
3. **Every Friday:** Routine 6 runs (Competitive Monitor)
4. **1st of month:** Routine 1 + 2 run (Content Generation + Calendar)
5. **5th of month:** Routine 8 runs (Repurposing Plan)
6. **15th of month:** Routine 9 runs (Audience Growth)
7. **Quarterly:** Routine 4 runs (Strategy Review)
8. **As needed:** Routine 10 (Real-time Response)

---

## SAMPLE WORKFLOW

### Week 1 of Month:
1. (1st) Routine 1 generates 8 posts
2. (1st) Routine 2 exports calendar
3. You review + schedule in Buffer (5 min)
4. (3rd) First 2 posts go live

### Week 2-4:
1. (Every Mon) Routine 3 = Weekly engagement summary
2. (Every Tue) Routine 7 = Lead attribution
3. (Every Fri) Routine 6 = Competitor monitor
4. Posts publish automatically per schedule

### End of Month:
1. (5th) Routine 8 = Repurposing ideas
2. (15th) Routine 9 = Growth analysis
3. You review what worked, plan Month 2

### End of Quarter:
1. (1st) Routine 4 = Strategy review
2. Adjust messaging, topics, pillars for Q2

---

## OUTPUT LOCATIONS

All routine outputs should go to:
- **Spreadsheets:** Export to CSV for Buffer import
- **Reports:** Save as markdown for review
- **Posts:** Ready-to-copy format for LinkedIn
- **Recommendations:** Actionable next steps

---

## MONTHLY CHECKLIST

- [ ] (1st) Monthly Content Generation runs
- [ ] (1st) Content Calendar exported
- [ ] (1st-5th) Posts reviewed and scheduled in Buffer
- [ ] (3rd-31st) Monitor weekly engagement + respond to comments
- [ ] (5th) Repurposing plan reviewed
- [ ] (15th) Growth analysis reviewed
- [ ] (Every Mon) Weekly engagement tracker reviewed
- [ ] (Every Fri) Competitive monitor reviewed
- [ ] (End of month) Prepare metrics for next month's generation

---

## NEXT STEPS

1. **Gather all environment variables** from this guide
2. **Create a Claude Routines document** with all variables
3. **Upload to Claude Routines** and enable each routine
4. **Test Routine 1** (Monthly Generation) first
5. **Then test Routine 2** (Calendar Export)
6. **Schedule Buffer import** workflow
7. **Enable remaining routines** one by one

You'll have a fully automated LinkedIn content system by next week.
