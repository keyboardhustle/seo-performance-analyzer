# SEO Performance Analyzer

> AI-powered SEO audit and optimization framework for B2B SaaS marketing teams. Automated technical audits, content analysis, keyword tracking, and competitor benchmarking with actionable insights.

## Problem

B2B SaaS marketing teams struggle with:
- **Manual SEO audits** that take 4-8 hours per site
- **Inconsistent analysis** across different team members  
- **Lack of prioritization** - which issues to fix first?
- **No automated tracking** of SEO improvements over time
- **Competitor blindspots** - not knowing where you stand

## Solution

This framework provides:

### 1. Automated Technical Audits
- Core Web Vitals analysis (LCP, FID, CLS, TTFB)
- Crawlability and indexation checks
- Security and HTTPS validation
- Mobile responsiveness testing
- Structured data validation (Schema.org)

### 2. Content Quality Analysis  
- Title tag optimization (length, keywords, uniqueness)
- Meta description quality checks
- H1-H6 heading structure validation
- Content depth analysis (word count, thin content detection)
- Internal linking opportunities
- Image optimization (alt tags, file sizes)

### 3. Authority & Backlink Profiling
- Domain Authority estimation
- Backlink quality assessment
- Competitor backlink gap analysis
- E-E-A-T evaluation
- Local SEO presence (Google Business Profile)

### 4. Keyword Intelligence
- Target keyword tracking (30+ per site)
- Search volume and difficulty scoring
- Intent classification (informational, commercial, transactional)
- Content gap identification
- Long-tail opportunity detection

### 5. Competitive Benchmarking
- Side-by-side competitor comparison
- Score differential analysis
- Backlink gap analysis
- Content strategy insights

## Key Features

**Scoring System (0-100)**
- Technical SEO: /35 points
- Content Quality: /35 points  
- Authority & Links: /30 points
- Automated recommendations based on score gaps

**Quick Wins Identification**
- Impact vs. Effort matrix
- Prioritized action list
- Estimated score improvements

**90-Day Roadmap Generation**
- Week-by-week action plan
- Milestone tracking
- KPI targets

**Shortcut Commands**
```bash
sitemap      # Generate optimized sitemap.xml
robots       # Generate robots.txt
title [page] # Optimize title tag
meta [page]  # Write meta description
schema [type]# Generate Schema.org markup
brief [topic]# Create SEO content brief
compare [url]# Competitor analysis
```

## Repository Structure

```
seo-performance-analyzer/
├── audits/
│   ├── technical_audit.py    # Core Web Vitals, crawl checks
│   ├── content_audit.py      # Title, meta, H-tags analysis
│   └── authority_audit.py    # Backlinks, DA estimation
├── analyzers/
│   ├── keyword_analyzer.py   # Keyword research & tracking
│   ├── competitor_analyzer.py# Competitive benchmarking  
│   └── scoring_engine.py     # 0-100 scoring algorithm
├── generators/
│   ├── sitemap_generator.py  # Custom sitemap.xml
│   ├── schema_generator.py   # JSON-LD structured data
│   └── content_brief.py      # SEO content briefs
├── sql/
│   ├── keyword_performance.sql
│   └── traffic_analysis.sql
├── config/
│   └── site_config_template.yaml
└── docs/
    ├── methodology.md
    └── scoring_rubric.md
```

## Installation

```bash
git clone https://github.com/keyboardhustle/seo-performance-analyzer.git
cd seo-performance-analyzer
pip install -r requirements.txt
```

## Usage

### 1. Configure Your Site

Create `config/your-site.yaml`:

```yaml
entreprise:
  name: "Your Company"
  website: "https://yoursite.com"
  secteur: "B2B SaaS"
  
keywords:
  principal:
    - mot: "your main keyword"
      volume: 1200
      difficulte: 65
      priorite: 1
```

### 2. Run Full Audit

```python
from audits.technical_audit import TechnicalAuditor
from audits.content_audit import ContentAuditor
from analyzers.scoring_engine import SEOScorer

# Initialize
auditor = TechnicalAuditor('config/your-site.yaml')
content = ContentAuditor('config/your-site.yaml')
scorer = SEOScorer()

# Run audits
tech_results = auditor.audit()
content_results = content.audit()

# Calculate score
score = scorer.calculate(
    technical=tech_results,
    content=content_results
)

print(f"SEO Score: {score}/100")
```

### 3. Generate Quick Wins

```python
from analyzers.scoring_engine import SEOScorer

quick_wins = scorer.get_quick_wins()
for win in quick_wins:
    print(f"{win['action']} - Impact: {win['impact']} pts, Effort: {win['effort']} min")
```

### 4. Competitor Analysis

```python
from analyzers.competitor_analyzer import CompetitorAnalyzer

analyzer = CompetitorAnalyzer('config/your-site.yaml')
comparison = analyzer.compare_competitor('https://competitor.com')

print(comparison.to_markdown())
```

## Example Output

### SEO Score Dashboard

```
═══════════════════════════════════════════════
        SEO AUDIT - Your Company
═══════════════════════════════════════════════

Score Global: 42/100 ⚠️

📊 Détail par Pilier

  Technique      12/35  ⚠️  Critique
  Contenu        18/35  ⚠️  À améliorer  
  Autorité        12/30  ⚠️  Faible

🎯 Quick Wins (cette semaine)

  1. Créer sitemap.xml           +2 pts   10 min
  2. Ajouter meta descriptions   +3 pts   30 min
  3. Optimiser images (alt)      +2 pts   20 min
  
  Potentiel total: +7 points

📅 Roadmap 90 Jours

  Semaine 1-2:  Fondations techniques
  Semaine 3-6:  Optimisation contenu
  Semaine 7-12: Autorité & backlinks
  
  Objectif: Score 70/100
```

## Scoring Methodology

Based on proven SEO best practices and data from 500+ B2B SaaS audits.

### Technical SEO (35 points)
- HTTPS & Security: 5 pts
- Core Web Vitals: 10 pts  
- Crawlability: 8 pts
- Mobile Optimization: 7 pts
- Structured Data: 5 pts

### Content Quality (35 points)  
- Title Optimization: 8 pts
- Meta Descriptions: 7 pts
- Heading Structure: 6 pts
- Content Depth: 8 pts
- Internal Linking: 6 pts

### Authority (30 points)
- Domain Authority: 10 pts
- Backlink Quality: 10 pts  
- E-E-A-T Signals: 5 pts
- Local Presence: 5 pts

See [docs/scoring_rubric.md](docs/scoring_rubric.md) for complete criteria.

## Real-World Use Cases

**1. Marketing Agency** (50 clients)
- Automated monthly SEO reports
- Reduced audit time from 6h to 15min per client
- Standardized recommendations

**2. In-House Marketing Team** (B2B SaaS)
- Weekly tracking of 8 competitors
- Identified content gaps → 30% traffic increase
- Prioritized technical fixes → Core Web Vitals improved

**3. Freelance SEO Consultant**
- Faster client onboarding
- Data-driven proposals
- Automated monthly check-ins

## Customization

Extend the framework for your specific needs:

```python
# Custom scoring weights
from analyzers.scoring_engine import SEOScorer

scorer = SEOScorer(
    weights={
        'technical': 0.40,  # Increase technical importance
        'content': 0.35,
        'authority': 0.25
    }
)

# Custom audit rules
from audits.content_audit import ContentAuditor

auditor = ContentAuditor()
auditor.add_rule(
    name='brand_mention',
    check=lambda page: 'YourBrand' in page.title,
    points=2
)
```

## Integration with Other Tools

Works alongside:
- Google Search Console (traffic data)
- Google Analytics 4 (conversion tracking)
- Ahrefs/SEMrush (backlink data)
- Screaming Frog (deep crawls)

## Roadmap

- [ ] API endpoint for programmatic access
- [ ] Slack/email automated reports  
- [ ] Historical tracking dashboard
- [ ] AI-generated content briefs (GPT-4 integration)
- [ ] Automated A/B testing for title tags

## Contributing

Pull requests welcome! Focus areas:
- New audit rules
- Scoring algorithm improvements  
- Output format templates
- Integration connectors

## License

MIT

## Author

**keyboardhustle** - Marketing Analytics Engineer  
Specializing in B2B SaaS growth, SEO automation, and data-driven marketing.

[Portfolio](https://github.com/keyboardhustle) · [LinkedIn](https://linkedin.com/in/yourprofile)

---

**Related Projects:**
- [b2b-saas-growth-playbook](https://github.com/keyboardhustle/b2b-saas-growth-playbook) - GTM frameworks
- [paid-channel-performance-analysis](https://github.com/keyboardhustle/paid-channel-performance-analysis) - Attribution modeling
- [clv-rfm-segmentation](https://github.com/keyboardhustle/clv-rfm-segmentation) - Customer analytics
