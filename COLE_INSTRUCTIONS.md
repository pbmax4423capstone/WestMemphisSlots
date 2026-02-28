# West Memphis Slots - Asset Generation Instructions for Cole Arnold

**Hi Cole! Welcome to the West Memphis Slots project.**

---

## Your Role

You'll be creating all the visual assets for our Wild West themed slot machine game:
- **13 symbol icons** (cowboys, animals, western items)
- **2 background images** (base game and free spins)
- **1 game logo** ("West Memphis Slots")

**Tool:** ChatGPT Plus with DALL-E 3 (or any AI image generator you prefer)

---

## Getting Started

### 1. Access the Project

**GitHub Repository:** https://github.com/pbmax4423capstone/WestMemphisSlots

**To clone (if you want local access):**
```bash
git clone https://github.com/pbmax4423capstone/WestMemphisSlots.git
cd WestMemphisSlots
```

**Or just browse on GitHub** - all the guides you need are there!

### 2. Get Added as Collaborator

Ask pbmax to add your GitHub username to the repository:
- Go to: https://github.com/pbmax4423capstone/WestMemphisSlots/settings/access
- Add you as a collaborator with write access

---

## Your Complete Asset List (16 Total)

### High-Paying Symbols (5) - Priority 1
- [ ] **Six Shooter** - Revolver pistol
- [ ] **Wolf** - WILD symbol (most important, make it dramatic!)
- [ ] **Marshall Badge** - Star-shaped sheriff badge
- [ ] **Cowboy Hat** - Brown leather hat
- [ ] **Lasso** - Coiled rope

### Low-Paying Symbols (5) - Priority 2
- [ ] **Horse** - Brown/white stallion
- [ ] **Buffalo** - American bison
- [ ] **Cow** - Black/white spotted cattle
- [ ] **Sheep** - White fluffy sheep
- [ ] **Boots** - Cowboy boots with spurs

### Special Symbols (2) - Priority 1
- [ ] **Shotgun** - SCATTER symbol (triggers free spins)
- [ ] **Bonus** - Optional (gold coin or poker chip)

### Backgrounds (2) - Priority 3
- [ ] **Base Game Background** - Western town, golden hour lighting
- [ ] **Free Spins Background** - Same town, dramatic sunset

### Logo (1) - Priority 4
- [ ] **Game Logo** - "WEST MEMPHIS SLOTS" text logo

---

## Key Resources (Read These!)

**Everything you need is in the `assets/` folder:**

1. **`assets/AI_PROMPTS.md`**
   - Ready-to-copy prompts for all 16 assets
   - Optimized for DALL-E 3 and other AI tools
   - Copy, paste, generate!

2. **`assets/GENERATION_GUIDE.md`**
   - Step-by-step instructions
   - Quality standards
   - Post-processing tips
   - Troubleshooting common issues

3. **`assets/ASSET_CHECKLIST.md`**
   - Track your progress
   - Quality verification checklist
   - File naming conventions

4. **`docs/GAME_DESIGN.md`**
   - Complete game specifications
   - Symbol descriptions
   - Theme and style guide

---

## Quick Start Guide

### Using ChatGPT Plus (DALL-E 3)

**Example for Six Shooter:**

1. Open ChatGPT Plus
2. Paste this prompt:
   ```
   Create a game icon of a six shooter revolver for a western slot machine game.
   The revolver should have a polished steel barrel and wooden grip with carved details.
   Show it at a three-quarter angle view. Clean, professional design with slight 3D effect.
   High quality game art style, solid color background. 512x512 pixels.
   ```

3. Download the generated image
4. Remove background (use remove.bg or Photopea)
5. Resize to exactly 512×512 pixels
6. Save as `Six_Shooter.png`
7. Upload to `assets/symbols/` folder

**That's it! Repeat for all symbols.**

---

## File Requirements

### Symbols (all 13)
- **Size:** Exactly 512×512 pixels
- **Format:** PNG with transparent background
- **File Size:** Under 100KB each
- **Quality:** Clear and recognizable at 64×64 size
- **Naming:** `Six_Shooter.png`, `Wolf.png`, `Marshall_Badge.png`, etc.
- **Location:** `assets/symbols/`

### Backgrounds (both)
- **Size:** 1920×1080 pixels (or larger)
- **Format:** PNG or JPG
- **File Size:** Under 1MB each
- **Quality:** Not too busy (symbols must be visible on top)
- **Naming:** `base_game_background.png`, `free_spins_background.png`
- **Location:** `assets/backgrounds/`

### Logo
- **Size:** 1000×300 pixels (or larger)
- **Format:** PNG with transparent background
- **Quality:** Readable at 200px wide
- **Style:** Western typography, weathered wood texture
- **Naming:** `west_memphis_slots_logo.png`
- **Location:** `assets/ui/`

---

## Style Guide

**Theme:** Wild West / Cowboy / Frontier Town

**Colors:**
- Browns, tans, warm earth tones
- Gold/brass for premium items
- Silver for weapons
- Weathered wood textures
- Gunmetal gray for metal

**Style:**
- Slightly stylized realism (not cartoon, not photo-real)
- Consistent lighting across all symbols
- Clean edges with transparency
- Visible texture but not overwhelming

**Most Important Symbols (Make These Stand Out):**
1. **Wolf (WILD)** - This is the wild symbol, make it dramatic!
2. **Shotgun (SCATTER)** - Triggers free spins, should look special
3. **Six Shooter** - Highest paying regular symbol

---

## Recommended Workflow

**Phase 1: Test & Learn (30 min)**
- Generate Six Shooter symbol
- Learn the post-processing workflow
- Verify quality meets standards

**Phase 2: High-Value Symbols (2-3 hours)**
- Wolf (WILD) - most important!
- Shotgun (SCATTER)
- Marshall Badge
- Cowboy Hat
- Lasso

**Phase 3: Low-Value Symbols (2-3 hours)**
- Generate all 5 in one batch session
- Horse, Buffalo, Cow, Sheep, Boots

**Phase 4: Environments (1-2 hours)**
- Base game background
- Free spins background (more dramatic version of base)

**Phase 5: Branding (30 min)**
- Game logo

**Total Estimated Time: 6-9 hours** (depending on revisions)

---

## Uploading Your Work

### Option 1: Via GitHub Web Interface (Easiest)
1. Go to https://github.com/pbmax4423capstone/WestMemphisSlots
2. Navigate to `assets/symbols/` (or backgrounds/ui)
3. Click "Add file" → "Upload files"
4. Drag and drop your completed assets
5. Add commit message: "Add [symbol name] assets"
6. Click "Commit changes"

### Option 2: Via Git (If you cloned locally)
```bash
# Add your files to the assets folder
cp /path/to/Six_Shooter.png assets/symbols/

# Commit and push
git add assets/
git commit -m "Add Six Shooter and Wolf symbols"
git push
```

---

## Quality Checklist (Before Uploading)

For each symbol, verify:
- [ ] Transparent background
- [ ] Exactly 512×512 pixels
- [ ] File size under 100KB
- [ ] PNG format
- [ ] Clear at small sizes (test at 64×64)
- [ ] Matches western theme
- [ ] Consistent style with other symbols
- [ ] Proper file naming (underscores, capitalized)

---

## Tools You'll Need

**Image Generation:**
- ChatGPT Plus (DALL-E 3) - recommended
- Or Midjourney, Leonardo.ai, Stable Diffusion

**Post-Processing:**
- **Remove.bg** - Free background removal (https://remove.bg)
- **Photopea** - Free online Photoshop (https://photopea.com)
- **TinyPNG** - Compress file sizes (https://tinypng.com)

---

## Getting Help

**Questions about:**
- **Assets/Design:** Check `assets/GENERATION_GUIDE.md` first
- **File specs:** See `assets/ASSET_CHECKLIST.md`
- **Game theme:** Read `docs/GAME_DESIGN.md`
- **Stuck?** Ask pbmax or leave a comment in GitHub Issues

**View Progress:**
- Track your work in `assets/ASSET_CHECKLIST.md`
- Update the checklist as you complete each asset

---

## Example: Complete Workflow for Six Shooter

1. **Generate:**
   - Open ChatGPT Plus
   - Use prompt from `assets/AI_PROMPTS.md`
   - Generate 2-3 variations, pick best

2. **Post-Process:**
   - Download image
   - Go to remove.bg → upload → download transparent version
   - Go to Photopea.com → open file
   - Resize to 512×512 (Image → Canvas Size)
   - Export as PNG (File → Export As → PNG)

3. **Verify:**
   - Check transparency (open in image viewer)
   - Check size (should be 512×512)
   - Check file size (should be <100KB)
   - View at 25% size to test visibility

4. **Upload:**
   - Save as `Six_Shooter.png`
   - Upload to `assets/symbols/` on GitHub
   - Commit with message: "Add Six Shooter symbol"

5. **Mark Complete:**
   - Check off Six Shooter in `assets/ASSET_CHECKLIST.md`

---

## Timeline

**Start:** As soon as you're added to the repository
**Target Completion:** 1-2 weeks (working part-time)
**Pace:** 2-4 assets per session, 2-3 sessions total

No rush - quality over speed! It's better to take time and get them right.

---

## What Happens Next

Once you complete all assets:
1. pbmax will integrate them into the frontend
2. The game will be tested with your visuals
3. Final adjustments if needed
4. Game submitted to Stake Engine for approval

**Your assets are critical to the game's success - they're what players see!**

---

## Quick Contact

- **pbmax:** Project lead (main developer)
- **GitHub Repo:** https://github.com/pbmax4423capstone/WestMemphisSlots
- **Documentation:** All guides in `assets/` and `docs/` folders

---

**Ready to create some awesome Wild West game art? Start with the Six Shooter! 🤠**

Check `assets/AI_PROMPTS.md` for your first prompt and follow the guide in `assets/GENERATION_GUIDE.md`.
