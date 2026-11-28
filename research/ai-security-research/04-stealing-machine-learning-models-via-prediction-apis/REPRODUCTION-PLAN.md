# Proposed reproduction — 04

**Status:** Proposed. No model, benchmark, extraction experiment or attack has been run for this entry.

## Setup and scope

A locally owned target and substitute model, a permitted synthetic query set and explicit query/output access.

Start with the original paper's full method and applicable code/data terms. Pin source, model, dataset and dependency versions before implementation. Agree resources and use a repository-specific isolated environment.

## Comparison

Compare label-only and richer prediction responses under fixed budgets; evaluate the substitute on an independent test set.

## Controls

Include a same-budget non-adaptive baseline and a held-out test set not reused for extraction.

## Measurements to collect

Decision agreement, task accuracy, query count, response information exposed and parameter similarity only where meaningful.

Preserve raw synthetic observations, exact parameters, failed attempts and reproducible instructions. Do not copy a published paper's result into the local results column.

## Acceptance and interpretation

A completed reproduction should identify the tested scope, whether the stated behavior occurred, supported alternative explanations, controls that retained permitted behavior and unresolved differences from the original study.

Functional similarity, parameter recovery and extraction of training records are distinct outcomes; extraction results depend on the interface and model.

Use [RESULT-RECORD.md](../RESULT-RECORD.md) when a real experiment is completed. [Paper and credits](README.md).
