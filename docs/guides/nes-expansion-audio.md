# NES: expansion audio (the Famicom's extra sound)

In Japan, a Famicom cartridge could carry **its own sound chip**. The console passed its normal sound through the cartridge, the chip added its extra channels, and the mix went back to the TV. When Nintendo redesigned the cartridge slot for the NES, those two audio pins were left out. The path still exists, but it ends at the **expansion port** under the console, which was never used.

The result: Japanese games like *Akumajou Densetsu* (the Japanese Castlevania III), *Gimmick!* or *Lagrange Point* sound noticeably richer on a Famicom than on a stock NES. On a front-loader, **one resistor** between two pins of the expansion port brings that sound back, in about 30 minutes.

!!! info "Sources"
    This guide is based on the NESdev Wiki pages on the [expansion port](https://www.nesdev.org/wiki/Expansion_port){ target=_blank }, the [EXP pins](https://www.nesdev.org/wiki/EXP_pins){ target=_blank }, the [cartridge connector](https://www.nesdev.org/wiki/Cartridge_connector){ target=_blank } and the [games with expansion audio](https://www.nesdev.org/wiki/List_of_games_with_expansion_audio){ target=_blank }, and on the [ConsoleMods Wiki expansion audio article](https://consolemods.org/wiki/NES:Expansion_(EXP)_Audio_Mod){ target=_blank }. The volume tips come from [Curriculum Crasher's 100k pot mod](https://curriculumcrasher.com/2017/01/24/nes-expanded-audio-100k-pot-mod/){ target=_blank }. All in English. The diagrams and photos on this page are PixelNet originals.

## What it does

- **Plays the extra sound channels** of Famicom games that have a sound chip, through the NES's normal audio output.
- **Works with flash carts** that support expansion audio (EverDrive N8 / N8 Pro and similar), and with **Famicom carts** on an adapter wired for audio (see below).
- **Changes nothing for regular NES games:** they don't send anything on that pin.
- **Reversible:** one resistor to desolder.

!!! warning "You need a source of expansion audio"
    The mod alone doesn't add any sound. You also need a flash cart with expansion audio, or a Famicom cartridge on an adapter that carries the audio. A plain Famicom adapter usually **doesn't**.

## How it works

On the Famicom's 60-pin connector, **pin 45** sends the console's sound to the cartridge and **pin 46** brings the mixed sound back. Most cartridges simply link the two. Cartridges with a sound chip put their own mixer between them.

The NES's 72-pin connector has no audio pins. Instead, it has ten **EXP** lines (EXP0 to EXP9) that go straight to the expansion port. The modern standard, used by flash carts, homebrew and recent adapters, is to send expansion audio on **EXP6** (cartridge pin 54, expansion port pin 9). The NES also has an **audio mix input** on expansion port pin 3. Linking the two through a resistor completes the path.

![The extra sound goes from the cartridge to expansion port pin 9, through the 47 kΩ resistor to pin 3, then to the NES audio output](../assets/guides/nes-expansion-audio/expaudio-path-en.png){ .pn-diagram }

## The sound chips

| Chip | Maker | Some games (Japanese releases) |
|---|---|---|
| **VRC6** | Konami | *Akumajou Densetsu* (Castlevania III), *Madara*, *Esper Dream 2* |
| **VRC7** | Konami | *Lagrange Point* (FM synthesis) |
| **Namco 163** | Namco | *King of Kings*, *Megami Tensei II*, *Rolling Thunder* |
| **Sunsoft 5B** | Sunsoft | *Gimmick!* |
| **MMC5** | Nintendo | *Just Breed*, *Metal Slader Glory* |
| **FDS** | Nintendo | Famicom Disk System games: *The Legend of Zelda*, *Metroid*, *Doki Doki Panic*... (needs a flash cart that emulates the FDS) |

A few other Japanese carts have voice or sample chips. The NESdev list linked above has the full list.

## Compatibility

| Console | This guide |
|---|---|
| **NES-001** (front-loader) | ✅ |
| NES-101 (top-loader) | ❌ No expansion port and no EXP6. A different mod exists (on EXP9, cart pin 51), not covered here |
| Famicom / AV Famicom | Nothing to do: expansion audio works stock |
| NES with a **Hi-Def NES** | Usually not needed: the HDMI kit handles expansion audio itself. Check its manual |

## What you need

- **47 kΩ resistor**, 1/4 W
- **Soldering iron**, thin solder and flux
- **Heat-shrink tubing** or Kapton tape, to insulate the legs
- **Multimeter**, to confirm the pins
- **Phillips screwdriver**
- *Optional, for a volume knob:* a **20 kΩ resistor** and a **50 kΩ or 100 kΩ potentiometer** (see "Balancing the volume")

This is the resistor used in the photos below: a 5-band, 1% metal film type. Read it from the yellow end (it looks greenish on the blue body): **yellow, violet, black, red, brown** = 47 kΩ. If you're not sure of a resistor's colours, check it with the multimeter before soldering.

![A 47 kΩ 1% resistor on its own, bands yellow, violet, black, red, brown](../assets/guides/nes-expansion-audio/photo-resistor-en.jpg){ .pn-diagram }

## Steps

### 1. Open the console

Unplug everything. Remove the 6 screws under the console and lift the top shell. Remove the screws that hold the metal shield and the cartridge tray, then take out the motherboard and the 72-pin connector.

### 2. Find the expansion port

Turn the motherboard over so you see the solder side. The expansion port connector is mounted on the other side of the board, so here you only see its pins: **two long rows of 24 solder joints**, side by side, with a **black plastic peg at each end**. On the NES-001, it sits in the lower half of the board, parallel to the cartridge edge (the gold fingers that go into the 72-pin connector). You solder the resistor right on these joints: no wires to run and no need to open the flap under the console.

![Back of the NES motherboard: the arrow points to the expansion port connector, two rows of 24 pins between two black pegs, with the resistor already in place](../assets/guides/nes-expansion-audio/photo-board-en.jpg){ .pn-diagram }

### 3. Identify pins 3 and 9

Pins 1 to 24 are on the row **farther from the cartridge edge**. Pin 1 is the first pin of that row at the end shown in the photo above. Pin 1 is **+5 V** and pin 2 is **ground**. Pin 3 is the next one, and pin 9 is six pins further along.

![Expansion port pins 1 to 9: pin 3 is the audio mix input and pin 9 is EXP6, linked by a 47 kΩ resistor](../assets/guides/nes-expansion-audio/expaudio-port-en.png){ .pn-diagram }

!!! warning "Confirm before soldering"
    Set the multimeter to continuity and check that **pin 2 beeps to ground** (the metal shield or a ground screw hole). That tells you which end is pin 1. Then count again. Pin **9** is EXP6; pin **6** is EXP9: they're easy to mix up.

### 4. Solder the resistor

Solder the **47 kΩ resistor** between **pin 9** and **pin 3**, right on their solder joints. Bend the legs so the body lies flat between the two rows, add a little fresh solder to each joint and don't bridge the neighbouring pins. Trim the extra leg length, and insulate the legs with heat-shrink or Kapton if they pass close to other joints.

![Close-up of the expansion port pins numbered 1 to 9, with the 47 kΩ resistor soldered on pins 3 and 9](../assets/guides/nes-expansion-audio/photo-pins-en.jpg){ .pn-diagram }

### 5. Set up your cartridge

- **Flash cart:** many need a setting or a jumper to send audio on EXP6. Check your cart's manual. For example, ConsoleMods notes that some EverDrive N8 Pro carts need a jumper changed.
- **Famicom cart on an adapter:** the adapter must link Famicom **pin 46** to NES **pin 54** (EXP6). A straight wire can be far too loud with the 47 kΩ already in the console; ConsoleMods suggests about **53 kΩ** in that wire (a 51 kΩ is the closest common value).

### 6. Test before closing

Put the 72-pin connector back, connect power, video and a controller. Play a game with expansion audio: you should hear the extra channels. Then play a regular NES game: it should sound exactly the same as before.

### 7. Close the console

Put the motherboard, shield, tray and shell back in place, in reverse order.

## Balancing the volume

Each chip, and each cartridge, mixes its sound differently, so a fixed resistor gives one fixed balance. VRC6 and FDS games show the biggest difference. If the extra channels are too loud or too quiet, you can:

- **Change the resistor:** higher value = quieter expansion audio, lower value = louder. Don't go too low: ConsoleMods reports that 22 kΩ is already too loud with a flash cart.
- **Add a volume knob:** replace the 47 kΩ with a **20 kΩ resistor in series with a 50 kΩ or 100 kΩ potentiometer**. Keep the fixed resistor: at 0 Ω the expansion audio would be far too loud.

## Troubleshooting

| Problem | Fix |
|---|---|
| No extra sound | Check the cart: flash cart setting or jumper, or an adapter that doesn't carry audio. Then check the resistor is really on pins 9 and 3 |
| The extra channels are much too loud | The adapter has a direct wire on top of the console resistor. Add about 51 kΩ in the adapter, or raise the resistor value |
| The extra channels are too quiet | Lower the resistor value a little (22 kΩ is already too loud), or add the volume knob |
| Hiss or buzz in every game | Check for solder bridges and a loose resistor leg. ConsoleMods suggests a 1 kΩ resistor from EXP6 to ground can reduce noise in some setups |
| The console doesn't start any more | Look for a solder bridge on the expansion port, especially to pin 1 or 2. Clean it off before powering on again |

!!! tip "Want it done for you?"
    PixelNet can add expansion audio during a 72-pin connector refurbish, a recap or another NES install. Write to [support@pixelnet.ca](mailto:support@pixelnet.ca) or visit [pixelnet.ca](https://pixelnet.ca).

Questions: [support@pixelnet.ca](mailto:support@pixelnet.ca)
