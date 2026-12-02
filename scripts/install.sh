#!/bin/sh
set -eu

usage() {
    echo "Usage: sh scripts/install.sh SKILLS_DIRECTORY [lstack|tech-refine-skill-creator]" >&2
    exit 2
}
[ "$#" -ge 1 ] && [ "$#" -le 2 ] || usage
skill=${2:-lstack}
case $skill in lstack|tech-refine-skill-creator) ;; *) usage ;; esac
destination=$1
case $destination in ''|--compat) usage ;; esac
root=$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)
mkdir -p -- "$destination"
destination=$(CDPATH='' cd -- "$destination" && pwd)
target=$destination/$skill

lock=$destination/.$skill-install.lock
if ! mkdir -- "$lock"; then
    echo "Cannot acquire install lock: $lock (see verification guide)" >&2
    exit 1
fi

publishing=false
committed=false
cleanup() {
    status=$?
    trap - EXIT
    trap '' HUP INT TERM
    if "$publishing" && ! "$committed"; then
        if [ ! -e "$lock/$skill" ]; then
            rm -rf -- "$target" || status=1
        fi
    fi
    rm -rf -- "$lock" || status=1
    exit "$status"
}
trap cleanup EXIT
trap 'exit 1' HUP INT TERM

if [ -e "$target" ] || [ -L "$target" ]; then
    echo "Existing entry: $target (see migration guide)" >&2
    exit 1
fi
cp -R "$root/skills/$skill" "$lock/$skill"

publishing=true
mv -- "$lock/$skill" "$target"
committed=true
echo "Installed $target/SKILL.md"
