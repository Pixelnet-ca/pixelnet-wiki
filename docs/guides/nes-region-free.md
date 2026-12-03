# NES: removing the region lock (CIC)

Every NES front-loader has a small lockout chip that checks each cartridge when you power on. If the game comes from another region, or if the chip can't read the cartridge properly, it resets the console about once per second: that's the famous **blinking red light**. Disabling the chip takes **one cut pin** and about 15 minutes.

!!! info "Sources"
    This guide is based on [RetroSix's article on the NES region-free install](https://retrosix.wiki/wiki/region-free-install-nes){ target=_blank } and on what is commonly known about the NES lockout chip. The diagrams on this page are PixelNet originals.

## What it does

- **Plays cartridges from every region:** NTSC (Canada, USA), PAL and Asian carts run on the same console.
- **No more blinking caused by the lockout chip.** The console stops resetting itself.
- **Makes Famicom adapters and flash carts easier:** they no longer need a working lockout chip of their own.
- **Reversible:** the pin can be soldered back at any time.

!!! warning "It doesn't change the video standard"
    Removing the lock doesn't turn an NTSC console into a PAL console. A PAL game on a Canadian NES runs at 60 Hz instead of 50 Hz: many play **faster**, with higher-pitched music, and a few may glitch. The reverse is true on a PAL console.

## How the lock works

The lockout chip is called the **CIC**, or **10NES**. It's a 16-pin chip on the motherboard. The cartridge carries a twin of that chip. At power-on, the two run the same program side by side and compare their answers. If they disagree, the console's chip resets the console, again and again.

Each region has its own version of the chip, so a cart from another region always fails the check:

| Chip marking | Region |
|---|---|
| **3193A** | NTSC (Canada, USA) |
| **3195A** | PAL-B (most of Europe) and Korea |
| **3196A** | Asia (Hong Kong) |
| **3197A** | PAL-A (UK, Italy, Australia) |

**Pin 4** of the chip tells it which job to do: *lock* (in the console) or *key* (in the cartridge). Only the lock can reset the console. Cutting pin 4 changes that setting, so the chip never sends the reset again.

## Compatibility

| Console | Lockout chip | This guide |
|---|---|---|
| **NES-001** (front-loader, every region) | ✅ Yes | ✅ |
| NES-101 (top-loader) | ❌ No | Already region-free, nothing to do |
| Famicom / AV Famicom | ❌ No | Nothing to do |

## What you need

- **Phillips screwdriver** (the NES-001 shell and inside screws are all Phillips)
- **Flush cutters**, small and sharp
- **Tweezers** or a small flat screwdriver, to bend the leg
- *Optional:* **multimeter**, to check that the pin is really cut
- *Optional, for the cleaner method:* **soldering iron**, flux and a **desoldering pump** or wick

## Two methods

| Method | How | Pros / cons |
|---|---|---|
| **Cut** | Cut pin 4 near the board with flush cutters, bend the leg up | Fastest, no soldering. To undo it, you bridge the cut with solder |
| **Lift** | Desolder pin 4, then bend it up and out of its hole | Cleaner and easier to undo (you just solder it back), but needs a soldering iron |

Both give the same result. The steps below follow the **cut** method.

## Steps

### 1. Open the console

Unplug everything. Remove the 6 screws under the console and lift the top shell. Remove the screws that hold the metal shield and the cartridge tray, then take out the motherboard and the 72-pin connector.

### 2. Find the lockout chip

Look on the motherboard for a **16-pin chip** marked **3193A** (or 3195A, 3196A, 3197A on a console from another region). Hold the board so you can read the marking, with the **notch or dot on the left**.

### 3. Find pin 4

Pin 1 is at the **bottom left**, next to the notch. Count four pins to the right along the **bottom row**.

![Lockout chip seen from above: pin 4 is the fourth pin from the left on the bottom row](../assets/guides/nes-region-free/cic-pinout-en.png){ .pn-diagram }

!!! warning "Count twice, cut once"
    A wrong pin can stop the console from booting. Check the notch side and count again before you cut.

### 4. Cut and bend the pin

Cut pin 4 **as close to the board as you can**, where it enters the solder joint. Then bend the leg up toward the chip body with tweezers, so it **can't touch the pad** again.

![Side view of pin 4 before and after the cut](../assets/guides/nes-region-free/cic-cut-en.png){ .pn-diagram }

With a multimeter in continuity mode, check that there's **no contact** between the bent leg and its pad.

### 5. Test before closing

Put the 72-pin connector back on the motherboard, then connect power, video and a controller. Test a game from your region, then a game from another region if you have one. The power light should stay **steady**.

### 6. Close the console

Put the motherboard, shield, tray and shell back in place, in reverse order.

## The over-voltage myth

You might read that some **unlicensed games** from the era, which got past the lockout chip by sending it a voltage spike, can **overheat parts** of the NES if the chip is disabled. [RetroSix covers this claim in its article](https://retrosix.wiki/wiki/region-free-install-nes){ target=_blank }: AngelSix, from RetroSix, considers it **a myth**. He says he tested it himself and thinks it's mostly misinformation built from half-truths.

If you'd rather be safe anyway, the mod is reversible: the pin can be soldered back at any time.

## Restoring the lock

- **Cut pin:** bend the leg back down and bridge the cut to the pad with a blob of solder.
- **Lifted pin:** put the leg back in its hole and solder it.

## Troubleshooting

| Problem | Fix |
|---|---|
| Still blinking | The cut didn't fully separate the pin, or the wrong pin was cut. Check with the multimeter and count the pins again |
| No more blinking, but a grey screen or garbled picture | The lock is gone, but the cartridge still isn't making good contact. Clean the cartridge and refurbish or replace the **72-pin connector** |
| The console doesn't start at all | Check the pin you cut. If it wasn't pin 4, solder it back right away |
| PAL game runs too fast or glitches | Normal on an NTSC console: see the 50/60 Hz note above |

!!! tip "Want it done for you?"
    PixelNet can disable the lockout chip during a 72-pin connector refurbish, a recap or another NES install. Write to [support@pixelnet.ca](mailto:support@pixelnet.ca) or visit [pixelnet.ca](https://pixelnet.ca).

Questions: [support@pixelnet.ca](mailto:support@pixelnet.ca)
