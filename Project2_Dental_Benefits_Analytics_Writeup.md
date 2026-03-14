# Project 2: Dental Benefits Utilization and Preventive Service Analytics

**Employer:** Medavie Blue Cross | **Role:** Data Analyst, Health Benefits Analytics
**Methods:** XmR Control Chart (Monthly Dental Claims Volume) + p-Chart (Preventive Service Utilization Rate)
**Tools:** Python (numpy, matplotlib), SPC, CDA Preventive Care Benchmark, Canadian Dental Care Plan

---

## Business Context

Medavie Blue Cross administers dental benefits for group plan sponsors and, since 2023, as an administrator for the federal Canadian Dental Care Plan (CDCP). Monthly dental claims volume and preventive service utilization rate are primary dental benefits KPIs aligned to Canadian Dental Association preventive care benchmarks. This project applied SPC to 24 months of dental claims data spanning preventive (38.4%), restorative (28.4%), prosthodontic (18.4%), and orthodontic (14.8%) service categories to identify demand variation and support preventive care promotion strategy.

---

## XmR Analysis: Monthly Dental Claims Volume (X-bar = 42,420)

The Individual (X) chart tracked total dental claims processed per month. Control limits: X-bar ± 3σ (σ = MR-bar / 1.128).

**Out-of-Control Events:**

1. **Month 4 — COVID-19 Dental Clinic Closure (below LCL, 19,400):** Provincial COVID restrictions mandated the closure of all non-emergency dental practices across Canada for 10–14 weeks. Claims volume fell 54.3% below X-bar — the largest single-month deviation in the 24-month series. Emergency dental services only accounted for 8% of typical monthly volume during the closure period.

2. **Month 13 — Post-Lockdown Catch-Up Surge (above UCL, 58,400):** As clinics reopened, pent-up demand from the 14-week closure drove a 37.7% above-UCL claims surge. Preventive appointments drove 48% of the surge volume, as patients who missed recall appointments during COVID returned for hygiene and examination. Claims processing turnaround time extended from 3 days to 11 days during peak surge.

3. **Month 21 — Canadian Dental Care Plan Expansion (above UCL, 56,800):** The federal CDCP Phase 2 expansion to seniors 65+ and adults with disabilities added an estimated 1.4 million newly eligible Canadians. Claims volume rose 33.9% above X-bar as Medavie processed CDCP claims alongside existing group plan volumes. Processing team expanded and automated adjudication rules updated for CDCP fee schedules.

---

## p-Chart Analysis: Preventive Dental Service Utilization Rate (p-bar = 64.2%, n = 800/month)

The p-chart tracked the proportion of eligible plan members using preventive dental services (examination, hygiene, radiographs) within the benefit year. UCL/LCL: p-bar ± 3√(p-bar(1−p-bar)/n).

**Out-of-Control Events:**

1. **Month 4 — COVID Clinic Closure — Preventive Services Deferred (below LCL, 57.4%):** The complete dental clinic closure caused preventive utilization to fall 6.8pp below LCL, as recall appointments were universally cancelled. Unlike restorative and emergency services, preventive appointments were not rescheduled during the closure period — they were simply deferred, creating a recall backlog estimated at 94,000 member-appointments.

2. **Month 14 — Patient Recall Campaign with CDCP Expansion (above UCL, 71.8%):** A targeted recall campaign — automated outreach to members with overdue preventive appointments — combined with the CDCP expansion bringing new preventive coverage to formerly uninsured members drove utilization 7.6pp above UCL. Signal sustained over 4 consecutive months.

3. **Month 22 — Provider Fee Schedule Dispute (below LCL, 56.8%):** A dispute between Medavie and the provincial dental association over fee schedule updates led to 12% of contracted providers temporarily suspending new patient bookings for plan members. Preventive utilization fell 7.4pp below LCL. Dispute resolved within 8 weeks following fee schedule arbitration.

---

## Key Findings & Impact

- COVID closure caused a 94,000-appointment preventive recall backlog — SPC-based volume tracking enabled processing team scaling and turnaround time management during the post-lockdown catch-up surge.
- Recall campaign drove the largest preventive utilization gain (+7.6pp), with estimated impact of 61 additional preventive appointments per month at the study cohort volume — each preventing an estimated 0.3 restorative procedures, generating plan savings.
- CDCP expansion above-UCL signal confirmed Medavie's claims processing infrastructure was absorbing federal volume without service degradation — data submitted to Health Canada in the first CDCP annual operational report.
- Provider fee dispute detection via SPC (Month 22 below-LCL) enabled a 4-week faster escalation to arbitration than would have been detected through quarterly provider network reviews.
