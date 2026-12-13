# Nagaport — Forge 1.12.2 development guide

The active source tree for the experimental NTM: Space port. See the [project overview](../README.md) for status, scope and upstream attribution. The [original README](../ntm-original-pristine/README.md) is preserved separately.

## Toolchain

| Component | Version |
| --- | --- |
| Minecraft | 1.12.2 |
| Java | JDK 8 (Temurin 8 used in development) |
| Forge development dependency | 14.23.5.2768 |
| Gradle wrapper | 4.10.3 |
| ForgeGradle | 2.3-SNAPSHOT |
| MCP mappings | stable_39 |
| CodeChickenLib | 1.12.2-3.2.3.358 |
| JEI | 4.12.0.216 |
| Port | 1.12.2-port.0.1.0 |

Java 8 is required for this legacy build chain. A modern Java version is not a drop-in replacement. The build downloads legacy dependencies; a working network connection and repositories that still serve the pinned artifacts are required for an initial setup.

## Build from source

1. Clone the repository and enter `ntm-port-1.12.2`.
2. Install a JDK 8, Python 3, and Git. Verify `java -version` uses Java 8.
3. Obtain the authentic Applied Energistics 2 release JAR `appliedenergistics2-rv6-stable-7.jar` for Minecraft 1.12.2 from the [upstream AE2 project](https://github.com/AppliedEnergistics/Applied-Energistics-2). Do not substitute a different version or upload the dependency to this repository. The installer verifies the expected SHA-256, archive integrity and version metadata.
4. Install the local development dependency:

   ```sh
   python porting/install-ae2-dependency.py /path/to/appliedenergistics2-rv6-stable-7.jar
   ```

5. If Gradle cannot resolve the old MCP artifacts, download the [official stable_39 ZIP](https://maven.minecraftforge.net/de/oceanlabs/mcp/mcp_stable/39-1.12/mcp_stable-39-1.12.zip) and [1.12.2 SRG ZIP](https://maven.minecraftforge.net/de/oceanlabs/mcp/mcp/1.12.2/mcp-1.12.2-srg.zip), then install them in the ignored local Maven repository. The installer verifies each pinned SHA-256 and archive contents.

   ```sh
   python porting/install-mcp-mappings.py /path/to/mcp_stable-39-1.12.zip --srg /path/to/mcp-1.12.2-srg.zip
   ```

6. Run the wrapper from this directory. On Windows PowerShell:

   ```powershell
   .\gradlew.bat build --console=plain
   ```

   On Linux/macOS (using a compatible Java 8 installation):

   ```sh
   bash gradlew build --console=plain
   ```

7. The packaged mod, if the build succeeds, is under `build/libs/`. Use the reobfuscated mod JAR, not a development or sources JAR. For local testing, use a separate Forge 1.12.2 instance and a disposable world. Keep the original mod and the port in separate instances.

`--offline` is appropriate only after the required Gradle artifacts have been cached. ForgeGradle 2.3 is a legacy snapshot dependency; an unavailable repository or missing cache is an environment failure, not evidence that the game source compiles or fails to compile. See [the historical scaffold guide](PORTING-1.12.2.md) for the reason the older Forge userdev version is pinned.

## Development and verification

- Prefer focused patches that preserve the existing 1.12.2 compatibility layer.
- Verify changes in a disposable client and, for shared logic, on a dedicated test server; check optional integrations with and without the relevant mod installed.
- Record the commit, toolchain, exact reproduction steps, expected and actual behavior, and whether the result was actually observed.
- The historical records in `porting/` document earlier milestones. They do not prove that the current commit is stable or that every feature has been exercised.
- See the [contribution guide](../CONTRIBUTING.md) for reporting and submitting work.

The inherited upstream license texts are preserved in [LICENSE](LICENSE) and [LICENSE.LESSER](LICENSE.LESSER). See the [upstream snapshot](../ntm-original-pristine/README.md) for original credits and links.
