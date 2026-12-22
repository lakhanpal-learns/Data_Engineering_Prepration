# The Blast Radius — Google SQL Practice

## Problem

Find each author's average latency score, rounded to 2 decimals and highest first, where every `svc_health` check logged for a service counts as one score for each `deploy_logs` deploy of that same service, however the deploy record cased or padded the service name. The release-engineering team's scoreboard carries one row per person, however their name happened to be typed on the deploy record.

## 1. Understand the English

- **“Find each author's average latency score”**: calculate the average `latency` from `svc_health` for each deployment author.
- **“rounded to 2 decimals”**: show the average with two decimal places using `ROUND(..., 2)`.
- **“and highest first”**: sort the largest average to the smallest.
- **“every svc_health check ... counts as one score for each deploy”**: match each deployment to every health-check row for that service. If a service has multiple deployments, its health checks contribute once for each matching deployment. Do not remove these repeated matches; they are part of the requirement.
- **“same service, however the deploy record cased or padded the service name”**: service names may differ by uppercase/lowercase or extra spaces, so normalize both sides before joining.
- **“one row per person ... name ... typed on the deploy record”**: group by the deployment author's name, after trimming spaces and ignoring case differences.

## 2. Tables and relevant columns

### `deploy_logs`

- `log_id`
- `svc_name`
- `version`
- `env_name`
- `status`
- `deploy_at`
- `dur_secs`
- `author`

### `svc_health`

- `check_id`
- `svc_name`
- `status`
- `latency`
- `uptime`
- `checked`
- `region`

The calculation uses `deploy_logs.svc_name`, `deploy_logs.author`, `svc_health.svc_name`, and `svc_health.latency`.

## 3. SQL solution

```sql
SELECT
    LOWER(TRIM(d.author)) AS author,
    ROUND(AVG(h.latency), 2) AS avg_score
FROM deploy_logs AS d
JOIN svc_health AS h
    ON LOWER(TRIM(d.svc_name)) = LOWER(TRIM(h.svc_name))
GROUP BY LOWER(TRIM(d.author))
ORDER BY avg_score DESC;
```

## 4. Line-by-line explanation

### Normalize the author's name

```sql
LOWER(TRIM(d.author)) AS author
```

- `TRIM` removes leading and trailing spaces.
- `LOWER` makes case consistent.
- For example, `"  AMAN "` and `"aman"` both become `"aman"`.

### Calculate the average latency

```sql
ROUND(AVG(h.latency), 2) AS avg_score
```

- `AVG` calculates the mean of the matched health-check latency values.
- `ROUND(..., 2)` rounds that average to two decimal places.
- The exact display format can depend on the SQL engine/client.

### Join deployments to health checks

```sql
FROM deploy_logs AS d
JOIN svc_health AS h
    ON LOWER(TRIM(d.svc_name)) = LOWER(TRIM(h.svc_name))
```

Both service names are trimmed and converted to lowercase before comparison. This allows values such as `" Payments "`, `"PAYMENTS"`, and `"payments"` to match.

The join intentionally creates one matched row for each deployment/health-check pair for the same normalized service. For example, if a service has 2 deployments and 3 health checks, the join produces 6 matched rows for that service. This follows the wording that every check counts once for each deployment.

### Group by author

```sql
GROUP BY LOWER(TRIM(d.author))
```

All deployments belonging to the same normalized author are grouped together, so the result has one row per normalized author.

### Sort highest first

```sql
ORDER BY avg_score DESC;
```

`DESC` sorts the average scores from highest to lowest.

## 5. Small join dry run

Suppose the normalized service name is `payments`.

**Deployments**

| deploy | author | service |
|---|---|---|
| D1 | Aman | payments |
| D2 | Riya | payments |

**Health checks**

| check | service | latency |
|---|---|---:|
| H1 | PAYMENTS | 100 |
| H2 | payments | 200 |
| H3 | Payments | 300 |

After the join, each deployment matches all three checks:

| deploy | author | check | latency |
|---|---|---|---:|
| D1 | Aman | H1 | 100 |
| D1 | Aman | H2 | 200 |
| D1 | Aman | H3 | 300 |
| D2 | Riya | H1 | 100 |
| D2 | Riya | H2 | 200 |
| D2 | Riya | H3 | 300 |

Each author's average in this small example is 200.

## 6. Common mistakes

1. **Joining raw service names directly** — can miss matches caused by case or surrounding spaces.
2. **Grouping by the raw author name** — can produce separate rows for values such as `"Aman"`, `" aman "`, and `"AMAN"`.
3. **Using `DISTINCT` to remove repeated join rows** — changes the requested weighting. Each health check must count once per matching deployment.
4. **Grouping only by service** — the requested output is one row per author.
5. **Sorting ascending** — the prompt says highest first, so use `DESC`.

## 7. Performance and correctness notes

- The provided table sizes were approximately 1 million deployment rows and 30 million health-check rows. A join can therefore create a large intermediate result, especially when a service has many deployments and many checks.
- Applying `LOWER(TRIM(...))` in the join condition may prevent ordinary indexes on the raw service-name columns from being used efficiently, depending on the database engine and available indexes. For production workloads, normalized/generated columns or matching expression indexes may help.
- This is an inner join. Deployments with no matching health-check row do not contribute to the output.
- If `author` is NULL, SQL groups the NULL author values together. The prompt does not specify filtering them out, so the query does not add such a filter.
- The query follows the requested multiplicity: every matching check is counted for every deployment of that service.

## Key concepts

- `JOIN`: combine rows that satisfy a matching condition.
- `LOWER` and `TRIM`: normalize text before comparing or grouping.
- `AVG`: calculate an arithmetic mean.
- `ROUND`: round a numeric result.
- `GROUP BY`: produce one aggregate result per group.
- `ORDER BY ... DESC`: sort from highest to lowest.
