# Contributing to Nagaport

This is an experimental Minecraft 1.12.2 mod port. Contributions that improve compatibility, reproducibility, documentation, or tests are welcome. Work in the active `ntm-port-1.12.2/` directory; preserve the upstream reference snapshot.

## Report an issue

Include the commit or mod build, Java and Forge versions, installed mod versions, client or server environment, steps to reproduce, and expected versus actual behavior. If useful, attach a short, redacted log or screenshot. Do not attach account credentials, private paths, full worlds, or unrelated session logs. Please distinguish verified defects from hypotheses and untested behavior.

## Submit a patch

1. Use a focused branch and explain the original issue and intended behavior.
2. Follow the [build guide](ntm-port-1.12.2/README.md).
3. Test the affected behavior in a disposable instance. Report build/test results and any cases not verified.
4. Keep generated files, caches, personal agent settings, and redistributable third-party binaries out of new changes. Do not modify the upstream snapshot or remove copyright or license notices.
5. Prefer small reviewable pull requests; avoid unrelated formatting or refactoring.

See the [original upstream contribution guidelines](ntm-original-pristine/CONTRIBUTING.md) for upstream-specific conventions. A successful build alone is not a release qualification.
