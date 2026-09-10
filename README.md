# SaaSMetrics — B2B Subscription Revenue & Unit Economics Intelligence

[![CI](https://github.com/abdussatarkhan/SaaSMetrics-Subscription-Revenue-Analytics/actions/workflows/ci.yml/badge.svg)](https://github.com/abdussatarkhan/SaaSMetrics-Subscription-Revenue-Analytics/actions)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Star_Schema-336791?style=for-the-badge&logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![Power BI](https://img.shields.io/badge/Power_BI-NRR_&_Rule_of_40-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com/)
[![Python](https://img.shields.io/badge/Python-Financial_Modeling-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Author](https://img.shields.io/badge/Author-Abdussatar-E50914?style=for-the-badge&logo=github&logoColor=white)](https://github.com/abdussatarkhan)

> **Enterprise B2B SaaS revenue intelligence platform tracking $95M+ ARR scaling, Monthly Recurring Revenue (MRR) waterfall decomposition, 134%–142% Net Revenue Retention (NRR), and Rule of 40 financial health.**

---

## 🏛️ System Architecture

```mermaid
graph TD
    subgraph Subscription Telemetry
        Stripe[Stripe Billing & Contracts] --> ETL[Python Revenue Engine]
        Salesforce[Salesforce Opportunity CRM] --> ETL
    end
    subgraph Financial Warehouse
        ETL --> Star[(PostgreSQL 16 Star Schema: MRR, Accounts, Sales Reps)]
        Star --> Waterfall[MRR Waterfall Decomposition Engine]
    end
    subgraph Executive BI & Reporting
        Waterfall --> PowerBI[Power BI Executive Suite: NRR, Magic Number, Rule of 40]
    end
```

---

## 📊 Visual Analytics & Performance Showcase

<div align="center">

| Ending ARR Growth Curve | MRR Waterfall Decomposition |
| :---: | :---: |
| ![ARR Growth](screenshots/01_saas_executive_hero.png) | ![MRR Waterfall](screenshots/02_mrr_waterfall_bridge.png) |

| Net Revenue Retention (NRR) Cohorts | Sales Velocity & ACV Win Rates |
| :---: | :---: |
| ![NRR Cohorts](screenshots/03_nrr_cohort_expansion.png) | ![Sales Velocity](screenshots/04_sales_pipeline_velocity.png) |

</div>

<div align="center">

[![Daily Streak](https://img.shields.io/badge/Daily%20Streak-Active%20%F0%9F%94%A5-brightgreen?style=flat-square&logo=github)](https://github.com/abdussatarkhan)
[![Master Portfolio](https://img.shields.io/badge/Portfolio-50%2B%20Enterprise%20Projects-0e75b6?style=flat-square&logo=github)](https://github.com/abdussatarkhan/abdussatarkhan)
[![Author: Abdussatar](https://img.shields.io/badge/Author-Abdussatar-24292e?style=flat-square&logo=github)](https://github.com/abdussatarkhan)

</div>


---

## 🌟 Key Technical Highlights

1. **MRR Waterfall Engine**: Decomposes revenue movements into *New*, *Expansion*, *Contraction*, and *Churn* categories for precise revenue bridging.
2. **NRR Cohort Tracking**: Models multi-year land-and-expand dynamics showcasing sustained 134%+ Net Revenue Retention.
3. **Executive Unit Economics**: Implements formulas for CAC Payback Period (Months), Sales Magic Number, and Rule of 40 efficiency.

---

## 🚀 Quickstart & Setup

```bash
# 1. Clone repository
git clone https://github.com/abdussatarkhan/SaaSMetrics-Subscription-Revenue-Analytics.git
cd SaaSMetrics-Subscription-Revenue-Analytics

# 2. Run data generator & tests
pip install pandas numpy pytest
python scripts/01_generate_synthetic_data.py
pytest tests/ -v
```

---

## 🗺️ Roadmap & Upcoming Features

- [x] B2B SaaS dimensional Star Schema data warehouse
- [x] MRR waterfall bridge calculation logic
- [x] Net Revenue Retention (NRR) multi-year cohort modeling
- [ ] Automated CAC payback period optimization calculator
- [ ] Real-time Stripe webhook sync pipeline

---

## 👨‍💻 Author & Profile

Built by **Abdussatar** ([@abdussatarkhan](https://github.com/abdussatarkhan)).  
Connect on [LinkedIn](https://www.linkedin.com/in/abdus-satar-5150813b5/) or explore other repositories on [GitHub](https://github.com/abdussatarkhan).

---

## 📜 License
MIT License — see LICENSE for details.


---

<div align="center">

### 👨‍💻 Maintained by [Abdussatar (@abdussatarkhan)](https://github.com/abdussatarkhan)
Part of the **[Master Enterprise Data Analytics & AI Portfolio](https://github.com/abdussatarkhan/abdussatarkhan)**.

⭐ If you find this repository valuable, consider dropping a star! ⭐

</div>
