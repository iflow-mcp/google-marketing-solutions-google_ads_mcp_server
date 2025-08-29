When filtering on string values in the Google Ads Query Language, the case
sensitivity of an operator is a key factor.

Here is a summary of operators and their default case sensitivity:

- `=` or `!=`: Case sensitive.
- `(NOT) IN`: Case sensitive.
- `(NOT) LIKE`: Case insensitive.
- `CONTAINS (...)`: Case sensitive.
- `REGEXP_MATCH`: Case sensitive by default, but can be made case insensitive by
  including `(?i)` in the expression.
