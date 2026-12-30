<div align="center">

<img src="./assets/profile-banner.svg" alt="Jaideep Gupta: Tableau Developer moving into Analytics & Data Engineering. Animated pipeline from sources through bronze, silver and gold layers to Tableau and Power BI." width="100%" />

[![Email](https://img.shields.io/badge/-Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:jaideepg.jg@gmail.com)
[![LinkedIn](https://img.shields.io/badge/-LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/guptajaideep)
[![Tableau Public](https://img.shields.io/badge/-Tableau%20Public-1A73E8?style=for-the-badge&logo=tableau&logoColor=white)](https://public.tableau.com/app/profile/jaideep.gupta7070/vizzes)
[![Portfolio](https://img.shields.io/badge/-Portfolio-6E40C9?style=for-the-badge&logo=googlechrome&logoColor=white)](https://codebasics.io/portfolio/Jaideep-Gupta)
[![YouTube](https://img.shields.io/badge/-YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/channel/UCMU9RMjwpglKIhV7HZ0m_5w)

<sub>📍 Noida, India &nbsp;·&nbsp; <a href="#about">About</a> &nbsp;·&nbsp; <a href="#projects">Projects</a> &nbsp;·&nbsp; <a href="#experience">Experience</a> &nbsp;·&nbsp; <a href="#certificates">Certificates</a> &nbsp;·&nbsp; <a href="#contact">Contact</a></sub>

</div>

## About Me <a id="about"></a>

I'm a Tableau Developer with 4+ years building BI for healthcare, real estate, EdTech and enterprise teams. Most dashboard problems start upstream, in ingestion, modeling and data quality, so I now build that layer too: ADF ingestion, Databricks medallion transforms, dbt models with tests in CI, and the Tableau or Power BI layer on top.

<img src="./assets/stats.svg" alt="4+ years in BI and analytics · 11 client engagements · 6+ industries · 6 Tableau Next POCs" width="100%" />

### Key Skills

| | |
|---|---|
| **Data engineering** | Databricks · dbt · Spark · Kafka · Airflow · Azure Data Factory · Microsoft Fabric |
| **BI** | Tableau · Tableau Next · Tableau Pulse · Salesforce Data Cloud · Power BI · DAX · Excel · Mixpanel |
| **Languages and databases** | SQL · Python · PostgreSQL · MySQL |
| **Engineering** | Git · GitHub Actions · Docker · FastAPI · Model Context Protocol |

## My Projects <a id="projects"></a>

<table>
<tr>
<td align="center" width="20%"><a href="#data-engineering"><b>Data Engineering</b></a><br><sub>2 projects</sub></td>
<td align="center" width="20%"><a href="#tableau"><b>Tableau</b></a><br><sub>3 projects</sub></td>
<td align="center" width="20%"><a href="#power-bi"><b>Power BI</b></a><br><sub>2 projects</sub></td>
<td align="center" width="20%"><a href="#python"><b>Python</b></a><br><sub>2 projects</sub></td>
<td align="center" width="20%"><a href="#more"><b>More</b></a><br><sub>3 projects</sub></td>
</tr>
</table>

### Data Engineering <a id="data-engineering"></a>

<table>
<tr>
<td colspan="2">

<a href="https://github.com/Jaideepgupta/AtliQ-Commerce-End-to-End-Capstone"><img src="./assets/atliq-architecture.svg" alt="AtliQ Commerce architecture. Batch: Azure SQL to ADF to Bronze, Silver on Databricks, Gold in dbt, Power BI. Streaming: Kafka to Structured Streaming, run by Airflow." width="100%" /></a>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/Jaideepgupta/AtliQ-Commerce-End-to-End-Capstone"><img src="./assets/previews/atliq-dashboard.png" alt="AtliQ Commerce executive sales dashboard in Power BI" width="100%" /></a>

</td>
<td width="50%" valign="top">

#### AtliQ Commerce: Batch + Real-Time Data Platform

<sub><b>E-commerce</b></sub>

An end-to-end platform, from an OLTP source to a tested Gold star schema and an executive dashboard.

- **Batch:** control-table-driven ADF ingestion, incremental `MERGE` into Silver, dbt Gold
- **Streaming:** Kafka and Structured Streaming with watermarking and deduplication
- **Reliability:** 13 dbt models and 18 tests, checked in CI; re-runs are idempotent and revenue reconciles to source

<sub><b>Tools:</b> Azure SQL · ADF · ADLS Gen2 · Databricks · dbt · Kafka · Airflow · Microsoft Fabric · Power BI · GitHub Actions</sub>

<a href="https://github.com/Jaideepgupta/AtliQ-Commerce-End-to-End-Capstone"><img alt="Code" src="https://img.shields.io/badge/Code-30363d?style=for-the-badge&logo=github&logoColor=white" /></a>

</td>
</tr>
</table>

<table>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/Jaideepgupta/Healthcare-Data-Platform"><img src="./assets/healthcare-architecture.svg" alt="Healthcare Data Platform: ten CSVs to Bronze, dbt staging, intermediate and marts, and a star schema with fact_encounter and fact_billing" width="100%" /></a>

</td>
<td width="50%" valign="top">

#### Healthcare Data Platform

<sub><b>Healthcare</b></sub>

A medallion lakehouse that turns 10 synthetic hospital datasets into a star schema for encounter, cost and outstanding-billing analysis. Facts are pre-aggregated before joining so rows never fan out, and 20 dbt tests guard keys and relationships.

<sub>The Azure setup follows a community tutorial; the dbt project is my own extension.</sub>

<sub><b>Tools:</b> Databricks · Delta Lake · Unity Catalog · dbt · ADLS Gen2</sub>

<a href="https://github.com/Jaideepgupta/Healthcare-Data-Platform"><img alt="Code" src="https://img.shields.io/badge/Code-30363d?style=for-the-badge&logo=github&logoColor=white" /></a>

</td>
</tr>
</table>

### Tableau <a id="tableau"></a>

<table>
<tr>
<td width="50%" valign="top">

<a href="https://jaideepgupta.github.io/Jaideepgupta/pharmacy-dashboard.html"><img src="./assets/previews/pharmacy.png" alt="Pharmacy sales performance dashboard in Tableau" width="100%" /></a>

#### Pharmacy Sales Dashboard

<sub><b>Pharma</b></sub>

8 analytical views for sales managers: rep performance, doctor engagement, effort vs. output, target achievement and call-outcome quality.

<sub><b>Tools:</b> Tableau · Excel</sub>

<a href="https://jaideepgupta.github.io/Jaideepgupta/pharmacy-dashboard.html"><img alt="Live Dashboard" src="https://img.shields.io/badge/Live%20Dashboard-1a7f37?style=for-the-badge" /></a> <a href="https://github.com/Jaideepgupta/Pharmacy-sales-dashboard"><img alt="Code" src="https://img.shields.io/badge/Code-30363d?style=for-the-badge&logo=github&logoColor=white" /></a>

</td>
<td width="50%" valign="top">

<a href="https://india-analytics-portfolio.vercel.app"><img src="./assets/previews/india-analytics.png" alt="Manufacturing Command Center, one of eight industry apps" width="100%" /></a>

#### India Analytics Portfolio

<sub><b>8 industries</b></sub>

32 dashboards across 8 industry apps, built as Tableau data apps and also published as a website. Click-to-filter, forecasting, what-if sliders and ₹ lakh/crore formatting, on synthetic data.

<sub><b>Tools:</b> Tableau Extensions API · JavaScript · Python · Vercel</sub>

<a href="https://india-analytics-portfolio.vercel.app"><img alt="Live Demo" src="https://img.shields.io/badge/Live%20Demo-1a7f37?style=for-the-badge" /></a> <a href="https://github.com/Jaideepgupta/Tableau-data-app"><img alt="Code" src="https://img.shields.io/badge/Code-30363d?style=for-the-badge&logo=github&logoColor=white" /></a>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://github.com/Jaideepgupta/tableau-mcp-analytics-assistant"><img src="./assets/previews/tableau-mcp.png" alt="Illustrated example: asked which region drives the rise in returns, the assistant answers West, up from 9.4% to 13.0%" width="100%" /></a>

</td>
<td width="50%" valign="top">

#### Tableau MCP Analytics Assistant

<sub><b>AI for analytics</b></sub>

Ask questions in plain English and get answers from **Tableau's governed semantic layer**, so the LLM picks fields and filters but never rewrites a metric. Includes my own MCP client and agent loop with a read-only tool allowlist, plus a golden-answer suite that checks the numbers against Tableau.

<sub><b>Tools:</b> Python · Model Context Protocol · Tableau Cloud · Tableau Pulse · Claude API · pytest</sub>

<a href="https://github.com/Jaideepgupta/tableau-mcp-analytics-assistant"><img alt="Code" src="https://img.shields.io/badge/Code-30363d?style=for-the-badge&logo=github&logoColor=white" /></a>

</td>
</tr>
</table>

### Power BI <a id="power-bi"></a>

<table>
<tr>
<td width="50%" valign="top">

<a href="https://app.powerbi.com/view?r=eyJrIjoiMzBiNWE5NTgtYWRkYi00MmZlLWE3NmQtMzIzYmJmNzQzMWFkIiwidCI6ImM2ZTU0OWIzLTVmNDUtNDAzMi1hYWU5LWQ0MjQ0ZGM1YjJjNCJ9"><img src="./assets/previews/bi360-sales.png" alt="Business Insights 360 Sales view in Power BI" width="100%" /></a>

#### Business Insights 360

<sub><b>Consumer electronics</b></sub>

Finance, Sales, Marketing, Supply Chain and Executive views across 27+ markets. Star schema over 1M+ transactions, tracking net sales, gross margin % and forecast accuracy.

<sub><b>Tools:</b> Power BI · DAX · SQL · Excel</sub>

<a href="https://app.powerbi.com/view?r=eyJrIjoiMzBiNWE5NTgtYWRkYi00MmZlLWE3NmQtMzIzYmJmNzQzMWFkIiwidCI6ImM2ZTU0OWIzLTVmNDUtNDAzMi1hYWU5LWQ0MjQ0ZGM1YjJjNCJ9"><img alt="Live Dashboard" src="https://img.shields.io/badge/Live%20Dashboard-1a7f37?style=for-the-badge" /></a> <a href="https://github.com/Jaideepgupta/Business_Insights_360"><img alt="Code" src="https://img.shields.io/badge/Code-30363d?style=for-the-badge&logo=github&logoColor=white" /></a>

</td>
<td width="50%" valign="top">

<a href="https://github.com/Jaideepgupta/Healthkart-Dashboard"><img src="./assets/previews/healthkart.png" alt="Influencer campaign performance dashboard in Power BI" width="100%" /></a>

#### Influencer Campaign Performance

<sub><b>Marketing</b></sub>

Tracks revenue, spend, ROAS and payouts by influencer, platform and product, on synthetic campaign data generated in Python.

<sub><b>Tools:</b> Power BI · DAX · Python · Faker</sub>

<a href="https://github.com/Jaideepgupta/Healthkart-Dashboard"><img alt="Code" src="https://img.shields.io/badge/Code-30363d?style=for-the-badge&logo=github&logoColor=white" /></a>

</td>
</tr>
</table>

### Python <a id="python"></a>

<table>
<tr>
<td width="50%" valign="top">

<a href="https://jaideepgupta-customer-churn-intelligence---predictiv-app-qaupr1.streamlit.app/"><img src="./assets/previews/churn.png" alt="Customer churn dashboard: executive overview" width="100%" /></a>

#### Customer Churn Intelligence

<sub><b>SaaS</b></sub>

Predicts churn for 10,000 synthetic SaaS accounts from product usage and support-ticket sentiment, and sizes the revenue at risk. Covers the full path from cleaning to a deployed app, with 50 tests.

<sub><b>Tools:</b> Python · scikit-learn · NLP · Streamlit · pytest</sub>

<a href="https://jaideepgupta-customer-churn-intelligence---predictiv-app-qaupr1.streamlit.app/"><img alt="Live App" src="https://img.shields.io/badge/Live%20App-1a7f37?style=for-the-badge" /></a> <a href="https://github.com/Jaideepgupta/Customer-Churn-Intelligence---Predictive-Analytics---NLP"><img alt="Code" src="https://img.shields.io/badge/Code-30363d?style=for-the-badge&logo=github&logoColor=white" /></a>

</td>
<td width="50%" valign="top">

<a href="https://github.com/Jaideepgupta/hospitality-eda-atliq-hotels"><img src="./assets/previews/hotels-eda.png" alt="Weekday vs weekend hotel occupancy by city" width="100%" /></a>

#### AtliQ Hotels: Hospitality EDA

<sub><b>Hospitality</b></sub>

Analysis of about 134K bookings across four cities: occupancy, realised revenue, cancellations, channel mix and ratings, turned into business recommendations.

<sub><b>Tools:</b> Python · Pandas · NumPy · Matplotlib · Seaborn</sub>

<a href="https://github.com/Jaideepgupta/hospitality-eda-atliq-hotels"><img alt="Code" src="https://img.shields.io/badge/Code-30363d?style=for-the-badge&logo=github&logoColor=white" /></a>

</td>
</tr>
</table>

### More <a id="more"></a>

<table>
<tr>
<td width="50%" valign="top">

<a href="https://jaideepgupta.github.io/ae-daily/"><img src="./assets/previews/ae-daily.png" alt="AE Daily grading a SQL answer as correct" width="100%" /></a>

#### AE Daily

<sub><b>Learning app</b></sub>

An offline practice app for analytics engineering interviews. SQL and Python answers are executed and graded in the browser, and spaced repetition brings concepts back. 126 questions, with every reference answer tested in CI.

<sub><b>Tools:</b> JavaScript · WebAssembly · SQLite · Python · GitHub Actions</sub>

<a href="https://jaideepgupta.github.io/ae-daily/"><img alt="Live App" src="https://img.shields.io/badge/Live%20App-1a7f37?style=for-the-badge" /></a> <a href="https://github.com/Jaideepgupta/ae-daily"><img alt="Code" src="https://img.shields.io/badge/Code-30363d?style=for-the-badge&logo=github&logoColor=white" /></a>

</td>
<td width="50%" valign="top">

<a href="https://github.com/Jaideepgupta/Videoscribe"><img src="./assets/previews/videoscribe.png" alt="VideoScribe transcript view with a sample transcript" width="100%" /></a>

#### VideoScribe

<sub><b>Backend engineering</b></sub>

Turns a video link or upload into clean, searchable text. FastAPI hands jobs to Celery workers for audio extraction and speech-to-text, with timestamps and multi-format export.

<sub><b>Tools:</b> FastAPI · Celery · Redis · PostgreSQL · Next.js · Docker</sub>

<a href="https://github.com/Jaideepgupta/Videoscribe"><img alt="Code" src="https://img.shields.io/badge/Code-30363d?style=for-the-badge&logo=github&logoColor=white" /></a>

</td>
</tr>
<tr>
<td width="50%" valign="top">

<a href="https://jaideepgupta.github.io/brsr-esg-data-story/"><img src="./assets/previews/brsr.png" alt="BRSR / ESG Data Story contents page" width="100%" /></a>

</td>
<td width="50%" valign="top">

#### BRSR / ESG Data Story

<sub><b>Statistics</b></sub>

An interactive walkthrough of ESG capability data for 99 companies: Spearman correlation with Holm correction, Poisson regression, robust standard errors and ANOVA.

<sub><b>Tools:</b> Statistics · Excel · SPSS · HTML</sub>

<a href="https://jaideepgupta.github.io/brsr-esg-data-story/"><img alt="Live Demo" src="https://img.shields.io/badge/Live%20Demo-1a7f37?style=for-the-badge" /></a> <a href="https://github.com/Jaideepgupta/brsr-esg-data-story"><img alt="Code" src="https://img.shields.io/badge/Code-30363d?style=for-the-badge&logo=github&logoColor=white" /></a>

</td>
</tr>
</table>

**Also:** [Excel sales and finance analytics](https://github.com/Jaideepgupta/Excel-Sales-Analytics) · [E-commerce lakehouse solution design](https://github.com/Jaideepgupta/ecommerce-lakehouse-ml-pipeline) · [dbt cheatsheet](https://github.com/Jaideepgupta/dbt-cheatsheet) · [Tableau cheatsheet](https://github.com/Jaideepgupta/tableau-cheatsheet) · [SQL prep](https://github.com/Jaideepgupta/sql-prep)

## My Experience <a id="experience"></a>

```
Aug 2025 ── Present     Tableau Developer · Kloudrac Group
Sep 2024 ── Aug 2025    Freelance Data Analyst
Jan 2024 ── Sep 2024    Associate Solution Leader · Brane Enterprises
Jun 2022 ── Dec 2023    SME → Product Analyst · TutorBin
```

<details open>
<summary><b>Tableau Developer</b> · Kloudrac Group &nbsp; <code>Aug 2025 – Present</code></summary>
<br>

- Delivered Tableau analytics for **11 client engagements across 6+ industries** (healthcare, pharma, real estate, logistics, manufacturing, renewable energy), from requirements gathering to dashboard handover
- Built a **5-page Tableau app** for an 8-hospital doctor-referral program (30K+ field visits, 3.8K referrals, 45+ reps), with drill-through from network to hospital to rep, parameters and month-on-month calculations
- Standardized **6 program KPIs** with definitions documented inside the dashboard, so all 8 hospitals measured performance the same way
- Built an executive revenue and inventory dashboard for a real-estate business, with quarter-on-quarter comparisons and 5-level sales-hierarchy filters across 15+ projects
- Built **6 Tableau Next POCs** on Salesforce Data Cloud for manufacturing, real-estate and healthcare prospects, showing agentic analytics and AI-driven insights

</details>

<details>
<summary><b>Freelance Data Analyst</b> &nbsp; <code>Sep 2024 – Aug 2025</code></summary>
<br>

- Delivered analytics projects for clients in Tableau, Power BI, SQL and Excel, covering data cleaning, KPI design and dashboards
- Built revenue, retention and lead-conversion dashboards that moved clients' recurring reporting from manual Excel files to interactive BI
- Trained 50+ students and professionals in SQL, Tableau and Power BI

</details>

<details>
<summary><b>Associate Solution Leader</b> · Brane Enterprises &nbsp; <code>Jan 2024 – Sep 2024</code></summary>
<br>

- Delivered BI and reporting projects for enterprise stakeholders end to end, from requirements gathering to sign-off
- Built reusable SQL templates and standardized KPI definitions so teams reported with consistent metric logic instead of separate spreadsheets

</details>

<details>
<summary><b>Subject Matter Expert → Product Analyst</b> · TutorBin &nbsp; <code>Jun 2022 – Dec 2023</code></summary>
<br>

- Analysed onboarding behaviour in Mixpanel and identified funnel drop-off points, giving the product team evidence to prioritise improvements
- Built dashboards tracking DAU, 30-day retention, conversion and feature adoption for product and leadership
- Ran funnel and cohort analyses to compare user groups and inform feature prioritisation
- Mentored 50+ students and professionals in statistics, SQL, Power BI and Tableau; supervised interns

</details>

### Currently learning

- **Snowflake + AWS S3:** loading raw files from S3 into Snowflake (external stages, `COPY INTO`, Snowpipe), with Tableau running on top of Snowflake
- **Analytics engineering in depth:** dbt incremental models, snapshots (SCD2), contracts, and data-quality testing
- **Tableau at scale:** semantic layers, extract vs. live trade-offs, and performance tuning on warehouse-backed data sources
- **AI for analytics:** building on the **Tableau MCP server** (Model Context Protocol) in my [analytics assistant](https://github.com/Jaideepgupta/tableau-mcp-analytics-assistant) so an LLM can query published data sources and Pulse metrics, alongside Tableau Next agentic analytics

## Certificates & Education <a id="certificates"></a>

<table>
<tr>
<td valign="top" width="50%">

**Data engineering and programming**
- Certified Data Engineer
- Data Engineering Basics for Data Analysts
- Python: Beginner to Advanced
- SQL: Beginner to Advanced

</td>
<td valign="top" width="50%">

**BI**
- Tableau Mini
- Power BI Data Analytics
- Microsoft Fabric Mini
- Excel: Mother of Business Intelligence

</td>
</tr>
<tr>
<td colspan="2">

**Education:** M.Sc. Economics, IIT Roorkee `2017–2019` · B.Sc. Statistics & Mathematics, CSJMU `2014–2017`

</td>
</tr>
</table>

Certificates are from Codebasics. [View them on my portfolio](https://codebasics.io/portfolio/Jaideep-Gupta).

## Let's Connect <a id="contact"></a>

<div align="center">

**Open to Tableau Developer and Analytics Engineer roles.**

[![Email](https://img.shields.io/badge/-Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white)](mailto:jaideepg.jg@gmail.com)
[![LinkedIn](https://img.shields.io/badge/-LinkedIn-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com/in/guptajaideep)
[![Tableau Public](https://img.shields.io/badge/-Tableau%20Public-1A73E8?style=for-the-badge&logo=tableau&logoColor=white)](https://public.tableau.com/app/profile/jaideep.gupta7070/vizzes)
[![Portfolio](https://img.shields.io/badge/-Portfolio-6E40C9?style=for-the-badge&logo=googlechrome&logoColor=white)](https://codebasics.io/portfolio/Jaideep-Gupta)
[![YouTube](https://img.shields.io/badge/-YouTube-FF0000?style=for-the-badge&logo=youtube&logoColor=white)](https://www.youtube.com/channel/UCMU9RMjwpglKIhV7HZ0m_5w)

</div>
