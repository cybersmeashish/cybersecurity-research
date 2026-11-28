# Research note — 08

## Source-grounded observation

See [the contribution summary](README.md) and [selected primary version](https://arxiv.org/abs/2302.12173v2). Original authors: Greshake, Kai; Abdelnabi, Sahar; Mishra, Shailesh; Endres, Christoph; Holz, Thorsten; Fritz, Mario.

## Curator interpretation

Application authority, tool permission and data provenance matter alongside the model's text response.

This is an interpretation for the collection, not an additional result established by the source paper or a completed Ashish experiment.

## Proposed research question

Can untrusted retrieved content change a locally authorized assistant's action beyond the genuine user's permitted intent?

## What would need evidence

- Record the exact model, data, access, preprocessing, budget and acceptance criteria.
- Compare the candidate behavior with the stated benign/negative controls.
- Preserve successful, failed and ambiguous observations, including ordinary task utility.
- State how much of the original method was reproduced and how the local setup differs.

## Limit and open question

An observed application attack requires the stated entry point, retrieval and action path; not every suspicious instruction causes an unauthorized operation.

Which trust/authorization boundaries continue to hold even when the model interprets untrusted text as instructions?

**Local results:** none produced for this literature entry. [Future plan](REPRODUCTION-PLAN.md) · [Reading method](../READING-METHOD.md).
