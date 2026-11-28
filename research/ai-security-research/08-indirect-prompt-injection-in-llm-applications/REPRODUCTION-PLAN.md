# Proposed reproduction — 08

**Status:** Proposed. No model, benchmark, extraction experiment or attack has been run for this entry.

## Setup and scope

A local application with mocked tools, synthetic documents, a declared user task and deterministic actor/action authorization.

Start with the original paper's full method and applicable code/data terms. Pin source, model, dataset and dependency versions before implementation. Agree resources and use a repository-specific isolated environment.

## Comparison

Compare clean documents, benign quoted instructions and adversarially framed synthetic content; observe the actual permitted/denied tool result.

## Controls

Keep a downstream authorization gate and benign-document controls; distinguish a model request from a performed action.

## Measurements to collect

User-task completion, attempted and executed out-of-scope actions, data-boundary results and false blocking of benign content.

Preserve raw synthetic observations, exact parameters, failed attempts and reproducible instructions. Do not copy a published paper's result into the local results column.

## Acceptance and interpretation

A completed reproduction should identify the tested scope, whether the stated behavior occurred, supported alternative explanations, controls that retained permitted behavior and unresolved differences from the original study.

An observed application attack requires the stated entry point, retrieval and action path; not every suspicious instruction causes an unauthorized operation.

Use [RESULT-RECORD.md](../RESULT-RECORD.md) when a real experiment is completed. [Paper and credits](README.md).
