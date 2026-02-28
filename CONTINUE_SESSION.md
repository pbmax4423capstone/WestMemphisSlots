# West Memphis Slots - Continue Session Instructions

**Copy and paste this into a new Claude chat to continue working on the project**

---

## Project Context

I'm working on **West Memphis Slots**, a Wild West themed slot machine game for Stake Engine. The project is stored at:

**GitHub Repository:** https://github.com/pbmax4423capstone/WestMemphisSlots

## Current Status

✅ **Completed:**
- Development environment setup (Python 3.12, Node.js 18, pnpm, Cargo)
- Game design finalized (20 paylines, 13 symbols, 96% RTP target, 5000x max win)
- Math engine configured and tested
- Successful simulation run (20,000 spins, ~95% RTP achieved)
- Complete documentation created
- All code pushed to GitHub

🔄 **Currently Working On:**
- AI asset generation (13 symbols + 2 backgrounds + 1 logo = 16 total assets)
- Using ChatGPT Plus (DALL-E 3) for generation

📅 **Upcoming:**
- Frontend SDK setup and customization
- Game integration and testing
- Submission to Stake Engine

## Project Structure

```
WestMemphisSlots/
├── math/                    # Math engine (COMPLETE)
│   ├── game_config.py      # Game configuration
│   ├── gamestate.py        # Game logic
│   ├── run.py             # Simulation runner
│   ├── reels/             # Reel strips (BR0, FR0, FRWCAP)
│   └── library/           # Generated simulation data
├── assets/                 # Asset generation (IN PROGRESS)
│   ├── AI_PROMPTS.md      # All AI prompts ready
│   ├── GENERATION_GUIDE.md # Step-by-step guide
│   ├── ASSET_CHECKLIST.md # Progress tracker
│   ├── symbols/           # Need to generate 13
│   ├── backgrounds/       # Need to generate 2
│   └── ui/               # Need to generate logo
├── docs/                  # Documentation (COMPLETE)
│   ├── GAME_DESIGN.md
│   └── PROGRESS_SUMMARY.md
└── README.md

Math SDK Location: C:\Users\pbmax\VSCode\stake-math-sdk\games\west_memphis_slots
```

## Key Files to Reference

1. **Game Design:** `docs/GAME_DESIGN.md` - Complete game specifications
2. **AI Prompts:** `assets/AI_PROMPTS.md` - Ready-to-use prompts for all 16 assets
3. **Generation Guide:** `assets/GENERATION_GUIDE.md` - Step-by-step asset creation
4. **Asset Checklist:** `assets/ASSET_CHECKLIST.md` - Track generation progress
5. **Session Summary:** `SESSION_SUMMARY_Feb3.md` - Full development session details

## Next Steps (Priority Order)

1. **Generate AI Assets** (Current Focus)
   - 13 symbols (Six Shooter, Wolf, Marshall Badge, etc.)
   - 2 backgrounds (base game, free spins)
   - 1 logo
   - Tool: ChatGPT Plus (DALL-E 3)
   - See `assets/GENERATION_GUIDE.md` for detailed instructions

2. **Set Up Frontend SDK**
   - Install dependencies in stake-web-sdk
   - Copy lines sample game as template
   - Import generated assets
   - Connect to math outputs

3. **Integration & Testing**
   - Test all game modes
   - Verify mobile/desktop responsiveness
   - Test all supported currencies

4. **Submission Preparation**
   - Create submission assets
   - Write complete rules document
   - Package and submit to Stake Engine

## How to Continue

**Clone the repository (if on new device):**
```bash
git clone https://github.com/pbmax4423capstone/WestMemphisSlots.git
cd WestMemphisSlots
```

**View current status:**
```bash
# Check latest commits
git log --oneline -5

# See project files
ls -la
```

**Important Paths:**
- Project Root: `C:\Users\pbmax\VSCode\WestMemphisSlots`
- Math SDK: `C:\Users\pbmax\VSCode\stake-math-sdk`
- Web SDK: `C:\Users\pbmax\VSCode\stake-web-sdk`
- Math Game Files: `C:\Users\pbmax\VSCode\stake-math-sdk\games\west_memphis_slots`

## What to Tell Claude

"I'm continuing work on West Memphis Slots. Please read:
1. `SESSION_SUMMARY_Feb3.md` to understand what's been completed
2. `assets/GENERATION_GUIDE.md` for the next steps on asset generation
3. `docs/GAME_DESIGN.md` for game specifications

We're currently generating AI assets using ChatGPT Plus (DALL-E 3). Start with the Six Shooter symbol following the guide in `assets/GENERATION_GUIDE.md`."

## Game Specifications (Quick Reference)

- **Theme:** Wild West / Cowboy
- **Type:** Lines-based slot (5×3 with 20 paylines)
- **RTP:** 96% target (currently ~95%)
- **Max Win:** 5,000x bet
- **Game Modes:** Base game, Bonus buy, Free spins

**Symbols:**
- High-paying: Six Shooter, Marshall Badge, Cowboy Hat, Lasso, Stage Coach
- Low-paying: Horse, Buffalo, Cow, Sheep, Boots
- Wild: Wolf (substitutes all except scatter, has multipliers in free spins)
- Scatter: Shotgun (triggers free spins: 3/4/5 = 10/15/20 spins)

## Stake Engine Requirements

- **RTP Range:** 90-99% (all modes within 0.5% of each other)
- **Max Win:** Must be achievable and declared
- **File-based outcomes:** Pre-calculated game results (COMPLETE)
- **Multi-currency:** Support all Stake currencies
- **Mobile-first:** Responsive design required
- **Assets:** Professional quality, optimized file sizes

## Tools Installed

- Python 3.12.10
- Node.js v18.20.8
- pnpm 10.5.0
- Cargo 1.93.0
- Git (configured with GitHub)
- GitHub CLI (authenticated as pbmax4423capstone)

## Collaboration

- **GitHub Account:** pbmax4423capstone
- **Repository:** WestMemphisSlots (public)
- **Collaborators:** Can be added via GitHub settings

## Contact & Questions

If you encounter issues:
1. Check `SESSION_SUMMARY_Feb3.md` for detailed troubleshooting
2. Reference the Stake Game Dev Guide (in docs/)
3. Review error logs in math/library/ if simulation issues occur

---

**Ready to continue! Focus on asset generation using the guides in the `assets/` folder.**
