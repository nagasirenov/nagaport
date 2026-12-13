# Nagaport — NTM: Space for Minecraft 1.12.2

Nagaport is an independent source port of **NTM: Space** from Minecraft 1.7.10 to Forge 1.12.2. The goal is to make the original sandbox-game content available on the 1.12.2 modding ecosystem while retaining the original gameplay and visual identity.

## Project status

**Experimental / pre-release (0.1.0).** The port is implemented and has reached successful builds and in-game smoke testing in previous development sessions. A full survival playthrough, regression coverage, and compatibility checks have not been completed. Do not treat the repository as a stable release or load irreplaceable worlds without backups.

The active port contains over 4,000 Java source files. Work includes migration of Forge APIs and registries, item and block metadata, inventory handling, world generation, client rendering and assets, networking, and integrations with the 1.12.2 modding ecosystem. These are porting changes, not a claim of authorship of the upstream mod.

## Where to start

- [Build and development guide](ntm-port-1.12.2/README.md) — Java 8, ForgeGradle and the pinned dependency.
- [Contributing](CONTRIBUTING.md) — issue reports, reviewable patches and verification.
- [Original upstream README](ntm-original-pristine/README.md) — preserved attribution and upstream links.
- [Historical porting scaffold](ntm-port-1.12.2/PORTING-1.12.2.md) and [development notes](ntm-port-1.12.2/porting/CURRENT.md) — historical checkpoints, not current release guarantees.

## Repository layout

| Path | Purpose |
| --- | --- |
| `ntm-port-1.12.2/` | Active Forge 1.12.2 source and Gradle wrapper |
| `ntm-original-pristine/` | Preserved upstream source snapshot for comparison |
| `ntm-port-1.12.2/porting/` | Migration tools and historical verification records |
| `mods1710/` | Historical reference material, not the current build output |

The root also contains optional Entire session-tracking configuration for maintainer workflows. It is not required for building the mod; local session data should not be published to the public repository.

## Next milestones

- Make build verification repeatable on a fresh checkout.
- Expand client and dedicated-server smoke tests using disposable worlds.
- Verify rendering, inventories, world generation, and mod integrations incrementally; document reproducible issues.
- Carry out longer survival regression testing before declaring a stable release.

## Upstream and licensing

Original project: [NTM: Space](https://github.com/JameH2/Hbm-s-Nuclear-Tech-GIT), based on HBM's Nuclear Tech Mod. The preserved source baseline is [upstream commit cf6a396](https://github.com/JameH2/Hbm-s-Nuclear-Tech-GIT/tree/cf6a396d6c3858880c5da39982cce5ebba9582c9). Credit belongs to its original authors and contributors. The preserved upstream snapshot and the active port retain the original [GPL v3](LICENSE) and [LGPL v3](LICENSE.LESSER) license texts. Existing component-specific notices and third-party terms remain applicable; these files do not relicense third-party assets or dependencies. The port is not an official release of the upstream project.
