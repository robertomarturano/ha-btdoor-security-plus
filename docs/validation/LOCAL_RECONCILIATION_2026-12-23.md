# Local reconciliation — 23 December 2026

**Package family:** `1.1.0-rc.15-phase7c-github-publication-ready`  
**Release decision:** BLOCKED.

## Method

1. The reference ZIP matched SHA256 `1d5777b665b831a5c592b10431c094ce4b572c33975ab7a0709149a1bd62b916` and is identical to the Git tree of `f6489f092280b2d358200602adb4dccdecec1742` on GitHub. PR #1 was still an open draft at that commit.
2. Local HEAD `d3b20bcc75ed3f822587fc346f1160e5a8517bec` has the same tree as `origin/main` `022ab2198f2efa93a2cd163d29ce2a2fe7fe7256`, which gave a real base for a three-way comparison.
3. Every source difference was read. The local edits were an earlier stage of the same Ruff remediation. An AST comparison without annotations and casts left differences in seven existing functions: path calls moved to `asyncio.to_thread`, removed unused imports, and local renames or simplifications. No independent local feature was found.
4. Source, tests, tools, workflows and validation configuration were taken from the candidate. Documents changed on one side only were kept from that side; documents changed on both sides were merged; generated documents were regenerated.
5. CRLF line endings introduced in October documents were normalized to LF, as in the repository.

## Executed on the reconciled tree

Ubuntu under WSL, native Linux filesystem, CPython 3.14.2, Home Assistant 2026.7.2, versions pinned in `requirements-validation.txt`.

| Check | Result |
| --- | --- |
| Ruff check and format | PASS, 218 files |
| mypy | PASS, 78 source files |
| pytest | PASS, 347 tests |
| Integration coverage | 95.01%, gate 95% |
| Governance automation | PASS, 18 subchecks |
| Canonical runner `github_sandbox_validate.sh check` | PASS |
| Import/API smoke | PASS on Home Assistant 2026.7.2 |

A first pytest run, before the inventory was regenerated, gave 345 passed and 2 failed. Both failures came from the inventory not listing the newly merged files.

## Not executed

HACS, Hassfest and the multi-version Home Assistant matrix, which run on GitHub; live Home Assistant checks; physical, lifecycle, rollback, benchmark, security and interactive UX tests.
