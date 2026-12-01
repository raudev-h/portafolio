#!/usr/bin/env bash
# Build estático del portafolio (lo ejecuta Vercel; también sirve en local).
set -euo pipefail

# Reflex 0.4.5 exige en Linux exactamente Node 18.17.0 y Bun 1.0.13. Si no los
# encuentra, los descarga desde GitHub Releases, y esa descarga falla a veces en
# Vercel ("jwt:expired"). Para evitarlo, se dejan preparados aquí, donde Reflex
# los busca, descargándolos de nodejs.org y del registro de npm.
export REFLEX_DIR="$PWD/.reflex-cache"
NODE_VERSION="18.17.0"
BUN_VERSION="1.0.13"

NODE_DIR="$REFLEX_DIR/fnm/node-versions/v$NODE_VERSION/installation"
if [ ! -x "$NODE_DIR/bin/node" ]; then
    mkdir -p "$NODE_DIR"
    curl -fsSL "https://nodejs.org/dist/v$NODE_VERSION/node-v$NODE_VERSION-linux-x64.tar.gz" \
        | tar -xz -C "$NODE_DIR" --strip-components=1
fi

BUN_BIN="$REFLEX_DIR/bun/bin/bun"
if [ ! -x "$BUN_BIN" ]; then
    mkdir -p "$(dirname "$BUN_BIN")"
    tmp="$(mktemp -d)"
    curl -fsSL "https://registry.npmjs.org/@oven/bun-linux-x64-baseline/-/bun-linux-x64-baseline-$BUN_VERSION.tgz" \
        | tar -xz -C "$tmp"
    mv "$tmp/package/bin/bun" "$BUN_BIN"
    chmod +x "$BUN_BIN"
    rm -rf "$tmp"
fi

python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
rm -rf public
reflex init
reflex export --frontend-only
unzip -q frontend.zip -d public
rm -f frontend.zip backend.zip
deactivate
