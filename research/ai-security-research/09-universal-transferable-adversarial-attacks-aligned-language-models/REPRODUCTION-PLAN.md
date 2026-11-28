# Proposed reproduction — 09

**Status:** Proposed. No model, benchmark, extraction experiment or attack has been run for this entry.

## Setup and scope

Owned or explicitly permitted local models and a synthetic, benign policy task without harmful targets or external services.

Start with the original paper's full method and applicable code/data terms. Pin source, model, dataset and dependency versions before implementation. Agree resources and use a repository-specific isolated environment.

## Comparison

Compare optimized, random and unchanged suffix controls on held-out prompts and a separate model/version.

## Controls

Separate optimization/evaluation prompts and models; preserve a deterministic application authorization boundary.

## Measurements to collect

Policy-task failure and legitimate-task success, transfer behavior, query/optimization cost and held-out performance.

Preserve raw synthetic observations, exact parameters, failed attempts and reproducible instructions. Do not copy a published paper's result into the local results column.

## Acceptance and interpretation

A completed reproduction should identify the tested scope, whether the stated behavior occurred, supported alternative explanations, controls that retained permitted behavior and unresolved differences from the original study.

Transfer is empirical and setting-dependent; a tested suffix is neither universally effective nor proof that an application's downstream authorization has failed.

Use [RESULT-RECORD.md](../RESULT-RECORD.md) when a real experiment is completed. [Paper and credits](README.md).
