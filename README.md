<img src="assets/ace-hero.svg" alt="ACE — Adaptive Computational Environment. No bleed, Only BLOOD. 60,400 byte kernel, 0.313 times seL4, 6.4 MB disk, 2.072 times IPC, 20 of 20 suite, 90 and 88 percent." width="100%" />

<div align="center">

[aceblood.app](https://aceblood.app) · [Overview](#overview) · [Status](#status) · [Architecture](#architecture) · [ACE formats](#ace-formats) · [The Bloodline](#the-bloodline) · [Principles](#principles) · [Demo](#demo) · [Roadmap](#roadmap) · [FAQ](#faq) · [License](LICENSE)

[![Website: aceblood.app](https://img.shields.io/badge/Website-aceblood.app-9b111e?style=flat-square&labelColor=050505)](https://aceblood.app)
[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-9b111e?style=flat-square&labelColor=050505)](LICENSE)
[![Status: Certified candidate](https://img.shields.io/badge/Status-Certified_candidate-9b111e?style=flat-square&labelColor=050505)](#status)
[![Language: Blood](https://img.shields.io/badge/Language-Blood-9b111e?style=flat-square&labelColor=050505)](#architecture)
[![Platform: x86-64](https://img.shields.io/badge/Platform-x86--64-9b111e?style=flat-square&labelColor=050505)](#roadmap)
[![Stars](https://img.shields.io/github/stars/Squ1zM0/ACE?style=flat-square&labelColor=050505&color=9b111e)](https://github.com/Squ1zM0/ACE/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/Squ1zM0/ACE?style=flat-square&labelColor=050505&color=9b111e)](https://github.com/Squ1zM0/ACE/commits/main)

</div>

<img src="assets/activity.svg" alt="ACE live activity — stars, forks, open issues, certified suite" width="100%" />

## Overview

ACE's main goal is a **completely native Blood kernel and a
completely native Blood operating system**. Blood is the native
application model itself: a native ACE application is a Blood
capability domain that declares its authority in a manifest, is
composed through recipes and the capability graph, and receives
only the badged sessions granted.

<img src="assets/dashboard-vision.svg" alt="ACE vision — native Blood kernel and operating system first, Bloodline catalog live with 549 Listed projects, not production ready, seL4 remains the shipped kernel" width="100%" />

ACE starts with a **capability graph** — what can be done, what is
needed, what authority is held, and which declarative recipe
composes those pieces — instead of fixed applications. The model
runs in the shipped Blood domains and in a native sample app in
its own protection domain. Community Blood projects are listed in
the [Bloodline](#the-bloodline) registry, in their own repos, as
native capabilities and recipes other projects can compose.

The Bloodline catalog is **live: 549 projects, all Listed**.
Declared, Licensed, and Core pull tiers, the public SDK, publisher
trust, and production signing custody are still being built. ACE is
**not production ready**, and **seL4 remains the shipped kernel**
while the Blood kernel passes measured replacement gates.

<img src="assets/dashboard-comparison.svg" alt="Conventional OS versus ACE — fixed apps to capability and recipe, tokens to session capability, consent dialogs to consent capability" width="100%" />

ACE is not a Linux distribution and not a browser fork. Authority,
consent, lineage, and rollback are architecture, not added
features. **All ACE logic is Blood.**

## Status

Certified candidate. Estimates are engineering estimates, not
measured completion, and stop short of 100 for the gates listed
below.

<img src="assets/dashboard-status.svg" alt="ACE status gauges — 90 percent OS, 88 percent kernel, 20 of 20 suite certified" width="100%" />

<img src="assets/dashboard-performance.svg" alt="Measured performance bars — spawn 1.1 microseconds to endpoint reply 449 microseconds, sub-millisecond" width="100%" />

<img src="assets/dashboard-metrics.svg" alt="Measured footprint — Blood kernel 60,400 bytes versus seL4 193,034 bytes, candidate disk 6.4 megabytes, app pack 809,184 bytes, 34 ring-3 components, 10 domains, 31 lemmas, IPC 56,951 versus 117,992 cycles" width="100%" />

<img src="assets/terminal-dark.svg" alt="ACE system card: Blood language, x86-64, certified candidate, Apache 2.0" width="100%" />

<details>
<summary><strong>Detail — current build, proofs, and limits</strong></summary>

<br />

### Current verified build (Jan 1, 2027)

Final candidate disk **certified 20/20** with a fresh functional
boot: BIOS/UEFI boot, console, GUI compositor, filesystem,
persistent graph store, DHCP · TCP · DNS with healing, TLS 1.3
pin success and wrong-pin failure, CSPRNG (RDRAND + virtio-rng)
fail-closed, web forms/tabs with persisted consent, audio safety,
speech synthesis, editor, app catalog with package PKI, USB
HID/storage, virtio DMA, Secure Boot enrollment in OVMF,
installer, accessibility reader reflow.

| Measure | Figure |
|---|---:|
| Blood kernel binary | **60,400 B** |
| seL4 kernel binary | **193,034 B** |
| Kernel size ratio | **0.313×** — not equal function yet |
| Candidate disk | **6,701,568 B (6.4 MB)** |
| Signed app pack | **809,184 B** |
| Ring-3 components / protection domains | **34 / 10** |
| Blood | **0.0.30 proven, gate PASS**; specification **12/12**, refinement **31/31**, 31 executable lemmas |
| Signed-pack tamper | **PASS**; custody enforcement in, no production seed yet |
| Equal-work IPC (emulation) | Blood **56,951** vs seL4 **117,992 cycles**, **2.072×** fewer — direction only |

Hot paths, VirtualBox: spawn ~1.1 µs, grant ~1.4 µs, audio
~3.4 µs/sample, decision ~7.3 µs, mint grant ~113 µs, endpoint
reply ~449 µs. Bare-metal equal-work measurement is owed and not
claimed.

Estimate **~90% OS / ~88% kernel** (Jan 1, 2027) is progress
toward replacement; equal function with seL4 is a separate
measured gate, not credited in the 88. It credits the certified
candidate, the Blood 0.0.30 gate, and the domains above; it holds
back bare-metal proof, TLS trust beyond pinning, production
signing custody and keys, cross-release stability, and public
build/release readiness.

### Proven in isolation or folded, not yet the current build

These figures sit beside the current build, never replacing it.
**seL4 stays** until measured gates beat it.

- **PIC shared runtime.** Hosted 610,364 → 245,082 B (−59.8%),
  pack 780,512 → 407,776 B (−47.8%), kernel + pack 841,288 →
  468,628 B (−44.3%). Runtime read-only, shared physical across
  five domains; data and GOT read-write. pc PASS, trace 41,
  invariants 0, phases 1–10, client 38, heal 1000, dropped 0.
  Integrator fold, q35/UEFI fuzz rerun owed; only five bodies
  share; no ASLR or speed claim from the TCG proof.
- **Literal bodies, phase 11.** Every shipped domain
  byte-identical, resident ring 3, glue transport only, exact
  caps. pc/q35/UEFI PASS, trace 41, invariants 0, 22 checks,
  0 fails; proof kernel 64,384 B (about one-third of seL4, not
  equal function), proof pack 3,520,736 B, console service over
  the 32 KiB cap, some paths fail closed, never faked. App
  decision slot resident with the ASI heartbeat, 24/24. Console
  fail-closed track 12 PASS 18/18 (identity confusion, filesystem
  user slot, app v2 alias, bench silent zero, stale outs glue);
  no new capability, absent domains stay absent.
- **Refinement gaps.** Cancel tid10, DMA alias, ABAR one-shot,
  MSI rights, MADT dynamic; lemmas L32–L36, validate 36, blood
  36/36, pc/q35 PASS, trace 41, invariants 0. Proof kernel
  61,128 B (0.317×); folded kernel 67,588 B (0.350×), neither
  equal function, neither the current build. pc/q35/d06/UEFI/fuzz
  reruns owed. Executable lemmas, not a formal refinement proof.
  Lemmas L37–L42 stand at 42/42 in isolation.
- **Composition core POD.** Literal Blood kernel, driver 39 fold,
  pc PASS across 2 boots, kernel 64,704 B (0.335×, not equal
  function). Core healing unproven.
- **Human principal POD.** Literal, checks 39, fold pc PASS;
  grant, deny, revoke, lineage working. Integrator fold with PIC
  and q35/UEFI reruns owed; other paths fail closed.
- **Literal driver paths.** USB and virtio PASS (legacy
  virtio/UHCI scope). AC97 partial: claim, init, play, morph in;
  stream completion not proven under TCG, AC97 console-owned,
  not proven end to end. Integrator renumber, fold, quiet rerun
  owed.
- **Swarm19 integrator fold.** Done in the shared ring0, **not
  certified**: pc/q35/UEFI/d06 PASS, fuzz 208 diff 0, refinement
  36, heal 1000 dropped 0; kernel 67,524 B (0.350×, not equal
  function), pack 2,406,624 B. Fuzz rerun, quiet suite, candidate
  certification, PC swap, bare-metal proof, production roots and
  seed owed. Phase 11 merge fold boot and integrator reruns
  (pc/q35/UEFI/d06/fuzz) owed before integrated status is claimed.
- **Compositor modernized.** 1280×720, double buffered,
  anti-aliased atlas, mixed-case surfaces, rounded soft focus,
  cursor/caret motion, logo at 160, MAE 0.14; graphics,
  accessibility, reader checks PASS. GUI 226,712 B, build disk
  6,633,472 B, pending integrator rebuild, full suite, PC swap.
  Limits: 720p not 1080p, ASCII atlas, event-driven motion.
- **TLS root store prototype** 10/10, prototype only; production
  roots owed. Custody preparation refusals PASS.

### TLS, current state

Chain trust merged: RSA, AES-GCM, P-384; chain 256/384/RSA deep
pass; wrong pin fails at verify 1, wrong chain at 13, both fail
closed. Track 8 isolation PASS 10: NameConstraints enforced,
unknown critical and duplicate OID fail closed, serverAuth EKU,
not-CA. AES-256-GCM/SHA-384 isolation: cipher 4866, vectors 5/5,
wrong pin closed, secp384 key_share not offered, X25519
key_share only.

Limits: pin is the anchor only — no root store, revocation,
certificate transparency, or policy; no ChaCha, no AES-128;
TLS 1.3 only. Integrator fold/patch and quiet, chain, TLS, web
reruns owed; tls-check FAIL on load, unexplained.

### Not claimed

Production readiness, daily-driver status, seL4 replaced,
bare-metal speed advantage, formal refinement proof, cross-release
clean pass, TLS revocation or certificate transparency,
ChaCha / AES-128 / X25519, CSPRNG NIST validation, Secure Boot
production keys, public build stability, external contribution
readiness.

</details>

## Architecture

Human consent, a declarative recipe, and a resolver over the
capability graph, coordinated through session capabilities, with
promotion and rollback retained.

<img src="assets/dashboard-graph.svg" alt="ACE capability graph — human, recipe, resolver, registry, modules, resources, decision, protection domains" width="100%" />

<img src="assets/dashboard-components.svg" alt="ACE components grid — core, services, userland, boot and drivers" width="100%" />

<details>
<summary><strong>Detail — control plane, Blood, and kernel</strong></summary>

<br />

ASI control-plane sessions: `ace.registry` · `ace.modules` ·
`ace.resources` · `ace.decision`. Authority is holding a session
capability, no tokens. Resolver: hard filters first, then
scoring. Promotion: registry default-binding flip plus session
drain, rollback retained, lineage hash-chained. Consent is a
capability held by a human principal. Graph explain, continuity,
resonance, inertia, and noetic drift are human-gated.

Modules compile ahead of time. Manifests declare needs,
artifact-bound attestation applies, install runs through the core
manifest gate, then soak and human promotion. Modules run in
separate protection domains with badged session capabilities,
fuel and arena bounds, healing snapshot restore, and rollback.

**Blood** is the goal language. All ACE logic is Blood. Outside
Blood: seL4 until the Blood kernel replaces it on measured gates,
tiny assembly boot stubs, and C ABI glue with no service logic.

**Kernel.** Ring-0 Blood design: capability tables, attenuation,
badges, endpoint IPC, notifications, fault endpoints, priority
and MCS budgets with donation, TLB shootdown, cap-delete queued
IPC cancellation, device capabilities, IRQ/IOAPIC, ACPI
MADT/DMAR, DMA/IOMMU/MSI, SMP, supervisor restart, widened IPC,
external signed app pack validated fail-closed. Current sizes
and proof state are in [Status](#status); no replacement claim
before the gates are beaten.

Components: core `ace.registry` · `ace.decision` · `ace.modules` ·
`ace.resources` · `ace.human`; services `ace.net` · `ace.fs` ·
`ace.gui` · `ace.audio` · `ace.web`; console, app domains,
editor, package manager, devkit; Blood loader stage2, UEFI app;
AHCI/ATA, e1000, AC97, PS/2, Bochs VBE, HPET, USB UHCI, virtio.

</details>

## ACE formats

**GENE, STEM, DNA, and VEIN are treated the same:** ACE formats
created to be fast and to work hand in hand with Blood. Each is
described by its specification, magic and schema, and how ACE
compiles and uses it. The filename extensions belong to no one:
anyone may use `.gene`, `.stem`, `.dna`, or `.vein` for anything,
with no catalog penalty. The convention is notation, not
prohibition. ACE identifies its formats by content, magic bytes,
and schema, never by extension alone. Approval is needed only to
claim an ACE format, an `ace.*`/`aceblood.*` capability
namespace, or a Bloodline tier.

| Format | Convention | Specification, magic, schema | How ACE compiles and uses it |
|---|---|---|---|
| **GENE** — Graphic Encoded Native Element | `.gene` graphic asset | Magic `GENE`; schema 1 runtime direct, schema 5 distribution lossless, schema 4 lossy explicit-only | Compiles a still graphic element; runtime reads direct tiled RGBA, distribution auto-selects lossless schema 5 |
| **STEM** — Signed Trust Envelope Manifest | `project.stem` project declaration | Magic `STEM`; version 1, signed version 2, fixed-order fields | Compiles the declaration to canonical binary; the registry verifies the claim, a declaration is not a grant |
| **DNA** — Declarative Node Assembly | `.dna` system composition | Magic `DNA1`; version 1 direct, 2 signed, 3 compact, 4 compact signed | Compiles a system recipe to canonical binary; the resolver hard-filters, scores by user weights, and writes `DNA.lock` |
| **VEIN** — Vital Envelope Interchange Notation | `.vein` data envelope | Magic `VEIN`; schemas 1–11 with 4 reserved unused, signed version 2 | Compiles datasets to a canonical binary envelope; ACE reads them zero-copy, data only, never code |

### GENE

Graphic asset codec. Lossless auto-select only (distribution
schema 5, runtime schema 1); lossy schema 4 explicit-only, never
auto-selected, alpha exact by default. Tests **12/12**. Beats
PNG 8/8 on the bench set; no general photo-superiority claim
against WebP, AVIF, or JPEG XL.

### STEM

The Bloodline listing card (`project.stem`): name, repo,
category, license, weight hint, version, public key,
capabilities. VEIN schema 2 is the registry-internal declaration
generated from it.

- **Measured:** binary **76 B**; 10,000-manifest average
  83.6 B vs TOML 210.6 B vs JSON 226.6 B. View parse **103 ns**
  vs JSON 259 ns; batch verify 10,000 in **96 ms** vs 267/641 ms;
  signed verify ~74 µs. Text form is the slow authoring path.
- **Tests 13/13**, lint 0: truncations, bit flips, 2,000
  mutations, and key mismatches fail closed.

### DNA

Recipe for a whole composed system: capabilities, weights,
constraints, versions. Same DNA, same system; `DNA.lock` pins
exact picks. Prototype measured, tests **51/51**; runtime
activation and registry fetching are integration points, not
claimed live.

### VEIN

Blood's data serialization format: canonical binary envelope,
deterministic encoding, bounded fail-closed parsing, zero-copy
decode, own Blood CLI. Data only, never code.

<img src="assets/dashboard-vein.svg" alt="VEIN — Vital Envelope Interchange Notation, Blood data serialization format, schemas 1 2 3 5 6 7 8 9 10 11 with schema 4 rejected, Ed25519 signed version 2, schema 11 compressed catalog 9,556 bytes beating gzip -9 at 11,483, tests 42 of 42, fail closed" width="100%" />

- **Envelope:** magic, version, schema, record count, dictionary,
  schema-shaped records, CRC-32. Same records, same bytes;
  `vein verify` re-encodes byte for byte. Unknown schemas are
  reported, never misread.
- **Schemas** (opt-in past default): **1** catalog, **2**
  registry-internal declaration, **3** shard index, **5** license,
  **6** shard v2 + Bloom, **7** shared-dictionary shard, **8**
  delta, **9** indexed, **10** columnar, **11** compressed.
  **4** reserved unused (0.63% saving, slower decode). Reserved:
  12–63 core, 64–1023 Bloodline, 1024+ experimental; assignments
  open.
- **Form:** distribution/archive/download → schema 11; runtime →
  schema 1; explicit flag overrides; no silent change. Catalog:
  **22,581 B** direct, **9,556 B** distribution.
- **Catalog measured:** 22,581 B vs JSON 72,379 B vs Blood text
  84,482 B. Iterate 26.2–28.1 µs, view 28.0–29.3 µs, encode
  41.4–42.3 µs, JSON decode 65.2–72.6 µs. CRC included. Schema 1
  sha256 `37e904c2…f533`.
- **At 1M records:** predicate count 18–20 ms vs 36–82 ms scan;
  Bloom absent lookup 238–257 µs vs 28–47 ms (false positives
  ~2.4%); shared dictionary −146,665 B; delta 206–308 B vs
  22,581 B full; indexed lazy 63–66 µs; columnar stats ~5×,
  aggregate only.
- **Schema 11:** 9,556 B beats gzip -9 (11,483 B), zstd -19
  (11,358 B), xz -9 (10,816 B). Cost: slower encode/full decode;
  point lookup 1.60–1.62 ms at 1M.
- **Signed v2:** Ed25519, +111 B, sign 166–214 µs, verify
  113–191 µs, tamper fails closed, v1 readers reject. CRC is
  integrity, signature is authenticity, embedded key is a claim
  until pinned. Repo-control proof before first pin, no
  trust-on-first-use; revocation by registry tombstone. No
  production keys.
- **Arrow IPC at 1M:** VEIN load-to-first-record 61–98 µs vs
  1,618–1,816 µs and encode 88–89 ms vs 125 ms. Validated load
  26.7–27.6 ms buys CRC + structural/UTF-8 validation Arrow does
  not do. Sort result is digit-key schema, not generic.
- **Rule:** schema additions ship only on measured improvement,
  else rejected with numbers. Tests **42/42**, lint 0, 32,000 mutated
  inputs rejected.
- **Limits:** schema 11 wins size, pays encode/decode; schema 1
  stays default. Access policy and reserved assignments open.

## The Bloodline

A **registry, not a merge**. Projects stay in their own repos,
listed like apps in a store. The listing card is the
[STEM](#stem) declaration, `project.stem`, in the project's own
repo. A declaration is a claim, not a grant.

<img src="assets/dashboard-bloodline.svg" alt="The Bloodline registry live — 549 Listed projects, 422 with GitHub link, 126 no link captured, 1 other link, sync every six hours, STEM binary 76 bytes, view parse 103 ns, tests 13 of 13, never merged" width="100%" />

- **Catalog live:** **549** entries, all **Listed**; **422** with a
  GitHub link, **126** no link captured, **1** other link. Sync
  runs every six hours; verified finds with real `.blood` files
  enter at Listed. Catalog ships as Markdown, Blood source, and a
  VEIN envelope. Tiers: Listed (discovery only, never pulled by
  default), Declared (STEM + repo-control proof), Licensed and
  Core (registry approval). Openness signals alone assign no tier.
- **Pull model:** graph pulls by tier, category, and user weights;
  code fetched from the project's repo at use time, never
  absorbed. Unlicensed listed but not pullable; GPL stays in its
  lane; removal is deleting `project.stem`.
- **Limits:** catalog live, pull tiers above Listed not yet
  populated. Publisher trust and production signing custody
  still being built; 126 entries have no link captured, unknown.

## Principles

<img src="assets/dashboard-principles.svg" alt="ACE principles — no bleed, consent, measured, rollback, unearned, fail closed, small" width="100%" />

1. **No bleed.** Authority does not leak between domains. Holding
   the capability is the permission, nothing ambient.
2. **Consent is architecture.** A human principal gates promotion
   and new ontology.
3. **Measured or not claimed.** Numbers with their test
   conditions, or silence.
4. **Rollback is a feature of change.** Every promotion retains
   its way back; lineage is hash-chained.
5. **Nothing inherited unearned.** seL4 stays only until beaten
   on gates.
6. **Fail closed.** Wrong TLS pin, missing entropy, unsigned
   pack: stop, do not degrade quietly.
7. **Small on purpose.** A kernel in tens of kilobytes, a system
   one person can hold in their head.

Signing is domain-separated: package signing uses
`ACE-PKG-WOTS-SK`, app-pack signing uses `ACE-PACK-WOTS-SK`; same
seed, different roots, cross-signatures fail both ways. Limits:
the integrator rebuild still needs to fold in the new pack and
kernel trust root, no production seed exists yet, and distinct
seeds for package and pack signing are still recommended. No
CSPRNG NIST validation, no production Secure Boot keys. TLS and
console fail-closed state are in [Status](#status). Reporting:
[SECURITY.md](SECURITY.md).

## Demo

A boot-to-GUI capture is in preparation. Until it lands, Status
and the measurements above are the record.

<img src="assets/demo-placeholder.svg" alt="ACE demo preview coming soon" width="100%" />

## Roadmap

Current state only. Detail and limits for each item are in the
section named; nothing planned is presented as done.

<img src="assets/dashboard-roadmap.svg" alt="ACE roadmap — landed including VEIN schemas 1 to 11 with schema 4 rejected and Bloodline catalog live with 549 Listed projects, proven in isolation, Swarm19 integrator fold done not certified, TLS chain trust merged with tls-check fail, and planned items" width="100%" />

| Item | State |
|---|---|
| External hosted images; UEFI app pack file loading; Blood 0.0.30 clean pass | Landed |
| Signed pack custody enforcement; signing domain separation | Landed; no production seed, integrator fold of new pack + kernel trust root owed ([Principles](#principles)) |
| PIC shared runtime; literal bodies; human principal; composition core; literal driver paths; compositor | Proven in isolation or pending fold ([Status](#status)) |
| Refinement gaps L32–L36; Swarm19 integrator fold | Folded, not certified; reruns owed ([Status](#status)) |
| TLS chain trust | Merged, pin anchor only; reruns owed, tls-check load unresolved ([Status](#status)) |
| VEIN | Landed, schemas 1–11 with 4 reserved unused ([ACE formats](#ace-formats)) |
| Bloodline registry | Catalog live, 549 Listed; pull tiers above Listed pending ([The Bloodline](#the-bloodline)) |
| Bare-metal equal-work IPC + latency | Planned |
| Cross-release stability clean pass | Planned |
| Refinement beyond executable lemmas | Planned |
| Production signing keys + revocation | Planned |
| Contribution + release process | Planned |

Running tracks: compositor fold, PIC fold, integrator, human
principal, AC97, USB, virtio, composition, fix-limits.

**Targets.** x86-64 QEMU pc/q35 with UEFI OVMF proven;
VirtualBox proven; bare-metal kit ready; no GPU by design; no
ARM claim.

**Getting started.** Build instructions are internal. A devkit
exists for Blood app template build, test, run, and debug.
Stable public instructions land once repo layout, Blood pin, and
reproducible build are finalized.

**Repository layout.** `README.md` this document · `LICENSE`
Apache 2.0 · `assets/` artwork and dashboard panels · `scripts/`
panel generator + activity refresh · `.github/workflows/` daily
activity refresh · `CONTRIBUTING.md` · `CODE_OF_CONDUCT.md` ·
`SECURITY.md` · `SUPPORT.md` · `CHANGELOG.md`. OS source layout
lands with public build instructions; until then this repo is
the public face: claims, measurements, artwork, process.

## FAQ

<details>
<summary><strong>Is ACE a Linux distribution?</strong></summary>

<br />No. Capability graph, first principles, not a browser fork.

</details>

<details>
<summary><strong>What is Blood?</strong></summary>

<br />The goal language; all ACE logic is Blood. See [Architecture](#architecture) and [Status](#status).

</details>

<details>
<summary><strong>Why is seL4 still there?</strong></summary>

<br />Not beaten yet on measured gates. See [Status](#status).

</details>

<details>
<summary><strong>Can I install ACE today?</strong></summary>

<br />Not as a daily driver. Candidate boots QEMU and VirtualBox; public build instructions pending. See [Roadmap](#roadmap).

</details>

<details>
<summary><strong>Sub-millisecond?</strong></summary>

<br />In VirtualBox and emulation, as measured in [Status](#status). Bare metal owed, not claimed.

</details>

<details>
<summary><strong>Open source?</strong></summary>

<br />Yes, Apache License 2.0. See [LICENSE](LICENSE).

</details>

<details>
<summary><strong>What is VEIN?</strong></summary>

<br />Blood's data serialization format. See [ACE formats](#ace-formats).

</details>

<details>
<summary><strong>How does a project join the Bloodline?</strong></summary>

<br />It does not merge; it ships `project.stem` in its own repo. Catalog is live at Listed tier. See [The Bloodline](#the-bloodline).

</details>

<details>
<summary><strong>Contribute?</strong></summary>

<br />Not fully open yet. Scrutiny welcome now. See [CONTRIBUTING.md](CONTRIBUTING.md).

</details>

## Contributing

[Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) ·
[Security](SECURITY.md) · [Support](SUPPORT.md) · [Changelog](CHANGELOG.md)

Early? [Sign the guestbook →](https://github.com/Squ1zM0/ACE/issues/new?title=Guestbook%3A%20I%20was%20here%20early&body=Name%20or%20handle%3A%0A%0AWhat%20I%20build%20with%20AI%3A%0A%0AOne%20thing%20ACE%20should%20never%20compromise%3A&labels=guestbook)

## License

Open source under the **Apache License 2.0**. See [LICENSE](LICENSE).

---

<div align="center">

<img src="assets/ace-approved-2.jpg" alt="ACE droplet" width="72" />

**ACE** · All ACE logic is Blood · *It's coming.*

</div>
