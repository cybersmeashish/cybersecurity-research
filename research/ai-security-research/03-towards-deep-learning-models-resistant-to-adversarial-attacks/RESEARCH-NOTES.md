# Research note — 03

## Source-grounded observation

See [the contribution summary](README.md) and [selected primary version](https://arxiv.org/abs/1706.06083v4). Original authors: Madry, Aleksander; Makelov, Aleksandar; Schmidt, Ludwig; Tsipras, Dimitris; Vladu, Adrian.

## Curator interpretation

A robustness statement needs the adversary, norm/budget, evaluation procedure and computational assumptions attached to it.

This is an interpretation for the collection, not an additional result established by the source paper or a completed Ashish experiment.

## Proposed research question

How does a declared perturbation set and iterative inner maximization change the robustness of a small controlled classifier?

## What would need evidence

- Record the exact model, data, access, preprocessing, budget and acceptance criteria.
- Compare the candidate behavior with the stated benign/negative controls.
- Preserve successful, failed and ambiguous observations, including ordinary task utility.
- State how much of the original method was reproduced and how the local setup differs.

## Limit and open question

An empirical iterative-attack result is not an unrestricted guarantee or a robustness certificate for every possible adversary.

How sensitive is the reported robustness to attack restarts, step choices and evaluation outside the training distribution?

**Local results:** none produced for this literature entry. [Future plan](REPRODUCTION-PLAN.md) · [Reading method](../READING-METHOD.md).
