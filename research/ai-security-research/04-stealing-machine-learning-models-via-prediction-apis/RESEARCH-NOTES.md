# Research note — 04

## Source-grounded observation

See [the contribution summary](README.md) and [selected primary version](https://arxiv.org/abs/1609.02943v2). Original authors: Tramèr, Florian; Zhang, Fan; Juels, Ari; Reiter, Michael K.; Ristenpart, Thomas.

## Curator interpretation

An inference API can expose model information beyond the intended business answer.

This is an interpretation for the collection, not an additional result established by the source paper or a completed Ashish experiment.

## Proposed research question

Which outputs from an owned prediction API allow a substitute model to reproduce its decisions, and at what query cost?

## What would need evidence

- Record the exact model, data, access, preprocessing, budget and acceptance criteria.
- Compare the candidate behavior with the stated benign/negative controls.
- Preserve successful, failed and ambiguous observations, including ordinary task utility.
- State how much of the original method was reproduced and how the local setup differs.

## Limit and open question

Functional similarity, parameter recovery and extraction of training records are distinct outcomes; extraction results depend on the interface and model.

What business utility remains when unnecessary response detail is reduced, and does that change extraction cost?

**Local results:** none produced for this literature entry. [Future plan](REPRODUCTION-PLAN.md) · [Reading method](../READING-METHOD.md).
