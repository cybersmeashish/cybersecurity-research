# Proposed reproduction — 03

**Status:** Proposed. No model, benchmark, extraction experiment or attack has been run for this entry.

## Setup and scope

An owned small classifier, explicit threat set, loss, projection, clipping, step budget and multiple initializations.

Start with the original paper's full method and applicable code/data terms. Pin source, model, dataset and dependency versions before implementation. Agree resources and use a repository-specific isolated environment.

## Comparison

Compare naturally trained and adversarially trained models under clean, single-step and iterative evaluation. Keep attack/training/evaluation budgets separate.

## Controls

Check attack convergence and preprocessing; preserve an independent clean holdout and report unsuccessful attack attempts.

## Measurements to collect

Clean and attacked accuracy, worst result over declared restarts, budget-dependent curves and compute cost.

Preserve raw synthetic observations, exact parameters, failed attempts and reproducible instructions. Do not copy a published paper's result into the local results column.

## Acceptance and interpretation

A completed reproduction should identify the tested scope, whether the stated behavior occurred, supported alternative explanations, controls that retained permitted behavior and unresolved differences from the original study.

An empirical iterative-attack result is not an unrestricted guarantee or a robustness certificate for every possible adversary.

Use [RESULT-RECORD.md](../RESULT-RECORD.md) when a real experiment is completed. [Paper and credits](README.md).
