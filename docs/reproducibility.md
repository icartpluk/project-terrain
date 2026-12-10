# Reproducibility and evidence reporting

Use this template when reporting observations of the inert demonstration.

| Field | Record |
| --- | --- |
| Repository revision | Commit SHA or release |
| Environment | Browser or Python version, operating system |
| Artifact | Hosted dashboard or local HTML filename |
| Configuration | Displayed map identifier and settings |
| Observation | What the software actually displayed |
| Repeat observation | Whether the same artifact produced the same recorded result |
| Limitations | Missing evidence and assumptions |

Preserve the original artifact and record discrepancies rather than silently discarding them. The hosted dashboard displays precomputed results; replaying it is not independent execution of the Python model. Consult the [existing simulation documentation](../simulation/README.md) for supported local execution. Do not interpret grid ticks or cells as physical units or claim real-world safety validation.

## Citation guidance

Cite Project TERRAIN, the repository URL, the exact revision and access date. A DOI has not been established here; do not invent one. External coverage is not peer review.

## Illustrative completed record (not a measured result)

| Field | Example |
| --- | --- |
| Revision | Record the actual full commit SHA before reporting |
| Environment | Example: desktop browser; record actual version |
| Artifact | Hosted dashboard |
| Configuration | Record displayed map and scenario |
| Observation | Example only: a recorded replay displays a status label |
| Repeat observation | Example only: the same label appears on replay |
| Limitations | Fixed artifact; no independent execution or physical measurement |

Replace every illustrative value with actual observations before publishing. If the hosted artifact revision cannot be established, explicitly report it as unknown rather than assuming it matches the current default branch.

Machine-readable citation metadata is available in [CITATION.cff](../CITATION.cff).
