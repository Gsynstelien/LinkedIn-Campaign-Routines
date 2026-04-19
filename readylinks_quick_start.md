# ReadyLinks LinkedIn Routines - Quick Start Guide
## 5-Step Setup (20 minutes to full automation)

---

## STEP 1: Copy Environment Variables (2 minutes)

1. Open the file: **readylinks_env_variables.md**
2. Select all environment variables (from "CORE COMPANY CONTEXT" through the bottom)
3. Copy to clipboard

Go to Claude Routines:
1. Settings → Environment Variables
2. Paste all variables
3. Save

✅ **DONE: Your variables are loaded**

---

## STEP 2: Create Routine #1 - Monthly Content Generation (3 minutes)

In Claude Routines, click "Create New Routine":

**Routine Name:** ReadyLinks - Monthly Content Generation

**Trigger:** 1st of each month at 8:00 AM (or set manually)

**Prompt:** Copy from main guide (readylinks_routines_config.md - ROUTINE 1 section)

**Enable:** ✓ Environment Variables

**Save and Test**

✅ **DONE: Monthly post generation is live**

---

## STEP 3: Create Routine #2 - Content Calendar Export (3 minutes)

Create New Routine:

**Routine Name:** ReadyLinks - Content Calendar Export

**Trigger:** Manual (run after Routine 1 completes)

**Prompt:** Copy from main guide (readylinks_routines_config.md - ROUTINE 2 section)

**Enable:** ✓ Environment Variables

**Save and Test**

✅ **DONE: Calendar export is ready**

---

## STEP 4: Create Remaining Routines (One per day, 3 min each)

Follow the same pattern for Routines 3-10:
- Routine 3: Weekly Engagement Tracker (Mon 9am)
- Routine 4: Quarterly Strategy Review (1st of Q2/Q3/Q4 9am)
- Routine 5: Post Performance Deep Dive (Manual)
- Routine 6: Competitive Content Monitor (Fri 10am)
- Routine 7: Lead Generation Tracking (Tue 2pm)
- Routine 8: Content Repurposing Plan (5th month 9am)
- Routine 9: Audience Growth Analysis (15th month 9am)
- Routine 10: Crisis/Rapid Response (Manual)

Each takes 3 minutes. Spread over the week if you prefer.

✅ **DONE: All 10 routines are active**

---

## STEP 5: Connect to Buffer (5 minutes)

After Routine 2 runs:
1. Get the CSV export
2. Go to Buffer.com
3. Tools → Import Posts
4. Paste CSV
5. Review + Schedule

✅ **DONE: Posts are scheduled**

---

## MONTHLY WORKFLOW (What you do each month)

### 1st of Month:
1. Routine 1 generates 8 posts (automatic, 9am)
2. Routine 2 exports calendar (automatic, 10am)
3. You receive notifications

### 1st-5th:
1. Review posts in email or Claude dashboard
2. Copy the calendar export
3. Import to Buffer
4. Posts schedule automatically

### Ongoing (3rd-31st):
1. Posts publish automatically per Buffer schedule
2. Monitor comments (LinkedIn notifications)
3. Respond to CTOs/VPs who engage

### Each Week:
- **Monday:** Routine 3 gives you engagement summary
- **Tuesday:** Routine 7 gives you lead attribution
- **Friday:** Routine 6 gives you competitive insights

### 5th of Month:
- Routine 8 gives repurposing ideas from top posts

### 15th of Month:
- Routine 9 gives growth analysis + next month recommendations

### End of Quarter:
- Routine 4 reviews 3-month strategy
- Make adjustments for next quarter

---

## WHAT YOU GET AUTOMATICALLY

### Monthly (from Routines 1 & 2):
✅ 8 complete LinkedIn posts  
✅ Scheduling calendar with optimal times  
✅ CTAs and engagement hooks built-in  
✅ Hashtags and pillar assignments  

### Weekly (from Routines 3, 6, 7):
✅ Engagement summary  
✅ Competitor monitoring insights  
✅ Lead generation tracking  

### As Needed:
✅ Post performance analysis (Routine 5)  
✅ Content repurposing ideas (Routine 8)  
✅ Growth analysis (Routine 9)  
✅ Real-time response posts (Routine 10)  

---

## REAL EXAMPLE: First Month Timeline

### April 1 (Tuesday, 8am)
- Routine 1 runs → generates 8 posts for April
- Email notification arrives
- Posts available in Claude dashboard

### April 1 (10am)
- Routine 2 runs → exports calendar in CSV format
- Email notification arrives

### April 1-5
- You review posts (optional edits)
- Copy CSV export
- Paste into Buffer
- Schedule for April 3-30

### April 3-31
- Posts publish Tuesday & Thursday per schedule
- You respond to comments (4 hours max)
- Monitor CTOs/VPs engaging

### Every Monday in April (9am)
- Routine 3 runs
- Weekly engagement summary in email
- See which posts performing

### Every Friday in April (10am)
- Routine 6 runs
- Competitive monitor summary

### May 1
- Routine 1 runs again
- 8 new posts for May
- Cycle repeats

---

## METRICS YOU'LL TRACK (Minimal data entry)

**What Routines Track Automatically:**
- Post content and scheduling
- Pillar distribution
- Hook types used
- CTAs and engagement strategies

**What You Provide Weekly:**
- LinkedIn impressions
- Engagement rate %
- Comment count
- Profile visits
- Top posts

**Time to input:** 2 minutes/week (just numbers from LinkedIn analytics)

---

## TROUBLESHOOTING

**Q: Posts aren't generating**
A: Check environment variables loaded (Step 1). If variables missing, paste again.

**Q: Calendar export isn't working**
A: Run Routine 1 first, wait for completion, then run Routine 2.

**Q: Engagement metrics not showing up**
A: You need to manually input weekly numbers into the environment variables before Routine 3 runs.

**Q: Want to change posting schedule?**
A: Edit LINKEDIN_OPTIMAL_TIMES variable in environment section.

**Q: Want to adjust content pillars?**
A: Edit CONTENT_PILLAR percentages in environment section.

---

## CUSTOMIZATION (Optional)

**Want to change posting times?**
Edit in environment variables:
```
LINKEDIN_OPTIMAL_TIMES="10am EST, 2pm EST"
```

**Want to focus more on one vertical?**
Edit pillar percentages:
```
CONTENT_PILLAR_2_PERCENT="40%" (up from 30%)
```

**Want more/fewer posts per month?**
Edit Routine 1 prompt:
```
"Create 10 LinkedIn posts for {{MONTH}}" (instead of 8)
```

**Want to include real customer names?**
Edit customer reference variables:
```
CUSTOMER_ANONYMIZATION="Include customer names where permission granted"
```

---

## BUFFER INTEGRATION (How posts actually get published)

**Why Buffer?**
- Free tier covers your needs
- Direct LinkedIn integration
- Analytics built-in
- Schedule up to 100 posts
- No API complexity

**How it works:**
1. Routine 2 exports posts as CSV
2. You import CSV to Buffer
3. Buffer schedules on LinkedIn automatically
4. You see analytics in Buffer dashboard

**Alternative: LinkedIn Native Scheduler**
- Copy/paste posts directly to LinkedIn
- LinkedIn schedules them
- Manual process but works fine

---

## SUCCESS METRICS (Track Monthly)

**After Month 1:**
- 8 posts published
- 2-4% engagement rate (target)
- 50+ new followers
- 3-5 CTO/VP comments

**After Month 3 (Quarterly Review):**
- 24 posts published
- Clear pillar performance data
- Identified best topics
- 200+ new followers
- 10+ qualified engagements from target audience

**After Month 6:**
- 48 posts published
- 2,000+ impressions per post
- 4-5% engagement rate
- 500+ new followers
- Lead attribution from LinkedIn

---

## NEXT STEPS

1. **Today:** Copy environment variables and create Routines 1 & 2
2. **Tomorrow:** Create Routines 3-6 (weekly/competitive)
3. **Later this week:** Create Routines 7-10 (as needed)
4. **May 1 (or first of next month):** Run Routine 1, test system
5. **May 1-5:** Schedule posts in Buffer
6. **May 3:** First posts go live
7. **May onwards:** Enjoy fully automated LinkedIn presence

---

## SUPPORT

**If you need to adjust:**
- Posting frequency
- Content pillars
- Tone/voice
- Verticals focused
- Competitive positioning
- Metrics tracked

...just update the environment variables. Routines automatically use the new values next run.

**You're now fully automated. Ship it! 🚀**
