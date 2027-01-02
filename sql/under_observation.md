# Under Observation

## Problem

Every release is recorded in `deploy_logs`, but only some services have health-check records in `svc_health`.

Among services with at least one health-check record, find the service whose deployment count increased the most from 2025 to 2026. Return the service name and the increase.

## Tables

### deploy_logs

- `log_id`
- `svc_name`
- `version`
- `env_name`
- `status`
- `deploy_at`
- `dur_secs`
- `author`

### svc_health

- `check_id`
- `svc_name`
- `status`
- `latency`
- `uptime`
- `checked`
- `region`

## SQL solution

```sql
SELECT
    d.svc_name,
    SUM(
        CASE
            WHEN EXTRACT(YEAR FROM d.deploy_at) = 2026 THEN 1
            ELSE 0
        END
    )
    -
    SUM(
        CASE
            WHEN EXTRACT(YEAR FROM d.deploy_at) = 2025 THEN 1
            ELSE 0
        END
    ) AS deploy_growth
FROM deploy_logs AS d
WHERE d.deploy_at >= '2025-01-01'
  AND d.deploy_at < '2027-01-01'
  AND EXISTS (
      SELECT 1
      FROM svc_health AS h
      WHERE h.svc_name = d.svc_name
  )
GROUP BY d.svc_name
ORDER BY deploy_growth DESC
LIMIT 1;
```

## Explanation

1. **Date filter:** Keep deployment records from 1 January 2025 up to, but not including, 1 January 2027.
2. **EXISTS:** Keep only services that have at least one matching row in `svc_health`. This avoids multiplying deployment rows when a service has many health checks.
3. **Count 2026 deployments:** The first `SUM(CASE...)` gives 1 to each 2026 deployment and 0 to every other deployment, then adds those values.
4. **Count 2025 deployments:** The second `SUM(CASE...)` does the same for 2025.
5. **Growth:** Subtract the 2025 count from the 2026 count.
6. **GROUP BY:** Calculate the counts and growth separately for each service.
7. **ORDER BY / LIMIT:** Put the largest growth first and return one row.

## Expected output

| svc_name | deploy_growth |
|---|---:|
| user-svc | 14 |

## JOIN alternative

A direct join to all health-check rows could duplicate deployment rows. If using a join, first reduce the health table to one row per service:

```sql
SELECT
    d.svc_name,
    SUM(CASE WHEN EXTRACT(YEAR FROM d.deploy_at) = 2026 THEN 1 ELSE 0 END)
    -
    SUM(CASE WHEN EXTRACT(YEAR FROM d.deploy_at) = 2025 THEN 1 ELSE 0 END)
        AS deploy_growth
FROM deploy_logs AS d
INNER JOIN (
    SELECT DISTINCT svc_name
    FROM svc_health
) AS h
    ON h.svc_name = d.svc_name
WHERE d.deploy_at >= '2025-01-01'
  AND d.deploy_at < '2027-01-01'
GROUP BY d.svc_name
ORDER BY deploy_growth DESC
LIMIT 1;
```

**Note:** If multiple services tie for the highest growth, `LIMIT 1` returns only one of them; add a secondary sort key for deterministic selection, or use `FETCH FIRST 1 ROW WITH TIES` if all tied services should be returned (depending on SQL dialect).
