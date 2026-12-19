# Validation report

Written by `scripts/03a_validate_data.py` on every rebuild. Limits: `config.toml`.
If a check fails, the rebuild stops and no output is updated.

**15 checks, all passed.**

| Check | Result | Found |
|---|---|---|
| AESO: no duplicate hours | pass | 0 in 34,319 hours |
| AESO: no gap in the timeline | pass | 0 steps that are not 1 hour |
| AESO: hours without a price | pass | 0 (allowed: 0) |
| AESO: prices between $0 and $1,000/MWh | pass | $0.00 to $999.99 |
| AESO: demand between 6,000 and 14,000 MW | pass | 7,873 to 12,785 MW |
| IESO: no duplicate projects | pass | 0 in 47 |
| IESO: every project has a capacity | pass | 0.95 to 405.0 MW |
| IESO: $/MWh prices between $20 and $300 | pass | $71.74 to $99.90 |
| IESO: $/MW-business day prices between $300 and $5,000 | pass | $527.20 to $2,380.00 |
| IESO: expected output between 10% and 60% of full capacity | pass | 20.7% to 37.0% |
| IESO: LT2e-1 MW = total printed in lt2e1_2026-04-09 | pass | 1,315.10 vs 1,315.10 MW |
| IESO: LT2e-1 MW = total printed in lt2e1_2026-05-08 | pass | 1,115.10 vs 1,115.10 MW |
| IESO: LT2c-1 MW = total printed in lt2c1_2026-07-02 | pass | 640.00 vs 640.00 MW |
| IESO: LT1 MW = total printed in lt1_2026-04-17 | pass | 1,784.22 vs 1,784.22 MW |
| IESO: E-LT1 MW = total printed in elt1_2023-09-18 | pass | 881.72 vs 881.72 MW |
