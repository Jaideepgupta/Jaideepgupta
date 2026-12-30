<div align="center">

<img src="./assets/profile-banner.svg" alt="Jaideep Gupta, Tableau Developer and Analytics Engineer. The same thirty data points shown raw, modelled and charted." width="100%" />

<a href="https://jaideepgupta.github.io/portfolio/"><img alt="Portfolio website" src="./assets/ui/b-portfolio.svg" /></a> <a href="mailto:jaideepg.jg@gmail.com"><img alt="Email" src="./assets/ui/b-email.svg" /></a> <a href="https://linkedin.com/in/guptajaideep"><img alt="LinkedIn" src="./assets/ui/b-linkedin.svg" /></a> <a href="https://public.tableau.com/app/profile/jaideep.gupta7070/vizzes"><img alt="Tableau Public" src="./assets/ui/b-tableau-public.svg" /></a> <a href="https://codebasics.io/portfolio/Jaideep-Gupta"><img alt="Codebasics profile" src="./assets/ui/b-codebasics.svg" /></a> <a href="https://www.youtube.com/channel/UCMU9RMjwpglKIhV7HZ0m_5w"><img alt="YouTube" src="./assets/ui/b-youtube.svg" /></a>

<sub>Noida, India &nbsp;·&nbsp; <a href="#about">About</a> &nbsp;·&nbsp; <a href="#client-work">Client work</a> &nbsp;·&nbsp; <a href="#projects">Projects</a> &nbsp;·&nbsp; <a href="#experience">Experience</a> &nbsp;·&nbsp; <a href="#certificates">Certificates</a> &nbsp;·&nbsp; <a href="#contact">Contact</a></sub>

</div>

## <a id="about"></a><img alt="About me" src="./assets/ui/h-about-me.svg" />

I'm a Tableau Developer and Analytics Engineer with 4+ years in BI. I've built and maintained **50+ dashboards** used by 40+ stakeholders across healthcare, real estate, EdTech and enterprise teams.

Most dashboard problems start upstream, in ingestion, modelling and data quality. So I now build that layer too: ADF ingestion, Databricks medallion transforms, dbt models with tests in CI, and the Tableau or Power BI layer on top.

## <a id="skills"></a><img alt="Key skills" src="./assets/ui/h-key-skills.svg" />

<table>
<tr><td width="30%"><b>BI and visualization</b></td><td>Tableau Desktop, Cloud, Prep, Pulse and Next; Power BI; DAX; Excel</td></tr>
<tr><td width="30%"><b>SQL and data modelling</b></td><td>SQL, window functions, query optimization, dimensional modelling, star schema, SCD Type 2</td></tr>
<tr><td width="30%"><b>Analytics engineering</b></td><td>dbt, ELT, data quality testing, reconciliation, Git, GitHub Actions</td></tr>
<tr><td width="30%"><b>Data engineering and cloud</b></td><td>Databricks, PySpark, Delta Lake, Kafka, Airflow, Azure Data Factory, Microsoft Fabric, Amazon RDS (PostgreSQL), Salesforce Data Cloud</td></tr>
<tr><td width="30%"><b>Python and data science</b></td><td>Pandas, NumPy, SciPy, scikit-learn, statistical modelling</td></tr>
<tr><td width="30%"><b>AI and apps</b></td><td>Tableau Agent, Model Context Protocol, Claude API, FastAPI, Docker</td></tr>
<tr><td width="30%"><b>Product analytics</b></td><td>Funnel and cohort analysis, KPI tracking, Mixpanel</td></tr>
</table>

## <a id="client-work"></a><img alt="Client work" src="./assets/ui/h-client-work.svg" />

Four client projects from my current role at Kloudrac Group. Client names and data are left out.

<img src="./assets/realty-architecture.svg" alt="Real estate reporting: 15+ Salesforce extracts to Amazon S3, to PostgreSQL on Amazon RDS, to a star schema with 4 facts and 5 dimensions, to one Tableau view. The ingestion already existed; my work is the star schema and the dashboards." width="100%" />

<table>
<tr>
<td width="50%" valign="top">

#### Sales Reporting Data Model

<sub><b>Real estate</b></sub>

An existing AWS pipeline fed Tableau dashboards whose numbers did not match, because the data model was incorrect. I redesigned the PostgreSQL layer as a star schema, writing the SQL for **4 fact and 5 dimension tables**, with SCD Type 2 on the sales user. That fixed the mismatched numbers at the source and gave the client one view with global date filters and a 5-level sales hierarchy.

<sub><b>Tools:</b> PostgreSQL (Amazon RDS) · SQL · Tableau</sub>

</td>
<td width="50%" valign="top">

#### ERP and CRM Reporting

<sub><b>Pharma</b></sub>

The client needed Tableau reporting from Navision ERP and Salesforce, but the ERP connection failed on NTLM authentication. I worked with the ERP developer to get a new OData endpoint, arranged read-only Salesforce access and corrected its table relationships. The result is **9 dashboard pages** covering purchases, vendors, batch expiry, sales and inventory, now in client use.

<sub><b>Tools:</b> Microsoft Navision · OData · Salesforce · Tableau Cloud</sub>

</td>
</tr>
<tr>
<td width="50%" valign="top">

#### Tableau Agent and Pulse Solution

<sub><b>Real estate</b></sub>

A property client wanted to use Tableau Agent on its own sales data. I arranged a read-only Salesforce integration user, used the agent to create calculations, dashboards and Pulse metrics, and presented a working **6-section sales solution** on live client data.

<sub><b>Tools:</b> Tableau Agent · Tableau Pulse · Salesforce</sub>

</td>
<td width="50%" valign="top">

#### Doctor-Referral Analytics App

<sub><b>Healthcare</b></sub>

An 8-hospital group needed to track its doctor-referral program across field teams. I built a **5-page Tableau app** covering 30K+ visits, 3.8K referrals and 45+ reps, with hospital-to-user drill-down, month-on-month comparison and chatbot outreach tracking. All 8 hospitals now share 6 standardized KPIs.

<sub><b>Tools:</b> Tableau</sub>

</td>
</tr>
</table>

## <a id="projects"></a><img alt="My projects" src="./assets/ui/h-my-projects.svg" />

<table>
<tr>
<td align="center" width="20%"><a href="#data-engineering"><b>Data Engineering</b></a><br><sub>2 projects</sub></td>
<td align="center" width="20%"><a href="#tableau"><b>Tableau</b></a><br><sub>3 projects</sub></td>
<td align="center" width="20%"><a href="#power-bi"><b>Power BI</b></a><br><sub>2 projects</sub></td>
<td align="center" width="20%"><a href="#python"><b>Python</b></a><br><sub>2 projects</sub></td>
<td align="center" width="20%"><a href="#more"><b>More</b></a><br><sub>3 projects</sub></td>
</tr>
</table>

### <a id="data-engineering"></a><img alt="Data engineering" src="./assets/ui/h-data-engineering.svg" />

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

<a href="https://github.com/Jaideepgupta/AtliQ-Commerce-End-to-End-Capstone"><img alt="Code" src="./assets/ui/b-code.svg" /></a>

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

<a href="https://github.com/Jaideepgupta/Healthcare-Data-Platform"><img alt="Code" src="./assets/ui/b-code.svg" /></a>

</td>
</tr>
</table>

### <a id="tableau"></a><img alt="Tableau" src="./assets/ui/h-tableau.svg" />

<table>
<tr>
<td width="50%" valign="top">

<a href="https://jaideepgupta.github.io/Jaideepgupta/pharmacy-dashboard.html"><img src="./assets/previews/pharmacy.png" alt="Pharmacy sales performance dashboard in Tableau" width="100%" /></a>

#### Pharmacy Sales Dashboard

<sub><b>Pharma</b></sub>

8 analytical views for sales managers: rep performance, doctor engagement, effort vs. output, target achievement and call-outcome quality.

<sub><b>Tools:</b> Tableau · Excel</sub>

<a href="https://jaideepgupta.github.io/Jaideepgupta/pharmacy-dashboard.html"><img alt="Live Dashboard" src="./assets/ui/b-live-dashboard.svg" /></a> <a href="https://github.com/Jaideepgupta/Pharmacy-sales-dashboard"><img alt="Code" src="./assets/ui/b-code.svg" /></a>

</td>
<td width="50%" valign="top">

<a href="https://india-analytics-portfolio.vercel.app"><img src="./assets/previews/india-analytics.png" alt="Manufacturing Command Center, one of eight industry apps" width="100%" /></a>

#### India Analytics Portfolio

<sub><b>8 industries</b></sub>

32 dashboards across 8 industry apps, built as Tableau data apps and also published as a website. Click-to-filter, forecasting, what-if sliders and ₹ lakh/crore formatting, on synthetic data.

<sub><b>Tools:</b> Tableau Extensions API · JavaScript · Python · Vercel</sub>

<a href="https://india-analytics-portfolio.vercel.app"><img alt="Live Demo" src="./assets/ui/b-live-demo.svg" /></a> <a href="https://github.com/Jaideepgupta/Tableau-data-app"><img alt="Code" src="./assets/ui/b-code.svg" /></a>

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

<a href="https://github.com/Jaideepgupta/tableau-mcp-analytics-assistant"><img alt="Code" src="./assets/ui/b-code.svg" /></a>

</td>
</tr>
</table>

### <a id="power-bi"></a><img alt="Power BI" src="./assets/ui/h-power-bi.svg" />

<table>
<tr>
<td width="50%" valign="top">

<a href="https://app.powerbi.com/view?r=eyJrIjoiMzBiNWE5NTgtYWRkYi00MmZlLWE3NmQtMzIzYmJmNzQzMWFkIiwidCI6ImM2ZTU0OWIzLTVmNDUtNDAzMi1hYWU5LWQ0MjQ0ZGM1YjJjNCJ9"><img src="./assets/previews/bi360-sales.png" alt="Business Insights 360 Sales view in Power BI" width="100%" /></a>

#### Business Insights 360

<sub><b>Consumer electronics</b></sub>

Finance, Sales, Marketing, Supply Chain and Executive views across 27+ markets. Star schema over 1M+ transactions, tracking net sales, gross margin % and forecast accuracy.

<sub><b>Tools:</b> Power BI · DAX · SQL · Excel</sub>

<a href="https://app.powerbi.com/view?r=eyJrIjoiMzBiNWE5NTgtYWRkYi00MmZlLWE3NmQtMzIzYmJmNzQzMWFkIiwidCI6ImM2ZTU0OWIzLTVmNDUtNDAzMi1hYWU5LWQ0MjQ0ZGM1YjJjNCJ9"><img alt="Live Dashboard" src="./assets/ui/b-live-dashboard.svg" /></a> <a href="https://github.com/Jaideepgupta/Business_Insights_360"><img alt="Code" src="./assets/ui/b-code.svg" /></a>

</td>
<td width="50%" valign="top">

<a href="https://github.com/Jaideepgupta/Healthkart-Dashboard"><img src="./assets/previews/healthkart.png" alt="Influencer campaign performance dashboard in Power BI" width="100%" /></a>

#### Influencer Campaign Performance

<sub><b>Marketing</b></sub>

Tracks revenue, spend, ROAS and payouts by influencer, platform and product, on synthetic campaign data generated in Python.

<sub><b>Tools:</b> Power BI · DAX · Python · Faker</sub>

<a href="https://github.com/Jaideepgupta/Healthkart-Dashboard"><img alt="Code" src="./assets/ui/b-code.svg" /></a>

</td>
</tr>
</table>

### <a id="python"></a><img alt="Python" src="./assets/ui/h-python.svg" />

<table>
<tr>
<td width="50%" valign="top">

<a href="https://jaideepgupta-customer-churn-intelligence---predictiv-app-qaupr1.streamlit.app/"><img src="./assets/previews/churn.png" alt="Customer churn dashboard: executive overview" width="100%" /></a>

#### Customer Churn Intelligence

<sub><b>SaaS</b></sub>

Predicts churn for 10,000 synthetic SaaS accounts from product usage and support-ticket sentiment, and sizes the revenue at risk. Covers the full path from cleaning to a deployed app, with 50 tests.

<sub><b>Tools:</b> Python · scikit-learn · NLP · Streamlit · pytest</sub>

<a href="https://jaideepgupta-customer-churn-intelligence---predictiv-app-qaupr1.streamlit.app/"><img alt="Live App" src="./assets/ui/b-live-app.svg" /></a> <a href="https://github.com/Jaideepgupta/Customer-Churn-Intelligence---Predictive-Analytics---NLP"><img alt="Code" src="./assets/ui/b-code.svg" /></a>

</td>
<td width="50%" valign="top">

<a href="https://github.com/Jaideepgupta/hospitality-eda-atliq-hotels"><img src="./assets/previews/hotels-eda.png" alt="Weekday vs weekend hotel occupancy by city" width="100%" /></a>

#### AtliQ Hotels: Hospitality EDA

<sub><b>Hospitality</b></sub>

Analysis of about 134K bookings across four cities: occupancy, realised revenue, cancellations, channel mix and ratings, turned into business recommendations.

<sub><b>Tools:</b> Python · Pandas · NumPy · Matplotlib · Seaborn</sub>

<a href="https://github.com/Jaideepgupta/hospitality-eda-atliq-hotels"><img alt="Code" src="./assets/ui/b-code.svg" /></a>

</td>
</tr>
</table>

### <a id="more"></a><img alt="More projects" src="./assets/ui/h-more-projects.svg" />

<table>
<tr>
<td width="50%" valign="top">

<a href="https://jaideepgupta.github.io/ae-daily/"><img src="./assets/previews/ae-daily.png" alt="AE Daily grading a SQL answer as correct" width="100%" /></a>

#### AE Daily

<sub><b>Learning app</b></sub>

An offline practice app for analytics engineering interviews. SQL and Python answers are executed and graded in the browser, and spaced repetition brings concepts back. 126 questions, with every reference answer tested in CI.

<sub><b>Tools:</b> JavaScript · WebAssembly · SQLite · Python · GitHub Actions</sub>

<a href="https://jaideepgupta.github.io/ae-daily/"><img alt="Live App" src="./assets/ui/b-live-app.svg" /></a> <a href="https://github.com/Jaideepgupta/ae-daily"><img alt="Code" src="./assets/ui/b-code.svg" /></a>

</td>
<td width="50%" valign="top">

<a href="https://github.com/Jaideepgupta/Videoscribe"><img src="./assets/previews/videoscribe.png" alt="VideoScribe transcript view with a sample transcript" width="100%" /></a>

#### VideoScribe

<sub><b>Backend engineering</b></sub>

Turns a video link or upload into clean, searchable text. FastAPI hands jobs to Celery workers for audio extraction and speech-to-text, with timestamps and multi-format export.

<sub><b>Tools:</b> FastAPI · Celery · Redis · PostgreSQL · Next.js · Docker</sub>

<a href="https://github.com/Jaideepgupta/Videoscribe"><img alt="Code" src="./assets/ui/b-code.svg" /></a>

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

<a href="https://jaideepgupta.github.io/brsr-esg-data-story/"><img alt="Live Demo" src="./assets/ui/b-live-demo.svg" /></a> <a href="https://github.com/Jaideepgupta/brsr-esg-data-story"><img alt="Code" src="./assets/ui/b-code.svg" /></a>

</td>
</tr>
</table>

**Also:** [Excel sales and finance analytics](https://github.com/Jaideepgupta/Excel-Sales-Analytics) · [E-commerce lakehouse solution design](https://github.com/Jaideepgupta/ecommerce-lakehouse-ml-pipeline) · [dbt cheatsheet](https://github.com/Jaideepgupta/dbt-cheatsheet) · [Tableau cheatsheet](https://github.com/Jaideepgupta/tableau-cheatsheet) · [SQL prep](https://github.com/Jaideepgupta/sql-prep)

## <a id="experience"></a><img alt="My experience" src="./assets/ui/h-my-experience.svg" />

<details open>
<summary><b>Tableau Developer</b> · Kloudrac Group &nbsp; <code>Aug 2025 – Present</code></summary>
<br>

- Developed and maintained **20+ Tableau dashboards** used by 35+ business users for daily decisions
- Delivered Tableau analytics for **11 client engagements across 6+ industries** (healthcare, pharma, real estate, logistics, manufacturing, renewable energy), from requirements gathering to dashboard handover
- Cut average report generation time from **8 minutes to 3** by optimizing calculated fields, parameters and filters
- Built a hospital CRM analytics suite: lead conversion, patient funnel, booking revenue and inventory
- Built **6 Tableau Next POCs** on Salesforce Data Cloud for manufacturing, real-estate and healthcare prospects, contributing to 4 new client pitches

</details>

<details>
<summary><b>Freelance Data Analyst</b> &nbsp; <code>Sep 2024 – Aug 2025</code></summary>
<br>

- Delivered **9 end-to-end analytics projects** across 4 industries in Tableau and Power BI, from data cleaning to dashboards
- Built revenue, retention and lead-conversion dashboards that moved clients' recurring reporting from manual Excel files to interactive BI
- Trained **20+** professionals and students in SQL, Tableau and Power BI

</details>

<details>
<summary><b>Associate Solution Leader</b> · Brane Enterprises &nbsp; <code>Jan 2024 – Sep 2024</code></summary>
<br>

- Led BI and reporting projects for **2 enterprise clients**, from requirements to stakeholder sign-off
- Built reusable reporting templates and standardized KPI definitions, giving **3 departments** one shared analytics framework

</details>

<details>
<summary><b>Subject Matter Expert → Product Analyst</b> · TutorBin &nbsp; <code>Jun 2022 – Dec 2023</code></summary>
<br>

- **Product Analyst (Sep to Dec 2023):** found a 22% drop-off at onboarding in Mixpanel, leading to UX changes
- Built dashboards tracking DAU (12K+), 30-day retention, conversion and feature adoption for product and leadership
- Ran funnel and cohort analyses to compare user groups and inform feature prioritisation
- **Subject Matter Expert (Jun 2022 to Sep 2023):** mentored **100+** students and professionals in statistics, SQL, Power BI and Tableau, and managed 6 interns

</details>

### <a id="learning"></a><img alt="Currently learning" src="./assets/ui/h-currently-learning.svg" />

- **Snowflake + AWS S3:** loading raw files from S3 into Snowflake (external stages, `COPY INTO`, Snowpipe), with Tableau running on top of Snowflake
- **Analytics engineering in depth:** dbt incremental models, snapshots (SCD2), contracts, and data-quality testing
- **Tableau at scale:** semantic layers, extract vs. live trade-offs, and performance tuning on warehouse-backed data sources
- **AI for analytics:** building on the **Tableau MCP server** (Model Context Protocol) in my [analytics assistant](https://github.com/Jaideepgupta/tableau-mcp-analytics-assistant) so an LLM can query published data sources and Pulse metrics, alongside Tableau Next agentic analytics

## <a id="certificates"></a><img alt="Certificates and education" src="./assets/ui/h-certificates-and-education.svg" />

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

Certificates are from Codebasics. [View them on Codebasics](https://codebasics.io/portfolio/Jaideep-Gupta).

## <a id="contact"></a><img alt="Let's connect" src="./assets/ui/h-lets-connect.svg" />

<div align="center">

Open to Tableau Developer and Analytics Engineer roles.

<a href="https://jaideepgupta.github.io/portfolio/"><img alt="Portfolio website" src="./assets/ui/b-portfolio.svg" /></a> <a href="mailto:jaideepg.jg@gmail.com"><img alt="Email" src="./assets/ui/b-email.svg" /></a> <a href="https://linkedin.com/in/guptajaideep"><img alt="LinkedIn" src="./assets/ui/b-linkedin.svg" /></a> <a href="https://public.tableau.com/app/profile/jaideep.gupta7070/vizzes"><img alt="Tableau Public" src="./assets/ui/b-tableau-public.svg" /></a> <a href="https://codebasics.io/portfolio/Jaideep-Gupta"><img alt="Codebasics profile" src="./assets/ui/b-codebasics.svg" /></a> <a href="https://www.youtube.com/channel/UCMU9RMjwpglKIhV7HZ0m_5w"><img alt="YouTube" src="./assets/ui/b-youtube.svg" /></a>

</div>
