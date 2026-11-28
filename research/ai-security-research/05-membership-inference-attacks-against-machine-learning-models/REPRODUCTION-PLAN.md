# Proposed reproduction — 05

**Status:** Proposed. No model, benchmark, extraction experiment or attack has been run for this entry.

## Setup and scope

Permitted non-sensitive data with known membership labels, matched train/nonmember distributions and a separate attack evaluation split.

Start with the original paper's full method and applicable code/data terms. Pin source, model, dataset and dependency versions before implementation. Agree resources and use a repository-specific isolated environment.

## Comparison

Compare an inference model with simple output-based baselines; document overlap and avoid reusing attack-training data for evaluation.

## Controls

Match distributions and record overfitting/generalization; do not use genuine personal records in public examples.

## Measurements to collect

ROC/PR behavior, true-positive rate at stated false-positive rates, precision at explicit membership base rates and subgroup results where justified.

Preserve raw synthetic observations, exact parameters, failed attempts and reproducible instructions. Do not copy a published paper's result into the local results column.

## Acceptance and interpretation

A completed reproduction should identify the tested scope, whether the stated behavior occurred, supported alternative explanations, controls that retained permitted behavior and unresolved differences from the original study.

Membership inference is probabilistic and depends on data, access and base rates; a positive prediction is not definitive proof about a person.

Use [RESULT-RECORD.md](../RESULT-RECORD.md) when a real experiment is completed. [Paper and credits](README.md).
