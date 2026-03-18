import pandas as pd
import requests
from datetime import datetime, timedelta
from typing import List, Dict
import json

class KeywordTracker:
    """
    B2B SaaS keyword ranking tracker and SERP analysis tool.
    Tracks visibility, position changes, and competitor keyword gaps.
    """

    def __init__(self, keywords: List[str], target_domain: str):
        self.keywords = keywords
        self.target_domain = target_domain
        self.history = []

    def simulate_rank_data(self) -> pd.DataFrame:
        """
        Generates sample keyword ranking data for demo/testing purposes.
        In production, replace with real Search Console API or rank tracker API.
        """
        import random
        rows = []
        for kw in self.keywords:
            rank = random.randint(1, 50)
            prev_rank = rank + random.randint(-5, 5)
            rows.append({
                "keyword": kw,
                "current_rank": rank,
                "prev_rank": max(1, prev_rank),
                "rank_change": prev_rank - rank,
                "search_volume": random.randint(100, 10000),
                "click_through_rate": round(max(0, 0.3 - (rank * 0.005)), 4),
                "date": datetime.now().strftime("%Y-%m-%d")
            })
        return pd.DataFrame(rows)

    def calculate_visibility_score(self, df: pd.DataFrame) -> float:
        """
        Weighted visibility score based on rank position.
        Top 3 = 100%, position 10 = 10%, position 50+ = 0%.
        """
        score = 0
        for _, row in df.iterrows():
            rank = row["current_rank"]
            weight = max(0, (10 - rank) / 10) if rank <= 10 else 0
            score += weight * row["search_volume"]
        total_volume = df["search_volume"].sum()
        return round((score / total_volume) * 100, 2) if total_volume > 0 else 0

    def identify_opportunities(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Identifies quick-win keywords: ranks 4-20 with high volume.
        These are easiest to push into top 3 with targeted content.
        """
        opportunities = df[
            (df["current_rank"] >= 4) & 
            (df["current_rank"] <= 20) & 
            (df["search_volume"] >= 500)
        ].sort_values("search_volume", ascending=False)
        return opportunities

    def generate_report(self) -> Dict:
        """Full keyword performance report with actionable insights."""
        df = self.simulate_rank_data()
        visibility = self.calculate_visibility_score(df)
        top3 = df[df["current_rank"] <= 3]
        opportunities = self.identify_opportunities(df)

        return {
            "domain": self.target_domain,
            "report_date": datetime.now().strftime("%Y-%m-%d"),
            "total_keywords": len(self.keywords),
            "keywords_top_3": len(top3),
            "keywords_top_10": len(df[df["current_rank"] <= 10]),
            "visibility_score": visibility,
            "quick_win_opportunities": len(opportunities),
            "avg_rank": round(df["current_rank"].mean(), 1),
            "keywords_improving": len(df[df["rank_change"] > 0]),
            "keywords_declining": len(df[df["rank_change"] < 0]),
        }


if __name__ == "__main__":
    keywords = [
        "b2b saas marketing analytics",
        "marketing attribution software",
        "clv prediction tool",
        "ab testing framework saas",
        "google ads automation",
        "saas growth metrics dashboard",
        "paid channel performance analysis",
        "rfm segmentation tool"
    ]

    tracker = KeywordTracker(keywords, "example-saas.com")
    report = tracker.generate_report()
    
    print(json.dumps(report, indent=2))
    print(f"\nVisibility Score: {report['visibility_score']}%")
    print(f"Quick Wins Available: {report['quick_win_opportunities']} keywords")
