"""West Memphis Slots - Game Configuration
Wild West themed slot machine with 20 paylines
Created for Stake Engine
"""

import os
from src.config.config import Config
from src.config.distributions import Distribution
from src.config.betmode import BetMode


class GameConfig(Config):

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        super().__init__()
        # Game Identity
        self.game_id = "west_memphis_slots"
        self.provider_number = 1001  # Your provider number
        self.working_name = "West Memphis Slots"
        self.wincap = 5000.0  # Maximum win: 5000x bet
        self.win_type = "lines"
        self.rtp = 0.9600  # Target RTP: 96%
        self.construct_paths()

        # Game Dimensions
        self.num_reels = 5
        self.num_rows = [3] * self.num_reels  # 5 reels x 3 rows

        # Symbol Paytable - West Memphis Symbols
        # Format: (count, symbol_id): payout_multiplier
        self.paytable = {
            # Wild Symbol - Wolf (W) - Highest paying
            (5, "W"): 500,   # 5 Wolves = 500x (special wild payout)
            (4, "W"): 100,   # 4 Wolves = 100x
            (3, "W"): 30,    # 3 Wolves = 30x

            # High-Paying Symbols
            # Six Shooter (SS) - Revolver
            (5, "SS"): 200,
            (4, "SS"): 50,
            (3, "SS"): 20,

            # Marshall Badge (MB)
            (5, "MB"): 150,
            (4, "MB"): 40,
            (3, "MB"): 15,

            # Cowboy Hat (CH)
            (5, "CH"): 100,
            (4, "CH"): 30,
            (3, "CH"): 10,

            # Lasso (LS)
            (5, "LS"): 80,
            (4, "LS"): 25,
            (3, "LS"): 8,

            # Stage Coach (SC)
            (5, "SC"): 60,
            (4, "SC"): 20,
            (3, "SC"): 7,

            # Low-Paying Symbols
            # Horse (H)
            (5, "H"): 30,
            (4, "H"): 10,
            (3, "H"): 5,

            # Buffalo (B)
            (5, "B"): 25,
            (4, "B"): 8,
            (3, "B"): 4,

            # Cow (C)
            (5, "C"): 20,
            (4, "C"): 7,
            (3, "C"): 3,

            # Sheep (SH)
            (5, "SH"): 15,
            (4, "SH"): 6,
            (3, "SH"): 2,

            # Boots (BT)
            (5, "BT"): 10,
            (4, "BT"): 5,
            (3, "BT"): 2,
        }

        # 20 Paylines Configuration
        # Format: line_id: [row_index_for_each_reel]
        # Row indices: 0 = top, 1 = middle, 2 = bottom
        self.paylines = {
            # Straight lines
            1: [1, 1, 1, 1, 1],  # Middle line (most common)
            2: [0, 0, 0, 0, 0],  # Top line
            3: [2, 2, 2, 2, 2],  # Bottom line

            # V shapes
            4: [0, 1, 2, 1, 0],  # V shape
            5: [2, 1, 0, 1, 2],  # Inverted V

            # Zigzag patterns
            6: [0, 0, 1, 2, 2],  # Ascending slope
            7: [2, 2, 1, 0, 0],  # Descending slope
            8: [1, 0, 1, 2, 1],  # M shape
            9: [1, 2, 1, 0, 1],  # W shape

            # Mountain/Valley patterns
            10: [0, 1, 1, 1, 2],  # Rising valley
            11: [2, 1, 1, 1, 0],  # Falling valley
            12: [0, 1, 0, 1, 2],  # Step up zigzag
            13: [2, 1, 2, 1, 0],  # Step down zigzag

            # Flat with dips
            14: [1, 1, 0, 1, 1],  # Slight dip up
            15: [1, 1, 2, 1, 1],  # Slight dip down

            # Complex patterns
            16: [0, 2, 1, 0, 2],  # Lightning 1
            17: [2, 0, 1, 2, 0],  # Lightning 2
            18: [0, 0, 2, 0, 0],  # Mountain peak
            19: [2, 2, 0, 2, 2],  # Valley
            20: [1, 0, 0, 0, 1],  # Shallow U
        }

        # Symbol Properties
        self.include_padding = True  # Show symbols above/below active area

        # Special Symbols Definition
        self.special_symbols = {
            "wild": ["W"],           # Wolf is Wild
            "scatter": ["SG"],       # Shotgun is Scatter
            "multiplier": ["W"]      # Wilds can have multipliers in free spins
        }

        # Free Spins Trigger Configuration
        # Format: gametype: {num_scatters: num_free_spins}
        self.freespin_triggers = {
            self.basegame_type: {3: 10, 4: 15, 5: 20},  # Base game scatter triggers
            self.freegame_type: {2: 5, 3: 8, 4: 12, 5: 15},  # Retrigger in free spins
        }

        # Anticipation triggers (one less than minimum scatter requirement)
        self.anticipation_triggers = {
            self.basegame_type: min(self.freespin_triggers[self.basegame_type].keys()) - 1,
            self.freegame_type: min(self.freespin_triggers[self.freegame_type].keys()) - 1,
        }

        # Reel Strips
        # BR0 = Base Reel 0 (base game)
        # FR0 = Free Reel 0 (free game with more wilds)
        # WCAP = Win Cap reel (for approaching max win)
        reels = {"BR0": "BR0.csv", "FR0": "FR0.csv", "WCAP": "FRWCAP.csv"}
        self.reels = {}
        for r, f in reels.items():
            self.reels[r] = self.read_reels_csv(os.path.join(self.reels_path, f))

        # Padding reels (symbols above/below visible area)
        self.padding_reels[self.basegame_type] = self.reels["BR0"]
        self.padding_reels[self.freegame_type] = self.reels["FR0"]

        # Wild symbol multiplier values (for free spins)
        # Format: symbol: {attribute: {value: weight}}
        self.padding_symbol_values = {
            "W": {
                "multiplier": {
                    2: 100,   # 2x multiplier - most common
                    3: 50,    # 3x multiplier - common
                    5: 30,    # 5x multiplier - uncommon
                    10: 10,   # 10x multiplier - rare
                    20: 5,    # 20x multiplier - very rare
                }
            }
        }

        # Distribution Conditions
        # These control how simulations are weighted across different scenarios

        # Free Game Condition - When free spins are triggered
        freegame_condition = {
            "reel_weights": {
                self.basegame_type: {"BR0": 1},
                self.freegame_type: {"FR0": 1},
            },
            "scatter_triggers": {3: 50, 4: 20, 5: 5},  # Scatter weighting
            "mult_values": {
                self.basegame_type: {1: 1},
                self.freegame_type: {
                    2: 60,   # 2x multiplier probability
                    3: 80,   # 3x multiplier probability
                    5: 30,   # 5x multiplier probability
                    10: 15,  # 10x multiplier probability
                    20: 5,   # 20x multiplier probability
                },
            },
            "force_wincap": False,
            "force_freegame": True,
        }

        # Base Game Condition - Regular spins without free spins
        basegame_condition = {
            "reel_weights": {self.basegame_type: {"BR0": 1}},
            "mult_values": {self.basegame_type: {1: 1}},  # No multipliers in base game
            "force_wincap": False,
            "force_freegame": False,
        }

        # Win Cap Condition - Approaching maximum win
        wincap_condition = {
            "reel_weights": {
                self.basegame_type: {"BR0": 1},
                self.freegame_type: {"FR0": 1, "WCAP": 5},  # Use win cap reel more
            },
            "mult_values": {
                self.basegame_type: {1: 1},
                self.freegame_type: {
                    2: 10,
                    3: 20,
                    5: 50,
                    10: 100,
                    20: 90,
                },
            },
            "scatter_triggers": {4: 1, 5: 2},
            "force_wincap": True,
            "force_freegame": True,
        }

        # Zero Win Condition - No payout
        zerowin_condition = {
            "reel_weights": {self.basegame_type: {"BR0": 1}},
            "mult_values": {
                self.basegame_type: {1: 1},
                self.freegame_type: {2: 100, 3: 80, 5: 30, 10: 10, 20: 5},
            },
            "force_wincap": False,
            "force_freegame": False,
        }

        # Maximum wins for each mode
        mode_maxwins = {"base": 5000, "bonus": 5000}

        # Bet Modes Configuration
        self.bet_modes = [
            # Base Game Mode (1x cost)
            BetMode(
                name="base",
                cost=1.0,
                rtp=self.rtp,
                max_win=mode_maxwins["base"],
                auto_close_disabled=False,
                is_feature=True,
                is_buybonus=False,
                distributions=[
                    # Win cap scenarios (0.1% of simulations)
                    Distribution(
                        criteria="wincap",
                        quota=0.001,
                        win_criteria=mode_maxwins["base"],
                        conditions=wincap_condition,
                    ),
                    # Free game triggers (10% of simulations)
                    Distribution(
                        criteria="freegame",
                        quota=0.1,
                        conditions=freegame_condition
                    ),
                    # Zero wins (40% of simulations)
                    Distribution(
                        criteria="0",
                        quota=0.4,
                        win_criteria=0.0,
                        conditions=zerowin_condition
                    ),
                    # Base game wins (remaining ~50%)
                    Distribution(
                        criteria="basegame",
                        quota=0.5,
                        conditions=basegame_condition
                    ),
                ],
            ),
            # Bonus Buy Mode (100x cost - instant free spins)
            BetMode(
                name="bonus",
                cost=100.0,
                rtp=self.rtp,
                max_win=mode_maxwins["bonus"],
                auto_close_disabled=False,
                is_feature=False,
                is_buybonus=True,
                distributions=[
                    # Win cap scenarios (0.1%)
                    Distribution(
                        criteria="wincap",
                        quota=0.001,
                        win_criteria=mode_maxwins["bonus"],
                        conditions=wincap_condition,
                    ),
                    # Free game (99.9% - always triggers free spins)
                    Distribution(
                        criteria="freegame",
                        quota=0.999,
                        conditions=freegame_condition
                    ),
                ],
            ),
        ]
