When querying the Google Ads API, you can specify a date range in your GAQL
query. There are two main ways to define this range: using a custom date range
or a predefined one.

For a custom date range, you specify the start and end dates in `YYYY-MM-DD`
format within the `BETWEEN` clause (e.g.,
`segments.date BETWEEN '2024-01-01' AND '2024-01-31'`).

Alternatively, you can use a set of predefined date ranges, such as `TODAY`,
`YESTERDAY`, `LAST_7_DAYS`, `LAST_BUSINESS_WEEK`, `THIS_MONTH`, `LAST_MONTH`,
`LAST_14_DAYS`, and `LAST_30_DAYS`, with the `DURING` clause (e.g.,
`segments.date DURING LAST_30_DAYS`). It is also possible to filter by week,
month, or quarter by specifying the first day of that period.
