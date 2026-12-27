#!/usr/bin/env bash
set -euo pipefail

if [[ $# != 1 || ! -d $1 ]]; then
    printf 'Usage: %s <publish-directory>\n' "$0" >&2
    exit 2
fi

cd -- "$1"
invalid_paths=$(find . \( -name '*#*' -o -name '*%*' -o -name '*[?]*' \) -print -prune)
if [[ -n $invalid_paths ]]; then
    printf 'Unsafe Netlify publish paths (literal #, %% or ?):\n%s\n' "$invalid_paths" >&2
    exit 1
fi

printf 'Netlify publish path check passed.\n'
