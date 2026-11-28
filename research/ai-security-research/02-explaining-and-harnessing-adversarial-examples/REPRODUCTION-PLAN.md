# Proposed reproduction — 02

**Status:** Proposed. No model, benchmark, extraction experiment or attack has been run for this entry.

## Setup and scope

A small owned classifier, differentiable loss, fixed preprocessing and a declared bounded perturbation threat model.

Start with the original paper's full method and applicable code/data terms. Pin source, model, dataset and dependency versions before implementation. Agree resources and use a repository-specific isolated environment.

## Comparison

Compare clean training with training that includes single-step adversarial examples; keep held-out evaluation data and compute budgets explicit.

## Controls

Include random-noise and unchanged-input controls; use a held-out evaluation strategy distinct from the training perturbations.

## Measurements to collect

Clean accuracy, bounded-attack accuracy, attack success by budget, training cost and held-out attack performance.

Preserve raw synthetic observations, exact parameters, failed attempts and reproducible instructions. Do not copy a published paper's result into the local results column.

## Acceptance and interpretation

A completed reproduction should identify the tested scope, whether the stated behavior occurred, supported alternative explanations, controls that retained permitted behavior and unresolved differences from the original study.

Improvement against the selected attack and budget does not establish robustness against stronger, adaptive or differently constrained attacks.

Use [RESULT-RECORD.md](../RESULT-RECORD.md) when a real experiment is completed. [Paper and credits](README.md).
