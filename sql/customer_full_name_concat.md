# Customer Full Name Concat

**Company:** Amazon  
**Topic:** String concatenation, column aliases, deterministic sorting

## Problem

An analyst keeps getting a differently ordered outreach roster from `customers` on every run, because plenty of customers share the same first and last name. List the full name (first name, a space, last name) on every record with its customer ID and country, alphabetical by full name and, among people with the same name, lowest customer ID first.

## 1. Understand the requirement

Return three columns:

1. `full_name`: first name, exactly one space, then last name.
2. `customer_id`.
3. `country`.

Keep every customer record, including customers who have identical names. Do not use `DISTINCT`.

Sort in this order:

1. Full name alphabetically (ascending).
2. For identical full names, customer ID ascending (smallest ID first).

## 2. SQL solution

This syntax works in PostgreSQL and SQLite:

```sql
SELECT
    first_name || ' ' || last_name AS full_name,
    customer_id,
    country
FROM customers
ORDER BY
    full_name ASC,
    customer_id ASC;
```

## 3. Line-by-line explanation

### Build the full name

```sql
first_name || ' ' || last_name AS full_name
```

- `||` concatenates text values in PostgreSQL and SQLite.
- `' '` is a string containing one space.
- `AS full_name` gives the calculated output column the name `full_name`.

For example, `Rahul` + one space + `Sharma` produces `Rahul Sharma`.

### Select the other required columns

```sql
customer_id,
country
```

These return the ID and country for each customer. They remain associated with the same customer row.

### Read from the source table

```sql
FROM customers
```

The records come from the `customers` table.

### Sort the output

```sql
ORDER BY full_name ASC, customer_id ASC
```

- `full_name ASC`: sort names alphabetically from A to Z.
- `customer_id ASC`: when names tie, sort IDs from lowest to highest.

The second sort key is a tie-breaker. It does not sort all IDs ahead of the names.

## 4. Dry run

Example input:

| customer_id | first_name | last_name | country |
|---:|---|---|---|
| 105 | Rahul | Sharma | India |
| 102 | Aman | Singh | India |
| 101 | Rahul | Sharma | Canada |
| 110 | Priya | Kumar | India |

After concatenating the names and sorting:

| full_name | customer_id | country |
|---|---:|---|
| Aman Singh | 102 | India |
| Priya Kumar | 110 | India |
| Rahul Sharma | 101 | Canada |
| Rahul Sharma | 105 | India |

Both Rahul Sharma records remain. ID 101 appears before ID 105 because 101 is smaller.

## 5. Important concepts

| Concept | Meaning |
|---|---|
| `||` | String concatenation in PostgreSQL/SQLite |
| `' '` | A literal single-space string |
| `AS` | Assigns an alias to an output expression |
| `ORDER BY` | Defines result ordering |
| `ASC` | Ascending order |
| Multiple sort keys | Apply later keys when earlier keys tie |

## 6. Common mistakes

- **Using `DISTINCT`:** would risk removing duplicate output rows, but the question requests every customer record.
- **Sorting only by name:** records with the same name have no specified relative order, so the roster may vary between runs.
- **Sorting by ID first:** does not meet the requirement to order names alphabetically first.
- **Forgetting the space:** `first_name || last_name` would produce `RahulSharma`, not `Rahul Sharma`.

## 7. NULL and dialect note

In PostgreSQL and SQLite, if either name value is `NULL`, concatenation with `||` results in `NULL`. The prompt does not specify how missing name parts should be handled, so this solution does not invent a replacement rule.

The `||` operator is not universal across all SQL dialects. For example, SQL Server commonly uses `CONCAT(first_name, ' ', last_name)` instead. Use the syntax supported by the database used in the exercise.

## 8. Complexity note

The query returns all rows and sorts them by the two requested keys. Sorting generally costs approximately (O(n \\log n)) time for (n) rows, though the actual execution plan and performance depend on the database engine, indexes, and data. An index on the source name fields may or may not satisfy this ordering directly because the sort key is a concatenated expression.
