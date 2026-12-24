# While Supplies Last — Workday SQL Practice

## Problem

A checkout system logs every sale in `transactions`, while `products` holds each item's category and stock flag. Considering only in-stock items, find the number of different items sold and the total revenue for each category, highest revenue first.

## 1. Understand the requirement

- **Only in-stock items**: filter products where `in_stock` is `TRUE`.
- **Number of different items sold**: count unique product IDs, not every transaction row.
- **Total revenue for each category**: add `total_amount` for the matching transactions.
- **Highest revenue first**: sort by total revenue in descending order.

## 2. Tables and relevant columns

### `transactions`

- `transaction_id`
- `product_id`
- `total_amount`

### `products`

- `product_id`
- `category`
- `in_stock`

## 3. SQL solution

```sql
SELECT
    p.category,
    COUNT(DISTINCT s.product_id) AS products_sold,
    SUM(s.total_amount) AS total_revenue
FROM transactions s
JOIN products p
    ON s.product_id = p.product_id
WHERE p.in_stock IS TRUE
GROUP BY p.category
ORDER BY total_revenue DESC;
```

## 4. Line-by-line explanation

### Join transactions with products

```sql
FROM transactions s
JOIN products p
    ON s.product_id = p.product_id
```

The transaction table contains sales, while the products table contains each product's category and stock status. The join connects each sale to its product details.

### Keep only in-stock products

```sql
WHERE p.in_stock IS TRUE
```

This removes transactions for products that are not currently marked as in stock.

### Count different products

```sql
COUNT(DISTINCT s.product_id) AS products_sold
```

- `COUNT` counts rows or values.
- `DISTINCT` removes duplicate product IDs before counting.
- This matters because the same product can appear in many transactions.

For example, product IDs `P1, P1, P2` represent 3 sales but only 2 different products.

### Calculate revenue

```sql
SUM(s.total_amount) AS total_revenue
```

Adds the transaction amounts for each category. Unlike the product count, repeated transactions must remain included because each sale contributes revenue.

### Group by category

```sql
GROUP BY p.category
```

Produces one result row for each product category.

### Sort by highest revenue

```sql
ORDER BY total_revenue DESC;
```

Sorts categories from the largest total revenue to the smallest.

## 5. Expected output

| category | products_sold | total_revenue |
|---|---:|---:|
| Electronics | 9 | 13111.02 |
| Automotive | 8 | 11666.70 |
| Clothing | 8 | 11336.46 |
| Toys | 8 | 11127.90 |
| Home & Kitchen | 8 | 10504.80 |
| Beauty | 8 | 10387.05 |
| Books | 7 | 9444.15 |
| Sports | 6 | 9387.24 |
| Garden | 7 | 8652.90 |
| Collectibles | 1 | 127.74 |

## 6. Common mistakes

1. **Using `COUNT(product_id)`** — counts every transaction, including repeat purchases of the same product.
2. **Forgetting `DISTINCT`** — gives the number of sales rather than the number of different products sold.
3. **Forgetting the stock filter** — includes sales of products that are not marked in stock.
4. **Using `DISTINCT` inside `SUM`** — can incorrectly remove repeated sale amounts. Revenue should include every qualifying transaction.
5. **Sorting by `products_sold`** — the prompt asks for highest revenue first, so sort by `total_revenue DESC`.

## Key concepts

- `JOIN`: combine transaction rows with product details.
- `WHERE`: filter rows before grouping.
- `COUNT(DISTINCT ...)`: count unique values.
- `SUM(...)`: add all qualifying sale amounts.
- `GROUP BY`: calculate one result per category.
- `ORDER BY ... DESC`: sort from highest to lowest.
