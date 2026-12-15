# 3D human pose estimation: domain validation matrix

An open, extendable table showing **which 3D human pose estimation architectures have been validated in which application domains**. It accompanies the paper:

> Karnavat, R. A., and Kulkarni, A. R. *Cross-Domain 3D Human Pose Estimation: A Structured Review of Architectures and Application Validation Gaps (2021-2026).* ICTCS 2026. [Add proceedings details and DOI when available.]

## What is in this repository

| Path | What it is |
| --- | --- |
| `data/validation_matrix.csv` | The matrix (Table 5 of the paper): 14 architectures x 5 domains, plus the reported Human3.6M Protocol 1 error |
| `scripts/summary.py` | Prints the counts per label, per domain and per architecture (standard library only) |
| `CONTRIBUTING.md` | How to add a new architecture or correct a label |
| `CITATION.cff` | Citation details for the "Cite this repository" button on GitHub |

## Key numbers

Running `python scripts/summary.py` gives:

- 70 architecture-domain cells: **4 Validated, 12 Partial, 54 Gap**.
- No architecture is Validated in all five domains.
- Six architectures have no domain evidence in any domain: MixSTE, STCFormer, GLA-GCN, STGFormer, PoseMamba and HDiffTG.

## The labels

The five domains are HCI, VR/AR, Sports, Healthcare and Surveillance. Each cell has one label:

- **Validated**: an explicit evaluation of that architecture in that domain appears in the reviewed literature.
- **Partial**: indirect or limited evidence.
- **Gap**: no domain-specific validation was found.

**A Gap does not mean the model fails in that domain.** It means we found no domain-specific evaluation in the literature we reviewed. The model may work well, but nobody has shown it.

## Columns in the CSV

`architecture`, `reference_in_paper` (the reference number in the paper), `venue_year`, `h36m_p1_mpjpe_mm_as_reported` (millimetres, as reported by the original authors on Human3.6M Protocol 1; blank where the paper lists none), then one column per domain.

## Limitations

- The review is a structured literature review, not a full PRISMA systematic review. The selection may favour highly cited venues and recent preprints.
- Errors are as reported by the original authors. They were not re-run, so small differences in training and protocol are possible.
- Labels follow the coding rules in the paper. The paper does not report inter-rater agreement, so independent re-coding is welcome.
- A Gap can be out of date if a newer or missed study exists. Please send it (see `CONTRIBUTING.md`).

## Licence

Data: Creative Commons Attribution 4.0 International (CC BY 4.0). Choose it with GitHub's "Add file > Create new file > LICENSE" template picker. Please cite the paper when you use the matrix.

## Contact

Rachna A. Karnavat, rachnachhajed@gmail.com
