import requests
from bs4 import BeautifulSoup
import urllib.robotparser
import pandas as pd
from typing import List, Dict
import time

class SEOAnalyzer:
    """
    Automated SEO performance analyzer for B2B SaaS.
    Derived from French SEO optimization framework and Claude Skills integration.
    """
    
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.results = []

    def check_robots_txt(self) -> Dict:
        """Evaluates robots.txt compliance and sitemap declarations."""
        rp = urllib.robotparser.RobotFileParser()
        rp.set_url(f"{self.base_url}/robots.txt")
        try:
            rp.read()
            return {
                "robots_txt_exists": True,
                "sitemaps": rp.site_maps(),
                "crawl_delay": rp.crawl_delay("*")
            }
        except Exception as e:
            return {"robots_txt_exists": False, "error": str(e)}

    def audit_page(self, url: str) -> Dict:
        """Performs a technical audit on a single page."""
        try:
            start_time = time.time()
            response = self.session.get(url, timeout=10)
            load_time = time.time() - start_time
            
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Metadata Checks
            title = soup.title.string if soup.title else "Missing"
            meta_desc = soup.find("meta", {"name": "description"})
            description = meta_desc["content"] if meta_desc else "Missing"
            
            # Hierarchy Checks
            h1_tags = [h.text.strip() for h in soup.find_all('h1')]
            
            # Canonical Check
            canonical = soup.find("link", {"rel": "canonical"})
            canonical_url = canonical["href"] if canonical else "Missing"

            return {
                "url": url,
                "status_code": response.status_code,
                "load_time_sec": round(load_time, 2),
                "title_length": len(title),
                "desc_length": len(description),
                "h1_count": len(h1_tags),
                "canonical_match": canonical_url == url,
                "is_indexable": "noindex" not in description.lower()
            }
        except Exception as e:
            return {"url": url, "error": str(e)}

    def calculate_seo_score(self, audit_data: Dict) -> float:
        """Calculates a performance score based on the French SEO scoring system (0-100)."""
        score = 100
        
        if audit_data.get("status_code") != 200: score -= 50
        if audit_data.get("load_time_sec", 0) > 2.5: score -= 15
        if audit_data.get("h1_count") != 1: score -= 20
        if not audit_data.get("canonical_match"): score -= 10
        if audit_data.get("title_length", 0) < 30 or audit_data.get("title_length", 0) > 60: score -= 5
        
        return max(0, score)

if __name__ == "__main__":
    # Example usage for a B2B SaaS target
    analyzer = SEOAnalyzer("https://example-saas.com")
    page_audit = analyzer.audit_page("https://example-saas.com/features")
    score = analyzer.calculate_seo_score(page_audit)
    
    print(f"SEO Performance Score: {score}/100")
    print(f"Audit Details: {page_audit}")
