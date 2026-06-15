# ============================================
# AEGIS LAUNCH INTELLIGENCE
# Constants
# ============================================

# ── Supported Blockchains ────────────────────
SUPPORTED_CHAINS = [
    "ethereum",
    "solana",
    "base",
    "bnb",
]

# ── Agent Types ──────────────────────────────
AGENT_TYPES = [
    "sentiment",
    "narrative",
    "social_growth",
    "smart_money",
    "whale",
    "scam",
    "liquidity",
    "low_cap",
]

# ── Signal Types ─────────────────────────────
SIGNAL_TYPES = [
    "bullish",
    "bearish",
    "neutral",
    "warning",
    "danger",
]

# ── Opportunity Tiers ────────────────────────
OPPORTUNITY_TIERS = {
    "exceptional": {"min": 90, "max": 100, "emoji": "🟢"},
    "strong":      {"min": 75, "max": 89,  "emoji": "🔵"},
    "moderate":    {"min": 60, "max": 74,  "emoji": "🟡"},
    "weak":        {"min": 40, "max": 59,  "emoji": "🟠"},
    "avoid":       {"min": 0,  "max": 39,  "emoji": "🔴"},
}

# ── Narrative Categories ─────────────────────
NARRATIVE_CATEGORIES = [
    "AI",
    "Gaming",
    "DePIN",
    "Layer2",
    "Memecoins",
    "RWA",
]

# ── Wallet Labels ────────────────────────────
WALLET_LABELS = [
    "smart_money",
    "whale",
    "exchange",
    "unknown",
]

# ── Social Platforms ─────────────────────────
SOCIAL_PLATFORMS = [
    "twitter",
    "reddit",
    "telegram",
    "discord",
    "youtube",
]

# ── Paper Trading ────────────────────────────
PAPER_TRADE_INITIAL_CAPITAL = 1000.00
PAPER_TRADE_STRATEGIES = [
    "smart_money",
    "narrative",
    "sentiment",
    "whale",
    "combined",
]

# ── Default Scoring Weights ──────────────────
DEFAULT_SCORE_WEIGHTS = {
    "smart_money": 0.20,
    "trust":       0.20,
    "sentiment":   0.15,
    "narrative":   0.10,
    "social_growth": 0.10,
    "whale":       0.10,
    "liquidity":   0.10,
    "low_cap":     0.05,
}

# ── Trust Score Safety Gate ──────────────────
TRUST_SCORE_DANGER_THRESHOLD = 30
TRUST_SCORE_DANGER_CAP = 25

# ── Ground Truth Time Windows ────────────────
GROUND_TRUTH_WINDOWS = {
    "1h": 3600,
    "4h": 14400,
    "24h": 86400,
    "7d": 604800,
}
