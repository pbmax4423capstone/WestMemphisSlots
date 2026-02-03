# West Memphis Slots - Game Design Document

## Game Overview
**Name:** West Memphis Slots
**Theme:** Wild West / Cowboy
**Type:** Lines-based slot machine (5 reels × 3 rows)
**Target RTP:** 96%
**Max Win:** 5,000x bet

---

## Symbol Organization

You provided 13 symbols. For a lines-based slot, we need to organize these into categories:

### High-Paying Symbols (5) - Premium Western Items
1. **Six Shooter** (Revolver) - Highest paying: 5x = 200x, 4x = 50x, 3x = 20x
2. **Marshall Badge** - High paying: 5x = 150x, 4x = 40x, 3x = 15x
3. **Cowboy Hat** - High paying: 5x = 100x, 4x = 30x, 3x = 10x
4. **Lasso** - Mid-high paying: 5x = 80x, 4x = 25x, 3x = 8x
5. **Stage Coach Wagon** - Mid-high paying: 5x = 60x, 4x = 20x, 3x = 7x

### Low-Paying Symbols (5) - Western Animals & Items
6. **Horse** - Low paying: 5x = 30x, 4x = 10x, 3x = 5x
7. **Buffalo** - Low paying: 5x = 25x, 4x = 8x, 3x = 4x
8. **Cow** - Low paying: 5x = 20x, 4x = 7x, 3x = 3x
9. **Sheep** - Low paying: 5x = 15x, 4x = 6x, 3x = 2x
10. **Boots** - Lowest paying: 5x = 10x, 4x = 5x, 3x = 2x

### Special Symbols (3)
11. **Wolf** - WILD symbol (substitutes for all symbols except Scatter)
12. **Double Barreled Shotgun** - SCATTER symbol (3+ triggers Free Spins)
13. **BONUS** text or special coin - Optional bonus buy trigger

---

## Game Modes

### 1. Base Game (Mode: "base")
- **Cost:** 1x bet
- **RTP:** 96.0%
- **Reels:** 5 reels, 3 rows
- **Paylines:** 20 fixed paylines
- **Max Win:** 5,000x
- **Features:**
  - Wild (Wolf) substitutes for all symbols except Scatter
  - 3+ Scatters trigger Free Spins

**Scatter Triggers:**
- 3 Shotguns = 10 Free Spins
- 4 Shotguns = 15 Free Spins
- 5 Shotguns = 20 Free Spins

### 2. Free Spins Mode (Mode: "freegame")
- **Triggered by:** 3+ Scatter symbols in base game
- **Cost:** Free (triggered by base game)
- **RTP:** 96.0% (same as base)
- **Enhanced Features:**
  - All wins have 2x or 3x multiplier
  - More Wild symbols on reels
  - Can retrigger: 2+ Scatters = +5 additional spins
  - Max Win: 5,000x

### 3. Bonus Buy (Mode: "bonus")
- **Cost:** 100x bet
- **RTP:** 96.0% (±0.5%)
- **Feature:** Instantly triggers Free Spins mode
- **Same as Free Spins mode but guaranteed entry**

---

## Paylines (20 Lines)

```
Reel positions:
[0,0] [1,0] [2,0] [3,0] [4,0]  ← Row 0
[0,1] [1,1] [2,1] [3,1] [4,1]  ← Row 1
[0,2] [1,2] [2,2] [3,2] [4,2]  ← Row 2
```

**Payline Patterns:**
1. [1,1,1,1,1] - Straight middle
2. [0,0,0,0,0] - Straight top
3. [2,2,2,2,2] - Straight bottom
4. [0,1,2,1,0] - V shape
5. [2,1,0,1,2] - Inverted V
6. [0,0,1,0,0] - Mountain top
7. [2,2,1,2,2] - Mountain bottom
8. [1,0,0,0,1] - Ascending then flat
9. [1,2,2,2,1] - Descending then flat
10. [0,1,1,1,0] - Valley
11. [2,1,1,1,2] - Peak
12. [0,1,0,1,0] - Zigzag up
13. [2,1,2,1,2] - Zigzag down
14. [1,2,1,0,1] - W shape
15. [1,0,1,2,1] - M shape
16. [0,0,1,2,2] - Ascending
17. [2,2,1,0,0] - Descending
18. [0,2,0,2,0] - Big zigzag
19. [2,0,2,0,2] - Big zigzag alt
20. [1,1,2,1,1] - Slight dip

---

## Complete Paytable

### High-Paying Symbols
| Symbol | 5-of-a-kind | 4-of-a-kind | 3-of-a-kind |
|--------|-------------|-------------|-------------|
| Six Shooter | 200x | 50x | 20x |
| Marshall Badge | 150x | 40x | 15x |
| Cowboy Hat | 100x | 30x | 10x |
| Lasso | 80x | 25x | 8x |
| Stage Coach | 60x | 20x | 7x |

### Low-Paying Symbols
| Symbol | 5-of-a-kind | 4-of-a-kind | 3-of-a-kind |
|--------|-------------|-------------|-------------|
| Horse | 30x | 10x | 5x |
| Buffalo | 25x | 8x | 4x |
| Cow | 20x | 7x | 3x |
| Sheep | 15x | 6x | 2x |
| Boots | 10x | 5x | 2x |

### Special Symbols
| Symbol | Description |
|--------|-------------|
| Wolf (Wild) | Substitutes for all except Scatter. If 5 Wilds appear, pays 500x |
| Shotgun (Scatter) | 3+ anywhere triggers Free Spins. Pays anywhere, not on lines |
| Shotgun Pays | 3 = 2x bet, 4 = 10x bet, 5 = 50x bet |

---

## Visual Asset Requirements

### Symbols (13 assets needed)
Each symbol needs to be created in multiple formats:
- **Base state**: Static image (512x512px recommended)
- **Win state**: Animated or glowing version
- **Format**: PNG with transparency

**Asset List:**
1. Six_Shooter.png (revolver, realistic or stylized)
2. Marshall_Badge.png (star-shaped badge)
3. Cowboy_Hat.png (brown cowboy hat)
4. Lasso.png (rope in circular shape)
5. Stage_Coach.png (old western wagon)
6. Horse.png (brown/white horse, side view)
7. Buffalo.png (American buffalo/bison)
8. Cow.png (cattle, black/white spots)
9. Sheep.png (white fluffy sheep)
10. Boots.png (cowboy boots with spurs)
11. Wolf.png (gray wolf, wild symbol - should stand out)
12. Shotgun.png (double-barrel shotgun, scatter symbol)
13. Bonus_Symbol.png (optional, for bonus buy feature)

### Background Images
- **Base Game Background**: Western town, saloon, desert landscape (1920x1080px)
- **Free Spins Background**: Same scene but sunset/dramatic lighting
- **Logo/Title**: "West Memphis Slots" text logo

### UI Elements
- Spin button (themed - maybe a wagon wheel or horseshoe)
- Bet buttons
- Win celebration animations
- Sound effects (optional but recommended)

---

## AI Asset Generation Prompts

### For Midjourney/DALL-E/Stable Diffusion:

**Symbol Style:** "high quality game icon, western theme, clean design, slight 3D effect, transparent background, 512x512"

**Examples:**
```
1. "Six shooter revolver game icon, western cowboy theme, polished metal, detailed, isometric view, game art style, transparent background"

2. "Marshall badge game icon, golden star badge, western sheriff theme, shiny metal texture, game art style, transparent background"

3. "Brown cowboy hat game icon, leather texture, western style, detailed, game art style, transparent background"

4. "Lasso rope game icon, coiled rope, western theme, brown leather, game art style, transparent background"

5. "Wolf wild symbol game icon, gray wolf howling, fierce, western theme, dramatic, game art style, transparent background"

6. "Double barrel shotgun game icon, old west firearm, wooden stock, metal barrels, game art style, transparent background"
```

**Background:**
```
"Wild west town scene, saloon, desert landscape, tumbleweeds, warm sunset colors, game background art, 1920x1080, cinematic"
```

---

## Development Phases

### Phase 1: Math Setup (This Week)
- [ ] Clone Stake Math SDK
- [ ] Set up game configuration
- [ ] Define paytable in Python
- [ ] Create reel strips
- [ ] Run initial simulations
- [ ] Verify RTP ~96%

### Phase 2: Asset Creation (This Week)
- [ ] Generate all 13 symbol assets using AI
- [ ] Generate background images
- [ ] Create game logo
- [ ] Organize assets for frontend

### Phase 3: Frontend Setup (Next Week)
- [ ] Clone Stake Frontend SDK
- [ ] Customize Lines sample game
- [ ] Import your symbols
- [ ] Set up paylines
- [ ] Connect to math outputs

### Phase 4: Polish & Test (Next Week)
- [ ] Add animations
- [ ] Test all currencies
- [ ] Test mobile view
- [ ] Create game rules document
- [ ] Prepare submission materials

---

## Game Rules (For Players)

**West Memphis Slots - Game Rules**

Welcome to the Wild West! Spin the reels to match symbols across 20 paylines.

**How to Play:**
1. Select your bet size (minimum $0.10, maximum $100)
2. Click SPIN or press SPACEBAR
3. Match 3 or more symbols on a payline to win!

**Special Symbols:**
- 🐺 **Wolf (WILD)**: Substitutes for any symbol except Scatter
- 🔫 **Shotgun (SCATTER)**: Land 3+ anywhere to trigger Free Spins!
  - 3 Shotguns = 10 Free Spins
  - 4 Shotguns = 15 Free Spins
  - 5 Shotguns = 20 Free Spins

**Free Spins Bonus:**
- All wins multiplied by 2x or 3x
- More Wild symbols appear
- Retrigger with 2+ Scatters

**Bonus Buy:**
- Pay 100x your bet to instantly trigger Free Spins

**RTP:** 96%
**Max Win:** 5,000x your bet

---

## Next Steps

1. **Set up project folders**
2. **Clone the Stake SDKs**
3. **Configure the math for West Memphis Slots**
4. **Start generating AI assets**

Ready to begin? Let me know and we'll start with the math setup!
