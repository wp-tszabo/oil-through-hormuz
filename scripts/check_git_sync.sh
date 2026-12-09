#!/usr/bin/env bash
#
# check_git_sync.sh — fail loudly if HEAD, local main, and origin/main have
# diverged.
#
# Why this exists (company-memory/critical-issues-log.md, 2026-12-07 90th
# cycle and 2026-12-09 92nd cycle; queued in backlog.md since the 87th
# cycle): at least six times a CEO cycle's container has started on a
# detached HEAD that was ahead of both local `main` and `origin/main`,
# meaning a prior cycle committed real work (daily refreshes, memory-log
# updates, even a PR merge) that never reached `origin/main` because the
# container ended before anyone fast-forwarded and pushed it. Twice (90th,
# 92nd cycles) this carried real unpushed commits that would have been
# silently lost had a future cycle run a destructive `git checkout`/`reset`
# instead of noticing and fast-forwarding by hand.
#
# This script is READ-ONLY / ADVISORY ONLY. It fetches `origin/main` and
# compares three refs — HEAD, local `main`, `origin/main` — and prints an
# unambiguous PASS/FAIL plus a recommended next action. It never pushes,
# resets, merges, or otherwise mutates any ref. The CEO (human or agent)
# still decides and executes the recovery action.
#
# Usage: run from anywhere inside the repo, no arguments.
#   scripts/check_git_sync.sh
# Exit code: 0 if HEAD == local main == origin/main (PASS).
#            1 if they differ in any way (FAIL) — includes the "ahead",
#              "behind", and "diverged" cases, each with their own
#              recommended action.
#            2 on a usage/environment error (not a git repo, fetch failed,
#              etc.) — distinguished from a FAIL so a caller can tell "the
#              check ran and found a problem" apart from "the check itself
#              could not run."

set -u

die_usage() {
  echo "check_git_sync.sh: $1" >&2
  exit 2
}

# Must be inside a git work tree.
git rev-parse --is-inside-work-tree >/dev/null 2>&1 || \
  die_usage "not inside a git repository"

REPO_ROOT="$(git rev-parse --show-toplevel)"
cd "$REPO_ROOT" || die_usage "could not cd to repo root ($REPO_ROOT)"

echo "check_git_sync: fetching origin main ..."
if ! git fetch origin main >/dev/null 2>&1; then
  die_usage "'git fetch origin main' failed — check network/auth before trusting any comparison below"
fi

HEAD_SHA="$(git rev-parse HEAD 2>/dev/null)" || die_usage "could not resolve HEAD"

if git show-ref --verify --quiet refs/heads/main; then
  MAIN_SHA="$(git rev-parse refs/heads/main)"
else
  die_usage "no local 'main' branch found (refs/heads/main missing)"
fi

if git show-ref --verify --quiet refs/remotes/origin/main; then
  ORIGIN_SHA="$(git rev-parse refs/remotes/origin/main)"
else
  die_usage "no 'origin/main' ref found after fetch (refs/remotes/origin/main missing)"
fi

HEAD_SHORT="$(git rev-parse --short "$HEAD_SHA")"
MAIN_SHORT="$(git rev-parse --short "$MAIN_SHA")"
ORIGIN_SHORT="$(git rev-parse --short "$ORIGIN_SHA")"

echo ""
echo "  HEAD          = $HEAD_SHA ($HEAD_SHORT)"
echo "  local main    = $MAIN_SHA ($MAIN_SHORT)"
echo "  origin/main   = $ORIGIN_SHA ($ORIGIN_SHORT)"
echo ""

if [ "$HEAD_SHA" = "$MAIN_SHA" ] && [ "$MAIN_SHA" = "$ORIGIN_SHA" ]; then
  echo "PASS: HEAD, local main, and origin/main all match ($ORIGIN_SHORT)."
  echo "Recommended action: nothing to do, all three refs match."
  exit 0
fi

echo "FAIL: HEAD, local main, and origin/main do not all match."
echo ""

is_ancestor() {
  # is_ancestor A B => true if A is an ancestor of (or equal to) B
  git merge-base --is-ancestor "$1" "$2"
}

# Describe the HEAD vs origin/main relationship, since that is the pair that
# actually mattered in both real incidents (local main was the stale ref,
# not the problem).
if [ "$HEAD_SHA" = "$ORIGIN_SHA" ] && [ "$MAIN_SHA" != "$ORIGIN_SHA" ]; then
  if is_ancestor "$ORIGIN_SHA" "$MAIN_SHA"; then
    echo "HEAD matches origin/main, but local main is AHEAD of both (local-only commits on main)."
    echo "Recommended action: push local main to origin — 'git push origin main' — after reviewing"
    echo "what those extra commits on local main are; do not discard them."
  elif is_ancestor "$MAIN_SHA" "$ORIGIN_SHA"; then
    echo "HEAD matches origin/main, but local main is BEHIND (stale local branch ref)."
    echo "Recommended action: fast-forward local main to origin/main —"
    echo "  'git checkout main && git merge --ff-only origin/main'"
  else
    echo "HEAD matches origin/main, but local main has DIVERGED from both (unrelated/rewritten history)."
    echo "Recommended action: do NOT fast-forward. Inspect 'git log main..origin/main' and"
    echo "'git log origin/main..main' by hand before deciding how to reconcile."
  fi
elif is_ancestor "$ORIGIN_SHA" "$HEAD_SHA" && [ "$MAIN_SHA" = "$ORIGIN_SHA" ]; then
  echo "HEAD is AHEAD of both local main and origin/main (the known recurring pattern:"
  echo "a prior cycle committed work on a detached HEAD that was never pushed)."
  echo "Recommended action: fast-forward main to HEAD and push —"
  echo "  'git checkout main && git merge --ff-only $HEAD_SHORT && git push origin main'"
  echo "Verify first with 'git log origin/main..HEAD' that this is a clean, non-destructive"
  echo "fast-forward (no commits would be lost either direction) before pushing."
elif is_ancestor "$HEAD_SHA" "$ORIGIN_SHA" && [ "$MAIN_SHA" = "$HEAD_SHA" ]; then
  echo "HEAD and local main match each other but are BEHIND origin/main."
  echo "Recommended action: fast-forward local main (and HEAD, if detached) up to origin/main —"
  echo "  'git checkout main && git merge --ff-only origin/main'"
else
  echo "Refs do not fit a simple ahead/behind pattern — treat this as a possible DIVERGENCE."
  echo "Recommended action: do NOT fast-forward, reset, or force-push anything automatically."
  echo "Inspect by hand: 'git log HEAD..origin/main', 'git log origin/main..HEAD',"
  echo "'git log main..origin/main', 'git log origin/main..main' to see what each ref has that"
  echo "the others don't, then decide the reconciliation (merge, rebase, or explicit discard)"
  echo "deliberately rather than via this script."
fi

echo ""
echo "This check is read-only: it fetched origin/main but made no other change."
echo "It does not push, reset, merge, or force anything — that decision and action are yours."
exit 1
