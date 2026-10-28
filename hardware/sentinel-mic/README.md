# Sentinel Mic (rev A)

ICS-43434 I2S MEMS microphone breakout for Sentinel Mesh nodes. 18 × 24 mm, 2 layers, 1.6 mm.

![Top](out/top.png) ![Bottom (viewed from the back)](out/bottom.png)

## Files

| Path | What |
|---|---|
| `sentinel-mic.kicad_pro` / `.kicad_sch` / `.kicad_pcb` | KiCad project (KiCad 7 format; KiCad 8/9/10 open and upgrade it) |
| `fab/sentinel-mic-rev-A-gerbers.zip` | Upload this to JLCPCB |
| `out/sentinel-mic-schematic.pdf`, `out/*.png` | Schematic and board renders |
| `tools/build.py` | Regenerates schematic + routed board + DRC (`python3 tools/build.py`) |
| `tools/export.sh` | Regenerates Gerbers, drills, PDF and renders |

Checks run: DRC 0 violations / 0 unconnected; schematic netlist matches the board pin-for-pin (28 pins).
The mic footprint and symbol come from KiCad's official library (`Sensor_Audio`), which follows TDK's land pattern.

## Ordering (JLCPCB Standard PCBA)

This is the setup agreed for rev A (the cart is saved in your JLCPCB account):

1. Upload `fab/sentinel-mic-rev-A-gerbers.zip`: 2 layers, 1.6 mm FR-4, green, HASL (with lead), qty 5.
2. Turn on PCB Assembly: **Standard** (Economic can't place the ICS-43434), top side, assemble 4, edge rails and
   fiducials added by JLCPCB, **Confirm Parts Placement = Yes**, board cleaning = **No**.
3. Upload `fab/assembly/sentinel-mic-bom.csv` and `fab/assembly/sentinel-mic-cpl.csv`. All 5 lines should be in stock
   (MK1 = LCSC C5656610, an Extended part; the part is end-of-life, so check stock).
4. Placement preview: rotate MK1 until the magenta pin-1 dot sits **top-left, on the silkscreen triangle**. On the rev A
   order that took 90° clockwise, then 180°. Check it on every order.
5. Assembly remark: *MK1 = ICS-43434 bottom-port MEMS microphone. No ultrasonic cleaning, no water wash, do not cover
   the sound hole. Pin 1 (dot on lid) goes top-left next to the silkscreen triangle.*
6. Shipping: Global Standard Direct Line (not DHL), and apply the best coupon. UK VAT is added at checkout.
7. After paying, check the DFM analysis in your order history 4-6 hours later.

## Bill of materials (per board)

| Ref | Part | Package | Notes |
|---|---|---|---|
| MK1 | TDK ICS-43434 | LGA-6 3.5×2.65 | LCSC C5656610, fitted by JLCPCB (genuine) |
| C1 | 100 nF X7R | 0603 | Decoupling, next to the mic (LCSC C14663) |
| C2 | 1 µF X5R/X7R | 0603 | Bulk (LCSC C15849) |
| R1 | 33 Ω | 0603 | Series damping on DOUT (LCSC C23140) |
| R2 | 100 kΩ | 0603 | SEL pull-down, default = left channel (LCSC C25803) |
| R3 | 100 kΩ | 0603 | DOUT pull-down (LCSC C25803). JLCPCB fits it on every board, so two boards sharing a data line give 50 kΩ, which the datasheet allows |
| J1 | 1×6 2.54 mm pin header | THT | Breadboard / Dupont. You solder this |
| J2 | JST-GH SM06B-GHS-TB | SMD | Not fitted; for the future carrier board |
| H1, H2 | M2 holes | | Use **nylon** M2 screws/standoffs |

Rev B change: move C1 right next to MK1's ground ring (the datasheet asks for it as close as possible).

## Hand assembly (only if you fit the parts yourself)

1. Paste through the stencil, place MK1, C1, C2, R1–R3 (and J2 if wanted).
2. Reflow (hotplate or hot air). Follow the reflow profile in TDK's datasheet; don't exceed it.
3. **Keep paste, flux and cleaner out of the sound hole.** No ultrasonic cleaning.
4. Solder J1 last.
5. Check with a meter: 3V3–GND is not shorted.

## Pinouts

J1 (2.54 mm, same order as the common breakouts, pin 1 = square pad):

| 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| SEL | LRCLK (WS) | DOUT (SD) | BCLK (SCK) | GND | 3V3 |

J2 (JST-GH, carrier board):

| 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| BCLK | GND | 3V3 | DOUT | LRCLK | SEL |

## Wiring 4 mics

All four boards share **BCLK** and **LRCLK**. Pair them on two data lines:

| Board | SEL | DOUT goes to |
|---|---|---|
| Mic A | GND (or leave open: R2 pulls it low) → left | Data line 1 |
| Mic B | 3V3 → right | Data line 1 |
| Mic C | GND → left | Data line 2 |
| Mic D | 3V3 → right | Data line 2 |

Phase 1 uses the classic ESP32 DevKit: BCLK GPIO 26, LRCLK GPIO 25, data line 1 GPIO 33, data line 2 GPIO 32.
From phase 2a the same boards move to the ESP32-P4.

Run the second I2S port as a slave to the first port's clocks so all four mics are sample-synchronous.
Keep cables under about 30 cm, and run a ground wire alongside the clock lines.
Firmware notes from the datasheet: 48 kHz with 64 BCLK cycles per frame (24-bit data), never clock the mics while
they're unpowered, and discard the first ~20 ms after power-up.

## Mounting

Sound enters from the **bottom** of the board (the side with the `SOUND` ring). Mount each board with that side facing
outward, behind the windshield. Tetrahedron with ~15 cm edges, one mic at each corner.
