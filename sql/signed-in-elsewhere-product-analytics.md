# Signed In Elsewhere — Product Analytics

## Question

List each username with every device type that user has recorded sessions on.

## Tables

- `users`: user details, including `user_id` and `username`.
- `user_sessions`: records of user sessions, including `user_id` and `device_id`.
- `devices`: device details, including `device_id` and `device_type`.

## Simple English

Find every user's username and all different types of devices they have used. If a user used the same device type multiple times, show that username-device combination only once.

## SQL Solution

```sql
SELECT DISTINCT
    u.username,
    d.device_type
FROM users u
JOIN user_sessions us
    ON u.user_id = us.user_id
JOIN devices d
    ON us.device_id = d.device_id;
```

## Explanation

1. Join `users` to `user_sessions` using `user_id` to find each user's sessions.
2. Join `user_sessions` to `devices` using `device_id` to identify the device type used in each session.
3. `DISTINCT` removes repeated `username, device_type` combinations.
4. No `ORDER BY` is used, so the output order is not guaranteed.

## Example

Before `DISTINCT`:

| username | device_type |
|---|---|
| alice | desktop |
| alice | desktop |
| alice | tablet |
| bob | mobile |
| bob | mobile |

After `DISTINCT`:

| username | device_type |
|---|---|
| alice | desktop |
| alice | tablet |
| bob | mobile |
