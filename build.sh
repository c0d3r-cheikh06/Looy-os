#!/bin/bash
# En root sur Debian 13, ou dans un conteneur debian:trixie --privileged
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y live-build ca-certificates
WORK=/var/tmp/looy-build
rm -rf "$WORK"; mkdir -p "$WORK"; cd "$WORK"
lb config \
  --distribution trixie \
  --archive-areas "main contrib non-free-firmware" \
  --binary-images iso-hybrid \
  --bootappend-live "boot=live components locales=fr_FR.UTF-8 keyboard-layouts=fr timezone=Africa/Dakar hostname=looy username=looy user-fullname=LOOY" \
  --iso-application "LOOY OS" \
  --iso-volume "LOOY_OS_0.1"
cp -r "$SRC/config/." config/
chmod +x config/hooks/normal/*.hook.chroot config/includes.chroot_after_packages/usr/local/bin/*
lb build
mkdir -p "$SRC/out"
cp live-image-amd64.hybrid.iso "$SRC/out/looy-os-0.1-amd64.iso"
cd "$SRC/out"
sha256sum looy-os-0.1-amd64.iso > looy-os-0.1-amd64.iso.sha256
