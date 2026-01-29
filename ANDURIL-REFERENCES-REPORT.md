# Anduril References - Comprehensive Analysis Report

## Executive Summary
- **Total "tryplaneta.com" domain references**: 589
- **Total "anduril" text references**: 1,535
- **Files affected**: 269 files (4 HTML, 263 JSON, 2 Markdown)

## Critical References in index.html (10 instances)

### 1. Meta Tags (SEO/Social)
```
Line 9:  <link rel="canonical" href="https://tryplaneta.com/">
Line 12: <meta property="og:url" content="https://tryplaneta.com/">
Line 20: <meta name="twitter:url" content="https://tryplaneta.com/">
Line 25: <link rel="alternate" type="application/rss+xml" title="Planeta RSS Feed" href="https://tryplaneta.com/feed.xml">
```

### 2. JavaScript Configuration
```javascript
Line 63: window._CONFIG_ = {
  "UIL_ID": "planeta-website",
  "USE_PUBLISHED_UIL_FOR_ENVS": ["staging-planeta", "production-planeta"],
  "SANITY_STUDIO_URL": "https://planeta.sanity.studio",
  ...
}

Line 69: window.UIL_ID = 'planeta-website';
Line 70: window.USE_PUBLISHED_UIL_FOR_ENVS = ["staging-planeta", "production-planeta"];
```

## Files with Most References

| File | References | Impact |
|------|------------|--------|
| original-embedded.json | 63 | High - Embedded content data |
| index.html | 10 | CRITICAL - Main page |
| index-pam.html | 10 | CRITICAL - PAM page |
| Various JSON files | 263 files | Medium - Content/data files |
| Markdown docs | 2 files | Low - Documentation |

## Recommended Actions

### Priority 1 - CRITICAL (Required for Domain Change)
1. **Replace domain in meta tags**: tryplaneta.com → tryplaneta.com
2. **Update canonical URL**
3. **Fix social media URLs** (og:url, twitter:url)
4. **Update RSS feed URL**

### Priority 2 - HIGH (Application Config)
5. **Update JavaScript config**:
   - UIL_ID: "planeta-website" → "planeta-website"
   - Environment names: "staging-planeta" → "staging-planeta"
   - Sanity Studio URL (if you have your own instance)

### Priority 3 - MEDIUM (Content)
6. **Review JSON files** - May contain Anduril branding/content
7. **Update embedded content** (original-embedded.json)

### Priority 4 - LOW (Optional)
8. **Markdown documentation** - Update branding references

## Replacement Strategy

### Safe Replacements (Automated):
- `https://tryplaneta.com/` → `https://tryplaneta.com/`
- `https://tryplaneta.com/` → `https://tryplaneta.com/`
- `tryplaneta.com` → `tryplaneta.com`

### Manual Review Required:
- UIL_ID and environment-specific configs
- Sanity CMS URLs (depends on your CMS instance)
- Content references (may be intentional Anduril mentions in news/content)

---
*Analysis Date: 2026-01-29*
*Analyzed By: Code Analysis Tool*
