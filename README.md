# Sentinel Mesh

Low-cost distributed drone detection. Each node listens for drone radio links (868 MHz, 2.4 GHz, 5.8 GHz), hears
propellers with a 4-mic array and watches the sky with a camera. A central dashboard fuses the detections into tracks,
tells your own drone (a signed Ed25519 beacon) from everything else, and logs crossings of a 3-node perimeter.

Personal project for the Edinburgh Award (Advanced Technician strand). Kept separate from SDP group work.

## Status (28 Oct 2026)

| Phase | State |
|---|---|
| 0 Foundations | Done: simulation, phased plan, mic board rev A designed and verified |
| 1a Bench pipeline | Ordering: 3 x E07-900M10S (CC1101), 868 MHz antennas, 30 AWG wire (£39.45). Node brain = classic ESP32 (owned) |
| 1b Hearing | Next: JLCPCB mic boards (5 PCBs, 4 assembled) once the 1a test passes |

Next up: phase 1a firmware (Wi-Fi test-tone stream, CC1101 868 MHz scanner) and the laptop receiver.

## What's here

| Path | What |
|---|---|
| [`plan/Sentinel-Mesh-Plan.xlsx`](plan/Sentinel-Mesh-Plan.xlsx) | Shopping list by phase (links, prices, live totals), roadmap, build tasks, per-node BOM, everything discussed, owned kit, decision log |
| [`plan/roadmap.html`](plan/roadmap.html) | Visual roadmap: gates, capability lanes, spend by phase, phase cards. Open it in a browser |
| [`plan/tools/`](plan/tools) | `data.py` holds every item, phase, task and decision; `build.py` and `gen_roadmap.py` rebuild the workbook and the roadmap from it |
| [`hardware/sentinel-mic/`](hardware/sentinel-mic) | KiCad project for the ICS-43434 I2S mic board (rev A): Gerbers, JLCPCB BOM + CPL, renders, ordering notes |
| [`prototype/simulation.html`](prototype/simulation.html) | Interactive simulation of a 3+ node perimeter: fusion, triangulation, friend/foe rules, crossing log |

## The plan in one table

Spend only moves forward when the previous phase's exit test passes. Figures are planned spend (Shopping List lines
counted in the totals) at US$1 = £0.75 and 20% VAT on JLCPCB orders.

| Phase | Adds | Exit test | Planned |
|---|---|---|---|
| 1a | CC1101 scanner, Wi-Fi streaming on the classic ESP32 | Test-tone stream under 1% loss for 10 min; RFD868 bursts detected | £39.45 |
| 1b | 4-mic array (JLCPCB boards), sound direction | 4 mics live; bearing within 15° at 5-10 m | £77.30 |
| 1c | IMX415 4K USB camera, first full detection | Your drone at 50 m by sound + camera, under 1 false alarm per hour | £94.46 |
| 2a | ESP32-P4, signed friend/foe beacon, 2.4 / 5.8 GHz receivers | Friend/foe test matrix passes | £96.74 |
| 2b | GPS time, weatherproofing, field power | 8 h outdoors unattended; ranges measured | £63.00 |
| 2c | Nodes 2 and 3, triangulation, perimeter | Positions within 10-20 m of GPS; every crossing logged | £353.94 |
| **Core project** | | | **£724.89** |
| 3-4 | Upgrades and deployment, only if a measured gap needs them | Each upgrade beats the baseline | £1,188.90 |

## Rebuilding the generated files

```sh
cd plan/tools
python3 build.py ../Sentinel-Mesh-Plan.xlsx          # workbook; Excel calculates the totals on open (LibreOffice: Ctrl+Shift+F9)
python3 gen_roadmap.py ../roadmap.html --standalone  # roadmap page
```

The mic board regenerates with KiCad 7+'s Python: see [`hardware/sentinel-mic/README.md`](hardware/sentinel-mic/README.md).

## Not in this repo

- TDK's ICS-43434 datasheet (DS-000069 v1.2): download it from TDK InvenSense.
- Shop screenshots and the private claude.ai copies of the roadmap and simulation.
