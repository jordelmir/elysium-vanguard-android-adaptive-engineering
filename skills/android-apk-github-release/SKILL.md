---
name: android-apk-github-release
description: Publish a user-authorized Android APK as a verifiable GitHub Release. Use whenever the user asks to upload, share, tag, or make an APK available from a repository, and whenever a release is visible but the wrong release is marked latest.
---

# Android APK GitHub Release

Publish only the exact APK the user authorized. Keep APKs and game payloads out of Git history; attach approved build artifacts to a GitHub Release instead.

## Workflow

1. **Resolve the target.** Confirm the local repository remote, GitHub owner/repository, intended tag, title, and artifact path from the current request and repository evidence. Check whether the tag or release already exists before creating anything.
2. **Inspect repository state.** Run `git status --short` and preserve unrelated user changes. Do not stage, commit, or push repository files when the request is only to publish an asset.
3. **Verify the artifact.** Confirm the APK is a regular, non-empty file. Read package name, version, ABI, and signing certificate with Android build tools when available. Record `shasum -a 256` and file size. Compare against any provenance or build manifest. Do not label an APK as tested unless that exact hash was installed and exercised.
4. **Audit release contents.** Include only user-authorized distributable files: APK, SHA-256 manifest, release notes, source patch or source link, build provenance, and applicable third-party notices. Exclude game data, ROMs, executables, saves, account data, private signing keys, local logs, personal screenshots, and private driver files.
5. **Create the release.** Use `gh release create <tag> <assets...> --repo <owner/repo> --title <title> --notes-file <file>`. Pin the intended target commit when creating a new tag. Preserve multiline notes in a file rather than shell-escaping them inline.
6. **Choose the visibility deliberately.** GitHub’s “Latest” marker is assigned to the newest non-draft, non-prerelease release. If the user wants the APK shown as the current latest release, do not pass `--prerelease`; use “experimental” in the title and notes if needed. Use `--prerelease` only when preview labeling is requested, and explain that it will not be the stable latest release.
7. **Verify the remote.** Read back the release with `gh release view <tag> --repo <owner/repo> --json url,isDraft,isPrerelease,assets,tagName,targetCommitish`. Check the visible release list with `gh release list`. Confirm the uploaded asset name, size, and digest (when GitHub exposes one) against the local file. If a digest is unavailable, download the remote asset to a temporary file and hash it.
8. **Report direct links.** Give the release page and a direct asset URL. State the tag, APK filename, package/version, SHA-256, and whether GitHub marks it `Latest` or `Pre-release`. If a repository page appears stale, provide the direct release link and suggest a refresh; do not infer a failed publication from a cached page.

## Safety and evidence

- Treat `gh` output as publication evidence only after querying the created release and its assets.
- Never publish a binary merely because it exists in a build directory; tie it to the requested app/version and verify its checksum.
- Never replace a release asset under an existing immutable tag without first checking the repository’s current release and preserving the previous artifact.
- Do not claim runtime success from build, installation, launch, or a single menu frame. Label each evidence level separately.
- Leave the release draft unpublished if the user has not authorized public distribution. A direct request to publish publicly authorizes that release.

## Report format

```text
Release: <URL>
Asset: <filename> (<bytes>)
Package/version: <applicationId> / <versionName>
SHA-256: <digest>
GitHub status: Latest | Pre-release | Draft
Runtime evidence: <not tested | installed | launched | observed in scene>
```
