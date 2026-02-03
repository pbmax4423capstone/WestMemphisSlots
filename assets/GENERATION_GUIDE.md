# AI Asset Generation Guide - West Memphis Slots

**Status:** Ready to Generate Assets
**Required Assets:** 13 symbols + 2 backgrounds + 1 logo = 16 total
**Estimated Time:** 4-8 hours (depending on tool and revisions)

---

## 🎯 Asset Checklist

### Symbols (13 total)
- [ ] **High-Paying Symbols (5)**
  - [ ] Six Shooter (revolver)
  - [ ] Marshall Badge (star badge)
  - [ ] Cowboy Hat (brown hat)
  - [ ] Lasso (rope coil)
  - [ ] Stage Coach (wagon)

- [ ] **Low-Paying Symbols (5)**
  - [ ] Horse (brown/white)
  - [ ] Buffalo (bison)
  - [ ] Cow (black/white)
  - [ ] Sheep (fluffy white)
  - [ ] Boots (cowboy boots with spurs)

- [ ] **Special Symbols (2)**
  - [ ] Wolf (WILD - gray wolf, dramatic)
  - [ ] Shotgun (SCATTER - double barrel)

- [ ] **Optional Bonus Symbol**
  - [ ] Bonus coin/chip

### Backgrounds (2 total)
- [ ] Base game background (western town, golden hour)
- [ ] Free spins background (same scene, dramatic sunset)

### Branding (1 total)
- [ ] "West Memphis Slots" logo

---

## 🛠️ Recommended Tools

### Option 1: Midjourney (Best Quality)
- **Pros:** Best quality, consistent style, professional results
- **Cons:** Requires Discord, subscription ($10/month basic)
- **Best for:** All assets
- **Speed:** Medium (queue-based)

### Option 2: DALL-E 3 (via ChatGPT Plus)
- **Pros:** Easy to use, good quality, natural language prompts
- **Cons:** Requires ChatGPT Plus ($20/month), sometimes adds backgrounds
- **Best for:** Symbols and backgrounds
- **Speed:** Fast

### Option 3: Stable Diffusion (Free)
- **Pros:** Free, unlimited generations, full control
- **Cons:** Requires setup, learning curve, quality varies
- **Best for:** Budget-conscious developers
- **Speed:** Very fast (local) or slow (free cloud)

### Option 4: Leonardo.ai (Recommended for Beginners)
- **Pros:** Free tier available, easy to use, game asset focused
- **Cons:** Limited free credits
- **Best for:** Game icons and UI elements
- **Speed:** Fast

---

## 📋 Step-by-Step Generation Process

### Phase 1: Setup (10 minutes)

1. **Choose your AI tool** (recommendation: Midjourney or Leonardo.ai)
2. **Set up account** (if needed)
3. **Test with one symbol** to verify style before batch generation
4. **Review prompts** in `AI_PROMPTS.md`

### Phase 2: Generate High-Paying Symbols (1-2 hours)

**Order of generation (most important first):**

#### 1. Six Shooter (Most Important)
```
Six shooter revolver game icon, western cowboy theme, polished steel metal barrel,
wooden grip with carved details, isometric three-quarter view, clean design,
slight 3D effect, high quality game art style, transparent background, 512x512
```

**Tips:**
- If background isn't transparent, use remove.bg afterward
- Try 2-3 variations, pick the best
- Save as `Six_Shooter.png`

#### 2. Wolf (WILD Symbol - Must Stand Out)
```
Gray wolf wild symbol game icon, fierce howling pose, dramatic, western wilderness theme,
glowing eyes, mystical aura, powerful stance, premium game art style,
transparent background, 512x512
```

**Tips:**
- This should look premium/special (it's the Wild symbol)
- Consider adding a subtle glow effect
- Save as `Wolf.png`

#### 3-5. Remaining High-Paying Symbols
Use prompts from `AI_PROMPTS.md` for:
- Marshall Badge
- Cowboy Hat
- Lasso
- Stage Coach

### Phase 3: Generate Low-Paying Symbols (1-2 hours)

Generate in batch using prompts from `AI_PROMPTS.md`:
- Horse
- Buffalo
- Cow
- Sheep
- Boots

**Consistency Tips:**
- Generate all in same session for style consistency
- Use same base prompt style for all
- Keep lighting direction consistent

### Phase 4: Generate Special Symbols (30 minutes)

#### Shotgun (SCATTER)
```
Double barrel shotgun game icon, old west firearm, wooden stock with carved details,
metal barrels, slightly worn, authentic western weapon, game art style,
transparent background, 512x512
```

**Tips:**
- Should be recognizable as special/bonus symbol
- Consider adding shine or metallic gleam

### Phase 5: Generate Backgrounds (1-2 hours)

#### Base Game Background
```
Wild west town main street scene, wooden saloon building with swinging doors,
dusty road with tumbleweeds, desert landscape with distant mesas,
warm golden hour lighting, bright blue sky, some cacti in foreground,
cinematic composition, game background art style, 1920x1080,
detailed but not overwhelming, clean and atmospheric
```

**Tips:**
- Test that symbols will be visible on top
- Avoid too much detail (symbols need to stand out)
- Save as `base_game_background.png`

#### Free Spins Background
```
Same wild west town at dramatic sunset, dark storm clouds gathering,
orange and purple sky, long shadows, lightning in distance,
wooden buildings silhouetted, intense atmosphere, cinematic lighting,
game background art style, 1920x1080, moody and dramatic, high contrast
```

**Tips:**
- Should feel more intense than base game
- Keep layout similar to base (same buildings/structure)
- Save as `free_spins_background.png`

### Phase 6: Generate Logo (30 minutes)

```
WEST MEMPHIS SLOTS text logo, bold western typography style,
weathered wood texture letters, metal rivets on corners,
vintage frontier design, saloon sign aesthetic, clear and readable,
game logo design, transparent background, 1000x300
```

**Tips:**
- Must be readable at various sizes
- Test on both dark and light backgrounds
- Save as `west_memphis_slots_logo.png`

---

## 🎨 Style Consistency Guidelines

### Color Palette (Western Theme)
- **Primary:** Browns, tans, warm earth tones
- **Accents:** Gold/brass (for premium items), silver (for weapons)
- **Leather:** Rich browns, slightly worn
- **Metal:** Gunmetal gray, polished steel
- **Wood:** Weathered brown, realistic grain

### Lighting & Style
- **Lighting:** Warm, sun-lit (simulating desert noon)
- **Shadows:** Present but not harsh
- **Style:** Slightly stylized realism (not cartoon, not photo-real)
- **Texture:** Visible but not overwhelming
- **Edge:** Clean edges, slight anti-aliasing

### DO's and DON'Ts

✅ **DO:**
- Keep consistent art style across all symbols
- Use transparent backgrounds for symbols
- Make symbols clearly recognizable
- Test symbols at small sizes (they should still be clear)
- Save high-res versions (you can downscale later)

❌ **DON'T:**
- Mix art styles (keep consistent)
- Use overly complex details (they blur at small sizes)
- Make symbols too similar to each other
- Forget to remove backgrounds
- Save at low resolution

---

## 🔧 Post-Processing Steps

### For Each Symbol:

1. **Remove Background** (if not transparent)
   - Use remove.bg, Photopea, or your AI tool's built-in feature
   - Ensure clean edges

2. **Resize to Exact Dimensions**
   - Symbols: 512×512 pixels
   - Backgrounds: 1920×1080 pixels
   - Logo: 1000×300 pixels

3. **Optimize File Size**
   - Use TinyPNG or similar
   - Target: <100KB per symbol
   - Backgrounds can be larger (500KB-1MB)

4. **Quality Check**
   - View at 25%, 50%, 100%, 200% sizes
   - Check transparency edges
   - Verify colors look good

5. **Organize Files**
```
assets/
├── symbols/
│   ├── Six_Shooter.png
│   ├── Marshall_Badge.png
│   ├── Cowboy_Hat.png
│   ├── Lasso.png
│   ├── Stage_Coach.png
│   ├── Horse.png
│   ├── Buffalo.png
│   ├── Cow.png
│   ├── Sheep.png
│   ├── Boots.png
│   ├── Wolf.png
│   ├── Shotgun.png
│   └── Bonus.png (optional)
├── backgrounds/
│   ├── base_game_background.png
│   └── free_spins_background.png
└── ui/
    └── west_memphis_slots_logo.png
```

---

## 🎯 Quality Standards Checklist

Before considering an asset "done":

### Symbol Quality
- [ ] Transparent background with clean edges
- [ ] Exactly 512×512 pixels
- [ ] Clear and recognizable at 64×64 pixels (test!)
- [ ] Consistent lighting with other symbols
- [ ] Matches western theme
- [ ] File size <100KB
- [ ] PNG format

### Background Quality
- [ ] 1920×1080 pixels (minimum)
- [ ] Symbols would be clearly visible on top
- [ ] Not too busy or detailed
- [ ] Matches theme and mood
- [ ] File size <1MB
- [ ] PNG or JPG format

### Logo Quality
- [ ] Readable at 200px wide
- [ ] Works on dark and light backgrounds
- [ ] Transparent background
- [ ] Western themed
- [ ] Professional appearance

---

## 💡 Pro Tips

### Batch Generation Strategy
1. **Start with 3 test symbols** (Six Shooter, Wolf, Horse)
2. **Review and refine** prompt if needed
3. **Generate rest in batches** of 3-4 symbols
4. **Take breaks** between batches to maintain objectivity

### Prompt Refinement
If your first results aren't perfect:
- Add "no background" or "white background" if getting scenes
- Add "game icon" or "mobile game asset" for cleaner look
- Add "clean edges" if getting messy borders
- Try "studio lighting" for more even illumination
- Use "isometric view" or "three-quarter view" for better angles

### Time-Saving Tips
- Generate 4 variations per symbol, pick best
- Don't aim for perfection on first try
- Low-paying symbols can be simpler than high-paying
- Backgrounds are more forgiving than symbols
- Test everything at actual game size

### Common Issues & Fixes

**Issue:** Background not transparent
**Fix:** Use remove.bg or Photopea's background removal

**Issue:** Symbols too detailed/busy
**Fix:** Add "simple, clean design" to prompt

**Issue:** Inconsistent style
**Fix:** Generate all in one session with same base prompt

**Issue:** Wrong dimensions
**Fix:** Use Photopea or Photoshop to resize exactly

**Issue:** File too large
**Fix:** Use TinyPNG or similar compression tool

---

## 📊 Progress Tracking

Track your progress as you generate:

```
High-Paying: [ ] [ ] [ ] [ ] [ ]  (0/5)
Low-Paying:  [ ] [ ] [ ] [ ] [ ]  (0/5)
Special:     [ ] [ ]              (0/2)
Optional:    [ ]                  (0/1)
Backgrounds: [ ] [ ]              (0/2)
Logo:        [ ]                  (0/1)
                                  ─────
                          TOTAL:   0/16
```

---

## 🚀 Next Steps After Generation

Once all assets are generated:

1. **Review all assets together** - Check style consistency
2. **Test symbols at small size** - Ensure clarity
3. **Commit to Git** - Version control your assets
4. **Prepare for frontend** - Ready to integrate
5. **Create asset variations** (optional):
   - Win state (glowing versions)
   - Animations (if desired)

---

## 📞 Need Help?

**Stuck on generation?**
- Try Leonardo.ai (easiest for beginners)
- Search "game icon prompts" for inspiration
- Look at other slot games for reference

**Not happy with results?**
- Refine prompts with more specific details
- Try different AI tools
- Consider hiring a designer on Fiverr ($20-50 for all symbols)

---

**Ready to start? Begin with Phase 1 and work through systematically!**

Good luck! 🤠
