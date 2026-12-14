#!/usr/bin/env bash
set -euo pipefail
kit="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
root="${1:-$PWD/external/filmmaking}"
mkdir -p -- "$root"
root="$(cd -- "$root" && pwd)"
failed=0
while IFS=$'\t' read -r name repo sha license; do
  target="$root/$name"
  url="https://github.com/$repo.git"
  if [[ -e "$target" ]]; then
    if [[ -d "$target/.git" ]] && [[ "$(git -C "$target" remote get-url origin 2>/dev/null)" == "$url" ]] && [[ "$(git -C "$target" rev-parse HEAD 2>/dev/null)" == "$sha" ]]; then
      printf 'Already at pinned commit: %s\n' "$name"
    else
      printf 'SKIP: existing path not at expected origin/commit: %s\n' "$target" >&2; failed=1
    fi
    continue
  fi
  tmp="$(mktemp -d "$root/.${name}.XXXXXX")"
  if git -C "$tmp" init -q && git -C "$tmp" remote add origin "$url" && git -C "$tmp" -c protocol.file.allow=never -c core.hooksPath=/dev/null fetch --depth=1 origin "$sha" && git -C "$tmp" -c core.hooksPath=/dev/null checkout --detach FETCH_HEAD && [[ "$(git -C "$tmp" rev-parse HEAD)" == "$sha" ]]; then
    mv -- "$tmp" "$target"; printf 'VERIFIED %s %s\n' "$name" "$sha"
  else
    printf 'FAILED %s; partial checkout retained at %s\n' "$name" "$tmp" >&2; failed=1
  fi
done < "$kit/repos.tsv"
exit "$failed"
