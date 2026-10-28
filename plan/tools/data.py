"""All project data, gathered from the full chat (25-28 Oct 2026) and the screenshots."""
from urllib.parse import quote_plus


def amz(q):
    return "https://www.amazon.co.uk/s?k=" + quote_plus(q)


PHASES = [
    # code, name, buy when (gate to enter), status
    ("0", "Foundations", "Done: no spend", "Done"),
    ("1a", "Bench pipeline: RF scanner + Wi-Fi streaming", "Now", "Ordering"),
    ("1b", "Hearing: 4-mic array + sound direction", "When the 1a test passes", "Next"),
    ("1c", "Seeing: 4K camera + first full detection", "When your drone flies", "Planned"),
    ("2a", "Complete node 1: friend/foe + 2.4/5.8 GHz", "When the phase 1 test passes", "Planned"),
    ("2b", "Field-ready node 1: power, weatherproofing, GPS time", "When the 2a test passes", "Planned"),
    ("2c", "Perimeter: nodes 2 and 3, triangulation, crossings", "When the 2b test passes", "Planned"),
    ("3", "Upgrades, each chosen from a measured weak spot", "After the 3-node test, one at a time", "Later"),
    ("4", "Deployment-grade: battery/solar, no cables", "Only if you take it towards real use", "Later"),
]

# Shopping list rows:
# id, phase, area, item, exact part / what to look for, qty, unit, cur, fixed (delivery/fixed fee),
# vat (Y if VAT is added at checkout), count (Y/N), priority, buy when, why, supplier, link, alt link,
# price basis, check on arrival, status
S = []


def row(**k):
    d = dict(fixed=0, cur="GBP", vat="N", count="Y", priority="Must", alt="", check="", status="To buy")
    d.update(k)
    S.append(d)


# ---------------- Phase 1a: order now ----------------
row(id="1a-01", phase="1a", area="RF", item="Ebyte E07-900M10S (CC1101) radio module",
    spec="868/915 MHz version, IPEX antenna variant (not the default 'stamp hole'). Not the E07-M1101D or any '433 MHz' CC1101. "
         "Qty 3 = one per node for one delivery charge; only 1 is needed in phase 1.",
    qty=3, unit=2.99, fixed=6.50, when="Now",
    why="The 868 MHz scanner: fast signal-strength sweeps of 863-870 MHz to catch ELRS/Crossfire drone control links.",
    supplier="EBYTE (Amazon UK)", link=amz("EBYTE E07-900M10S CC1101 868MHz IPEX"),
    alt="https://www.cdebyte.com/products/E07-900M10S", basis="Your Amazon basket (28 Oct)",
    check="IPEX socket fitted. Power from 3.3 V only, never 5 V.", status="In basket")
row(id="1a-02", phase="1a", area="RF", item="Nelawya 868 MHz antenna kit #1 (2 x 3 dBi SMA-male + 2 x 15 cm IPEX to SMA-female)",
    spec="Packing list: 868 MHz antenna x2, 15 cm IPEX extension cable x2. Kit #1 of 3: E07 on node 1 + one spare.",
    qty=1, unit=9.99, when="Now",
    why="The E07 can't take an antenna without the IPEX pigtail; never transmit without an antenna.",
    supplier="Nelawya (Amazon UK)", link="https://www.amazon.co.uk/dp/B0D359GRPZ", basis="Your Amazon basket (28 Oct)",
    check="Pigtail: IPEX plug one end, gold SMA-female socket the other.", status="In basket")
row(id="1a-03", phase="1a", area="Tools", item="LightingWill 30 AWG silicone wire kit (8 colours x 5 m)",
    spec="30 AWG (0.05 mm2) tinned, silicone insulation. Your 24 AWG is too thick for the E07's small edge pads.",
    qty=1, unit=13.99, when="Now",
    why="Bridge-free soldering to the E07, colour-coded SPI wiring, bodge wires later.",
    supplier="LightingWill (Amazon UK)", link=amz("LightingWill 30 AWG silicone wire kit 8 colours 5m"),
    basis="Your Amazon basket (28 Oct)", status="In basket")
row(id="1a-04", phase="1a", area="Tools", item="USB data cable for the ESP32 DevKit to the Mac (USB-C), or a USB-C hub",
    spec="Must be a data cable (many are charge-only). Match your DevKit's port (micro-USB or USB-C).",
    qty=1, unit=6.00, count="N", priority="If not owned", when="Now, only if you don't have one",
    why="Flashing and powering the ESP32 from the MacBook (USB-C only).",
    supplier="Amazon UK", link=amz("USB C to micro USB data cable"), basis="Estimate")
row(id="1a-05", phase="1a", area="Tools", item="Breadboard (830 point)",
    spec="Only if you don't already have one (you have jumper wires).",
    qty=1, unit=5.00, count="N", priority="If not owned", when="Now, only if you don't have one",
    why="Holding the ESP32 and test wiring.", supplier="Amazon UK", link=amz("830 point breadboard"), basis="Estimate")

# ---------------- Phase 1b: mic array ----------------
JLC_A = "JLC order 1 (rev A)"
row(id="1b-01", phase="1b", area="PCB", item="JLCPCB: 5 x mic board PCB rev A (bare boards)",
    spec="Upload fab/sentinel-mic-rev-A-gerbers.zip: 2 layers, 1.6 mm, green, HASL (with lead), qty 5. Your cart is saved.",
    qty=1, unit=5.00, cur="USD", vat="Y", when="When the 1a test passes",
    why="The boards the genuine ICS-43434 mics are fitted to.",
    supplier="JLCPCB", link="https://cart.jlcpcb.com/quote", alt="https://jlcpcb.com",
    basis="Your JLC cart (28 Oct): $5.00 for 10")
row(id="1b-02", phase="1b", area="PCB", item="JLCPCB Standard PCBA: 4 boards assembled (ICS-43434 + passives)",
    spec="Standard PCBA (Economic can't place the mic). Qty = boards assembled; unit is about $5.14 per board (mic about $4.03 + passives/joints); "
         "fixed fee about $49.22 (setup $25 + stencil + extended-part and engineering fees). Upload BOM + CPL, rotate MK1 so the pin-1 dot "
         "is top-left, Confirm Parts Placement = Yes, board cleaning = No, paste the assembly remark.",
    qty=4, unit=5.14, cur="USD", fixed=49.22, vat="Y", when="Same order as 1b-01",
    why="Professionally fitted genuine mics. 4 is the minimum for the tetrahedron (direction + height).",
    supplier="JLCPCB", link="https://cart.jlcpcb.com/quote", alt="https://www.lcsc.com/product-detail/C5656610.html",
    basis="Derived from your cart: $74.92 for 5, $100.61 for 10",
    check="DFM check in your order history 4-6 h after paying. On arrival: 3V3-GND not shorted, SEL about 100 kOhm to GND, about 0.5 mA when powered.")
row(id="1b-03", phase="1b", area="PCB", item="JLCPCB shipping: Global Standard Direct Line",
    spec="Not DHL ($23-31). The panel with edge rails weighs about 0.6 kg.",
    qty=1, unit=10.00, cur="USD", vat="Y", when="Same order", why="Cheapest tracked option to the UK (8-12 working days).",
    supplier="JLCPCB", link="https://jlcpcb.com", basis="Estimate ($4.22 seen on a lighter order)")
row(id="1b-04", phase="1b", area="PCB", item="JLCPCB coupon",
    spec="Apply the best coupon at checkout (your cart showed -$10). Check its minimum spend and expiry date before waiting too long.",
    qty=1, unit=-10.00, cur="USD", vat="Y", priority="-", when="Same order", why="Saving.",
    supplier="JLCPCB", link="https://jlcpcb.com", basis="Your JLC cart (28 Oct)")
row(id="1b-05", phase="1b", area="Audio", item="Tetrahedron mic frame v0 (about 15 cm edges)",
    spec="6 wooden dowels + hot glue or a 3D-printed hub. Boards mount on their two M2 holes with the SOUND side facing out.",
    qty=1, unit=3.00, priority="Should", when="When the mic boards arrive",
    why="Direction-finding needs the four mics fixed in a known 3D shape.",
    supplier="DIY / Amazon UK", link=amz("wooden dowel rods 6mm"), basis="Estimate")
row(id="1b-06", phase="1b", area="Audio", item="M2 nylon screws, nuts and standoffs kit",
    spec="Nylon, so nothing conductive sits near the mic pads (as in the mic board README).",
    qty=1, unit=7.00, priority="Should", when="With 1b-05", why="Mounting the mic boards to the frame.",
    supplier="Amazon UK", link=amz("M2 nylon standoff screw nut kit"), basis="Estimate")
row(id="1b-07", phase="1b", area="Tools", item="USB logic analyser, 24 MHz 8-channel (works with PulseView)",
    spec="Clone about £10 on Amazon, or the SparkFun-type one at The Pi Hut (£26.30).",
    qty=1, unit=10.00, count="N", priority="Optional", when="If the mics are silent on the first try",
    why="Shows BCLK, LRCLK and data on the wires in minutes, so you know whether it's wiring or firmware.",
    supplier="Amazon UK", link=amz("USB logic analyzer 24MHz 8 channel"),
    alt="https://thepihut.com/products/usb-logic-analyzer-24mhz-8-channel", basis="Estimate / web price (Oct 2026)")

# ---------------- Phase 1c: camera ----------------
row(id="1c-01", phase="1c", area="Vision", item="innomaker USB 3.0 UVC camera, Sony IMX415 (4K30 / 1080p60)",
    spec="Plug-and-play UVC, 105 degree stock lens, sold by InnoMaker and shipped by Amazon, 30-day returns.",
    qty=1, unit=68.99, fixed=4.49, when="When your drone flies (your phone covers you until then)",
    why="The spotting camera, and training data you can downscale later (1080p can never be upscaled).",
    supplier="InnoMaker (Amazon UK)", link=amz("innomaker USB 3.0 UVC camera module IMX415 4K"),
    alt="https://www.ebay.co.uk/itm/188562854234", basis="Listing seen (27 Oct)",
    check="Shows 3840x2160 and 1080p60 in a webcam app. Check whether the lens is an M12 mount.")
row(id="1c-02", phase="1c", area="Vision", item="PATIKIL 12 mm 5 MP M12 lens (F2.0, 1/2.5\")",
    spec="About 26 degrees wide on the IMX415; roughly 4x the identification range of the stock wide lens.",
    qty=1, unit=9.19, priority="Should", when="Only after the camera arrives and the M12 mount is confirmed",
    why="Range tests at 100-200 m once your drone flies.",
    supplier="PATIKIL (Amazon UK)", link=amz("PATIKIL 12mm 5MP M12 CCTV lens"), basis="Listing seen (27 Oct)")
row(id="1c-03", phase="1c", area="Legal", item="CAA Operator ID (1 year)",
    spec="Needed before flying outdoors if your drone weighs 100 g+ or has a camera (check the CAA page for the 2026 rules). You must be 18+. "
         "Correction: earlier in the chat I said it was free; it isn't.",
    qty=1, unit=11.79, when="Before your first outdoor flight", why="Legal flying in the UK.",
    supplier="UK CAA", link="https://www.caa.co.uk/drones/getting-started-with-drones-and-model-aircraft/get-an-operator-id",
    basis="CAA page (Oct 2026)")
row(id="1c-04", phase="1c", area="Legal", item="CAA Flyer ID (online theory test)",
    spec="Free, valid 5 years.", qty=1, unit=0.00, when="Before your first outdoor flight", why="Legal flying in the UK.",
    supplier="UK CAA", link="https://www.caa.co.uk/drones/", basis="CAA (free)")
row(id="1c-05", phase="1c", area="Vision", item="Annadue 16 mm 5 MP M12 lens",
    spec="About 20 degrees wide; about a third more identification range than the 12 mm.",
    qty=1, unit=8.73, count="N", priority="Optional", when="For long-range identification tests",
    why="Longer reach, narrower view.", supplier="Annadue (Amazon UK)", link=amz("Annadue M12 16mm 5MP lens"),
    basis="Listing seen (27 Oct)")
row(id="1c-06", phase="1c", area="Vision", item="Active USB 3.0 extension cable (5 m)",
    spec="Active (powered) so 4K still works at 5 m.", qty=1, unit=12.00, count="N", priority="Optional",
    when="If the camera needs to sit at a window or outside", why="Camera outside, Mac inside.",
    supplier="Amazon UK", link=amz("active USB 3.0 extension cable 5m"), basis="Estimate")
row(id="1c-07", phase="1c", area="Vision", item="Small tripod / clamp mount for the camera board",
    spec="1/4\" thread or clamp; the board has mounting holes.", qty=1, unit=8.00, count="N", priority="Optional",
    when="With the camera", why="Steady sky recordings.", supplier="Amazon UK", link=amz("mini tripod clamp mount 1/4"),
    basis="Estimate")
row(id="1c-08", phase="1c", area="Test target", item="Backup toy drone (R07-type)",
    spec="Only if your own build is delayed. Toy drones sound higher-pitched and quieter than FPV drones.",
    qty=1, unit=30.00, count="N", priority="Optional", when="Only if your drone build stalls",
    why="Something real to detect.", supplier="Amazon UK", link=amz("R07 mini drone"), basis="Estimate (£25-60)")

# ---------------- Phase 2a: complete node 1 ----------------
row(id="2a-01", phase="2a", area="Compute", item="Waveshare ESP32-P4-NANO-WIFI6-DB (basic kit)",
    spec="Must be the WIFI6-DB version (ESP32-C5: 2.4 + 5 GHz Wi-Fi 6). Not the KIT-C (likely the 2.4 GHz-only C6). "
         "It's in your basket now: removing it saves £24.99 today, because your classic ESP32 covers phase 1. "
         "If you keep it, change Phase to 1a.",
    qty=1, unit=24.99, when="Phase 2a (or keep it in today's basket)",
    why="5 GHz uplink keeps the node's own 2.4 GHz sensors clear; 3x I2S/TDM, 32 MB PSRAM, Ethernet and PoE header, onboard mic.",
    supplier="Waveshare (Amazon UK)", link=amz("Waveshare ESP32-P4-NANO-WIFI6-DB"),
    alt="https://www.waveshare.com/esp32-p4-nano-wifi6-db.htm", basis="Your Amazon basket (28 Oct)", status="In basket")
row(id="2a-02", phase="2a", area="RF", item="Ebyte E22-900M22S (SX1262 LoRa, 868 MHz, 22 dBm)",
    spec="The 14 x 20 mm '900M22S' (not the tiny 'MM22S'). Keep transmissions in 869.4-869.65 MHz, up to 500 mW ERP, at most 10% airtime.",
    qty=1, unit=6.00, fixed=6.50, when="Phase 2a",
    why="Receives your signed friendly beacons; later the node-to-node LoRa alert mesh.",
    supplier="EBYTE (Amazon UK)", link=amz("EBYTE E22-900M22S SX1262 868MHz"),
    alt="https://www.robotshop.com/products/ebyte-e22-900m22s-ebyte-tcxo-22dbm-6500m-sx1262-900mhz-new-lora-module-smd-wireless-transceiver-module",
    basis="Estimate ($5.25-5.76 at overseas shops)", check="Solder with the 30 AWG wire like the E07.")
row(id="2a-03", phase="2a", area="RF", item="Nelawya 868 MHz antenna kit #2",
    spec="Antenna + pigtail for the E22 on node 1 and the E07 on node 3.", qty=1, unit=9.99, when="Phase 2a",
    why="Each 868 MHz radio needs its own antenna.", supplier="Nelawya (Amazon UK)",
    link="https://www.amazon.co.uk/dp/B0D359GRPZ", basis="Listing seen (28 Oct)")
row(id="2a-04", phase="2a", area="Friend/foe", item="Seeed XIAO ESP32S3 & Wio-SX1262 kit (the friendly beacon)",
    spec="Tiny 868 MHz LoRa board that rides on your drone. Flash your own beacon firmware.", qty=1, unit=10.50,
    when="Phase 2a", why="Your drone sends id + position + counter signed with Ed25519, so it shows as Friend and anything else as Hostile.",
    supplier="The Pi Hut", link="https://thepihut.com/products/xiao-esp32s3-wio-sx1262-kit-for-meshtastic-lora",
    basis="Web price (Pi Hut, Oct 2026: £10.50, or £9.60 'coming soon')")
row(id="2a-05", phase="2a", area="Friend/foe", item="Seeed L76K GNSS module for XIAO",
    spec="Plugs onto the XIAO; gives the beacon its position.", qty=1, unit=11.90, when="Phase 2a",
    why="Beacon position, and the server uses it to work out which way each node is facing (no compass needed).",
    supplier="The Pi Hut", link="https://thepihut.com/products/gnss-add-on-module-for-seeed-studio-xiao",
    basis="Web price (Pi Hut, Oct 2026)")
row(id="2a-06", phase="2a", area="RF", item="RX5808 5.8 GHz receiver, SPI-modded",
    spec="Listing must say 'SPI mode'. Check whether it has an antenna connector or needs a pigtail.", qty=1, unit=8.00,
    priority="Should", when="Phase 2a", why="Detects analogue FPV video by signal strength per channel.",
    supplier="OnBuy / AliExpress", link="https://www.onbuy.com/gb/p/58ghz-rx5808-wireless-audio-video-receiver-module-spi-mode~p135911464/",
    basis="Estimate ($5-15)")
row(id="2a-07", phase="2a", area="RF", item="5.8 GHz omni antenna (match the RX5808's connector)",
    spec="SMA or RP-SMA to match; often sold in pairs.", qty=1, unit=5.00, priority="Should", when="With 2a-06",
    why="Omni first; direction-finding patches come in phase 3.", supplier="Amazon UK", link=amz("5.8GHz FPV antenna SMA"),
    basis="Estimate")
row(id="2a-08", phase="2a", area="RF", item="CC2500 2.4 GHz module + antenna (ideally with PA/LNA)",
    spec="Check it really is a CC2500 (not an nRF24L01).", qty=1, unit=7.00, priority="Should", when="Phase 2a",
    why="Watches 2.4 GHz drone control links.", supplier="Amazon UK / AliExpress", link=amz("CC2500 2.4GHz module SPI"),
    basis="Estimate")
row(id="2a-09", phase="2a", area="RF", item="Pardarsey 4 x U.FL/IPEX to SMA-female pigtails (10 cm)",
    spec="Spares for the RX5808, CC2500 and beacon antennas.", qty=1, unit=6.86, priority="Should", when="Phase 2a",
    why="Connects modules with IPEX sockets to SMA antennas.", supplier="Pardarsey (Amazon UK)",
    link=amz("Pardarsey 4 Pcs RF U.FL IPEX Mini PCI to SMA Female Pigtail"), basis="Seen in your basket (27 Oct)")
row(id="2a-10", phase="2a", area="RF", item="ESP32-C5-DevKitC-1 (Remote ID fallback)",
    spec="Only if the P4's onboard C5 can't sniff Remote ID alongside the uplink. Your classic ESP32 can also sniff Wi-Fi and BLE 4 Remote ID.",
    qty=1, unit=12.90, count="N", priority="Optional", when="Only if Remote ID on the onboard C5 fails",
    why="Dedicated dual-band Remote ID / Wi-Fi sniffer.", supplier="DigiKey UK",
    link="https://www.digikey.co.uk/en/products/detail/espressif-systems/ESP32-C5-DEVKITC-1-N8R8/28718162",
    alt=amz("ESP32-C5 dev board dual band"), basis="Web price (DigiKey UK incl. VAT; Amazon £14.39 seen)")
row(id="2a-11", phase="2a", area="Vision", item="MG90S pan-tilt kit",
    spec="Cheap way to point the USB camera at an audio bearing. Jitters and has no position feedback.", qty=1, unit=6.00,
    count="N", priority="Optional", when="If you want camera cueing before phase 3", why="Audio points the camera.",
    supplier="Amazon UK", link=amz("MG90S pan tilt kit"), basis="Estimate")

# ---------------- Phase 2b: field-ready node 1 ----------------
row(id="2b-01", phase="2b", area="Timing", item="GPS module with PPS output (ATGM336H or u-blox NEO-M8N, antenna included)",
    spec="The PPS (pulse-per-second) pin must be broken out. Recommended over the SparkFun board to save about £35 per node.",
    qty=1, unit=10.00, when="Phase 2b", why="Node position, plus microsecond time stamps so nodes can be compared later.",
    supplier="Amazon UK", link=amz("ATGM336H GPS module PPS antenna"), basis="Estimate (£8-15)",
    check="PPS LED blinks once a second after a fix; PPS reaches a GPIO.")
row(id="2b-02", phase="2b", area="Timing", item="(Premium alternative) SparkFun MAX-M10S GNSS breakout + Bingfu active SMA antenna",
    spec="Unit = SparkFun board (DigiKey 1568-18037-ND, £34.33 + VAT = £41.20); fee column = Bingfu antenna (£8.98). "
         "DigiKey charges £22 delivery under £65, so The Pi Hut (also stocks it) may be cheaper. Check the schematic for a PPS pin on the header.",
    qty=1, unit=41.20, fixed=8.98, vat="N", count="N", priority="Optional", when="Only if the cheap GPS isn't good enough",
    why="Better sensitivity, SMA socket, Qwiic.", supplier="DigiKey UK + Amazon UK",
    link="https://www.digikey.co.uk/en/products/detail/sparkfun-electronics/18037/16719314",
    alt=amz("Bingfu GPS antenna SMA male active"), basis="Your DigiKey basket + Amazon (27 Oct)")
row(id="2b-03", phase="2b", area="Audio", item="Mic windshields: foam + faux-fur covers (pack of 4+)",
    spec="Lavalier-size covers over each mic board's sound hole.", qty=1, unit=8.00, when="Phase 2b",
    why="Outdoors, wind noise limits range more than the mic does.", supplier="Amazon UK",
    link=amz("lavalier microphone windscreen foam furry"), basis="Estimate")
row(id="2b-04", phase="2b", area="Enclosure", item="IP65 junction box + cable glands", spec="Big enough for the P4, radios and power bank.",
    qty=1, unit=12.00, when="Phase 2b", why="Weatherproofing.", supplier="Amazon UK", link=amz("IP65 junction box cable glands"),
    basis="Estimate")
row(id="2b-05", phase="2b", area="Mounting", item="2 m light stand / tripod", spec="Height gets the mics and radios above ground clutter.",
    qty=1, unit=15.00, priority="Should", when="Phase 2b", why="Line of sight.", supplier="Amazon UK",
    link=amz("2m light stand tripod"), basis="Estimate")
row(id="2b-06", phase="2b", area="Power", item="20,000 mAh USB-C PD power bank",
    spec="The node draws about 1-2 W, so this runs a full day. No PoE needed while the camera stays on the laptop.",
    qty=1, unit=18.00, when="Phase 2b", why="Cable-free field tests.", supplier="Amazon UK",
    link=amz("20000mAh USB C PD power bank"), basis="Estimate")
row(id="2b-07", phase="2b", area="Storage", item="1 TB portable SSD",
    spec="Only if the Mac's 256 GB fills before you can copy sessions to your training machine (4K HEVC is about 5-10 GB per hour).",
    qty=1, unit=60.00, count="N", priority="Optional", when="If storage runs out", why="Recordings.",
    supplier="Amazon UK", link=amz("1TB portable SSD USB-C"), basis="Estimate")

# ---------------- Phase 2c: nodes 2 and 3 ----------------
row(id="2c-01", phase="2c", area="Compute", item="Waveshare ESP32-P4-NANO-WIFI6-DB x2", spec="Same board as node 1.",
    qty=2, unit=24.99, when="When the 2b test passes", why="Brains for nodes 2 and 3.", supplier="Waveshare (Amazon UK)",
    link=amz("Waveshare ESP32-P4-NANO-WIFI6-DB"), alt="https://www.waveshare.com/esp32-p4-nano-wifi6-db.htm",
    basis="Your Amazon basket (28 Oct)")
row(id="2c-02", phase="2c", area="PCB", item="JLCPCB: 10 x mic board PCB rev B",
    spec="Rev B moves C1 right next to the mic's ground ring. Re-run DRC and the datasheet check before ordering.",
    qty=1, unit=5.00, cur="USD", vat="Y", when="With nodes 2 and 3", why="8 mics for nodes 2 and 3, plus spares.",
    supplier="JLCPCB", link="https://cart.jlcpcb.com/quote", basis="Your JLC cart (28 Oct)")
row(id="2c-03", phase="2c", area="PCB", item="JLCPCB Standard PCBA: 8 boards assembled",
    spec="Same per-board / fixed-fee model as 1b-02. Check ICS-43434 stock first (the part is end-of-life).",
    qty=8, unit=5.14, cur="USD", fixed=49.22, vat="Y", when="With nodes 2 and 3", why="Fitted genuine mics.",
    supplier="JLCPCB", link="https://cart.jlcpcb.com/quote", alt="https://www.lcsc.com/product-detail/C5656610.html",
    basis="Derived from your cart (28 Oct)")
row(id="2c-04", phase="2c", area="PCB", item="JLCPCB shipping: Global Standard Direct Line", spec="Heavier panel than rev A.",
    qty=1, unit=12.00, cur="USD", vat="Y", when="Same order", why="Delivery.", supplier="JLCPCB",
    link="https://jlcpcb.com", basis="Estimate")
row(id="2c-05", phase="2c", area="RF", item="Ebyte E22-900M22S x2", spec="As 2a-02.", qty=2, unit=6.00, fixed=6.50,
    when="With nodes 2 and 3", why="Friendly-beacon receivers and LoRa mesh on nodes 2 and 3.", supplier="EBYTE (Amazon UK)",
    link=amz("EBYTE E22-900M22S SX1262 868MHz"), basis="Estimate")
row(id="2c-06", phase="2c", area="RF", item="Nelawya 868 MHz antenna kit #3", spec="For the E22s on nodes 2 and 3. (Node 2's E07 uses kit #1's spare.)",
    qty=1, unit=9.99, when="With nodes 2 and 3", why="Antennas.", supplier="Nelawya (Amazon UK)",
    link="https://www.amazon.co.uk/dp/B0D359GRPZ", basis="Listing seen (28 Oct)")
row(id="2c-07", phase="2c", area="RF", item="RX5808 SPI-modded x2", spec="As 2a-06.", qty=2, unit=8.00, priority="Should",
    when="With nodes 2 and 3", why="FPV video detection on every node.", supplier="OnBuy / AliExpress",
    link="https://www.onbuy.com/gb/p/58ghz-rx5808-wireless-audio-video-receiver-module-spi-mode~p135911464/", basis="Estimate")
row(id="2c-08", phase="2c", area="RF", item="5.8 GHz omni antenna x2", spec="As 2a-07.", qty=2, unit=5.00, priority="Should",
    when="With nodes 2 and 3", why="For the RX5808s.", supplier="Amazon UK", link=amz("5.8GHz FPV antenna SMA"), basis="Estimate")
row(id="2c-09", phase="2c", area="RF", item="CC2500 module + antenna x2", spec="As 2a-08.", qty=2, unit=7.00, priority="Should",
    when="With nodes 2 and 3", why="2.4 GHz control links on every node.", supplier="Amazon UK / AliExpress",
    link=amz("CC2500 2.4GHz module SPI"), basis="Estimate")
row(id="2c-10", phase="2c", area="RF", item="Pardarsey IPEX to SMA-female pigtails (pack of 4)", spec="As 2a-09.", qty=1, unit=6.86,
    priority="Should", when="With nodes 2 and 3", why="Pigtails for nodes 2 and 3.", supplier="Pardarsey (Amazon UK)",
    link=amz("Pardarsey 4 Pcs RF U.FL IPEX Mini PCI to SMA Female Pigtail"), basis="Seen in your basket (27 Oct)")
row(id="2c-11", phase="2c", area="Timing", item="GPS module with PPS x2", spec="As 2b-01.", qty=2, unit=10.00,
    when="With nodes 2 and 3", why="Shared GPS time lets the server compare bearings and arrival times across nodes.",
    supplier="Amazon UK", link=amz("ATGM336H GPS module PPS antenna"), basis="Estimate")
row(id="2c-12", phase="2c", area="Audio", item="Mic windshields x2 sets", spec="As 2b-03.", qty=2, unit=8.00,
    when="With nodes 2 and 3", why="Outdoor audio.", supplier="Amazon UK", link=amz("lavalier microphone windscreen foam furry"),
    basis="Estimate")
row(id="2c-13", phase="2c", area="Audio", item="Tetrahedron mic frames x2", spec="Copy node 1's frame (the M2 kit from 1b-06 covers all nodes).",
    qty=2, unit=3.00, when="With nodes 2 and 3", why="Same geometry on every node.", supplier="DIY / Amazon UK",
    link=amz("wooden dowel rods 6mm"), basis="Estimate")
row(id="2c-14", phase="2c", area="Enclosure", item="IP65 junction box + glands x2", spec="As 2b-04.", qty=2, unit=12.00,
    when="With nodes 2 and 3", why="Weatherproofing.", supplier="Amazon UK", link=amz("IP65 junction box cable glands"),
    basis="Estimate")
row(id="2c-15", phase="2c", area="Mounting", item="2 m light stand x2", spec="As 2b-05.", qty=2, unit=15.00, priority="Should",
    when="With nodes 2 and 3", why="Height.", supplier="Amazon UK", link=amz("2m light stand tripod"), basis="Estimate")
row(id="2c-16", phase="2c", area="Power", item="20,000 mAh USB-C PD power bank x2", spec="As 2b-06.", qty=2, unit=18.00,
    when="With nodes 2 and 3", why="Power.", supplier="Amazon UK", link=amz("20000mAh USB C PD power bank"), basis="Estimate")
row(id="2c-17", phase="2c", area="Compute", item="Used desktop PC with an NVIDIA GPU (GTX 1660 / RTX 3060 class)",
    spec="Only if the Mac can't keep up with three nodes plus the camera. Measure first (task T2c-5).",
    qty=1, unit=200.00, count="N", priority="Optional", when="Only if measurements say so",
    why="Live AI on several streams.", supplier="CEX / eBay", link="https://uk.webuy.com/search?stext=gtx%201660%20pc",
    basis="Estimate (£150-250)")

# ---------------- Phase 3: upgrades ----------------
row(id="3-01", phase="3", area="RF", item="RX5808 x9 (3 more per node) for 4-sector direction finding",
    spec="Each node gets 4 receivers facing N/E/S/W.", qty=9, unit=8.00, priority="Should", when="If FPV video needs a direction",
    why="The loudest of 4 patches gives a rough bearing to the video transmitter.", supplier="OnBuy / AliExpress",
    link="https://www.onbuy.com/gb/p/58ghz-rx5808-wireless-audio-video-receiver-module-spi-mode~p135911464/", basis="Estimate")
row(id="3-02", phase="3", area="RF", item="5.8 GHz patch antennas x12 (4 per node)",
    spec="Directional patches, about 8 dBi; one per sector.", qty=12, unit=8.00, priority="Should", when="With 3-01",
    why="Directional gain for the sector receivers.", supplier="Amazon UK / AliExpress", link=amz("5.8GHz patch antenna SMA FPV"),
    basis="Estimate")
row(id="3-03", phase="3", area="RF", item="tinySA Ultra (ZS-406), genuine",
    spec="Buy from a reseller on the tinySA 'Where to buy' list: many clones exist.", qty=1, unit=130.00, priority="Should",
    when="If drones may be on non-standard frequencies", why="100 kHz-5.3 GHz wideband sweeps over USB catch off-band links.",
    supplier="Eleshop (EU)", link="https://eleshop.eu/tinysa-ultra-spectrum-analyser-7918.html", basis="Web price (€125 ex VAT, Oct 2026)")
row(id="3-04", phase="3", area="Vision", item="Sony STARVIS IP camera board (IMX335/IMX415, OpenIPC-supported) x3",
    spec="One per node, streaming RTSP over PoE. Check OpenIPC's supported-hardware list before buying.", qty=3, unit=40.00,
    priority="Should", when="When every node needs its own camera", why="Vision at every node, not just the control post.",
    supplier="AliExpress", link="https://openipc.org/", basis="Estimate (£25-45)")
row(id="3-05", phase="3", area="Vision", item="M12 lenses for the IP cameras (6-8 mm) x3", spec="5 MP rated.", qty=3, unit=9.00,
    priority="Should", when="With 3-04", why="Field of view to suit each node.", supplier="Amazon UK", link=amz("M12 6mm 5MP lens"),
    basis="Estimate")
row(id="3-06", phase="3", area="Network", item="TP-Link TL-SG1005P PoE+ switch (5 ports, 4 PoE+)",
    spec="Plugs into the Virgin router.", qty=1, unit=35.35, priority="Should", when="With 3-04",
    why="One cable per node carries power and data for IP cameras.", supplier="Various (PriceSpy)",
    link="https://pricespy.co.uk/product.php?p=4491005", basis="Web price (PriceSpy lowest, Oct 2026)")
row(id="3-07", phase="3", area="Network", item="TP-Link TL-POE10R PoE splitter (12/9/5 V) x3",
    spec="802.3af (about 12 W): fine for P4 + sensors + IP camera. Servos + zoom camera need an 802.3at splitter.", qty=3, unit=9.85,
    priority="Should", when="With 3-06", why="Powers each node from the switch.", supplier="Inside-Tech",
    link="https://inside-tech.co.uk/product/tp-link-tl-poe10r-poe-splitter-for-data-and-power-via-cable-dc-supply/",
    basis="Web price (Oct 2026)")
row(id="3-08", phase="3", area="Network", item="Outdoor Cat5e cable, 30 m x3", spec="Outdoor-rated (UV-resistant).", qty=3, unit=15.00,
    priority="Should", when="With 3-06", why="Switch to each node.", supplier="Amazon UK", link=amz("outdoor cat5e cable 30m"),
    basis="Estimate")
row(id="3-09", phase="3", area="Vision", item="30x optical zoom block camera (IP/RTSP, STARVIS IMX327/IMX662)",
    spec="Buy one and test it on node 1 first; quality varies a lot.", qty=1, unit=180.00, count="N", priority="Optional",
    when="If identification range is the weak spot", why="A 30 cm drone covers about 30 pixels at 500 m.",
    supplier="Alibaba / AliExpress", link="https://www.aliexpress.com/w/wholesale-30x-zoom-camera-module-ip.html",
    basis="Estimate ($75-300)")
row(id="3-10", phase="3", area="Vision", item="Pan-tilt: 2 x Feetech STS3215 (12 V) + Waveshare Bus Servo Adapter (A) + bracket",
    spec="12 V version (not 7.4 V). The servos report their position, so the server knows where the camera points.", qty=1, unit=70.00,
    count="N", priority="Optional", when="With the zoom camera", why="Points the zoom camera at a contact.",
    supplier="OpenELAB / Waveshare", link="https://openelab.io/de/collections/feetech-motor",
    alt="https://www.waveshare.com/product/robotics/drivers-sensors/drivers/bus-servo-adapter-a.htm", basis="Estimate (STS3215 about €28 each)")
row(id="3-11", phase="3", area="Vision", item="Thermal camera, 256x192, USB/UVC",
    spec="Motors and batteries glow against a cold sky; the only camera that really works at night.", qty=1, unit=200.00,
    count="N", priority="Optional", when="If night detection matters", why="Night operation.", supplier="Amazon UK",
    link=amz("thermal camera 256x192 USB UVC"), basis="Estimate (£150-600)")
row(id="3-12", phase="3", area="Audio", item="4 x Primo EM272 capsules + custom ES7210 4-channel ADC board",
    spec="Only pays off at quiet rural sites (14 dBA self-noise, about 15 dB quieter than the ICS-43434).", qty=1, unit=80.00,
    count="N", priority="Optional", when="Only for quiet sites", why="Hears fainter, more distant drones.",
    supplier="Micbooster + JLCPCB", link="https://micbooster.com/", basis="Estimate")
row(id="3-13", phase="3", area="PCB", item="Node carrier PCB rev A x5 (JLCPCB, power parts assembled)",
    spec="P4-NANO plugs on top. JST-GH mic sockets, E07/E22 soldered down, RX5808 sockets, GPS + PPS, servo bus, 12 V in to 5 V to low-noise 3.3 V. "
         "Design only once the pin map is frozen.", qty=1, unit=70.00, priority="Should", when="Once the pin map is frozen",
    why="Replaces jumper-wire nests: faster builds, fewer loose wires outdoors.", supplier="JLCPCB",
    link="https://cart.jlcpcb.com/quote", basis="Estimate")
row(id="3-14", phase="3", area="PCB", item="Pre-made JST-GH 6-pin cables (pack)",
    spec="Mic boards' J2 to the carrier. Easier than crimping SSHL-002T-P0.2 contacts.", qty=1, unit=10.00, priority="Should",
    when="With 3-13", why="Locking mic cables.", supplier="Amazon UK", link=amz("JST GH 1.25mm 6 pin cable"), basis="Estimate")
row(id="3-15", phase="3", area="PCB", item="Friendly-beacon PCB x5 (batch with the carrier)",
    spec="ESP32 module + E22 + GPS + LiPo input on one light board.", qty=1, unit=30.00, count="N", priority="Optional",
    when="With 3-13", why="Lighter, tidier beacon.", supplier="JLCPCB", link="https://cart.jlcpcb.com/quote", basis="Estimate")

# ---------------- Phase 4: deployment-grade ----------------
row(id="4-01", phase="4", area="RF", item="Second RFD868 (same model as yours, e.g. RFD868x EU v2)",
    spec="Must match your unit's model and firmware so the pair links.", qty=1, unit=140.00, priority="Should",
    when="When nodes go wireless", why="Multi-km link from the node network back to the control post.",
    supplier="3DXR (UK)", link="https://www.3dxr.co.uk/products/rf-design-rfdesign-rfd-868x-eu-v2-radio-modem-uk-and-europe",
    alt="https://www.unmannedtechshop.co.uk/products/rfd-868x-long-range-telemetry-modem-sl4",
    basis="Web price (3DXR £140; Unmanned Tech £97.53 when in stock)")
row(id="4-02", phase="4", area="Power", item="12 V LiFePO4 battery, about 20 Ah x3", spec="About a day of runtime per node.", qty=3, unit=65.00,
    priority="Should", when="Phase 4", why="Power without mains.", supplier="Amazon UK", link=amz("12V 20Ah LiFePO4 battery"),
    basis="Estimate")
row(id="4-03", phase="4", area="Power", item="30 W solar panel + charge controller x3", spec="Sized after measuring real node power draw.",
    qty=3, unit=45.00, priority="Should", when="Phase 4", why="Long unattended deployments.", supplier="Amazon UK",
    link=amz("30W solar panel kit charge controller 12V"), basis="Estimate")
row(id="4-04", phase="4", area="Power", item="12 V to 5 V 5 A buck converter x3", spec="USB-C PD output if the P4 is powered over USB.",
    qty=3, unit=8.00, priority="Should", when="Phase 4", why="Battery to node electronics.", supplier="Amazon UK",
    link=amz("12V to 5V 5A buck converter USB C"), basis="Estimate")
row(id="4-05", phase="4", area="Enclosure", item="Hardening per node: IP67 box, acrylic camera window, glands, surge protection x3",
    spec="", qty=3, unit=20.00, priority="Should", when="Phase 4", why="Survives weather and long cable runs.",
    supplier="Amazon UK", link=amz("IP67 enclosure clear lid"), basis="Estimate")
row(id="4-06", phase="4", area="Compute", item="Raspberry Pi 5 (4 GB) + AI HAT (Hailo-8L) x3",
    spec="Only if vision has to run on the node. Audio models can run on the P4 itself (Espressif ESP-DL).", qty=3, unit=125.00,
    count="N", priority="Optional", when="Only once a trained model must run on-node", why="On-node vision AI.",
    supplier="The Pi Hut", link="https://thepihut.com/search?q=raspberry+pi+5+ai+hat", basis="Estimate")
row(id="4-07", phase="4", area="Network", item="4G USB modem", spec="Only if a node is out of Wi-Fi/LoRa range.", qty=1, unit=30.00,
    count="N", priority="Optional", when="Only if needed", why="Backhaul from remote sites.", supplier="Amazon UK",
    link=amz("4G USB modem dongle"), basis="Estimate")


ROADMAP = {
    "0": dict(goal="Turn the idea into a plan you can test, without spending.",
              builds_on="Your brief: multi-sensor nodes, RF first, signed friend/foe, 3-node perimeter, dashboard.",
              adds="Nothing bought. Uses what you own: classic ESP32, RFD868, USB-TTL adapter, laptop, router, phone.",
              builds="Interactive simulation (nodes, perimeter, fusion, friend/foe rules, crossing log). Mic board rev A: KiCad, DRC clean, netlist matches board, footprint checked against TDK's datasheet, JLC cart saved. This plan.",
              gate="Done: plan agreed, parts reviewed, mic board verified (including a third-party Gerber review).",
              unlocks="Phase 1a purchase.",
              evidence="Simulation link, PCB renders, DRC report, datasheet comparison, third-party review, this workbook."),
    "1a": dict(goal="Prove data flows ESP32 to Wi-Fi to laptop to dashboard, and that the CC1101 hears 868 MHz.",
               builds_on="Phase 0's message format and simulation dashboard.",
               adds="E07-900M10S x3 (1 used now), 868 MHz antennas + pigtails, 30 AWG wire. Your classic ESP32 is the node.",
               builds="ESP32 firmware: Wi-Fi UDP stream of a generated 4-channel 48 kHz test tone; CC1101 signal-strength sweep of 863-870 MHz. Laptop: receiver to WAV + JSON, MQTT broker, live RF on the dashboard. Camera tool v0 using your phone or webcam.",
               gate="10-minute test-tone stream with under 1% lost packets, and RFD868 bursts (sent via your USB-TTL adapter) detected at 1-5 m and shown on the dashboard.",
               unlocks="The audio path is proven, so ordering the mic boards only leaves the mics themselves to prove.",
               evidence="Dashboard screen recording, packet-loss log, RF sweep screenshot, wiring photo, log entry."),
    "1b": dict(goal="Real 4-mic audio and a sound direction.",
               builds_on="1a's streaming pipeline: the test tone is swapped for real I2S audio.",
               adds="JLCPCB mic boards (5 PCBs, 4 assembled), tetrahedron frame v0, nylon M2 hardware (logic analyser optional).",
               builds="I2S0 master + I2S1 slave sharing BCLK/LRCLK (48 kHz, 64 clocks per frame, 24-bit); first 20 ms discarded; laptop direction-finding (GCC-PHAT); audio classifier baseline (YAMNet + small head) trained on public drone audio + your bench-motor recordings.",
               gate="All 4 mics live; bearing within about 10-15 degrees in a speaker test at 5-10 m; drone sound recognised in playback.",
               unlocks="Audio can point the camera, so the camera is now worth buying.",
               evidence="Board bring-up photos, multimeter checks, direction plot, classifier confusion matrix."),
    "1c": dict(goal="First full single-node detection of your own drone.",
               builds_on="1b's audio bearing (tells the camera where to look) and 1a's camera tool.",
               adds="innomaker IMX415 4K USB camera, 12 mm lens (if M12), CAA Flyer ID + Operator ID. Your finished drone build.",
               builds="1080p60 live detection with a motion pre-filter; 4K HEVC session recording; sky-negative dataset (birds, planes, insects, clouds); YOLO drone/bird fine-tune; single-node fusion of RF + audio + vision into one track.",
               gate="Your drone detected at 50 m by sound and camera, with fewer than 1 false alarm per hour over a 1-hour session.",
               unlocks="Phase 2: the single-node detector works, so add friend/foe and more bands.",
               evidence="Detection video, false-alarm log, dataset stats, first range numbers."),
    "2a": dict(goal="Every detection type and friend/foe on one node.",
               builds_on="Phase 1 firmware, ported to the P4, plus phase 1 fusion.",
               adds="ESP32-P4-NANO (5 GHz uplink), E22 SX1262, friendly beacon (XIAO + Wio-SX1262 + L76K GNSS), CC2500, RX5808 + antenna, pigtails. The classic ESP32 stays useful as a Remote ID sniffer or bench test beacon.",
               builds="ESP-IDF port; Ed25519-signed beacons with a replay counter; Remote ID decoding (treated as a claim, never as proof); 2.4 and 5.8 GHz scans; Friend/Hostile/Neutral/Unknown rules from the prototype.",
               gate="Beacon drone = Friend; unsigned or replayed beacon = Hostile; non-beaconing 868 MHz transmitter = Hostile; a 25 mW 5.8 GHz test transmitter is detected.",
               unlocks="Node 1 is complete, so take it outside.",
               evidence="Friend/foe test matrix, signed-beacon packet capture, code review notes."),
    "2b": dict(goal="Node 1 runs outdoors all day and records.",
               builds_on="2a's complete node.",
               adds="GPS with PPS, windshields, IP65 box, 2 m stand, power bank (SSD optional).",
               builds="GPS time stamps on every audio block and RF reading; node heartbeat + offline alert; range-test script; mic board rev B (C1 next to the mic's ground ring).",
               gate="8+ hours unattended outdoors, and every sensor's detection range measured with your drone at 25/50/100/200 m.",
               unlocks="The node design is frozen and measured, so copy it twice.",
               evidence="Field photos, uptime log, range table, rev B change note."),
    "2c": dict(goal="Three nodes fix a drone's position and log perimeter crossings.",
               builds_on="The frozen node design (2b) and GPS time.",
               adds="2 more P4s, 8 rev B mic boards, 2 E22s, radios, GPS, frames, windshields, boxes, stands, power banks (GPU PC only if measured need).",
               builds="Time sync across nodes; bearing triangulation + signal-strength trilateration; node heading calibration from the beacon drone's GPS; perimeter entry/exit with a 1 s debounce; alerts. Vision stays at the control post (USB camera).",
               gate="Scripted flight: beacon drone's computed position within about 10-20 m of its GPS; every entry and exit logged; a non-beaconing drone flagged.",
               unlocks="Upgrades chosen from the measured weak spots.",
               evidence="Track vs GPS overlay, crossing log, demo video, final report and reflection."),
    "3": dict(goal="Fix the weakest measured link first, one upgrade at a time.",
              builds_on="Phase 2's range and false-alarm measurements.",
              adds="Per-node IP cameras + PoE; 4-sector 5.8 GHz direction finding; tinySA wideband; node carrier PCB. Optional: zoom camera + servo pan-tilt, thermal, EM272 analog mics.",
              builds="RTSP camera ingest; camera cueing; wideband anomaly detection; carrier PCB from the frozen pin map.",
              gate="Each upgrade must beat the baseline on a measured number (range, bearing error or false alarms).",
              unlocks="Hardware worth hardening for deployment.",
              evidence="Before/after measurements for each upgrade."),
    "4": dict(goal="Nodes that run without mains power or cables.",
              builds_on="Phase 3's hardware.",
              adds="LiFePO4 + solar, buck converters, hardened enclosures, second RFD868 backhaul. Optional: Pi 5 + Hailo for on-node vision.",
              builds="On-node audio model (ESP-DL on the P4); alert-only LoRa / RFD868 links; tamper and heartbeat alerts; open-source release.",
              gate="72-hour unattended run on solar, with alerts reaching the control post without Wi-Fi.",
              unlocks="Real-world pilots (check UK export rules before sending anything abroad).",
              evidence="Power budget, 72-hour log, published designs + dataset."),
}

TASKS = [
    # id, phase, workstream, task, depends, done when, status
    ("T0-1", "0", "Prototype", "Interactive simulation: nodes, perimeter, fusion, friend/foe rules, crossing log", "-", "Published and working", "Done"),
    ("T0-2", "0", "PCB", "Mic board rev A: schematic, routed board, DRC, netlist check, footprint vs datasheet", "-", "Gerbers + BOM + CPL ready", "Done"),
    ("T0-3", "0", "PCB", "JLC cart saved: Standard PCBA, MK1 rotation fixed, assembly remark, cheap shipping", "T0-2", "Cart ready to pay", "Done"),
    ("T0-4", "0", "Evidence", "Start the project log; use this workbook's Decisions tab as the decision record", "-", "First entries written", "To do"),
    ("T1a-1", "1a", "Firmware", "Toolchain: VS Code + PlatformIO + Arduino-ESP32 3.x on the Mac; flash a blink sketch", "-", "Board flashes from the Mac (port /dev/cu.usbserial-*)", "To do"),
    ("T1a-2", "1a", "Laptop", "Message format {node, ts, modality, bearing, class, conf} + Mosquitto MQTT broker on the Mac", "-", "A test message shows on the dashboard", "To do"),
    ("T1a-3", "1a", "Firmware", "Wi-Fi audio stream: generated 4-channel 48 kHz test tone over UDP with sequence numbers", "T1a-1", "Laptop receives it", "To do"),
    ("T1a-4", "1a", "Laptop", "Receiver: WAV per channel, lost/late packet counter, level meters to MQTT", "T1a-2, T1a-3", "Under 1% loss over 10 minutes", "To do"),
    ("T1a-5", "1a", "Hardware", "Wire the E07 to the ESP32 with 30 AWG: VCC 3V3, GND, SCK 18, MOSI 23, MISO 19, CSn 5, GDO0 34, GDO2 35", "Parts arrive", "No shorts between neighbouring pads", "To do"),
    ("T1a-6", "1a", "Firmware", "CC1101 sweep of 863-870 MHz: learn the background, flag bursts, send JSON", "T1a-5", "Channel + signal strength stream on the laptop", "To do"),
    ("T1a-7", "1a", "Test", "RFD868 as the test transmitter via USB-TTL (57600 baud, +++, ATI/ATI5/ATI7, low power, antenna always fitted)", "T1a-6", "Bursts detected at 1-5 m", "To do"),
    ("T1a-8", "1a", "Laptop", "Camera tool v0 with phone/webcam: capture, motion pre-filter, YOLO baseline, save clips on detection", "-", "Clips saved with time stamps", "To do"),
    ("T1a-9", "1a", "Dashboard", "Feed live RF, audio levels and camera detections into the prototype dashboard", "T1a-2, T1a-4, T1a-6", "All three show live", "To do"),
    ("T1b-1", "1b", "Order", "JLC order (5 PCBs / 4 assembled); check ICS-43434 stock and coupon expiry first", "Gate 1a", "Order placed; DFM check passed", "To do"),
    ("T1b-2", "1b", "Hardware", "Bring-up: solder headers; 3V3-GND not shorted; SEL about 100 kOhm to GND; about 0.5 mA", "T1b-1", "All 4 boards pass", "To do"),
    ("T1b-3", "1b", "Firmware", "I2S capture: I2S0 master + I2S1 slave on shared BCLK/LRCLK; 48 kHz, 64 clocks/frame, 24-bit; never clock unpowered mics; drop first 20 ms", "T1b-2", "4 clean channels", "To do"),
    ("T1b-4", "1b", "Hardware", "Tetrahedron frame v0 (15 cm edges), SOUND side outward, mic positions measured", "T1b-2", "Positions known to about 2 mm", "To do"),
    ("T1b-5", "1b", "Laptop", "Direction finding: GCC-PHAT time differences to azimuth + elevation", "T1b-3, T1b-4", "Bearing error under 15 degrees in a speaker test", "To do"),
    ("T1b-6", "1b", "ML", "Audio classifier baseline: YAMNet embeddings + small head; DroneAudioDataset/DREGON + bench-motor + speaker recordings", "T1b-3", "Drone vs not-drone on held-out clips", "To do"),
    ("T1c-1", "1c", "Test target", "Finish your drone build; get CAA Flyer ID + Operator ID; first hovers", "-", "Stable hover", "To do"),
    ("T1c-2", "1c", "Order", "Buy the IMX415 camera (12 mm lens only once the M12 mount is confirmed)", "T1c-1", "4K30 and 1080p60 confirmed", "To do"),
    ("T1c-3", "1c", "Laptop", "Camera tool v1: 1080p60 live detection; 4K HEVC session recording on the Mac's hardware encoder", "T1c-2, T1a-8", "20-minute session recorded with no dropped frames", "To do"),
    ("T1c-4", "1c", "ML", "Dataset: sky negatives + own-drone positives; label; fine-tune YOLO drone/bird", "T1c-3", "Validation score recorded", "To do"),
    ("T1c-5", "1c", "Fusion", "Single-node fusion: audio bearing points the camera's region of interest; RF + audio + vision into one track", "T1b-5, T1c-3", "One track per drone", "To do"),
    ("T1c-6", "1c", "Test", "Phase 1 exit test: your drone at 50 m, 1-hour session, false alarms counted", "T1c-5", "Detected by sound + camera; under 1 false alarm per hour", "To do"),
    ("T2a-1", "2a", "Firmware", "Port to the P4 (ESP-IDF): I2S/TDM, CC1101 over SPI, 5 GHz Wi-Fi via the onboard C5", "Gate 1", "Same results as on the classic ESP32", "To do"),
    ("T2a-2", "2a", "Friend/foe", "Beacon firmware (XIAO + Wio-SX1262 + L76K): id, position, counter, Ed25519 signature; 869.4-869.65 MHz; 10% airtime max", "-", "Node's E22 receives the packets", "To do"),
    ("T2a-3", "2a", "Friend/foe", "Node verification: key list, signature check, replay check (counter); Remote ID treated as a claim only", "T2a-1, T2a-2", "Friend/Hostile matches the test matrix", "To do"),
    ("T2a-4", "2a", "Firmware", "CC2500 2.4 GHz sweep + RX5808 5.8 GHz channel scan", "T2a-1", "Test transmitters detected", "To do"),
    ("T2a-5", "2a", "Firmware", "Remote ID sniffing (Wi-Fi beacon/NAN + BLE) on the onboard C5 or the classic ESP32", "T2a-1", "Remote ID decoded from a test broadcaster", "To do"),
    ("T2a-6", "2a", "Fusion", "Classification rules v2 from the prototype's rule table", "T2a-3, T2a-4", "Dashboard labels match the test matrix", "To do"),
    ("T2b-1", "2b", "Hardware", "Field kit: box, stand, power bank, windshields; GPS PPS wired to a GPIO", "Gate 2a", "Node packed and powered", "To do"),
    ("T2b-2", "2b", "Firmware", "GPS time stamps on every audio block and RF reading", "T2b-1", "Time stamps within 1 ms of GPS time", "To do"),
    ("T2b-3", "2b", "Dashboard", "Heartbeat + node-offline alert", "T1a-9", "Alert fires within 10 s of a node going quiet", "To do"),
    ("T2b-4", "2b", "Test", "Range tests: your drone at 25/50/100/200 m; record what each sensor detects", "T2b-1", "Range table filled in", "To do"),
    ("T2b-5", "2b", "PCB", "Mic board rev B: move C1 next to the MK1 ground ring; rerun DRC and the datasheet check", "T1b-2", "Rev B Gerbers ready", "To do"),
    ("T2b-6", "2b", "Test", "8-hour unattended outdoor run", "T2b-1, T2b-2, T2b-3", "Uptime log with no crashes", "To do"),
    ("T2c-1", "2c", "Build", "Nodes 2 and 3: order the 2c parts + rev B boards; flash the same firmware image", "Gate 2b", "3 identical nodes", "To do"),
    ("T2c-2", "2c", "Fusion", "Multi-node time sync + bearing triangulation (least squares) + signal-strength trilateration", "T2c-1", "Live positions on the map", "To do"),
    ("T2c-3", "2c", "Fusion", "Node heading calibration from the beacon drone's GPS track", "T2c-2", "Heading error under 5 degrees", "To do"),
    ("T2c-4", "2c", "Fusion", "Perimeter: convex hull, entry/exit with 1 s debounce, alerts", "T2c-2", "Every crossing logged in a scripted flight", "To do"),
    ("T2c-5", "2c", "Decision", "Central computer: measure the Mac's load with 3 nodes + camera; buy a used GPU PC only if needed", "T2c-2", "Decision recorded", "To do"),
    ("T2c-6", "2c", "Evidence", "Demo video, report and reflection; open-source the designs and dataset", "T2c-4", "Published", "To do"),
    ("T3-1", "3", "Decision", "Rank weak spots from the phase 2 data; pick one upgrade at a time", "Gate 2c", "Upgrade chosen with a target number", "To do"),
    ("T3-2", "3", "Vision", "Per-node IP cameras over PoE (RTSP ingest)", "T3-1", "Every node streams video", "To do"),
    ("T3-3", "3", "RF", "4-sector 5.8 GHz direction finding", "T3-1", "Bearing to a test video transmitter", "To do"),
    ("T3-4", "3", "RF", "tinySA wideband anomaly sweeps over USB", "T3-1", "Off-band test transmitter flagged", "To do"),
    ("T3-5", "3", "PCB", "Node carrier PCB from the frozen pin map", "T2c-1", "Carrier rev A builds a node with no jumper wires", "To do"),
    ("T4-1", "4", "Power", "Power budget + solar sizing; 72-hour unattended run", "Phase 3", "72 hours without intervention", "To do"),
    ("T4-2", "4", "Firmware", "On-node audio model (ESP-DL) and alert-only LoRa / RFD868 links", "Phase 3", "Alerts arrive with no Wi-Fi", "To do"),
    ("T4-3", "4", "Admin", "Check UK export rules before sending anything abroad", "-", "Answer recorded", "To do"),
]

OWNED = [
    # item, details, used for, phases, notes
    ("Classic ESP32 DevKit", "ESP32-D0WD-V3 rev 3.1, dual-core 240 MHz, Wi-Fi + Bluetooth, 4 MB flash, CH340 USB-serial (no PSRAM listed)",
     "Phase 1 node brain: CC1101 scanner, 4-mic I2S streaming over 2.4 GHz Wi-Fi", "1a-1c, then 2a",
     "Stays useful in phase 2 as a Remote ID sniffer or bench test beacon. On the Mac it appears as /dev/cu.usbserial-*."),
    ("RFDesign RFD868 telemetry modem + spare antenna", "868 MHz long-range serial modem; spare antenna is probably RP-SMA",
     "868 MHz test transmitter now; long-range backhaul once paired (phase 4)", "1a, 4",
     "Never transmit without an antenna. Use low power at close range."),
    ("USB-to-TTL serial adapter", "", "Drives the RFD868 (57600 baud, AT commands)", "1a", ""),
    ("2019 13\" MacBook Pro", "Intel, 8 GB RAM, 256 GB SSD, USB-C only", "Dashboard, receiver, MQTT, 1080p detection, 4K HEVC recording", "All",
     "Needs a 61 W+ USB-C PD charger (the Anker 100 W in your basket is fine)."),
    ("AI training machine", "Separate compute", "Model training", "1b onwards", "Copy recordings here and delete them from the Mac."),
    ("Virgin Media router", "Locked firmware", "Wi-Fi access point / LAN at the control post", "All", "Can't run custom code; don't build a node around it."),
    ("Phone", "4K camera", "Sky recordings now; webcam via Continuity Camera or DroidCam", "1a-1c", "Free stand-in for the IMX415 until your drone flies."),
    ("Mini drones (broken)", "", "Bench motor noise; hang from a pole as a visual target", "1a-1c", ""),
    ("Drone build parts (work in progress)", "", "Becomes the main test target", "1c onwards", "If it has an ELRS receiver, that's the exact control link the scanner hunts."),
    ("Soldering / micro-electronics setup", "Iron, hotplate or hot air, flux, IPA, multimeter (assumed: confirm the multimeter)", "E07 wiring, headers, bodges", "All", ""),
    ("Solder paste", "", "Hand fixes (JLCPCB assembles the mic boards)", "Any", "Keep it in the fridge."),
    ("2.54 mm pin headers", "", "J1 on each mic board", "1b", ""),
    ("Jumper wires", "", "Prototyping", "1a-2c", "Confirm you also have a breadboard (1a-05 if not)."),
    ("24 AWG wire", "", "Longer runs (too thick for the E07 pads)", "1a", ""),
]

DECISIONS = [
    # date, decision, alternatives, why, cost effect, status
    ("25 Oct", "Audio and vision run all the time, not only when RF hears nothing", "RF first, audio/vision as fallback",
     "Fibre-optic and autonomous drones give off no RF", "-", "Decided"),
    ("25 Oct", "Friend = valid Ed25519-signed beacon (id, position, counter); everything else that transmits is Hostile",
     "Trust Remote ID / any valid RF", "Remote ID has no cryptography and is easy to fake; the counter stops replays", "-", "Decided"),
    ("25 Oct", "Virgin Media router used only as a Wi-Fi access point / LAN", "Repurpose it as a node", "Locked firmware", "-", "Decided"),
    ("27 Oct", "RFD868 = long-range backhaul later (needs a second unit); test transmitter now", "Use it as a detector",
     "It hops channels and can't be tuned to listen; it only links to another RFD", "-", "Decided"),
    ("27 Oct", "Machine learning runs on the laptop; no Pis until a trained model justifies them", "Pi 5 + Hailo per node",
     "Cost; nodes only need to capture and stream", "Saves about £125+ per node", "Decided"),
    ("27 Oct", "No Tapo / finished cameras: bare sensors on lenses", "Tapo C210 pan-tilt", "Your requirement: better quality, bare-bones", "-", "Decided"),
    ("27 Oct", "ESP32-P4 (Waveshare P4-NANO, WIFI6-DB with ESP32-C5) as the eventual node brain", "Heltec LoRa32, XIAO S3 Sense",
     "Fastest ESP32, 3 I2S ports, Ethernet; the C5 adds 5 GHz Wi-Fi", "-", "Decided"),
    ("27 Oct", "CC1101 via Ebyte E07-900M10S (868/915 MHz, IPEX)", "ChicBosom / Elecbee / AYWHP CC1101", "Those are 433 MHz boards and would be deaf at 868", "-", "Decided"),
    ("27 Oct", "Genuine ICS-43434 on our own PCB", "Amazon / AliExpress / eBay breakouts", "Clones and 'frequently returned' listings; the part is end-of-life", "-", "Decided"),
    ("27 Oct", "Rule: never design RF circuitry ourselves; use ready-made radio modules", "Custom RF boards",
     "RF layout and certification are the hard part", "-", "Decided"),
    ("27 Oct", "Camera moved off the P4 to a USB IMX415 on the laptop", "OV5647 / IMX219 / MIPI IMX415 on the P4",
     "The P4's image processor caps at 1080p and has no IMX415 driver; the laptop does the ML anyway", "-", "Decided"),
    ("27 Oct", "Later camera plan: wide 4K spotting camera + zoom camera on a pan-tilt, thermal for night", "One better camera",
     "No single lens can both spot and identify", "Phase 3 spend", "Decided"),
    ("27 Oct", "DigiKey order dropped; JLCPCB assembles the mic boards from LCSC stock", "DigiKey chips + passives, hand-soldered",
     "Backorders, £22 shipping, hand-reflow risk", "Saves about £93 (the GPS was only in it for free shipping)", "Decided"),
    ("28 Oct", "Standard PCBA ($25 setup) instead of hand-fitting the mics", "Economic PCBA + mics from LCSC",
     "Economic can't place the mic; buying mics separately adds its own fees", "About +$10-15 net", "Decided"),
    ("28 Oct", "Assemble 4 boards (of 5 PCBs) for rev A", "10 or 5 assembled", "First revision; rev B is planned for nodes 2-3; 4 is the tetrahedron minimum",
     "Saves about $25-30 vs 10", "Decided"),
    ("28 Oct", "Global Standard Direct Line shipping, HASL with lead, best coupon", "DHL Express, ENIG", "Cheaper; HASL is fine for prototypes",
     "Saves about $15-25", "Decided"),
    ("28 Oct", "MK1 rotated in JLC's viewer (90 degrees then 180) until the pin-1 dot sat top-left; Confirm Placement = Yes; no board cleaning", "-",
     "JLC's part model was rotated relative to KiCad; the datasheet forbids washing", "-", "Done"),
    ("28 Oct", "Phase 1 split into 1a / 1b / 1c; buy the next part only once the previous step works", "Buy phase 1 in one go",
     "Spreads cost and proves each step", "Phase 1 up-front spend from about £250 to about £39", "Decided"),
    ("28 Oct", "E07 test board dropped: RFD868 + USB-TTL is the 868 MHz test transmitter", "E07-900MBL-01 (£10.12)", "You already own both", "Saves £10.12 + delivery", "Decided"),
    ("28 Oct", "Pardarsey pigtails dropped from phase 1", "Buy separately", "The Nelawya kit includes 2 IPEX to SMA-female cables", "Saves £6.86", "Decided"),
    ("28 Oct", "microSD dropped", "32 GB card", "The laptop records everything", "Saves £9-18", "Decided"),
    ("28 Oct", "Waveshare KIT-C rejected", "KIT-C £43.99", "Probably the 2.4 GHz-only C6 board; PoE and the OV5647 not needed", "Saves £19", "Decided"),
    ("28 Oct", "PoE only for a test field with network cameras; real deployment = battery/solar + wireless", "PoE everywhere", "Nobody runs Ethernet across a front line", "-", "Decided"),
    ("28 Oct", "Keep the IMX415 as the camera choice, but defer it until your drone flies; use your phone until then", "1080p STARVIS camera now; buy IMX415 now",
     "4K data can be downscaled, never upscaled; nothing to film yet", "Defers £73.48", "Decided"),
    ("28 Oct", "12 mm lens deferred until the M12 mount is confirmed and the drone flies", "Buy now", "Close-range tests don't need it", "Defers £9.19", "Decided"),
    ("28 Oct", "Keep the Nelawya antennas rather than using the RFD868's spare", "RFD spare + RP-SMA pigtail", "RFD antennas are usually RP-SMA; saving would be £0-5", "-", "Decided"),
    ("28 Oct", "30 AWG silicone wire kit (LightingWill)", "uxcell 30 AWG wire-wrap (£9.59)", "Flexible, colour-coded", "+£4.40", "Decided"),
    ("28 Oct", "Classic ESP32 (owned) runs phase 1; the P4 moves to phase 2a", "P4 now", "The camera is on the laptop, so phase 1 only needs SPI + 2 I2S + Wi-Fi",
     "Saves £24.99 now", "Recommended (P4 still in your basket)"),
    ("28 Oct", "GPS: cheap ATGM336H / NEO-M8N module with PPS instead of the SparkFun MAX-M10S", "SparkFun + Bingfu antenna",
     "PPS timing is what matters for stationary nodes", "Saves about £35 per node", "Proposed"),
    ("28 Oct", "Phase 2 perimeter uses audio + RF at every node and the camera at the control post; per-node cameras wait for phase 3 (IP cameras + PoE)",
     "A USB camera per node", "USB cables stop at about 5 m", "Per-node cameras + PoE (about £255) wait for phase 3", "Proposed"),
    ("28 Oct", "Correction: CAA Operator ID costs £11.79 a year (Flyer ID is free)", "-", "Earlier in the chat I said it was free", "+£11.79", "Correction"),
    ("28 Oct", "Correction: phase 1a basket is £39.45, and JLC mic boards are about £65-70 including VAT", "-",
     "My earlier figures (£37 and about £50) left out the silicone wire price difference and UK VAT", "-", "Correction"),
]

# Everything discussed: item, area, first discussed, status, where now (phase / shopping ID / tab), why, price seen, link
E = [
    # Compute
    ("Raspberry Pi 5 (4 GB) + active cooler", "Compute", "25 Oct", "Deferred", "4-06", "Only if a trained vision model must run on the node", "about £60", ""),
    ("Raspberry Pi AI Kit / AI HAT (Hailo-8L)", "Compute", "25 Oct", "Deferred", "4-06", "As above", "about £70", ""),
    ("Raspberry Pi 4 (2 GB, used)", "Compute", "27 Oct", "Dropped", "-", "You chose to avoid Pis; nodes only stream", "about £30 used", ""),
    ("microSD for a Pi (32-64 GB)", "Compute", "25 Oct", "Dropped", "-", "Went with the Pi", "£5-10", ""),
    ("Seeed XIAO ESP32-S3 Sense (OV2640 camera)", "Compute", "27 Oct", "Dropped", "-", "640x480 camera too weak; camera moved to the laptop", "£14", ""),
    ("AI-Thinker ESP32-CAM", "Compute", "27 Oct", "Dropped", "-", "Few free pins, weak camera", "£7", ""),
    ("Heltec WiFi LoRa32 V3", "Compute / RF", "27 Oct", "Dropped", "-", "Replaced by dedicated modules (E07 scanning, E22 LoRa)", "£18-20", ""),
    ("Classic ESP32 DevKit (ESP32-D0WD-V3)", "Compute", "28 Oct", "Owned", "Owned tab", "Phase 1 node brain; reused in phase 2", "owned", ""),
    ("Waveshare ESP32-P4-NANO-WIFI6-DB", "Compute", "27 Oct", "Planned", "2a-01, 2c-01", "Moved out of phase 1 on 28 Oct (still in your basket)", "£24.99", "https://www.waveshare.com/esp32-p4-nano-wifi6-db.htm"),
    ("Waveshare ESP32-P4-NANO-KIT-C", "Compute", "28 Oct", "Rejected", "-", "Probably 2.4 GHz-only C6; PoE/camera not needed", "£43.99", ""),
    ("ESP32-C5 dev board (ESP32-C5-WROOM-1)", "Compute / RF", "27 Oct", "Optional", "2a-10", "The P4's onboard C5 comes first", "£14.39", ""),
    ("Dell Wyse 3040 thin client", "Compute", "27 Oct", "Not pursued", "-", "Close to Pi cost", "about £25", ""),
    ("Old Android phones as nodes", "Compute", "27 Oct", "Not pursued", "-", "No sound direction; RF still needed", "£0-25", ""),
    ("Used desktop with NVIDIA GPU", "Compute", "28 Oct", "Optional", "2c-17", "Only if the Mac can't keep up", "£150-250", ""),
    ("2019 13\" MacBook Pro", "Compute", "28 Oct", "Owned", "Owned tab", "Central computer for now", "owned", ""),
    ("Anker 100 W USB-C charger", "Power", "28 Oct", "Personal (not counted)", "-", "Your Mac needs 61 W+ USB-C PD; any 65-100 W GaN charger works", "£26.99", ""),
    # Cameras
    ("Raspberry Pi Camera Module 3 Wide", "Vision", "25 Oct", "Dropped", "-", "Pi path dropped", "£35", ""),
    ("PlayStation 3 Eye (camera + 4 mics)", "Vision", "27 Oct", "Dropped", "-", "640x480; mics in a line", "£5 used", ""),
    ("TP-Link Tapo C210 / C110 / C510W / C520WS", "Vision", "27 Oct", "Rejected", "-", "You wanted bare, better sensors", "£20-55", ""),
    ("OV5647 camera with M12 mount (eBay 142651237208)", "Vision", "27 Oct", "Dropped", "-", "Camera moved off the P4", "about £12", "https://www.ebay.co.uk/itm/142651237208"),
    ("Dealikee OV5647 with IR-cut", "Vision", "27 Oct", "Dropped", "-", "As above", "£14.99", ""),
    ("Arducam 8 MP IMX219 (175 degree M12)", "Vision", "27 Oct", "Rejected", "-", "Third-party P4 driver, fisheye lens, Amazon US", "£31.67", ""),
    ("Raspberry Pi Camera Module 3 (IMX708)", "Vision", "27 Oct", "Skipped", "-", "Fixed lens; P4 driver unconfirmed", "£25-35", ""),
    ("Raspberry Pi HQ Camera (IMX477)", "Vision", "27 Oct", "Not possible", "-", "No P4 driver", "£50", ""),
    ("Arducam IMX415 '15-15pin' (MIPI)", "Vision", "27 Oct", "Rejected", "-", "MIPI, not USB; no P4 driver", "£44.14", ""),
    ("DFRobot 4K USB camera IMX415 (FIT1043)", "Vision", "27 Oct", "Alternative", "1c-01", "Same sensor, UVC; out of stock, 1 per customer", "£26.04", "https://www.dfrobot.com/product-3134.html"),
    ("eBay 'IMX415 8MP USB' (csmtoug6, 206434778743)", "Vision", "27 Oct", "Rejected", "-", "Photo shows a MIPI ribbon; no returns", "£27.59", "https://www.ebay.co.uk/itm/206434778743"),
    ("eBay '8MP 4K USB 3.0 IMX415' (SP16889, 188562854234)", "Vision", "27 Oct", "Alternative", "1c-01 alt", "Clearly USB 3.0 + M12; no returns", "£61.19", "https://www.ebay.co.uk/itm/188562854234"),
    ("innomaker USB 3.0 UVC IMX415", "Vision", "27 Oct", "Planned", "1c-01", "30-day returns, 1080p60 mode, known brand", "£68.99 + £4.49", ""),
    ("1080p STARVIS USB camera (IMX291/307/462)", "Vision", "28 Oct", "Alternative", "-", "Saves about £45, but half the range", "£17-25", ""),
    ("PATIKIL 12 mm 5 MP M12 lens", "Vision", "27 Oct", "Planned", "1c-02", "Only once the M12 mount is confirmed", "£9.19", ""),
    ("Annadue 16 mm 5 MP M12 lens", "Vision", "27 Oct", "Optional", "1c-05", "Longer-range identification", "£8.73", ""),
    ("4 mm M12 lens", "Vision", "27 Oct", "Dropped", "-", "The camera's stock lens is already wide", "", ""),
    ("Arducam M12 lens set", "Vision", "27 Oct", "Rejected", "-", "Lenses you won't use", "£73.53", ""),
    ("M12 IR-cut filter (650 nm)", "Vision", "27 Oct", "Optional", "-", "Only if colours look pink", "about £3", ""),
    ("Camera ribbon 30-50 cm (15/22-pin)", "Vision", "27 Oct", "Dropped", "-", "No camera on the P4", "about £3", ""),
    ("Sony STARVIS IP camera board (OpenIPC)", "Vision", "27 Oct", "Planned", "3-04", "Per-node cameras in phase 3", "£25-45", "https://openipc.org/"),
    ("30x zoom block camera (IP)", "Vision", "27 Oct", "Optional", "3-09", "Identification at 500 m+", "$75-300", ""),
    ("20-30x ONVIF PTZ security camera", "Vision", "27 Oct", "Alternative", "3-09", "Less DIY, weatherproof", "£150-300", ""),
    ("Thermal camera (256x192 to 384x288)", "Vision", "27 Oct", "Optional", "3-11", "Night detection", "£150-600", ""),
    ("Your phone as 4K camera / webcam", "Vision", "28 Oct", "Owned", "Owned tab", "Stand-in until your drone flies", "owned", ""),
    # Audio
    ("ReSpeaker 4-Mic Array", "Audio", "25 Oct", "Dropped", "-", "Mics too close together", "£35", ""),
    ("INMP441 I2S mics", "Audio", "25 Oct", "Dropped", "-", "ICS-43434 is quieter (65 vs 61 dB SNR)", "about £2 each", ""),
    ("ICS-43434 breakout (Amazon, Pinafresa)", "Audio", "27 Oct", "Rejected", "-", "'Frequently returned'; not genuine-guaranteed", "£7.49 each", ""),
    ("ICS-43434 AliExpress 5-packs", "Audio", "27 Oct", "Rejected", "-", "Not genuine-guaranteed", "£22.77 / £28.01", ""),
    ("ICS-43434 eBay ModuleMe breakout", "Audio", "27 Oct", "Rejected", "-", "Copy of an open-source board; chip unknown", "£8.39", ""),
    ("ICS-43434 bare chips (DigiKey 1428-1066-1-ND)", "Audio", "27 Oct", "Dropped", "-", "JLC fits genuine chips from LCSC (C5656610)", "£2.23 each", "https://www.digikey.co.uk/en/products/detail/tdk-invensense/ICS-43434/6140298"),
    ("Custom mic board rev A (JLCPCB)", "Audio / PCB", "27 Oct", "Planned", "1b-01 to 1b-04", "Genuine chip, locking connector, damping + pull-downs, SOUND mark", "about £67 incl. VAT", ""),
    ("Custom mic board rev B", "Audio / PCB", "28 Oct", "Planned", "2c-02 to 2c-04", "C1 moved next to the ground ring", "", ""),
    ("DigiKey passives (KEMET C0603C104K5RACTU, Murata GRM188R61C105KA12D, Stackpole RMCF0603FG100K, Yageo RC0603FR-0733RL)", "Audio / PCB", "27 Oct", "Dropped", "-", "JLC basic parts instead (C14663, C15849, C25803, C23140)", "pennies each", ""),
    ("Samsung CL10B104KB8NNNC / CL10A105KB8NNNC, Yageo RC0603FR-07100KL / -13100KL", "Audio / PCB", "27 Oct", "Dropped", "-", "Backordered at DigiKey", "", ""),
    ("Yageo AR0603FR-07100KL, RC0603FR-10100KL", "Audio / PCB", "27 Oct", "Dropped", "-", "Duplicate 100 kOhm lines", "£8.17 / £0.56", ""),
    ("Sullins PRPC040SAAN-RC header strips", "Audio / PCB", "27 Oct", "Dropped", "-", "You own headers", "£0.78 each", ""),
    ("JST-GH SM06B-GHS-TB sockets, GHR-06V-S housings, SSHL-002T-P0.2 crimps", "Audio / PCB", "27 Oct", "Deferred", "3-14", "For the carrier board; buy pre-made cables", "£0.37 / £0.20 / £0.10", ""),
    ("Chip Quik SMD291AX10T4 solder paste", "Tools", "27 Oct", "Owned", "Owned tab", "You have paste", "about £19-20", ""),
    ("JLCPCB stencil (0.10 mm, non-framework)", "PCB", "27 Oct", "Not needed", "-", "Standard PCBA includes one", "about £7", ""),
    ("Foam + faux-fur windshields", "Audio", "27 Oct", "Planned", "2b-03, 2c-12", "Biggest outdoor gain", "£5-8", ""),
    ("Tetrahedron mic frame (15 cm)", "Audio", "27 Oct", "Planned", "1b-05, 2c-13", "3D geometry gives height as well as direction", "£2-3", ""),
    ("M2 nylon screws / standoffs", "Audio", "27 Oct", "Planned", "1b-06", "Non-conductive mounting", "about £7", ""),
    ("Primo EM272 capsules + ES7210 ADC board", "Audio", "27 Oct", "Optional", "3-12", "Quiet rural sites only", "about £80", ""),
    ("ESD wrist strap", "Tools", "28 Oct", "Not needed", "-", "Only for hand-fitting mics; JLC fits them", "", ""),
    # RF
    ("RTL-SDR Blog v4", "RF", "27 Oct", "Not pursued", "-", "CC1101 sweeps cover 868/915 MHz; tinySA later for wideband", "£35-40", ""),
    ("RTL-SDR Blog v3 / Nooelec NESDR / generic RTL2832U + R820T2", "RF", "27 Oct", "Not pursued", "-", "As above", "£8-30", ""),
    ("RFDesign RFD868 (yours) + spare antenna", "RF", "27 Oct", "Owned", "Owned tab", "Test transmitter now; backhaul later", "owned", ""),
    ("Second RFD868", "RF", "27 Oct", "Planned", "4-01", "Long-range backhaul", "£97.53-140", ""),
    ("FTDI / USB-TTL serial adapter", "RF", "27 Oct", "Owned", "Owned tab", "Drives the RFD868", "owned", ""),
    ("ChicBosom CC1101 (Amazon)", "RF", "27 Oct", "Rejected", "-", "433 MHz version", "£8.09", ""),
    ("Elecbee / AYWHP CC1101 modules", "RF", "27 Oct", "Rejected", "-", "433 MHz versions", "£7.89-12.99", ""),
    ("Ebyte E07-M1101D (blue board)", "RF", "27 Oct", "Rejected", "-", "Believed to be the 433 MHz version", "£3.23", ""),
    ("Ebyte E07-900M10S (IPEX)", "RF", "27 Oct", "In basket", "1a-01", "x3: one per node", "£2.99 + £6.50", "https://www.cdebyte.com/products/E07-900M10S"),
    ("Ebyte E07-900MBL-01 test board", "RF", "27 Oct", "Dropped", "-", "RFD868 + USB-TTL is the test transmitter", "£10.12", ""),
    ("Nelawya 868 MHz antennas + IPEX pigtails", "RF", "27 Oct", "In basket", "1a-02, 2a-03, 2c-06", "Kit #1 now; #2 and #3 later", "£9.99", "https://www.amazon.co.uk/dp/B0D359GRPZ"),
    ("Pardarsey 4 x IPEX to SMA-female pigtails", "RF", "27 Oct", "Planned", "2a-09, 2c-10", "Dropped from phase 1 (Nelawya includes 2)", "£6.86", ""),
    ("TUOLNK RP-SMA female to IPX pigtails", "RF", "27 Oct", "Rejected", "-", "RP-SMA doesn't mate with SMA antennas", "£9.98", ""),
    ("TUOLNK SMA-female to U.FL MHF1 (15 / 30 cm)", "RF", "27 Oct", "Alternative", "2a-09", "Also correct", "£9.48-9.58", ""),
    ("Right-angle SMA to MHF4 pigtails", "RF", "27 Oct", "Rejected", "-", "MHF4 is smaller than the E07's socket", "£7.99", ""),
    ("Eightwood GSM thumb 868 MHz antenna", "RF", "27 Oct", "Not chosen", "-", "Nelawya kit includes pigtails", "£6.99", ""),
    ("8.2 cm quarter-wave wire antenna", "RF", "28 Oct", "Alternative", "-", "Only with the stamp-hole E07", "£0", ""),
    ("Ebyte E22-900M22S (SX1262)", "RF", "27 Oct", "Planned", "2a-02, 2c-05", "Friendly beacons + LoRa mesh", "about £6", ""),
    ("CC2500 module (+ PA/LNA)", "RF", "27 Oct", "Planned", "2a-08, 2c-09", "2.4 GHz control links", "about £7", ""),
    ("RX5808 (SPI-modded) + omni antenna", "RF", "27 Oct", "Planned", "2a-06, 2c-07", "Analogue FPV video", "about £8", ""),
    ("5.8 GHz patch antennas (4 per node)", "RF", "27 Oct", "Planned", "3-02", "Direction to the video transmitter", "about £8 each", ""),
    ("tinySA Ultra", "RF", "27 Oct", "Planned", "3-03", "Wideband (off-standard frequencies)", "about £130", ""),
    ("Remote ID sniffing (ESP32-C5 / onboard C5 / classic ESP32)", "RF", "27 Oct", "Planned", "T2a-5", "Claimed ID only, never proof", "free", ""),
    # Timing
    ("u-blox NEO-M8N GPS", "Timing", "25 Oct", "Alternative", "2b-01", "Has PPS", "£8-15", ""),
    ("NEO-6M GPS", "Timing", "27 Oct", "Alternative", "-", "Older, cheapest", "about £5", ""),
    ("ATGM336H GPS (with PPS)", "Timing", "27 Oct", "Recommended", "2b-01, 2c-11", "Cheap, has PPS", "£8-15", ""),
    ("SparkFun MAX-M10S breakout (1568-18037-ND)", "Timing", "27 Oct", "Optional", "2b-02", "Premium alternative", "£34.33 + VAT", "https://www.digikey.co.uk/en/products/detail/sparkfun-electronics/18037/16719314"),
    ("Bingfu active GPS antenna (SMA male)", "Timing", "27 Oct", "Optional", "2b-02", "Only with the SparkFun board", "£8.98", ""),
    ("Sourcing map 90-degree active GPS antenna", "Timing", "27 Oct", "Not chosen", "-", "Bingfu chosen", "£8.89", ""),
    # Power / network / mounting
    ("12 V LiFePO4 battery (about 20 Ah)", "Power", "25 Oct", "Planned", "4-02", "Deployment power", "about £60-65", ""),
    ("12 V to 5 V 5 A buck converter", "Power", "25 Oct", "Planned", "4-04", "", "about £8-10", ""),
    ("20-50 W solar panel + charge controller", "Power", "25 Oct", "Planned", "4-03", "", "about £40-45", ""),
    ("IP65 enclosure + cable glands", "Enclosure", "25 Oct", "Planned", "2b-04, 2c-14", "", "about £12-15", ""),
    ("Clear acrylic camera window", "Enclosure", "25 Oct", "Planned", "4-05", "", "", ""),
    ("Pole / tripod (2-3 m)", "Mounting", "25 Oct", "Planned", "2b-05, 2c-15", "", "about £10-15", ""),
    ("20,000 mAh USB-C PD power bank", "Power", "27 Oct", "Planned", "2b-06, 2c-16", "Day-long field tests", "about £18", ""),
    ("10,000 mAh power bank", "Power", "27 Oct", "Superseded", "2b-06", "20,000 mAh chosen", "about £10", ""),
    ("4-port PoE+ switch", "Network", "27 Oct", "Planned", "3-06", "Only with network cameras", "about £35-45", ""),
    ("PoE splitter (12 V) + 12 V to 5 V", "Network", "27 Oct", "Planned", "3-07", "", "about £10-12", ""),
    ("Outdoor Cat5e 30 m (x3)", "Network", "27 Oct", "Planned", "3-08", "", "about £15 each", ""),
    ("Waveshare PoE module for the P4-NANO", "Network", "28 Oct", "Alternative", "3-07", "Sold in kits; standalone price unconfirmed", "about £8-10", ""),
    ("Silvertel Ag5300 PoE module", "Network", "27 Oct", "Optional", "-", "Solder-down PoE on the carrier board", "", ""),
    ("1 TB external SSD", "Storage", "27 Oct", "Optional", "2b-07", "Only if the Mac fills up", "about £50-60", ""),
    ("4G USB modem", "Network", "25 Oct", "Optional", "4-07", "Only if out of range", "about £30", ""),
    ("Virgin Media router", "Network", "25 Oct", "Owned", "Owned tab", "Access point / LAN only", "owned", ""),
    ("Mosquitto MQTT, WireGuard, TimescaleDB, Leaflet (offline tiles)", "Software", "25 Oct", "Planned (free)", "Build Tasks", "Server stack", "free", ""),
    ("1 m USB extension (SDR noise)", "Tools", "27 Oct", "Dropped", "-", "Went with the SDR", "£2", ""),
    ("USB-C to USB-A adapter / hub", "Tools", "28 Oct", "If not owned", "1a-04", "The Mac is USB-C only", "about £6", ""),
    ("Active USB extension (camera at a window)", "Vision", "27 Oct", "Optional", "1c-06", "", "about £12", ""),
    ("Small tripod / clamp for the camera", "Vision", "27 Oct", "Optional", "1c-07", "", "about £8", ""),
    ("Breadboard", "Tools", "27 Oct", "If not owned", "1a-05", "", "£4-6", ""),
    ("ELEGOO 120-piece jumper wires", "Tools", "27 Oct", "Owned", "Owned tab", "You have jumper wires", "£6.99", ""),
    ("Soldering iron kit (Pinecil-type)", "Tools", "27 Oct", "Owned", "Owned tab", "You have a setup", "£25-35", ""),
    ("Multimeter, flux, IPA, hotplate / hot air", "Tools", "27 Oct", "Owned (assumed)", "Owned tab", "Confirm the multimeter", "", ""),
    ("uxcell 30 AWG wire-wrap (650 ft)", "Tools", "27 Oct", "Replaced", "1a-03", "Silicone kit chosen", "£9.59", ""),
    ("LightingWill 30 AWG silicone wire kit", "Tools", "28 Oct", "In basket", "1a-03", "", "£13.99", ""),
    ("24 AWG wire", "Tools", "28 Oct", "Owned", "Owned tab", "Too thick for the E07 pads", "owned", ""),
    ("USB logic analyser (24 MHz, 8 ch)", "Tools", "27 Oct", "Optional", "1b-07", "Debugs the mics fast", "£8-26", ""),
    ("microSD 32 GB (Lexar / Integral / Netac)", "Storage", "27 Oct", "Dropped", "-", "The laptop records", "£17.99 / £12.95 / £9.34", ""),
    ("MG90S pan-tilt kit", "Vision", "27 Oct", "Optional", "2a-11", "Cheap camera pointing", "about £6", ""),
    ("Feetech STS3215 (12 V) x2 + bracket + bus servo adapter", "Vision", "27 Oct", "Optional", "3-10", "Precise pointing for the zoom camera", "about £41-70", ""),
    ("Node carrier PCB", "PCB", "27 Oct", "Planned", "3-13", "Once the pin map is frozen", "about £60-80", ""),
    ("Friendly-beacon PCB", "PCB", "27 Oct", "Optional", "3-15", "Batch with the carrier", "about £30", ""),
    ("Full custom P4 node board (4-layer)", "PCB", "27 Oct", "Not planned", "-", "Only when building many nodes", "", ""),
    ("XIAO ESP32-S3 + Wio-SX1262 + L76K (friendly beacon)", "Friend/foe", "27 Oct", "Planned", "2a-04, 2a-05", "Your drone's signed beacon", "about £22", ""),
    # Test / legal / data
    ("Your mini drones (broken)", "Test target", "28 Oct", "Owned", "Owned tab", "Bench motors + visual target", "owned", ""),
    ("Your drone build (work in progress)", "Test target", "28 Oct", "Owned", "Owned tab", "Main test target from 1c", "owned", ""),
    ("R07-type toy drone", "Test target", "27 Oct", "Optional", "1c-08", "Only if your build stalls", "£25-60", ""),
    ("CAA Flyer ID", "Legal", "27 Oct", "Planned", "1c-04", "Free, 5 years", "£0", ""),
    ("CAA Operator ID", "Legal", "27 Oct", "Planned", "1c-03", "£11.79 a year (earlier I wrongly said free)", "£11.79", "https://www.caa.co.uk/drones/getting-started-with-drones-and-model-aircraft/get-an-operator-id"),
    ("Public datasets: DroneAudioDataset, DREGON, Anti-UAV, Drone-vs-Bird, Roboflow", "Data", "28 Oct", "Planned (free)", "T1b-6, T1c-4", "Training data before your drone flies", "free", ""),
    ("Interactive simulation prototype", "Software", "25 Oct", "Done", "Phase 0", "Fusion + friend/foe logic to reuse", "free", "https://claude.ai/artifact/LrZQNmFB3AewDVWKh6xna2"),
    ("Mic board KiCad project (hardware/sentinel-mic in the repo)", "PCB", "27 Oct", "Done", "Phase 0", "Rev A ready to order", "free", ""),
]
