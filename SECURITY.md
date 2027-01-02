# Security Policy

**ACE — Adaptive Computational Environment**

ACE is a small system built from first principles, where authority, consent, lineage, and rollback are part of the architecture. This policy explains how to report a security issue and, just as importantly, what ACE does and does not claim today.

## Reporting a vulnerability

**Do not open a public issue, pull request, or discussion for a security vulnerability. Do not publish exploit details publicly.**

Report privately through GitHub:

1. **Preferred:** use GitHub's private vulnerability reporting for this repository (the **Security** tab, then **Report a vulnerability**), if it is enabled.
2. **Otherwise:** open a private issue or contact a maintainer privately through their GitHub profile, marked as a security report, and wait for a private channel before sharing exploit details.

Include, as far as you can:

- What the issue is and which component it affects.
- The conditions required to trigger it.
- A minimal proof of concept, shared only through the private channel.
- The impact you believe it has, stated plainly.

A maintainer will acknowledge the report, assess it against ACE's stated claims and limits, and coordinate a fix and disclosure timeline with you. Please give the project a reasonable window to respond before any public disclosure. Credit will be given to reporters who want it, once a fix or a clear determination is ready.

If you are unsure whether something is a security issue, report it privately anyway. A mistaken private report costs nothing; a public exploit disclosure cannot be taken back.

## The security model

ACE's model is **consent and capability**, not tokens and ambient authority.

- **Authority is a held capability.** Holding a session capability is the authority. There are no bearer tokens to leak, replay, or forge in the model as designed.
- **Capabilities are attenuated and badged.** Modules run in separate protection domains with badged session capabilities, fuel and arena bounds, and fault endpoints. A module holds only what it was granted, narrowed to its task.
- **Consent is a capability.** A human principal gates new ontology and promotion. Persisted consent is part of the system, not a dialog bolted on afterward.
- **Promotion is reversible.** Promotion is a registry default-binding flip plus session drain, with rollback retained and lineage hash-chained. A bad promotion can be undone; its history cannot be quietly rewritten.
- **Install is gated.** Modules compile ahead of time, manifests declare needs, artifact-bound attestation applies, install runs through the core manifest gate, then soak and human promotion.
- **Fail closed where proven.** Examples proven to date include TLS 1.3 pin verification (a wrong pin fails closed), a CSPRNG seeded from RDRAND and virtio-rng that fails closed, and an external signed app pack validated fail-closed.

## Honest limits

ACE is **not production-ready** and does not claim to be. Security-relevant limits, stated plainly:

- **Not a production daily-driver operating system.** Do not run ACE as your primary system, and do not entrust it with data or workloads that require production security guarantees.
- **No formal refinement proof yet.** Executable lemmas and measured gates exist; a full formal proof of the kernel or system does not.
- **The Blood kernel has not replaced seL4.** seL4 stays until the Blood kernel beats it on measured gates. Kernel size and emulation IPC numbers are direction, measured honestly, not equal-function or bare-metal claims.
- **TLS chain trust is merged, with limits.** RSA, AES-GCM, and P-384 chain verification is in and fails closed, but the pin remains the anchor only: no revocation or certificate transparency is in scope, TLS 1.3 only, a quiet regression rerun is owed, and tls-check currently reports FAIL on load, unexplained.
- **CSPRNG is not NIST-validated.** It fails closed on its proven sources; it carries no certification.
- **Secure Boot uses enrollment keys, not production keys.** Production signing keys, custody, and revocation are planned, not in place.
- **Public build stability is not claimed.** Build instructions are internal; there is no stable public build to audit end to end yet.
- **Bare-metal security is not proven.** Proven targets are virtualized (QEMU pc/q35 with UEFI OVMF, and VirtualBox earlier). Bare metal is kit-ready, not proven.

A report that ACE lacks a property it explicitly does not claim is still welcome as a roadmap discussion, but it will be treated as a known limit, not a vulnerability. A report that ACE fails a property it **does** claim, for example a capability that can be forged, consent that can be bypassed, a wrong TLS pin that does not fail closed, or rollback that does not restore, is exactly what this policy exists for.

## Supported versions

ACE has no production releases yet. Security fixes, when they land, land on the main development line. There are no supported release branches to backport to at this stage. This section will be updated when versioned releases begin.

## Safe harbor

Good-faith security research reported through the private channel above is welcome. Do not access, modify, or exfiltrate data that is not yours, do not degrade service for others, and do not publish exploit details before coordinated disclosure. Within those bounds, the project will not pursue action against a reporter for finding and privately reporting a flaw.
