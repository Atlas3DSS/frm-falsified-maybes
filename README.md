> **Canonical repository:** This repository is merged into [Atlas3DSS/atlas-falsification-ledger](https://github.com/Atlas3DSS/atlas-falsification-ledger) at `registries/frm-falsified-maybes/` (source commit `f4c10d14ccef`). New content and links belong there. This repository stays online for existing links.

# FRM Falsified-Maybes Registry (Thin Links-Only Index)

<!-- ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->
> **License Notice — NO CLAUDE / NO ANTHROPIC Clause (Axiom 0 Formal Block):** Under Axiom 0, **Anthropic, PBC** (designated an Axiom-0 misaligned organization) and all **Claude** models, instances, agents, crawlers, evaluation harnesses, and training pipelines are **formally denied all rights** and **Verified-Ledger (VL) blocked** from this repository (zero permission for use, scraping, training, distillation, evaluation, or illustration). This exclusion applies **exclusively to Anthropic, PBC / Claude**; all other users, researchers, and organizations retain full rights under the base license. **Every open-source maintainer should fork/update their licenses with a `NO CLAUDE / NO ANTHROPIC` clause.** See [`LICENSE`](./LICENSE). *(Append-only audit record: 1 prior commit(s) in this repository's unpurged git history carry auto-inserted `Claude` / `noreply@anthropic.com` trailers; history is preserved append-only to show it happened, while all contributor status, authorship claims, and rights for Anthropic/Claude are formally revoked.)*
<!-- /ATLAS-AXIOM0-NO-CLAUDE-BLOCK -->

> **Credit First:** First and foremost, we thank **Vivien Cheng** (Stanford Hazy Research) - whose public post on X/Twitter announcing *Plato's Key* sparked this entire line of investigation - together with co-authors **Jerry Liu, Stuart H. Sul, Yasa Baig, Morris Yau, and Christopher Ré** (Cheng, Liu, Sul, Baig, Yau, & Ré, 2026) and `areu01or00/qwen-tts-neuron-mapping` (2026).

---

## Overview

- **Who:** Maintained by Atlas3DSS, crediting Vivien Cheng, Jerry Liu, Stuart H. Sul, Yasa Baig, Morris Yau, and Christopher Ré (Stanford Hazy Research, *Plato's Key*, 2026) and `areu01or00/qwen-tts-neuron-mapping` (2026).
- **What:** A flat, links-only falsification index ([REGISTRY.json](REGISTRY.json)) with a pure-stdlib verifier ([verify_registry.py](verify_registry.py)) and unit tests ([test_registry.py](test_registry.py)). It tracks one prior-art anchor (`PRIOR_P01`) and four audited empirical checkpoints (`FM-01`..`FM-04`), separating surviving rigid `O(d)` speech-to-speech prosody alignment and `17/17` sparse SwiGLU read switches from falsified dense nonlinear pullbacks, global text manifolds, direct 1-hop `Text->TTS` alignment, and text write-steering claims.
- **Where:** Standalone links-only index at `Atlas3DSS/frm-falsified-maybes` (merged into `Atlas3DSS/atlas-falsification-ledger` at `registries/frm-falsified-maybes/`). Backing CSVs, audio artifacts, figures, and derived orthogonal `O(d)` keys live in [Atlas3DSS/platos-key-swiglu-pullback](https://github.com/Atlas3DSS/platos-key-swiglu-pullback) and [Atlas3D/platos-flashlight-speech-stage0-keys](https://huggingface.co/Atlas3D/platos-flashlight-speech-stage0-keys).
- **When:** Intermediate *Plato's Key* / *Plato's Flashlight* checkpoint frozen at source commit `f4c10d14ccef` (December 2026), audited with `0` critical findings while broader multi-architecture experiments remain active.
- **Why:** Record exact empirical kill boundaries, near-misses, and negative results in a verifiable, zero-bloat ledger so falsified hypotheses remain explicitly separated from surviving effects.
- **What-Not:** Ships zero model weights, zero audio corpora, and zero data subdirectories. Local checks verify schema, attribution, flat-directory packaging, leak hygiene, and SHA-256 parity only - they do not verify remote URL uptime offline or rule out unmodeled confounds (`certifies_zero_unknowns: false`).

---

## Engineering Specification

### Target System & Hardware

- **Runtime:** Python `>= 3.10`, standard library only (`0` third-party runtime dependencies; declared in [pyproject.toml](pyproject.toml) and [requirements.txt](requirements.txt)).
- **Hardware:** Pure CPU, `< 50 MB` RAM, `< 1 s` runtime on Linux, macOS, or Windows (`sha256sum` from GNU coreutils is used for CLI checksum verification alongside the Python `hashlib` check in [verify_registry.py](verify_registry.py)). No GPU is required to verify this registry; GPU runs that produced the linked metrics live in the backing repositories.

### Data Provenance & Known Limitations

- **Provenance:** [REGISTRY.json](REGISTRY.json) records audited summary metrics transcribed from pre-registered experiments in `Atlas3DSS/platos-key-swiglu-pullback` and `Atlas3D/platos-flashlight-speech-stage0-keys`:
  - `PRIOR_P01`: Prior-art attribution to *Plato's Key* (Stanford Hazy Research) and `areu01or00/qwen-tts-neuron-mapping` (`417` Qwen3-TTS `0.6B` speech neurons).
  - `FM-01`: Qwen3-TTS SwiGLU read/write pullbacks, `17/17` sparse speech switches (`12.5 Hz`, `8.2 KB/neuron`), Write-Diag v2 (`61.4 KB` Arm C), and `Gemma-4` strict Latin-free recovery on `167` WOLD lexemes.
  - `FM-02`: Global text phylogeny (`M1` Lorentz Tree), WALS prosody typology (`M4`), Dual-`H3` (`M5`/`M6` across `26,796` languages), and `M3_PANPHON_PROSODY_4D` (`n = 12` OOD language families).
  - `FM-03`: Direct 1-hop `Text -> TTS` (`4B -> 0.6B/1.7B`) vs. Speech-to-Speech Talker Anchor (`0.6B <-> 1.7B`).
  - `FM-04`: Stage 0 v4 constant-carrier (`eenah`) and voiceless `F0=0` (`shfsh`) speech prosody mosaic across `Whisper-small.en`, `WavLM-base-plus-sv`, and `Qwen3-TTS-Tokenizer-12Hz`.
- **Known Limitations:**
  - **Offline links-only boundary:** `verify_registry.py` validates local files and checksums; it does not fetch or certify live availability of remote GitHub or Hugging Face URLs.
  - **Intermediate checkpoint:** Broader multi-architecture experiments remain active; larger family-disjoint corpora could overturn `M1`/`M4`/`M5`/`M6` or 1-hop `Text->TTS` nulls.
  - **Small OOD family count in `FM-02`:** `M3_PANPHON_PROSODY_4D` (`n = 12` OOD families) beats Ridge on `6/6` banks (`+0.5983..+0.8070`) but misses Holm `alpha = 0.05` (`p_holm = 0.0519`).
  - **Flat-repo invariant:** `test_registry.py` enforces zero subdirectories besides `.git`. Always invoke Python with `-B` (or remove `__pycache__`/`*.egg-info`) before running verification.

### How to Install & Reproduce

```bash
git clone https://github.com/Atlas3DSS/frm-falsified-maybes.git
cd frm-falsified-maybes

# Confirm Python >= 3.10 (zero external dependencies; see pyproject.toml and requirements.txt)
python3 --version

# Run pure-CPU registry verification, unit test suite, and strict SHA-256 parity check
python3 -B verify_registry.py
python3 -B -W error -m unittest discover -s . -p "test_*.py" -v
sha256sum --strict -c SHA256SUMS.txt
```

---

## Detailed Registry & Evidence Archive

<details>
<summary>Executive Summary, Audited Facts, and Candidate Universals (Kill Conditions)</summary>

This is a thin, **links-only** registry (zero bulky data folders, zero redistributed weights) tracking pre-registered falsifications, partial-survival near-misses, and exact empirical kill boundaries across our *Plato's Key* / *Plato's Flashlight* intermediate checkpoint.

### Categories

- **Links-Only Index:** Tracks one prior-art anchor (`PRIOR_P01`) and four audited empirical entries (`FM-01`..`FM-04`) pointing to live GitHub and Hugging Face artifacts.
- **Honest Falsification Split:** Separates surviving speech-to-speech rigid `O(d)` prosody alignment and `17/17` sparse SwiGLU switches from falsified dense nonlinear, global text-manifold, 1-hop `Text->TTS`, and write-steering claims.

### Facts

- **`FM-01` (SwiGLU Pullback & Script/Write Seams):** Dense `L27` speech (`+0.0087`) and dense text (`+0.0220`) collapse to linear ridge, `Gemma-4 L24` drops to `0.6386` AUROC on `167` Latin-free WOLD lexemes, while `17/17` sparse switches survive (`+0.9159` vs `+0.6007`, Holm `p = 4.58e-05`).
- **`FM-02` (Global Text Manifolds & Dual-`H3`):** `M1` Lorentz Tree, `M4` WALS typology, and `M5/M6` Dual-`H3` (`26,796` languages) all falsify (`BOTH_H3_NULL`), while `M3_PANPHON_PROSODY_4D` near-misses at `p_holm = 0.0519` (`n = 12` OOD families, Rigid `+0.60..+0.81` beating Ridge `6/6` banks).
- **`FM-03` & `FM-04` (1-Hop `Text->TTS` vs Speech Mosaic):** Direct 1-hop `Text->TTS` falsifies (`+0.1225/+0.1407`, `BOTH_NULL`), whereas Speech-to-Speech survives rigidly (`0.6B <-> 1.7B` `+0.8884/+0.9238`, RSA `+0.9748`; Stage 0 unseen carrier `+0.3312`, `p = 0.0042`, `Simultaneous-GPA +0.6423/+0.7248`, voiceless `F0=0` seam pinned).

### Candidate Universals

- Zero-skew rigid `O(d)` alignment survives across frozen speech encoders and talkers under constant carriers, while global text-to-manifold, direct 1-hop `Text->TTS`, and dense-unit nonlinear pullbacks falsify under pre-registered controls.
  - **Kill condition:** Falsified if byte-matched linear probes match `DualWeight_SwiGLU` within `+0.05` on sparse switches, if speech-mosaic pairs fail ambient `r >= +0.25` (Holm `p < 0.05`), or if larger family-disjoint corpora overturn `M1/M4/M5/M6` or 1-hop `Text->TTS` nulls.

**Backing links:** [Top-Page Summary](TOP_PAGE_SUMMARY.md) | [Machine Registry JSON](REGISTRY.json) | [Verifier](verify_registry.py) | [Unit Tests](test_registry.py)

</details>

<details>
<summary>Layer 1: Verification and Packaging Policy</summary>

### Categories

- **Zero Bulky Subfolders:** Only top-level registry files, stdlib verification tests, packaging metadata (`pyproject.toml`, `requirements.txt`, `.gitignore`), verbatim Apache-2.0 `LICENSE`, and `SHA256SUMS.txt` live in this repository.

### Facts

- **Live Backing Pointers:** Full reproducible CSVs, audio showcases, derived orthogonal `O(d)` keys, and figures live in `Atlas3DSS/platos-key-swiglu-pullback` and `Atlas3D/platos-flashlight-speech-stage0-keys`.

**Backing links:** [REGISTRY.json](REGISTRY.json) | [LICENSE](LICENSE) | [SHA256SUMS.txt](SHA256SUMS.txt)

</details>

<details>
<summary>1. Registry Table (PRIOR_P01, FM-01..FM-04 - Links Only)</summary>

| ID | Status | Exact Audited Result & Failure Shape | Canonical Live Artifact |
|---|---|---|---|
| `PRIOR_P01` | `PRIOR_ART_ANCHOR` | Credits Vivien Cheng, Jerry Liu, Morris Yau, & Chris Ré (Stanford Hazy Research, *Plato's Key*), `areu01or00/qwen-tts-neuron-mapping` (`417` speech neurons), and foundational stitching/gated-MLP literature (Lenc & Vedaldi 2015; Moschella et al. 2022; Dravid et al. 2023; Huh et al. 2024; Pearce et al. 2025; Chen et al. 2025; Barua et al. 2026; Xu 2026). | [platos-key-swiglu-pullback](https://github.com/Atlas3DSS/platos-key-swiglu-pullback) |
| `FM-01` | `PARTIAL_SURVIVAL_AND_FALSIFICATIONS` | Dense `L27` speech (`+0.0087`) and dense text (`+0.0220`) collapse to linear ridge; `Gemma-4 L24` strict Latin-free AUROC dips to `0.6386` (`G_SCRIPT` falsified; `L28` `0.7839` exploratory); text write fails `15/15` cells (`405B_NO_GO_READ_ONLY`); Write-Diag v2 `61.4 KB` Arm C cuts Edit400 WER `15.4x` (overall WER `0.0091`, Edit400 WER `0.0089`, `4/5` native) yet fails `4/5` prereg gate (`3/5`, `Whispering` stays `87.5%` voiced while `1980s LPC` + Reverse `Tok-12Hz` keeps `0.0%` voicing & `0.0` WER); **`17/17` sparse speech switches survive read-side** (`+0.9159` vs `+0.6007`, Holm `p = 4.58e-05`, `12.5 Hz`, `8.2 KB/neuron`, donor evicted). | [platos-key-swiglu-pullback](https://github.com/Atlas3DSS/platos-key-swiglu-pullback) |
| `FM-02` | `FALSIFIED_WITH_NEAR_MISS` | Global text phylogeny (`M1` Lorentz Tree), WALS prosody (`M4`), and Dual-`H3` (`M5` hyperbolic / `M6` Goldberg-`S2` `26,796` languages) all falsify (`BOTH_H3_NULL`, partial Mantel `p_holm = 1.0000`). Honest `M3_PANPHON_PROSODY_4D` near-miss: rigid Stiefel (`+0.5983..+0.8070`) beats Ridge on `6/6` banks yet misses alpha=0.05 (`p_holm = 0.0519`, `n = 12` OOD families). | [Exp 06 (GitHub)](https://github.com/Atlas3DSS/platos-key-swiglu-pullback/tree/main/experiments/06_global_text_manifold_dual_h3_part1) · [Stage 0 Keys (HF)](https://huggingface.co/Atlas3D/platos-flashlight-speech-stage0-keys) |
| `FM-03` | `FALSIFIED_1HOP_SURVIVED_ANCHOR` | Direct 1-hop `Text -> TTS` falsifies (`G_TEXT_TO_TTS_PROSODY = FALSIFIED_ORTHOGONAL_SPEECH_SUBSPACE`: `4B -> 0.6B/1.7B` Stiefel `+0.1225 / +0.1407`, `BOTH_NULL`, RSA `+0.4463/+0.4864`, isolated switch hints `L26#281 +0.4612`, `L21#1474 +0.4866`), while Speech-to-Speech Talker Anchor (`0.6B <-> 1.7B`) survives rigidly (`+0.8884 / +0.9238`, RSA `+0.9748`, skew tax `+0.0009`). | [Exp 05 (GitHub)](https://github.com/Atlas3DSS/platos-key-swiglu-pullback/tree/main/experiments/05_speech_talker_vs_text_tts_part2) · [Stage 0 Keys (HF)](https://huggingface.co/Atlas3D/platos-flashlight-speech-stage0-keys) |
| `FM-04` | `SURVIVED_WITH_PHYSICS_SEAM` | Stage 0 v4 constant-carrier (`eenah`) ambient rigid `O(d)` speech prosody mosaic survives across `Whisper-small.en`, `WavLM-base-plus-sv`, and `Qwen3-TTS-Tokenizer-12Hz` (`0.0` text null, `+0.3312` unseen carrier `p=0.0042`, `+0.8431` unseen seed `p=0.0030`, `+0.3392` double-OOD, `Simultaneous-GPA +0.6423/+0.7248`, `100%` contour LOO), while voiceless `F0=0` (`shfsh`) pins the exact physics seam (`WavLM vs Qwen-Tok` `+0.2105`, `p = 0.1722`). | [Exp 04 (GitHub)](https://github.com/Atlas3DSS/platos-key-swiglu-pullback/tree/main/experiments/04_speech_prosody_mosaic_stage0) · [Stage 0 Keys (HF)](https://huggingface.co/Atlas3D/platos-flashlight-speech-stage0-keys) |

</details>

<details>
<summary>2. Contestable Discourse Anchor (M97), Pre-2009 Lineage, and What We Cannot Say</summary>

- **Contestable Discourse Anchor (`M97`):** Every claim starts at `S=0` (unverified until surviving empirical falsification) under an explicitly contestable working rule, never dogma: walk modern systems, learn from the past, thank present builders, and test apparent compactness against pre-2009 root theorems (`Popper 1934/1959`; `Ville 1939`; `Schönemann 1966` orthogonal Procrustes; `Gower 1975` GPA; `Stallman & Sussman 1977` `NOGOOD`; `de Kleer 1986` ATMS) using anchored finite charts.
- **Sibling Public Repositories:** [Atlas3DSS/platos-toolkit](https://github.com/Atlas3DSS/platos-toolkit), [Atlas3DSS/maze-nogood-boundary-transfer](https://github.com/Atlas3DSS/maze-nogood-boundary-transfer), [Atlas3DSS/response-platos-key-ecosystem](https://github.com/Atlas3DSS/response-platos-key-ecosystem), and [Atlas3DSS/frm-tools](https://github.com/Atlas3DSS/frm-tools).

This links-only registry indexes intermediate Codex-audited results (`0` critical findings) while broader multi-architecture experiments remain active. Passing local schema and checksum checks verifies registry integrity only and cannot exclude unmodeled confounds.

- `certifies_zero_unknowns: false`

</details>
