# AI Personhood and the Judgment-Proof Problem: code for the numerical results

Code for the paper "AI Personhood and the Judgment-Proof Problem: Liability for Defects in Shared AI Models" by Claudio Zucca (European Investment Bank and Luxembourg School of Business). Earlier versions of the paper were titled "Personhood for AI Entities: Fragmentation, Correlation, and Capital" and "AI Personhood and Shared Models: Common Defects, Asset Partitioning and Capital". The scripts reproduce every number, table and figure in the paper. Proposition, corollary and section numbers below refer to the version of 19 December 2026.

## Requirements

Python 3.10 or later with numpy, scipy and matplotlib:

```
pip install -r requirements.txt
```

## Running

```
python scripts/run_all.py
```

This runs every script in about half a minute and writes Figure 1 to `output/fig_retention.pdf`. Each script can also be run on its own from the `scripts` folder.

| Script | What it reproduces |
| --- | --- |
| `section3_retention_and_aggregation.py` | Corollary 1 (share through prices of about 0.7% with aggregated deployers) and Corollary 3 (a 5% retention raises the developer's share from 1% to about 6%, remark on securitization) |
| `section3_defect_severity.py` | Corollary 2 and Table 1: with capital 1.7% of H and q = 1%, groups owe nothing for defects hitting fewer than about 0.7% of deployments and need less developer liability than single-unit deployers up to about 41.6% |
| `section4_vasicek_tail.py` | Section 4 footnote: share of marginal harm beyond the 99.5% quantile in a one-factor model, 0.9% to 9.4% |
| `section4_second_best.py` | Proposition 7: second-best retention (about 0.8 and 0.5 in the examples; threshold of about 0.5% for c), closed form checked against a brute-force search |
| `model1_calibration.py` | Section 5: S* = 0.015, the multiplier H/S* of about 67 (Proposition 9(i)), care near zero with capital 0.010 and 0.483 with capital 0.017 (exact binomial, Q = 1,000; Proposition 8), and the cost-of-capital comparison |
| `model1_entity_size.py` | Proposition 9(iii): the threshold f-bar (about 0.0006), optimal entity sizes of 2 to 7 units for f between 0.001 and 0.0125, 89% to 98% of the liability shield kept, care below 0.05 |
| `section6_joint_care.py` | Section 6: with a 5% defect probability, first-best deployer care falls from 0.5 to 0.475 and S*_pi rises from 0.0150 to 0.01525 |
| `section6_finite_groups.py` | Table 2 and the group-size figures in Section 6: deployer care in finite groups with developer care at first best (best responses, not equilibria) |
| `section6_equilibria.py` | Section 6, "Other equilibria": the example with a first-best equilibrium and an equilibrium in which groups take no care, and the capital (0.860) that rules out the second |
| `section6_deployment.py` | Proposition 11 example (Appendix A): social cost of EUR 10,990 per deployment against EUR 110 and EUR 1,090 |
| `figure1_retention.py` | Figure 1: retention delivered by each capital rule |

All parameter values are illustrative and are not estimates for actual companies.

## AI assistance

The code was written with the help of Claude (Anthropic), as declared in the paper. The author reviewed it and takes responsibility for it.

## Licence

MIT. See `LICENSE`.
