#!/usr/bin/env bash
# Invoke explicitly from Cloud Codex's Install script (legacy: Setup script).
# This file is not an automatic Cloud configuration file.
set -euo pipefail

e12_root="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
e12_python="${E12_PYTHON:-python3}"
e12_venv="$e12_root/.venv"
e12_check_only=false
e12_with_tex=true

usage() {
    cat <<'EOF'
Usage: bash scripts/setup_codex.sh [--check] [--python-only]

Default: install pinned Python packages in .venv and missing TeX dependencies.
--check: check the existing environment without installing anything.
--python-only: omit TeX installation and checks.
E12_PYTHON: interpreter used to create .venv (default python3; 3.12 recommended).

Run computations with .venv/bin/python. No activation in a later shell is assumed.
This script does not build the paper, run research computations, or change Git.
EOF
}

for e12_arg in "$@"; do
    case "$e12_arg" in
        --check) e12_check_only=true ;;
        --python-only) e12_with_tex=false ;;
        -h|--help) usage; exit 0 ;;
        *) usage >&2; exit 2 ;;
    esac
done

fail() { printf 'e12 setup: %s\n' "$*" >&2; exit 1; }

install_apt_packages() {
    local -a e12_prefix=()
    command -v apt-get >/dev/null || fail "Install these system packages in the environment image: $*"
    if (( EUID != 0 )); then
        command -v sudo >/dev/null && sudo -n true ||
            fail "System packages require root or non-interactive sudo: $*"
        e12_prefix=(sudo -n)
    fi
    "${e12_prefix[@]}" env DEBIAN_FRONTEND=noninteractive apt-get update
    "${e12_prefix[@]}" env DEBIAN_FRONTEND=noninteractive \
        apt-get install -y --no-install-recommends --no-upgrade "$@"
}

check_python() {
    [[ -x "$e12_venv/bin/python" ]] || return 1
    PYTHONDONTWRITEBYTECODE=1 "$e12_venv/bin/python" - "$e12_root/requirements-codex.txt" <<'PY'
import importlib
import importlib.metadata
from pathlib import Path
import sys

if sys.version_info < (3, 11):
    raise SystemExit("Python >= 3.11 is required (3.12 is recommended).")
modules = {"python-flint": "flint", "numpy": "numpy", "sympy": "sympy", "mpmath": "mpmath"}
for line in Path(sys.argv[1]).read_text().splitlines():
    line = line.strip()
    if not line or line.startswith("#"):
        continue
    name, expected = line.split("==")
    actual = importlib.metadata.version(name)
    if actual != expected:
        raise SystemExit(f"{name}: expected {expected}, found {actual}")
    importlib.import_module(modules[name])
    print(f"{name}=={actual}")
print(f"Python {sys.version.split()[0]}: imports and pinned versions OK")
PY
}

e12_tex_files=(
    ltjsarticle.cls luatexja.sty luaotfload.sty fix-cm.sty
    amsmath.sty amssymb.sty amsthm.sty mathtools.sty booktabs.sty
    mathrsfs.sty geometry.sty hyperref.sty rsfs10.tfm
    HaranoAjiMincho-Regular.otf HaranoAjiGothic-Medium.otf
)

check_tex_inputs() {
    local e12_item e12_missing=false
    for e12_item in latexmk lualatex kpsewhich; do
        if ! command -v "$e12_item" >/dev/null; then
            printf 'Missing executable: %s\n' "$e12_item" >&2
            e12_missing=true
        fi
    done
    if command -v kpsewhich >/dev/null; then
        for e12_item in "${e12_tex_files[@]}"; do
            if ! kpsewhich "$e12_item" >/dev/null; then
                printf 'Missing TeX input: %s\n' "$e12_item" >&2
                e12_missing=true
            fi
        done
    fi
    [[ "$e12_missing" == false ]]
}

check_tex_format() {
    if ! command -v kpsewhich >/dev/null ||
       ! kpsewhich -engine=luahbtex -format=fmt lualatex.fmt >/dev/null; then
        printf 'Missing LuaHBTeX format: lualatex.fmt\n' >&2
        return 1
    fi
}

if [[ "$e12_check_only" == false ]]; then
    command -v "$e12_python" >/dev/null ||
        fail "Python is missing; provide Python 3.12 and set E12_PYTHON if needed."
    "$e12_python" -c 'import sys; assert sys.version_info >= (3, 11), "Python >= 3.11 required"'
    if [[ ! -x "$e12_venv/bin/python" ]]; then
        if ! "$e12_python" -m venv "$e12_venv"; then
            printf 'Installing the system venv support package.\n' >&2
            install_apt_packages python3-venv
            "$e12_python" -m venv "$e12_venv" ||
                fail "Cannot create .venv with $e12_python; install its venv/ensurepip support."
        fi
    fi
    if ! check_python >/dev/null 2>&1; then
        PIP_DISABLE_PIP_VERSION_CHECK=1 PIP_NO_INPUT=1 \
            "$e12_venv/bin/python" -m pip install --only-binary=:all: \
            -r "$e12_root/requirements-codex.txt"
    fi
    if [[ "$e12_with_tex" == true ]] && ! check_tex_inputs >/dev/null 2>&1; then
        install_apt_packages latexmk texlive-luatex texlive-lang-japanese \
            texlive-latex-recommended texlive-fonts-recommended
    fi
    if [[ "$e12_with_tex" == true ]] && ! check_tex_format >/dev/null 2>&1; then
        check_tex_inputs || fail "Repair TeX inputs before generating lualatex.fmt."
        command -v fmtutil-sys >/dev/null || fail "Install fmtutil-sys to generate lualatex.fmt."
        if (( EUID == 0 )); then
            fmtutil-sys --byfmt lualatex
        elif command -v sudo >/dev/null && sudo -n true; then
            sudo -n fmtutil-sys --byfmt lualatex
        else
            fail "Generate lualatex.fmt with fmtutil-sys --byfmt lualatex in the environment image."
        fi
    fi
fi

check_python || fail "Python environment is incomplete; run bash scripts/setup_codex.sh."
if [[ "$e12_with_tex" == true ]]; then
    check_tex_inputs || fail "TeX inputs are incomplete; provide the listed packages or repair TEXMF configuration."
    check_tex_format || fail "LuaLaTeX format is missing; run setup or repair TEXFORMATS configuration."
    printf 'LuaLaTeX format, latexmk, Japanese fonts and manuscript packages: available\n'
fi
printf 'Environment check passed. Use: %s/bin/python\n' "$e12_venv"
