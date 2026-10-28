#!/usr/bin/env bash
# Export JLCPCB-ready Gerbers + drill files, renders and a schematic PDF.
# Usage (from the project folder): tools/export.sh
set -euo pipefail
cd "$(dirname "$0")/.."
NAME=sentinel-mic
OUT=fab/gerbers
rm -rf fab && mkdir -p "$OUT" out

kicad-cli pcb export gerbers -o "$OUT/" --subtract-soldermask \
  --layers F.Cu,B.Cu,F.Paste,F.Silkscreen,B.Silkscreen,F.Mask,B.Mask,Edge.Cuts "$NAME.kicad_pcb"
kicad-cli pcb export drill -o "$OUT/" --format excellon --excellon-units mm \
  --excellon-separate-th "$NAME.kicad_pcb"
(cd "$OUT" && zip -q "../$NAME-rev-A-gerbers.zip" ./*)

kicad-cli sch export pdf -o "out/$NAME-schematic.pdf" "$NAME.kicad_sch"
kicad-cli pcb export svg --layers F.Cu,F.Paste,F.Silkscreen,F.Mask,Edge.Cuts --page-size-mode 2 \
  --exclude-drawing-sheet -o out/top.svg "$NAME.kicad_pcb"
kicad-cli pcb export svg --layers B.Cu,B.Silkscreen,B.Mask,Edge.Cuts --mirror --page-size-mode 2 \
  --exclude-drawing-sheet -o out/bottom.svg "$NAME.kicad_pcb"
ls -1 fab "$OUT"
