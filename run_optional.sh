#!/usr/bin/env bash
set -euo pipefail
usage(){ echo 'Usage: bash run_optional.sh ani OUTDIR QUERY.fa REF.fa [...] | pan OUTDIR CLEAN_MODE A.gff B.gff [...]' >&2; exit 2; }
(( $# >= 4 )) || usage
mode=$1
out=$2
shift 2
here=$(cd "$(dirname "$0")" && pwd)
case "$mode" in
ani)
    command -v fastANI >/dev/null || { echo 'Install FastANI first' >&2; exit 1; }
    for file in "$@"; do [[ -s "$file" ]] || usage; done
    query=$1
    shift
    mkdir -- "$out"
    printf '%s\n' "$@" > "$out/refs.txt"
    fastANI -q "$query" --rl "$out/refs.txt" -o "$out/raw.tsv"
    python3 "$here/compare.py" ani "$out/raw.tsv" > "$out/ani.tsv"
    echo 'Check refs.txt for omitted pairs. Missing estimates are not zero.'
    ;;
pan)
    (( $# >= 3 )) || usage
    clean=$1
    shift
    case "$clean" in strict|moderate|sensitive) ;; *) usage ;; esac
    command -v panaroo >/dev/null || { echo 'Install Panaroo first' >&2; exit 1; }
    for file in "$@"; do [[ -s "$file" ]] || usage; done
    mkdir -- "$out"
    panaroo -i "$@" -o "$out/results" --clean-mode "$clean"
    python3 "$here/compare.py" pan "$out/results/gene_presence_absence.Rtab" > "$out/pan.tsv"
    ;;
*) usage ;;
esac
