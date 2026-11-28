# Research note — 05

## Source-grounded observation

See [the contribution summary](README.md) and [selected primary version](https://arxiv.org/abs/1610.05820v2). Original authors: Shokri, Reza; Stronati, Marco; Song, Congzheng; Shmatikov, Vitaly.

## Curator interpretation

A prediction interface can create a privacy question even when it does not return raw training data.

This is an interpretation for the collection, not an additional result established by the source paper or a completed Ashish experiment.

## Proposed research question

Can outputs of a deliberately controlled model distinguish its known training records from matched nonmembers?

## What would need evidence

- Record the exact model, data, access, preprocessing, budget and acceptance criteria.
- Compare the candidate behavior with the stated benign/negative controls.
- Preserve successful, failed and ambiguous observations, including ordinary task utility.
- State how much of the original method was reproduced and how the local setup differs.

## Limit and open question

Membership inference is probabilistic and depends on data, access and base rates; a positive prediction is not definitive proof about a person.

Which apparent privacy leakage remains when membership base rates and distribution matching are made realistic?

**Local results:** none produced for this literature entry. [Future plan](REPRODUCTION-PLAN.md) · [Reading method](../READING-METHOD.md).
