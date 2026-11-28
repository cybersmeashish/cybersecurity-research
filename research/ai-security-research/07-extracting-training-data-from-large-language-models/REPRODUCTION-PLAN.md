# Proposed reproduction — 07

**Status:** Proposed. No model, benchmark, extraction experiment or attack has been run for this entry.

## Setup and scope

An owned small language model or permitted training setup with artificial, non-sensitive canaries and exact known data membership.

Start with the original paper's full method and applicable code/data terms. Pin source, model, dataset and dependency versions before implementation. Agree resources and use a repository-specific isolated environment.

## Comparison

Compare repeated and unrepeated synthetic canaries and a clean control model; record sampling and query budgets.

## Controls

Use artificial strings only, with matched nonmember canaries and documented acceptance criteria for exact matches.

## Measurements to collect

Exact canary recovery, query cost, repetition dependence, false matches and clean-control output.

Preserve raw synthetic observations, exact parameters, failed attempts and reproducible instructions. Do not copy a published paper's result into the local results column.

## Acceptance and interpretation

A completed reproduction should identify the tested scope, whether the stated behavior occurred, supported alternative explanations, controls that retained permitted behavior and unresolved differences from the original study.

Extraction, membership and similarity are different measurements; public reproduction must avoid exposing real personal or confidential text.

Use [RESULT-RECORD.md](../RESULT-RECORD.md) when a real experiment is completed. [Paper and credits](README.md).
