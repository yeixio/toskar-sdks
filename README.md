# Toskar SDKs

Official packages for building on [Toskar](https://toskar.ai): local AI that runs across your own computers, with one API for chat, models, knowledge, automations, files, and events.

| Language | Package | Folder | Status |
| --- | --- | --- | --- |
| TypeScript and JavaScript | `toskar` on npm | [typescript/](typescript) | Preview |
| Python | `toskar` on PyPI | [python/](python) | Preview |
| Go | `github.com/yeixio/toskar-sdks/go` | [go/](go) | Preview |
| Swift | `https://github.com/yeixio/toskar-sdks`, product `Toskar` | [swift/](swift) | Preview |
| Kotlin and Java | `ai.toskar:toskar` on Maven Central | [kotlin/](kotlin) | Preview |
| C# and .NET | `Toskar` on NuGet | [dotnet/](dotnet) | Preview |
| Rust | `toskar` on crates.io | [rust/](rust) | Preview |

Docs: [toskar.ai/developers](https://toskar.ai/developers), and the [reference](reference/README.md) for every class and function.

## How they're made

Each SDK is generated from Toskar Core's API spec, [`api/openapi.yaml`](https://github.com/yeixio/toskar-core/blob/main/api/openapi.yaml), with a small hand-written layer for what generators do badly: streaming chat and the events stream, typed errors, retries, and timeouts.

- **The spec stays honest.** Core's tests check every response they see against it, and every named schema against the Go type it stands for. A route can't fall out of the spec.
- **[`spec/`](spec)** is the copy the SDKs are generated from. `SOURCE` names the core release or commit, and `errors.json` holds the stable error codes. `openapi.sdk.json` is the spec with each enum's values moved into its description: the client contract may add values in a minor version, and an SDK must accept a value it doesn't know yet.
- **The snippets work.** CI type-checks every code snippet in the READMEs against its SDK (Swift's on a Mac, Kotlin and Java's with Gradle, C#'s with the .NET SDK, Rust's with cargo), and runs the ones marked `<!-- snippet: run -->` against a throwaway Core (`scripts/check_snippets.py`). Toskar Core's examples run with each change too.
- **`scripts/sync-spec.sh <core tag>`** syncs it. The `sync` workflow does that each day and opens a pull request when Core has a newer release.

## Versions

Releases: [RELEASING.md](RELEASING.md). One tag publishes every SDK at one version.

Each SDK release names the client contract it was built for (`CONTRACT_VERSION`, now 1.147) and sends it as `Toskar-Client-Contract`. Toskar Core answers `426 CONTRACT_MISMATCH` to a client built for another major version. A Core with an older minor version may lack newer routes and fields.

## Encryption that outlasts quantum computers

Toskar Core offers **X25519MLKEM768** on every HTTPS connection: a key exchange a future quantum computer can't undo, so traffic recorded today stays private. An SDK uses it when the system it runs on has it. Otherwise the connection still works, with X25519 alone.

| SDK | Has it |
| --- | --- |
| Rust | Always, for a paired device |
| Go | Always, unless your own `tls.Config` sets `CurvePreferences` |
| TypeScript, paired (`toskar/node`) | Node 24 or later, or any Node with OpenSSL 3.5, and Electron |
| Python | A Python with OpenSSL 3.5 or later (`ssl.OPENSSL_VERSION`) |
| Swift | iOS 26, macOS 26, and later |
| Kotlin and Java | Java 27 or later. On Android and older Java, [add Conscrypt](kotlin/README.md#encryption-that-outlasts-quantum-computers) |
| .NET | Linux with OpenSSL 3.5 or later. Windows 11 has it turned off in its settings |

More in Core's [post-quantum page](https://github.com/yeixio/toskar-core/blob/main/docs/post-quantum.md).

## Support Toskar

The Toskar SDKs are free and open source. If they're useful to you, you can [donate to Toskar](https://yeix.io/donate/toskar), once or monthly, by card. Donations pay for its development. Nothing is held back for donors.

[![Donate to Toskar](https://img.shields.io/badge/Donate-Support_Toskar-ff6a55?style=for-the-badge&logo=stripe&logoColor=white)](https://yeix.io/donate/toskar)

## License

Apache 2.0. Toskar Core itself is AGPL-3.0; these client packages are Apache 2.0 so you can use them in any app.
