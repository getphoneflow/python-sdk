#!/usr/bin/env bash
set -euo pipefail

current="$(uv version --short)"
changelog="$(grep -m1 -oE '^## [0-9]+\.[0-9]+\.[0-9]+' CHANGELOG.md | cut -c4-)"

echo "Current version: $current"
PS3="Pick the new version: "
select version in \
  "$(uv version --bump patch --dry-run --short)" \
  "$(uv version --bump minor --dry-run --short)" \
  "$(uv version --bump major --dry-run --short)"; do
  [ -n "$version" ] && break
done

if [ "$version" != "$changelog" ]; then
  echo "CHANGELOG.md has no entry for $version (latest is $changelog)." >&2
  exit 1
fi

read -rp "Release v$version? [y/N] " confirm
[ "$confirm" = "y" ] || exit 1

uv version --no-sync "$version"
git commit --all --message "chore: release v$version"
git tag "v$version"
git push
git push origin "v$version"
