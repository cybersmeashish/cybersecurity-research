# Research note — 01

## Source-grounded observation

See [the contribution summary](README.md) and [selected primary version](https://arxiv.org/abs/1312.6199v4). Original authors: Szegedy, Christian; Zaremba, Wojciech; Sutskever, Ilya; Bruna, Joan; Erhan, Dumitru; Goodfellow, Ian; Fergus, Rob.

## Curator interpretation

A high clean-data score is a separate claim from robustness under a defined input adversary.

This is an interpretation for the collection, not an additional result established by the source paper or a completed Ashish experiment.

## Proposed research question

Which perturbations change an owned model's decision while preserving the intended task semantics, and how often do they transfer to a separately trained model?

## What would need evidence

- Record the exact model, data, access, preprocessing, budget and acceptance criteria.
- Compare the candidate behavior with the stated benign/negative controls.
- Preserve successful, failed and ambiguous observations, including ordinary task utility.
- State how much of the original method was reproduced and how the local setup differs.

## Limit and open question

Transfer observed for a particular setup is not a guarantee across all architectures, preprocessing pipelines or perturbation budgets.

How do preprocessing and independently chosen training seeds change apparent transferability?

**Local results:** none produced for this literature entry. [Future plan](REPRODUCTION-PLAN.md) · [Reading method](../READING-METHOD.md).
