# Adding Cole Arnold as a Collaborator

## Steps to Add Cole to the Repository

### Option 1: Via GitHub Web Interface (Easiest)

1. **Go to Repository Settings**
   - Navigate to: https://github.com/pbmax4423capstone/WestMemphisSlots
   - Click "Settings" (top right of repository)

2. **Access Collaborators**
   - In left sidebar, click "Collaborators and teams"
   - You may need to confirm your password

3. **Add Cole**
   - Click "Add people" (green button)
   - Enter Cole's GitHub username or email
   - Select appropriate permission level:
     - **Write** (recommended) - Can push, pull, create branches
     - **Maintain** - Write access plus manage issues/PRs
     - **Admin** - Full access including settings

4. **Send Invitation**
   - Click "Add [username] to this repository"
   - GitHub will send Cole an email invitation
   - Cole must accept the invitation to gain access

### Option 2: Via GitHub CLI

```bash
# Add Cole as a collaborator with write access
gh api repos/pbmax4423capstone/WestMemphisSlots/collaborators/COLE_GITHUB_USERNAME -X PUT

# Example if Cole's username is "colearnold":
gh api repos/pbmax4423capstone/WestMemphisSlots/collaborators/colearnold -X PUT
```

---

## What Cole Can Do Once Added

**With Write Access:**
- Clone the repository
- Create branches
- Commit and push changes
- Upload assets directly to the repository
- Create and comment on issues
- Review pull requests

**Recommended Workflow for Cole:**
1. Clone repository: `git clone https://github.com/pbmax4423capstone/WestMemphisSlots.git`
2. Create feature branch: `git checkout -b cole/asset-generation`
3. Add assets to `assets/symbols/`, `assets/backgrounds/`, `assets/ui/`
4. Commit changes: `git add . && git commit -m "Add [asset names]"`
5. Push to GitHub: `git push origin cole/asset-generation`
6. Create Pull Request for review (optional, or just push directly to main)

---

## File Structure for Cole's Work

```
WestMemphisSlots/
└── assets/
    ├── symbols/              # Cole uploads 13 symbol PNGs here
    │   ├── Six_Shooter.png
    │   ├── Wolf.png
    │   ├── Marshall_Badge.png
    │   ├── Cowboy_Hat.png
    │   ├── Lasso.png
    │   ├── Stage_Coach.png
    │   ├── Horse.png
    │   ├── Buffalo.png
    │   ├── Cow.png
    │   ├── Sheep.png
    │   ├── Boots.png
    │   ├── Shotgun.png
    │   └── Bonus.png
    ├── backgrounds/          # Cole uploads 2 backgrounds here
    │   ├── base_game_background.png
    │   └── free_spins_background.png
    └── ui/                   # Cole uploads logo here
        └── west_memphis_slots_logo.png
```

---

## Alternative: Cole Can Work Without Repository Access

If you prefer to review assets before they're added to the repo, Cole can:

1. Generate all assets following `COLE_INSTRUCTIONS.md`
2. Share via:
   - Google Drive folder
   - Dropbox
   - WeTransfer
   - Email (if file sizes allow)
3. You review and upload them to the repository yourself

---

## Communication

**Recommended:**
- Use GitHub Issues for tracking asset completion
- Create an issue: "Asset Generation Progress Tracker"
- Cole can comment with updates and links to completed assets
- You can review and provide feedback directly in the issue

**Example Issue Template:**
```markdown
# Asset Generation Progress

## Symbols (13)
- [ ] Six Shooter
- [ ] Wolf (WILD)
- [ ] Marshall Badge
- [ ] Cowboy Hat
- [ ] Lasso
- [ ] Stage Coach
- [ ] Horse
- [ ] Buffalo
- [ ] Cow
- [ ] Sheep
- [ ] Boots
- [ ] Shotgun (SCATTER)
- [ ] Bonus

## Backgrounds (2)
- [ ] Base game background
- [ ] Free spins background

## Branding (1)
- [ ] Logo

Cole: Check off each item as completed and comment with preview link
```

---

## Next Steps

1. Get Cole's GitHub username
2. Add him as collaborator (Write access recommended)
3. Send him `COLE_INSTRUCTIONS.md`
4. Create a GitHub Issue for tracking progress (optional)
5. Let Cole start generating assets!

---

**Repository:** https://github.com/pbmax4423capstone/WestMemphisSlots
**Settings:** https://github.com/pbmax4423capstone/WestMemphisSlots/settings/access
