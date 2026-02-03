# West Memphis Slots 🤠

A Wild West themed slot machine game for Stake Engine.

## 🎰 Game Overview

**Theme:** Wild West / Cowboy
**Type:** Lines-based slot (5 reels × 3 rows)
**Paylines:** 20 fixed lines
**RTP:** 96%
**Max Win:** 5,000x bet

## 🎮 Game Modes

### Base Game
- Standard 5×3 slot with 20 paylines
- Wild symbols (Wolf) and Scatter symbols (Shotgun)
- 3+ Scatters trigger Free Spins

### Free Spins
- Triggered by 3+ Scatter symbols
- 2x-3x win multipliers
- Can retrigger with 2+ Scatters

### Bonus Buy
- Costs 100x bet
- Instantly triggers Free Spins

## 🎨 Symbols

### High-Paying
- Six Shooter (200x max)
- Marshall Badge (150x max)
- Cowboy Hat (100x max)
- Lasso (80x max)
- Stage Coach Wagon (60x max)

### Low-Paying
- Horse (30x max)
- Buffalo (25x max)
- Cow (20x max)
- Sheep (15x max)
- Boots (10x max)

### Special
- Wolf (WILD)
- Double Barreled Shotgun (SCATTER)

## 📁 Project Structure

```
WestMemphisSlots/
├── math/                  # Python math engine
│   ├── library/          # Generated simulation outputs
│   ├── reels/            # Reel strip CSV files
│   └── docs/             # Math documentation
├── frontend/             # Svelte/PixiJS frontend
├── assets/               # Game assets
│   ├── symbols/         # Symbol images
│   ├── backgrounds/     # Background images
│   ├── sounds/          # Audio files
│   └── ui/              # UI elements
├── docs/                # Documentation
└── README.md
```

## 🛠️ Development Setup

### Prerequisites
- Python 3.12+
- Node.js 18.18.0
- pnpm 10.5.0
- Rust/Cargo (for optimization)

### Installation

1. **Clone Stake SDKs:**
```bash
# Math SDK
git clone git@github.com:StakeEngine/math-sdk.git ../stake-math-sdk

# Frontend SDK
git clone git@github.com:StakeEngine/web-sdk.git ../stake-web-sdk
```

2. **Set up Math Engine:**
```bash
cd math
python -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
pip install -r requirements.txt
```

3. **Set up Frontend:**
```bash
cd frontend
pnpm install
```

## 🚀 Running the Game

### Generate Math Simulations
```bash
cd math
python run.py
```

### Run Frontend (Storybook)
```bash
cd frontend
pnpm run storybook
```

### Build for Production
```bash
cd frontend
pnpm run build
```

## 📝 Development Progress

- [x] Initial project setup
- [x] Game design documentation
- [ ] AI asset generation
- [ ] Math engine configuration
- [ ] Math simulations
- [ ] Frontend customization
- [ ] Integration testing
- [ ] Submission preparation

## 📋 Requirements Checklist

### Math Requirements
- [ ] RTP 90-99% (target: 96%)
- [ ] All modes within 0.5% RTP
- [ ] Max win obtainable (5,000x)
- [ ] 100,000+ simulations
- [ ] Reasonable hit rate

### Frontend Requirements
- [ ] Unique visual assets
- [ ] Mobile & desktop support
- [ ] All currencies supported
- [ ] Language support (English minimum)
- [ ] Game rules accessible
- [ ] Paytable visible
- [ ] RTP displayed
- [ ] Bet size selector
- [ ] Balance display
- [ ] Sound toggle
- [ ] Spacebar spin trigger

### Submission Requirements
- [ ] Background image (1200×1200px+)
- [ ] Foreground/character image (1200×1200px+)
- [ ] Provider logo
- [ ] Game description
- [ ] Complete game rules

## 📄 License

Proprietary - All rights reserved

## 👤 Author

pbmax

## 🔗 Links

- [Stake Engine Documentation](https://stake-engine.com/docs)
- [Game Design Document](./docs/GAME_DESIGN.md)
