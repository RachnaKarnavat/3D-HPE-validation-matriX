# Contributing

Thank you for helping keep the matrix current. There are two ways to contribute: add a row, or correct a label.

## Add a new architecture

1. Open an issue or a pull request that adds one row to `data/validation_matrix.csv`.
2. Fill `architecture`, `venue_year`, and the Human3.6M Protocol 1 error in millimetres as reported by its authors (leave blank if not reported).
3. For each of the five domains, use exactly one of `Validated`, `Partial` or `Gap`. Leave `reference_in_paper` blank for rows that are not in the paper.
4. For every `Validated` or `Partial` label, include the evidence in the pull request description: a link to the study, the domain, the dataset or setting, and the metric reported.
5. Run `python scripts/summary.py`. It stops with an error if a label is misspelled.

## Correct a label

Open an issue titled "Label correction: <architecture> / <domain>" with a link to the study that supports the change, and say what was evaluated and how.

## Label rules (from the paper)

- **Validated**: an explicit evaluation of that architecture in that domain in the reviewed literature.
- **Partial**: indirect or limited evidence.
- **Gap**: no domain-specific validation was found.

A Gap is not a statement that the model fails in that domain.

## Independent coding

The paper does not report inter-rater agreement. If you re-code the matrix independently, please share your labels in an issue so agreement can be measured and reported in a later version.
