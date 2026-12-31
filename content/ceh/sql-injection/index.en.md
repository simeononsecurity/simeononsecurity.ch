---
title: "CEH v13: SQL Injection"
date: 2025-01-01
lastmod: 2026-12-31
toc: true
draft: false
description: "Master SQL injection for the EC-Council Certified Ethical Hacker (CEH v13) exam. Learn in-band, blind, and out-of-band injection, SQLMap, authentication bypass, and parameterized query defenses."
genre: ["EC-Council CEH Course", "Ethical Hacking", "Penetration Testing", "Offensive Security", "Cybersecurity", "Network Security", "Security Testing", "Hacking Techniques", "CEH Certification", "Information Security"]
tags: ["CEH", "CEH v13", "ethical hacking", "EC-Council", "penetration testing", "sql injection", "offensive security", "cybersecurity", "hacking", "security testing"]
cover: "/img/cover/ceh-v13-sql-injection-exploitation-techniques.webp"
coverAlt: "An illustration showing a database with color-coded tables and arrows representing SQL injection attacks, set against a dark background with vibrant colors."
coverCaption: "Master SQL Injection for the CEH v13 Exam"
---

[Click Here to Return To the Certified Ethical Hacker (CEH v13) Course Page](/ceh-start/)

**SQL Injection** is a dedicated module in the **EC-Council CEH v13** course. This module covers injecting database commands through application input and the defenses that stop it. *Test injection only against applications inside your authorized scope.*

SQL injection happens when an application builds a database query from user input without sanitizing it. You insert SQL that the database runs as part of the query, which exposes or alters data.

## Types of SQL Injection

| Type | How you get results |
|------|---------------------|
| **In-band** | Results return in the page (UNION, error-based) |
| **Blind** | No direct output, you infer from true/false or time |
| **Out-of-band** | Data leaves through DNS or HTTP channels |

**Error-based** injection reads database errors. **UNION-based** injection appends a second query to merge attacker data into the result.

## Authentication Bypass

A login form that builds a query from input is a classic target.

```sql
-- Input that turns the WHERE clause always true
' OR '1'='1' --
```

When the application inserts this into a login query, the condition is always true and the comment sequence `--` ignores the rest, which logs you in without a valid password.

## Automating with SQLMap

You confirm and exploit injection points quickly with **SQLMap**.

```bash
# Detect injection and enumerate databases
sqlmap -u "http://target.example/item?id=1" --dbs
sqlmap -u "http://target.example/item?id=1" -D appdb --tables
```

SQLMap fingerprints the database, extracts schemas and tables, and dumps credentials when a parameter is vulnerable.

## Defenses

You stop injection at the code level.

- **Parameterized queries (prepared statements)** separate code from data.
- **Stored procedures** with bound parameters reduce risk.
- **Input validation** constrains expected types, ranges, and allowed identifiers. Do not rely on character filtering as the sole defense.
- **Least privilege** limits what a compromised query reaches.

Bound parameters protect values in supported query positions. They do not safely parameterize table names, column names, or query structure. Choose identifiers from an allowlist, avoid dynamic SQL where possible, and test each query path. Stored procedures remain vulnerable when they concatenate untrusted input into SQL.

## Review a saved report filter

An application safely stores a customer’s filter using a **bound parameter**. A nightly report later reads the saved value and joins the text directly into a new SQL statement. This second use creates a risk of **second-order SQL injection**.

Bind the filter value again when building the report. Map sort choices to fixed column names. *For a regression check, use a sample surname with an apostrophe and verify the report returns only the expected customer rows.*

## Recognize the limits of SQL injection filters

A web application firewall and a database parser sometimes interpret the same input differently. This creates a risk of **filter evasion**. A keyword filter also rejects legitimate text, such as a book title containing the word “select.” Review how the application constructs the query. A blocked request alone leaves the underlying query safety unknown.

## Interpret the SQL injection category in a finding

An in-band finding reports database-influenced output on the application channel. A blind finding describes an indirect behavior difference with no direct database output. An out-of-band finding describes evidence on a separate channel. Those labels describe how the evidence appeared. For each category, review the data flow from input to query and verify parameter binding at the database boundary. Treat timing or traffic anomalies alone as inconclusive.

## Decide what a database fix report covers {#decide-database-fix-report-coverage}

A defensive review package includes a database-risk finding, a build review showing parameter binding on a corrected search path, and a passing test result for a different build. The exported report path has no corresponding review or test record.

**Worked decision.** Keep the application finding open. Match the affected feature, deployed build, corrected query handling, and test result before accepting the search fix. Ask the owner to verify the report path separately and preserve both results. A filter alert or a scanner conclusion on its own leaves the application's query behavior unverified.

## Next Steps

Move off the wire and into the air with [Hacking Wireless Networks](/ceh/hacking-wireless-networks/). Revisit the broader application surface in [Hacking Web Applications](/ceh/hacking-web-applications/). Return to the [Certified Ethical Hacker (CEH v13) Course](/ceh-start/).
