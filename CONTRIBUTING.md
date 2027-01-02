# Contributing to ACE

**ACE — Adaptive Computational Environment**

Thank you for your interest. ACE is open source under the Apache License 2.0, but external code contributions are **not fully open yet**.

That is deliberate, not an oversight. ACE is an AI-native adaptive operating system built around a capability graph, declarative recipes, and the Blood language. Authority, consent, lineage, and rollback are part of the architecture. Opening the code to drive-by changes before review gates, a stable public build, and contribution process are finalized would risk the exact regressions this project refuses to accept.

## What is welcome now

The most useful contribution at this stage is scrutiny.

- **Read what is published.** Check the claims in the README against what is actually stated. ACE states its limits plainly; if a claim does not hold, or a limit is missing, say so.
- **Test what is claimed.** Where a claim is measurable, measure it. Report the method, the environment, and the result, not just a conclusion.
- **Raise what does not hold.** Open an issue for a factual error, an unclear claim, a broken link, or a gap between what is claimed and what is proven. Specific beats general: quote the line, state what you found, and show your evidence.
- **Sign the guestbook.** If you are early and want to be counted, sign the guestbook linked from the README. A maintainer reads every entry before anything is quoted or pinned.

Questions, corrections, and well-evidenced disagreement are welcome. Opinions and disagreement are never a violation of the [Code of Conduct](CODE_OF_CONDUCT.md).

## What is not open yet

- **Unsolicited pull requests.** Code, documentation, and asset changes from outside contributors are not being accepted yet. A pull request opened now may be closed without merge, not as a judgment on its quality, but because the review process for it does not exist yet.
- **Build and release process.** Build instructions are internal at this stage. Stable public instructions land once repo layout, the Blood pin, and a reproducible build are finalized.
- **Roadmap commitments.** The roadmap in the README is directional. Nothing there is a promise of date or scope.

If you have a change you believe ACE needs, open an issue describing the problem and your proposed approach first. That conversation is welcome now, even though the merge path is not.

## When contributions open

Contributions will open when the following are in place:

1. A code of conduct and security policy (see [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) and [SECURITY.md](SECURITY.md)).
2. Review gates: every change verified, no regressions, claims measured before they are stated.
3. A stable public build and documented contribution process.

This file will be updated with concrete instructions at that point: how to build, how to test, what a good pull request looks like, and how review works.

## Ground rules that will apply

These hold now and will hold when contributions open:

- **No regressions.** A change that breaks a proven claim does not land, however good the intent.
- **Measured claims only.** Performance, size, and security claims require evidence. Direction is stated as direction; proof is stated as proof.
- **Honest limits.** If something is not production-ready, not proven on bare metal, or not formally verified, the documentation says so.
- **All ACE logic is Blood.** Contributions that add service logic outside Blood will not fit the architecture.
- **Consent and capability first.** Changes that weaken the consent or capability model need explicit justification and maintainer approval.

## License

By contributing to ACE, when contributions open, you agree that your contributions will be licensed under the Apache License 2.0, the same license that covers the project. See [LICENSE](LICENSE).

## Security issues

Do not open a public issue for a security vulnerability. Follow [SECURITY.md](SECURITY.md) instead.
