# NES: installing the Lava RGB 2.0 / 2.1

From the factory, the NES front-loader only outputs composite and RF: a soft, smeared picture. The **Lava RGB** board (versions 2.0 and 2.1) taps the video chip (PPU) directly and gives you **RGB, S-Video and clean composite**, plus 8 colour palettes and an in-game reset.

!!! warning "Advanced install"
    You have to **remove the PPU** (40 pins) and the **original power/A/V module** from the motherboard. You need a good desoldering tool and some patience. Not comfortable? PixelNet can [install it for you](https://pixelnet.ca/products/lava-rgb-nes).

!!! info "Sources"
    This guide is based on the instructions that come with the kit and on a [detailed public build log](https://amaiorano.io/2025/09/03/lava-rgb.html){ target=_blank } (NES-CPU-10 board). The diagrams on this page are PixelNet originals.

!!! note "Our photos"
    The photos on this page come from a PixelNet install of a **Lava RGB 2.1** with its power unit, on a **NES-CPU-11** motherboard (December 2026). The steps are the same for the 2.0.

## What it does

- **RGB, S-Video and composite** generated straight from the PPU: no more NES composite blur.
- **8 palettes** you can switch from the controller.
- **In-game reset (IGR):** reset the game from the controller.
- A **new power/A/V module** with a DIN connector (Saturn style) replaces the original module (optional, see below).

![The Lava RGB VER 2.1 board, before the install](../assets/guides/nes-lava-rgb/lava21-board.jpg){ .pn-photo }


## Compatibility

| Console | Compatible | Note |
|---|---|---|
| **NES-001** (front-loader, NTSC) | ✅ | This guide |
| **Famicom / AV Famicom** | ✅ | Different install: follow the kit instructions |
| NES-101 (top-loader) | ⚠️ | Not covered here |

The motherboard revision is printed on the board (for example **NES-CPU-10**).

## What you need

**Kit (Lava RGB 2.0 or 2.1):**

- The Lava RGB mod board
- The replacement power/A/V module (with DIN connector): *optional*, only in some kits. See [the note below](#steps)
- A 12-wire connector
- Two 20-pin headers (square pins)

![The 2.1 power unit: DC jack, switch and DIN A/V connector, with composite and audio RCA jacks at the back](../assets/guides/nes-lava-rgb/lava21-power-unit.jpg){ .pn-photo }

**To buy separately:**

- A **40-pin DIP socket** (if you want the board to be removable, recommended)
- **Two 20-pin machined (round) pin headers**: they hold much better in the socket than the square ones in the kit
- A **NES-001 cap kit** (recommended: the capacitors are 35+ years old)
- *Optional:* a **47 kΩ** resistor for expansion audio
- *Optional:* a SNES multi-out connector + 8-wire ribbon, if you prefer a SNES RGB cable to the DIN

**Tools:** soldering iron, flux, **desoldering gun** (or a good pump), solder wick, flush cutters, multimeter.

## Two install methods

| Method | How | Pros / cons |
|---|---|---|
| **Kit instructions** | Mod board soldered **directly** to the motherboard | Simpler, but hard to remove later |
| **Socketed** (PixelNet recommendation) | Socket on the motherboard, PPU soldered **onto the mod board** | The board can be pulled out for service; needs round pin headers |

![The two install methods: soldered directly or socketed](../assets/guides/nes-lava-rgb/lava-methods-en.png){ .pn-diagram }

The steps below follow the **socketed** method.

!!! tip "The new power unit is optional"
    You don't have to replace the power/A/V module. The Lava RGB works with the original module too, but the wiring is different: skip steps 3 and 7, and run the **8 video wires (GND to CS#)** to the output connector you add instead (for example a SNES multi-out), following the kit's diagram. The steps below use the new power unit.

    **Something to weigh** if you install the new unit:

    - **You lose the RF output** (the coax jack): the DIN port takes its place.
    - **The shell needs a small modification:** the DIN port doesn't fit the RF opening as is.
    - **It's less solid** than the original module, because it only holds on the motherboard by its **5 pins**. Plugging and unplugging cables at the back puts stress on those joints. If you only use it for power (RGB going out through a multi-out, for example), it's not an issue.

## Steps

### 1. Open the console and remove the motherboard

Remove the shell screws, the cartridge slot (the "72-pin connector") and pull the motherboard out. Note the board revision (ours: **NES-CPU-11**).

### 2. Remove the PPU

The PPU is the 40-pin video chip. Add fresh solder and flux on every pin, then clear each pin with the desoldering gun. Pins on the large **ground plane** hold heat: add solder, wait, desolder again. When every pin moves freely, lift the PPU out without forcing it.

![Desoldering gun on the PPU pins, under the motherboard](../assets/guides/nes-lava-rgb/nes-ppu-desolder.jpg){ .pn-photo }

![Clean, empty holes: the pin is free](../assets/guides/nes-lava-rgb/nes-ppu-pads-clear.jpg){ .pn-photo }

### 3. Remove the original power/A/V module

1. Flux the **4 large anchor pins** of the metal case and remove the solder (gun, then wick).
2. Pry off the module's metal cover.
3. From the inside, desolder the module's **5 pins**.
4. Rock the module free. **The 5 pins stay on the motherboard**: the new module solders onto them.

![The original power/A/V module, still on the motherboard](../assets/guides/nes-lava-rgb/nes-original-av-module.jpg){ .pn-photo }

![Module removed: the 5 pins stay on the motherboard](../assets/guides/nes-lava-rgb/nes-module-5-pins.jpg){ .pn-photo }

### 4. Lay the capacitors flat

Three capacitors on the motherboard are too tall: the mod board won't fit over them. Replace them (cap kit) and **lay them flat** before soldering. Same capacitance, voltage equal or higher, respect polarity.

![Before: the original capacitor stands too tall](../assets/guides/nes-lava-rgb/nes-caps-before.jpg){ .pn-photo }

![After: new capacitor, laid flat](../assets/guides/nes-lava-rgb/nes-caps-after.jpg){ .pn-photo }

### 5. Prepare the mod board

1. Solder the **40-pin socket** in place of the PPU, **notch on the same side** as the original chip.
2. Push the two **round pin headers** into the socket, long pins down.
3. Lay the mod board on top, pins through the right holes, and solder.
4. Gently rock the board out of the socket (round pins bend easily).
5. Trim any pins that would sit under the PPU with flush cutters.
6. Solder the **PPU onto the mod board**, notch aligned with the board marking.

![The 40-pin socket soldered where the PPU was](../assets/guides/nes-lava-rgb/nes-socket-installed.jpg){ .pn-photo }

![Round machined pins soldered under the Lava board](../assets/guides/nes-lava-rgb/lava21-machined-pins.jpg){ .pn-photo }

![The PPU now lives on the Lava board](../assets/guides/nes-lava-rgb/lava21-ppu-on-board.jpg){ .pn-photo }

### 6. Wire the 12-wire connector

Connector labels on the 2.1, in order: **GND, C, Y, V, B, G, R, CS#**, then **RST, CLK, DATA, LATCH**.

![The 12 pads and their labels on the Lava RGB 2.1](../assets/guides/nes-lava-rgb/lava21-header-labels.jpg){ .pn-photo }

| Wires | Goes to |
|---|---|
| **1 to 8** (GND to CS#) | Matching pads on the **new power/A/V module** (same order as the labels on both boards) |
| **RST** | The motherboard **reset line** (where the Reset button connects) |
| **CLK, DATA, LATCH** | **Player 1 controller** lines (for IGR and palettes) |

![12-wire connector: where each wire goes](../assets/guides/nes-lava-rgb/lava-wiring-en.png){ .pn-diagram }

![The 12-wire connector soldered on the Lava board](../assets/guides/nes-lava-rgb/lava21-connector-soldered.jpg){ .pn-photo }

!!! warning "DATA and LATCH"
    On the motherboard side, **DATA and LATCH are swapped** compared to their order on the Lava board. Check each wire with the multimeter against the kit diagram before soldering.

On the motherboard, the reset wire goes to the reset line and the three controller wires go to the player 1 port pads (DATA, LATCH, CLK):

![Where the reset and player 1 wires go on the NES-CPU-11 motherboard](../assets/guides/nes-lava-rgb/lava21-reset-p1-wires-en.jpg){ .pn-photo }

### 7. Install the new power/A/V module

1. Solder a **GND** wire from the module to the motherboard ground plane.
2. Dry-fit, then solder the module onto the **5 pins** left on the motherboard.
3. Connect **5 V** to the module's **PV** pad and **audio** to the **PA** pad.
4. Optional: wire the 8-wire ribbon to a SNES multi-out connector.

![The power unit soldered in place, its 8 wires connected](../assets/guides/nes-lava-rgb/lava21-power-unit-wired.jpg){ .pn-photo }

![The connectors at the back of the console](../assets/guides/nes-lava-rgb/lava21-power-unit-ports.jpg){ .pn-photo }

The new unit sits in the shell where the original module was: the DC jack and the switch line up with their openings, and the **DIN port takes the place of the RF output**. It doesn't fit the RF opening as is, so **trim the shell a little** around it.

![The 2.1 power unit in the shell: DC jack, switch and DIN port](../assets/guides/nes-lava-rgb/lava21-power-unit-in-shell.jpg){ .pn-photo }

![The DIN port in the old RF opening, where the shell needs trimming](../assets/guides/nes-lava-rgb/lava21-din-rf-opening.jpg){ .pn-photo }

### 8. First test (before closing)

Plug the mod board back into the socket and route the wires down and to the side. Connect power and controller, then test **composite + audio**, then **RGB** with the right cable.

![Everything in place before closing: Lava board, connector and power unit](../assets/guides/nes-lava-rgb/lava21-full-install.jpg){ .pn-photo }

### 9. Optional: expansion audio

To hear expansion audio (Famicom games through an adapter, some flash carts): solder a **47 kΩ resistor between pins 3 and 9** of the expansion port, under the console.

### 10. Close the console

- Put back the cartridge slot and the motherboard, careful: **the new module is held only by its 5 pins**.
- **Leave the RF shield off**: it would pinch the reset and controller wires.
- Screw the shell back on.

## Using it

![Controller shortcuts: hold Select, then A or Up](../assets/guides/nes-lava-rgb/lava-controls-en.png){ .pn-diagram }

| Action | Controller (player 1) |
|---|---|
| **In-game reset** | Hold **Select** ~2 s, then **A** |
| **Change palette** | Hold **Select** ~2 s, then **Up**. The palette name appears on screen |

## Troubleshooting

| Problem | Fix |
|---|---|
| A PPU pin won't come out | Add solder + flux, desolder again. Never pull |
| Grey or black screen | Check the PPU orientation and the socket pins. Check every wire with the multimeter |
| IGR not working | Check the **RST** wire and the **DATA / LATCH** order |
| A colour is missing (often green) | Try another RGB cable before blaming the install |
| Expansion audio silent | Only one 47 kΩ resistor between **pins 3 and 9**, nothing else |

[Lava RGB installation service :material-cart:](https://pixelnet.ca/products/lava-rgb-nes){ .md-button .md-button--primary }

Questions: [support@pixelnet.ca](mailto:support@pixelnet.ca)
