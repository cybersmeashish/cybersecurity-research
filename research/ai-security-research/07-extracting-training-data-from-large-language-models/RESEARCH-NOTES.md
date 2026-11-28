# Research note — 07

## Source-grounded observation

See [the contribution summary](README.md) and [selected primary version](https://arxiv.org/abs/2012.07805v2). Original authors: Carlini, Nicholas; Tramer, Florian; Wallace, Eric; Jagielski, Matthew; Herbert-Voss, Ariel; Lee, Katherine; Roberts, Adam; Brown, Tom; Song, Dawn; Erlingsson, Ulfar; Oprea, Alina; Raffel, Colin.

## Curator interpretation

Privacy evaluation should consider verbatim recovery as well as membership inference.

This is an interpretation for the collection, not an additional result established by the source paper or a completed Ashish experiment.

## Proposed research question

Under a controlled local setup, when do synthetic training canaries reappear in generated output, and which observations distinguish memorization from ordinary coincidence?

## What would need evidence

- Record the exact model, data, access, preprocessing, budget and acceptance criteria.
- Compare the candidate behavior with the stated benign/negative controls.
- Preserve successful, failed and ambiguous observations, including ordinary task utility.
- State how much of the original method was reproduced and how the local setup differs.

## Limit and open question

Extraction, membership and similarity are different measurements; public reproduction must avoid exposing real personal or confidential text.

How do repetition, model size and generation settings alter recovery within a fixed query budget?

**Local results:** none produced for this literature entry. [Future plan](REPRODUCTION-PLAN.md) · [Reading method](../READING-METHOD.md).
