Power BI Dashboard: Predictive Maintenance Layout Guide
------------------------------------------------------
Data sources:
- data/processed_sensors.csv (or direct connection to model output / Azure SQL / Blob)
- data/logs.csv (maintenance logs)

Suggested visuals:
1. KPI cards
   - Number of machines at-risk (pred_time_to_failure < threshold)
   - Average predicted time-to-failure
   - Open maintenance actions (from logs)

2. Line chart (Machine health over time)
   - Axis: timestamp
   - Legend: machine_id
   - Values: pred_time_to_failure (or smoothed risk score)

3. Bar chart (Action counts by machine)
   - Source: logs.csv grouped by action

4. Table (Upcoming maintenance schedule)
   - Columns: machine_id, next_maintenance_date, predicted_time_to_failure, recommended_action

5. Map (optional)
   - If machines have location metadata, show geographic distribution of risk.

Dataflows & Refresh:
- If using Azure: connect to Azure Blob or Azure SQL, enable scheduled refresh (e.g., hourly/day).
- Use parameters for risk thresholds so operators can tune.
