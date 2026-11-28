# Proposed reproduction — 06

**Status:** Proposed. No model, benchmark, extraction experiment or attack has been run for this entry.

## Setup and scope

A small owned classifier and permitted synthetic trigger scenario, with separately recorded clean and deliberately modified training paths.

Start with the original paper's full method and applicable code/data terms. Pin source, model, dataset and dependency versions before implementation. Agree resources and use a repository-specific isolated environment.

## Comparison

Compare clean and deliberately backdoored models on clean, triggered and irrelevant-pattern held-out inputs.

## Controls

Keep poison/trigger placement and evaluation splits explicit; retain clean-model and irrelevant-pattern comparisons.

## Measurements to collect

Clean accuracy, trigger-target success, unintended trigger activations and behavior after a declared fine-tuning step.

Preserve raw synthetic observations, exact parameters, failed attempts and reproducible instructions. Do not copy a published paper's result into the local results column.

## Acceptance and interpretation

A completed reproduction should identify the tested scope, whether the stated behavior occurred, supported alternative explanations, controls that retained permitted behavior and unresolved differences from the original study.

A particular trigger experiment does not measure the prevalence of backdoors or establish a general detection/removal method.

Use [RESULT-RECORD.md](../RESULT-RECORD.md) when a real experiment is completed. [Paper and credits](README.md).
