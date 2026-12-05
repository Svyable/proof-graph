#!/usr/bin/env bash
set -euo pipefail
# Run only on a disposable Linux worker. The dependency preparation stage
# trusts pinned Mathlib and its dependency closure. External proof modules
# execute only after entering the network-disabled, credential-free namespace.
repo=$(cd "$(dirname "$0")/.." && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
git clone --no-checkout https://github.com/hongjin-he/erdos-lean "$work/source"
git -C "$work/source" checkout --detach b932841ff3d80f369a5a9308b6b3e88a78dd37ee
mkdir "$work/project"
project="$work/project"
cat > "$project/lean-toolchain" <<'EOF'
leanprover/lean4:v4.35.0-rc2
EOF
cat > "$project/lakefile.toml" <<'EOF'
name = "ProofGraphReplay514"
version = "0.1.0"
defaultTargets = ["ErdosLean"]
[leanOptions]
relaxedAutoImplicit = false
maxSynthPendingDepth = 3
[[require]]
name = "mathlib"
git = "https://github.com/leanprover-community/mathlib4"
rev = "065356127b1dc0016f66b7283ce0ce2c4055aa55"
[[lean_lib]]
name = "ErdosLean"
EOF
cd "$project"
elan toolchain install "$(cat lean-toolchain)"
lake update
# Check the entire pinned dependency closure before acquiring cache artifacts.
python "$repo/scripts/stage_514.py" "$work/source" "$project"
# Remove untrusted source files before executing the networked cache utility.
# The pinned dependency project is trusted for cache preparation; no external
# theorem modules are present in this phase.
mv ErdosLean Candidate.lean SourceAudit.lean "$work/"
lake exe cache get
mv "$work/ErdosLean" "$work/Candidate.lean" "$work/SourceAudit.lean" .
prefix=$(lean --print-prefix)
# No host home, repository token, external network, or host writable mounts.
# Preserve the exact installed toolchain and dependency paths for Lake.
sandbox=(bwrap --unshare-all --die-with-parent --new-session --clearenv
  --ro-bind /usr /usr --ro-bind /lib /lib
  --ro-bind /lib64 /lib64 --ro-bind /bin /bin
  --ro-bind "$prefix" "$prefix" --bind "$project" "$project"
  --proc /proc --dev /dev --tmpfs /tmp
  --setenv PATH "$prefix/bin:/usr/bin:/bin"
  --setenv HOME /tmp --setenv LANG C.UTF-8
  --chdir "$project")
(
  ulimit -n 512
  ulimit -t 1800
  timeout 35m "${sandbox[@]}" "$prefix/bin/lake" build ErdosLean.Erdos514.Main
  timeout 5m "${sandbox[@]}" "$prefix/bin/lake" env lean SourceAudit.lean
) > "$work/source.log" 2>&1 || { cat "$work/source.log"; exit 1; }
cat "$work/source.log"
cd "$repo"
python -m proofgraph.audit "$work/source.log" Erdos514.erdos_514
# A source audit is not independent kernel verification. Keep candidate
# composition separate, and do not certify the original upstream target.
timeout 5m "${sandbox[@]}" "$prefix/bin/lake" env lean Candidate.lean > "$work/candidate.log" 2>&1 || { cat "$work/candidate.log"; exit 1; }
cat "$work/candidate.log"
python -m proofgraph.audit "$work/candidate.log" ProofGraphCase514.candidate
echo "Diagnostic replay only; independent kernel and upstream statement gates remain."
