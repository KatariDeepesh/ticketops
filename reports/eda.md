# Data report: raw tickets

Source: `Tobi-Bueck/customer-support-tickets` / `aa_dataset-tickets-multi-lang-5-2-50-version.csv` (revision `ddf1c81`).

## Size

- All rows: 28,587
- Rows per language: {'en': 16338, 'de': 12249}
- English rows kept: 16,338
- Duplicate texts (subject + body): 0

## Missing values (English rows)

| column | missing |
|---|---|
| subject | 2607 |
| body | 0 |
| queue | 0 |
| priority | 0 |

## Text length in words (subject + body)

| statistic | words |
|---|---|
| count | 16338.0 |
| mean | 58.6 |
| std | 26.9 |
| min | 2.0 |
| 25% | 36.0 |
| 50% | 60.0 |
| 75% | 82.0 |
| max | 172.0 |

## Category (queue) distribution

| queue (category) | count | percent |
|---|---|---|
| Technical Support | 4737 | 29.0 |
| Product Support | 3073 | 18.8 |
| Customer Service | 2410 | 14.8 |
| IT Support | 1942 | 11.9 |
| Billing and Payments | 1595 | 9.8 |
| Returns and Exchanges | 820 | 5.0 |
| Service Outages and Maintenance | 664 | 4.1 |
| Sales and Pre-Sales | 513 | 3.1 |
| Human Resources | 348 | 2.1 |
| General Inquiry | 236 | 1.4 |

## Priority distribution

| priority | count | percent |
|---|---|---|
| medium | 6618 | 40.5 |
| high | 6346 | 38.8 |
| low | 3374 | 20.7 |

## Category vs priority

| queue \ priority | high | low | medium |
|---|---|---|---|
| Billing and Payments | 483 | 342 | 770 |
| Customer Service | 452 | 837 | 1121 |
| General Inquiry | 38 | 129 | 69 |
| Human Resources | 35 | 171 | 142 |
| IT Support | 938 | 178 | 826 |
| Product Support | 899 | 599 | 1575 |
| Returns and Exchanges | 185 | 313 | 322 |
| Sales and Pre-Sales | 88 | 188 | 237 |
| Service Outages and Maintenance | 467 | 83 | 114 |
| Technical Support | 2761 | 534 | 1442 |
