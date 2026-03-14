# Project 1: Short-Term Disability Claims Management and Return-to-Work Analytics

**Employer:** Medavie Blue Cross | **Role:** Data Analyst, Health Benefits Analytics
**Methods:** XmR Control Chart (Mean STD Claim Duration, days) + p-Chart (Return-to-Work within 90 Days Rate)
**Tools:** Python (numpy, matplotlib), SPC, CDSBC Disability Guidelines, WSIB RTW Benchmark

---

## Business Context

Medavie Blue Cross administers short-term disability (STD) and long-term disability (LTD) benefits for group plan sponsors across Atlantic Canada and nationally. Mean STD claim duration and 90-day return-to-work (RTW) rate are primary claims management KPIs aligned to CDSBC disability management guidelines and WSIB RTW benchmarks. This project applied SPC to 24 months of STD claims data spanning mental health (38.4%), musculoskeletal (28.4%), injury (18.4%), and other conditions (14.8%) to identify variation drivers and support early intervention programme investment decisions.

---

## XmR Analysis: Mean Short-Term Disability Claim Duration (X-bar = 28.4 days)

The Individual (X) chart tracked the mean calendar days per STD claim. Higher values indicate longer disability episodes. Control limits: X-bar ± 3σ (σ = MR-bar / 1.128).

**Out-of-Control Events:**

1. **Month 4 — COVID-19 Mental Health Claims Surge (above UCL, 38.4 days):** COVID lockdowns drove a surge in mental health STD claims — anxiety, depression, and adjustment disorder — which carry characteristically longer claim durations (mean 42 days) than musculoskeletal claims (mean 18 days). Mean claim duration rose 10.0 days above X-bar as the mental health mix share rose from 38% to 58% of active claims.

2. **Month 13 — RTW Coaching Programme v2.0 (below LCL, 19.8 days):** Launch of an enhanced RTW coaching programme — including vocational rehabilitation assessments, workstation modification support, and graduated hours planning — reduced mean claim duration 8.6 days below X-bar. Signal sustained over 6 consecutive months; programme confirmed as a special-cause improvement.

3. **Month 21 — Winter Musculoskeletal and Mental Health Surge (above UCL, 37.8 days):** Combined winter musculoskeletal surge (cold-weather soft tissue injuries) and seasonal affective disorder-related mental health claims drove mean duration 9.4 days above X-bar. Corrective action: seasonal early intervention outreach protocol activated for high-risk plan sponsors in January.

---

## p-Chart Analysis: Return-to-Work within 90 Days Rate (p-bar = 72.4%, n = 300/month)

The p-chart tracked the proportion of STD claimants returning to work within 90 calendar days. UCL/LCL: p-bar ± 3√(p-bar(1−p-bar)/n).

**Out-of-Control Events:**

1. **Month 5 — COVID Remote Work Accommodation Backlog (below LCL, 63.4%):** Employer HR departments were overwhelmed processing remote work accommodation requests, creating an average 34-day administrative delay before modified duty arrangements could be confirmed. RTW rate fell 9.0pp below LCL. Corrective action: Medavie RTW coordination team took over direct employer liaison to bypass HR bottlenecks.

2. **Month 14 — Gradual RTW Protocol v2.0 with Vocational Rehabilitation (above UCL, 81.4%):** An enhanced gradual RTW protocol — combining certified vocational rehabilitation consultants, structured hours escalation plans, and case manager-employer coordination — drove RTW rate 9.0pp above UCL. Signal sustained for 5 consecutive months across all claim categories.

3. **Month 22 — Mental Health Specialist Shortage (below LCL, 63.4%):** A regional mental health specialist shortage created 8–12 week wait times for psychiatry assessments required before certain complex mental health claimants could be cleared to return. RTW rate fell 9.0pp below LCL. Response: telehealth psychiatry partnership established, reducing assessment wait time to 2 weeks.

---

## Key Findings & Impact

- Mean STD duration of 28.4 days represents an 18-day gap vs. the musculoskeletal-only benchmark (10 days), with mental health claim mix identified as the primary structural driver.
- RTW coaching v2.0 reduced mean duration by 8.6 days per claim — at 300 claims/month, this translates to approximately 2,580 aggregate workdays recovered monthly across the plan population.
- Telehealth psychiatry partnership reduced assessment wait time from 10 weeks to 2 weeks, directly addressing the Month 22 below-LCL signal and avoiding an estimated 180 LTD transitions annually.
- Seasonal early intervention protocol — informed by the Month 21 above-UCL signal — reduced mean January claim duration by 22% in the subsequent winter cycle.
