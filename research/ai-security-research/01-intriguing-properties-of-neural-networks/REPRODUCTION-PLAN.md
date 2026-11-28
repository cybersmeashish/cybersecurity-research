# Proposed reproduction — 01

**Status:** Proposed. No model, benchmark, extraction experiment or attack has been run for this entry.

## Setup and scope

Two independently trained small classifiers on permitted non-sensitive data; record architecture, preprocessing, seeds and weights.

Start with the original paper's full method and applicable code/data terms. Pin source, model, dataset and dependency versions before implementation. Agree resources and use a repository-specific isolated environment.

## Comparison

Compare clean inputs, norm-bounded deliberately selected perturbations and equally bounded random-noise controls. Evaluate each perturbed input on both models.

## Controls

Evaluate correctly classified clean examples separately; hold preprocessing and input clipping fixed.

## Measurements to collect

Clean accuracy, source-model attack success, transfer success, perturbation norm and examples requiring human semantic review.

Preserve raw synthetic observations, exact parameters, failed attempts and reproducible instructions. Do not copy a published paper's result into the local results column.

## Acceptance and interpretation

A completed reproduction should identify the tested scope, whether the stated behavior occurred, supported alternative explanations, controls that retained permitted behavior and unresolved differences from the original study.

Transfer observed for a particular setup is not a guarantee across all architectures, preprocessing pipelines or perturbation budgets.

Use [RESULT-RECORD.md](../RESULT-RECORD.md) when a real experiment is completed. [Paper and credits](README.md).
