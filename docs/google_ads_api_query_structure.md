A query in the Google Ads Query Language is composed of several clauses. The
`SELECT` clause is mandatory and specifies a comma-separated list of resource
fields, segment fields, and metrics to retrieve. The `FROM` clause, also
required, defines the primary resource for the query, which determines the
fields available in all other clauses.

You can filter data using the `WHERE` clause by providing one or more
conditions, and the `ORDER BY` clause allows you to sort the results. To
restrict the number of results returned, you can use the `LIMIT` clause.
Finally, the optional `PARAMETERS` clause lets you specify meta-parameters for
the request, such as including draft entities in the results.
