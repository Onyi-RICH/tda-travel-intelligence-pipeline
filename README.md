# ✈️ Automated Travel Market Shock & Distribution Pipeline

**🌐 Live Application URL:** [https://tda-travel-intelligence-pipeline.streamlit.app/](https://tda-travel-intelligence-pipeline.streamlit.app/)

A production-grade data engineering, validation, and analytics pipeline built to simulate how **Travel Data + Analytics (TDA)** transforms fragmented transactional retail feeds into valid, market-representative trend reports under severe macroeconomic and geopolitical constraints.

---

## 🏗️ System Architecture & Ingestion Flow

The following interactive sequence maps how unstructured, high-variance distribution logs are ingested, normalized, dynamically adjusted, and pushed to the client reporting layer:

```mermaid
graph TD
    A[Kaggle Hub API / Hospitality PMS Data] -->|Streaming / Batch Ingestion| B[Step 1: Strict Ingestion Schema Layer]
    B -->|Convert Arrival Strings & Map TDA Regions| C[Step 2: Volatility & Net Revenue Engine]
    C -->|Deduct Cancellations / Isolate Inflation| D[Step 3: Anomaly Injection Handler]
    D -->|Evaluate Threshold Velocity >35%| E[Automated System Red Alert UI Trigger]
    D -->|Seasonal Dynamic Bucketing| F[Streamlit Public Reporting Platform]
```

---

## 💼 The Burden & The Hidden Problems Solved

Static data pipelines routinely break down when exposed to sudden travel sector market shocks. This architecture is designed to address two distinct data problems identified in TDA's market bulletins:

### 1. The Volatility Mapping Problem (Gross vs. Net Realities)
*   **The Burden:** During catastrophic geopolitical events (such as the market shocks noted in TDA's March report where bookings plummeted by nearly half), massive cancellation waves flood mid-office databases. If a pipeline tracking algorithm evaluates only *gross incoming sales lines*, the system overstates sector health.
*   **The Solution:** This pipeline maps matching cancellation tracking indices directly back to gross values. By actively generating **Net Market Revenue Yield**, it handles extreme negative balances gracefully without crashing downstream processes.

### 2. The Anomaly Injection Problem (Isolating Black Swans)
*   **The Burden:** Black swan events introduce extreme variance into baseline datasets. If these anomalous tracking windows pass unfiltered into downstream machine learning scripts (e.g., XGBoost demand forecasting systems), the metrics poison predictive models.
*   **The Solution:** Implements strict automated threshold testing. If a specific geographic corridor's cancellation velocity breaks a critical **35% boundary** within a standard tracking window, the system isolates the row vectors and flashes an operational alarm flag to direct analysis routes.

### 3. Price Inflation vs. Demand Volume Control
*   **The Burden:** In periods of crisis, travel revenue in stable regions often appears artificially inflated due to localized rate shifts (e.g., the 5% Canary Islands price surge noted in TDA's April report). Mistaking price hikes for organic passenger demand growth leads to misallocated fleet routing.
*   **The Solution:** Explicitly decouples **Passenger Counts (Pax Volume)** from financial turnover, tracking average ticket value as an analytical variance anchor.

---

## 📊 Core Data Infrastructure

*   **Primary Data Source:** Real-world hospitality property management system (PMS) files parsed dynamically via the automated `kagglehub` pipeline interface.
*   **Data Footprint:** 32 baseline features detailing `lead_time`, `is_canceled`, `adr` (Average Daily Rate), room allocation status, traveler volumes, and retail channel codes (`distribution_channel`).

---

## 🖥️ Live Pipeline Visualizations

### 🟢 Scenario A: Balanced Early-Booking Market (Peace Phase)
*When evaluating standard windows, the tracking system maps distributed sales across season boundaries smoothly, retaining balanced regional risks.*

![Peace Phase Screenshot](assets/peace_phase.png)

### 🔴 Scenario B: High-Variance Crisis Shock (Shock Phase)
*When tracking months exposed to high-volume cancellation triggers (such as November 2016), the automated anomaly engine flags the specific compromised geographic corridor instantly via a public workspace alert.*

![Shock Phase Screenshot](assets/shock_phase.png)

---

## 📈 Business & Strategic Capital Impact

*   **Elimination of Manual Data Cleanse Overhead:** Shifting manual checking, formatting, and imputation routines to automated pipeline layers reduces data processing delays, shortening report delivery cycles.
*   **Inventory Protection for Tour Operators:** Delivering live Net Market Revenue Yield metrics protects travel coordinators from over-committing to un-fillable hotel room allotments and chartered airline slots.
*   **Robust ML Training Protections:** By continuously flagging non-organic data shocks, the ingestion platform safeguards long-term time-series forecast models against structural data poisoning.
