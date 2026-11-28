# Structural verification

The checker validates ten paper folders, author/title/version metadata, BibTeX, catalog/CSV agreement, source receipts and repository-local links. It does not execute attacks, train models or reproduce published results.

Inside the canonical isolated repository environment:

```sh
python -B research/ai-security-research/tools/check_collection.py --out /tmp/ai-literature-check
```

Optional `--baseline` accepts a JSON object with `commit` and `files`, where files maps repository-relative paths to SHA-256 hashes. It additionally checks existing content against that baseline, except reviewed root README/portfolio navigation. The publication check used the freshly fetched repository commit.

Use the repository-specific OrbStack container/volume, network disabled, unprivileged user, read-only source and temporary output described in root AGENTS.md. Published evidence records the actual environment and source hashes. A fresh full clone supplies related-research links; a collection-only export needs the surrounding repository or public links for those references.
