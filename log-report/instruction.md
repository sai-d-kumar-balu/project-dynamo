You have an Apache-style access log at /app/access.log. Parse it and produce a JSON report at /app/report.json with the following structure:

{"total_requests": <int>, "unique_ips": <int>, "top_path": "<string>"}

Success criteria:

1. total_requests is the total number of request lines in the log.
2. unique_ips is the count of distinct client IP addresses.
3. top_path is the request path that appears most frequently.

Write the output to /app/report.json as valid JSON.
