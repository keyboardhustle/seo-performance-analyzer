import pandas as pd
import requests
from bs4 import BeautifulSoup
from typing import List, Dict
from urllib.parse import urlparse
import time

class CompetitorBenchmark:
    """
    Competitor SEO benchmarking for B2B SaaS marketing teams.
    Compares technical SEO, content depth, and authority signals.
    """

    def __init__(self, target: str, competitors: List[str]):
        self.target = target
        self.competitors = competitors
        self.all_domains = [target] + competitors

    def audit_domain(self, url: str) -> Dict:
        """Scrapes basic SEO signals from a competitor's homepage."""
        try:
            headers = {"User-Agent": "Mozilla/5.0 (compatible; SEOBot/1.0)"}
            r = requests.get(url, headers=headers, timeout=10)
            soup = BeautifulSoup(r.text, 'html.parser')
            
            title = soup.title.string.strip() if soup.title else ""
            meta = soup.find("meta", {"name": "description"})
            description = meta["content"] if meta else ""
            h1_tags = soup.find_all("h1")
            links = soup.find_all("a", href=True)
            internal_links = [l for l in links if urlparse(url).netloc in l["href"]]
            
            return {
                "domain": urlparse(url).netloc,
                "title": title,
                "title_length": len(title),
                "meta_desc_length": len(description),
                "h1_count": len(h1_tags),
                "total_links": len(links),
                "internal_links": len(internal_links),
                "status_code": r.status_code,
                "has_ssl": url.startswith("https")
            }
        except Exception as e:
            return {"domain": url, "error": str(e)}

    def run_benchmark(self) -> pd.DataFrame:
        """Benchmarks all domains and returns comparison DataFrame."""
        results = []
        for url in self.all_domains:
            print(f"Auditing: {url}")
            data = self.audit_domain(url)
            data["is_target"] = url == self.target
            results.append(data)
            time.sleep(1)  # Respectful crawling
        return pd.DataFrame(results)

    def identify_gaps(self, df: pd.DataFrame) -> Dict:
        """Identifies areas where target underperforms vs competitors."""
        target_row = df[df["is_target"] == True].iloc[0]
        competitor_rows = df[df["is_target"] == False]
        
        gaps = {}
        for col in ["title_length", "meta_desc_length", "internal_links"]:
            if col in df.columns:
                comp_avg = competitor_rows[col].mean()
                target_val = target_row.get(col, 0)
                if target_val < comp_avg * 0.8:
                    gaps[col] = {
                        "target": target_val,
                        "competitor_avg": round(comp_avg, 1),
                        "gap": round(comp_avg - target_val, 1)
                    }
        return gaps


if __name__ == "__main__":
    benchmarker = CompetitorBenchmark(
        target="https://your-saas.com",
        competitors=[
            "https://competitor1.com",
            "https://competitor2.com"
        ]
    )
    
    # For demo, print sample structure
    print("Competitor Benchmark Framework")
    print("Target: your-saas.com")
    print("Metrics: Title Length, Meta Desc, Internal Links, SSL, H1 Tags")
    print("Run benchmarker.run_benchmark() to execute live analysis")
