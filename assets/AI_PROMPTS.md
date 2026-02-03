# AI Asset Generation Prompts for West Memphis Slots

This file contains all AI prompts ready to use with Midjourney, DALL-E 3, or Stable Diffusion.

## General Style Guide
- **Style:** Clean game icon, slightly 3D, detailed but not cluttered
- **Quality:** High resolution, professional game art
- **Background:** Transparent for symbols, scenic for backgrounds
- **Theme:** Wild West, cowboy, rugged frontier aesthetic

---

## SYMBOL PROMPTS (512×512px, transparent background)

### High-Paying Symbols

#### 1. Six Shooter (Revolver)
```
Six shooter revolver game icon, western cowboy theme, polished steel metal barrel,
wooden grip with carved details, isometric three-quarter view, clean design,
slight 3D effect, high quality game art style, transparent background, 512x512
```

#### 2. Marshall Badge
```
Golden star marshall badge game icon, western sheriff theme, shiny metal texture,
engraved details saying SHERIFF, clean design, slight 3D effect, professional game art,
transparent background, 512x512
```

#### 3. Cowboy Hat
```
Brown leather cowboy hat game icon, western style, detailed texture, slight wear,
hatband detail, viewed from slight angle, clean design, game art style,
transparent background, 512x512
```

#### 4. Lasso
```
Coiled brown leather lasso rope game icon, western cowboy theme, detailed rope texture,
circular coil shape, clean design, slight 3D effect, game art style,
transparent background, 512x512
```

#### 5. Stage Coach Wagon
```
Old western stage coach wagon game icon, wooden wheels, canvas top, detailed wood texture,
classic frontier design, isometric view, game art style, transparent background, 512x512
```

### Low-Paying Symbols

#### 6. Horse
```
Brown and white horse game icon, western wild stallion, side profile, flowing mane,
strong stance, clean design, game art style, transparent background, 512x512
```

#### 7. Buffalo
```
American buffalo bison game icon, powerful stance, dark brown fur, side view,
western frontier animal, clean design, game art style, transparent background, 512x512
```

#### 8. Cow
```
Black and white spotted cow game icon, western cattle, friendly appearance, side profile,
clean design, game art style, transparent background, 512x512
```

#### 9. Sheep
```
White fluffy sheep game icon, western farm animal, woolly texture, cute appearance,
clean design, game art style, transparent background, 512x512
```

#### 10. Boots
```
Brown leather cowboy boots with metal spurs game icon, western style, worn leather texture,
detailed stitching, angled view, game art style, transparent background, 512x512
```

### Special Symbols

#### 11. Wolf (WILD Symbol)
```
Gray wolf wild symbol game icon, fierce howling pose, dramatic, western wilderness theme,
glowing eyes, mystical aura, powerful stance, premium game art style,
transparent background, 512x512
```

Alternative WILD prompt:
```
Majestic gray wolf game icon, golden glow effect, WILD text integrated,
western theme, fierce but regal, game art style with magical elements,
transparent background, 512x512
```

#### 12. Double Barreled Shotgun (SCATTER Symbol)
```
Double barrel shotgun game icon, old west firearm, wooden stock with carved details,
metal barrels, slightly worn, authentic western weapon, game art style,
transparent background, 512x512
```

Alternative SCATTER prompt:
```
Double barrel shotgun with golden shine, SCATTER text integrated subtly,
old west theme, dramatic presentation, premium game art style,
transparent background, 512x512
```

#### 13. Bonus Symbol (Optional)
```
Golden poker chip or coin game icon, BONUS text engraved, western saloon theme,
shiny metallic gold, detailed engraving, premium game art style,
transparent background, 512x512
```

---

## BACKGROUND PROMPTS (1920×1080px)

### Base Game Background
```
Wild west town main street scene, wooden saloon building with swinging doors,
dusty road with tumbleweeds, desert landscape with distant mesas,
warm golden hour lighting, bright blue sky, some cacti in foreground,
cinematic composition, game background art style, 1920x1080,
detailed but not overwhelming, clean and atmospheric
```

Alternative base game:
```
Western frontier saloon interior visible through windows, wooden boardwalk,
hitching posts, barrels and crates, warm afternoon sunlight,
inviting atmosphere, game background art, 1920x1080
```

### Free Spins Background
```
Same wild west town at dramatic sunset, dark storm clouds gathering,
orange and purple sky, long shadows, lightning in distance,
wooden buildings silhouetted, intense atmosphere, cinematic lighting,
game background art style, 1920x1080, moody and dramatic, high contrast
```

Alternative free spins:
```
Wild west ghost town at night, full moon, eerie blue moonlight,
mysterious atmosphere, fog rolling in, wooden buildings in shadows,
dramatic and exciting, game background art, 1920x1080
```

---

## LOGO & UI PROMPTS

### Game Logo
```
WEST MEMPHIS SLOTS text logo, bold western typography style,
weathered wood texture letters, metal rivets on corners,
vintage frontier design, saloon sign aesthetic, clear and readable,
game logo design, transparent background, 1000x300
```

Alternative logo:
```
WEST MEMPHIS SLOTS logo with lasso rope border, western style font,
gold metallic letters, sheriff star accents, professional game branding,
transparent background, clean and bold
```

### Spin Button
```
Circular wagon wheel game UI button, wooden spokes, metal rim,
western theme, clean design, game interface element,
transparent background, 256x256
```

Alternative spin button:
```
Sheriff star shaped button, golden metal, SPIN text in center,
western theme, game UI element, transparent background, 256x256
```

---

## PROVIDER LOGO

```
[Your Studio Name] game developer logo, professional design, western theme optional,
clean and modern, transparent background, 500x200
```

---

## GAME TILE ASSETS (For Stake Submission)

### Background Image
```
West Memphis Slots game tile background, epic wild west scene,
wooden saloon, desert landscape, dramatic sunset sky,
tumbleweeds and cacti, cinematic composition, high quality,
1200x1200 minimum
```

### Foreground/Character Image
```
Tough cowboy character or majestic wolf standing tall,
western hero pose, detailed costume/fur, dramatic lighting,
full body or bust, PNG with transparent background,
game character art, 1200x1200 minimum
```

Or animal focus:
```
Powerful gray wolf in heroic pose, fierce expression,
western wilderness theme, detailed fur, dramatic lighting,
transparent background, character art quality, 1200x1200 minimum
```

---

## TIPS FOR BEST RESULTS

### For Midjourney:
- Add `--ar 1:1` for square symbols
- Add `--v 6` for latest version
- Use `--style raw` for more literal interpretation
- Try variations with `--v 1,2,3,4`

### For DALL-E 3:
- Be specific about "transparent background" and "PNG format"
- Mention "game art style" or "mobile game icon"
- You may need to remove backgrounds manually in post

### For Stable Diffusion:
- Use models trained on game assets (e.g., "game-icons-lora")
- Add negative prompt: "blurry, low quality, jpeg artifacts, watermark"
- Use ControlNet for consistent style across all symbols

### Post-Processing:
1. Remove backgrounds (if not transparent): remove.bg, Photopea
2. Resize to exact dimensions: 512×512 for symbols
3. Optimize file size: TinyPNG, ImageOptim
4. Ensure consistent lighting/style across all symbols

---

## BATCH GENERATION WORKFLOW

1. **Generate High-Paying Symbols First** (most important visually)
2. **Generate Special Symbols** (WILD/SCATTER need to stand out)
3. **Generate Low-Paying Symbols** (keep style consistent)
4. **Generate Backgrounds** (make sure symbols will be visible)
5. **Generate Logo and UI Elements**
6. **Review and Ensure Consistency** across all assets

---

## NEXT STEPS AFTER GENERATION

1. ✓ Save all assets with proper naming
2. ✓ Organize into correct folders
3. ✓ Remove backgrounds if needed
4. ✓ Resize to specifications
5. ✓ Optimize file sizes
6. ✓ Review all assets together for style consistency
7. ✓ Create win state versions (glowing/highlighted)
8. ✓ Test in game interface

Good luck with your asset generation! 🤠
