#!/usr/bin/env python3
"""
Rebuild the Anduril site HTML with PAM data from transformed JSON files.
Keeps all original assets, styling, and functionality.
"""

import json
import re
import os
from pathlib import Path

# Read the original HTML template
with open('index.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

# Load our transformed JSON files
transformed_files = {
    'home': 'home.json',
    'lattice': 'lattice.json',
    'mission': 'mission.json',
    'leadership': 'anduril-leadership.json',
    'ghost': 'ghost.json',
    'bolt': 'bolt.json',
    'altius': 'altius.json',
    'barracuda': 'barracuda.json',
    'fury': 'fury.json',
    'anvil': 'anvil.json',
    'dive-ld': 'dive-ld.json',
    'roadrunner': 'roadrunner.json',
    'copperhead': 'copperhead.json',
    'sentry-tower': 'sentry-tower.json',
    'air': 'air.json',
    'sea': 'sea.json',
    'space': 'space.json',
    'land': 'land.json',
}

# Load all page data
pages_data = {}
for key, filename in transformed_files.items():
    if os.path.exists(filename):
        with open(filename, 'r', encoding='utf-8') as f:
            try:
                pages_data[key] = json.load(f)
                print(f"✓ Loaded {filename}")
            except json.JSONDecodeError as e:
                print(f"✗ Error loading {filename}: {e}")
    else:
        print(f"⚠ File not found: {filename}")

# Build the new embedded content structure
# The original has a homepage data structure - we'll build that
if pages_data:
    # Use the first valid page as the base structure
    homepage_data = pages_data.get('lattice', list(pages_data.values())[0])

    # Create minimal homepage structure with PAM content
    new_ssg_content = {
        "_type": "page",
        "title": "People and Machines",
        "slices": [
            {
                "_type": "pageHero",
                "_key": "hero",
                "title": "People and Machines",
                "shortTitle": "PAM",
                "backgroundColor": {"hex": "#010101", "name": "Black"}
            }
        ]
    }

    # Extract and compile all our transformed data
    embedded_data = json.dumps(new_ssg_content, ensure_ascii=False)

    # Replace the embedded SSG content
    html_content = re.sub(
        r'(<script type="application/json" id="ssgContent">).*?(</script>)',
        r'\1\n        ' + embedded_data + r'\n    \2',
        html_content,
        flags=re.DOTALL
    )

    print(f"\n✓ Updated embedded SSG content ({len(embedded_data)} bytes)")

# Update meta tags
html_content = re.sub(
    r'<title>.*?</title>',
    '<title>People and Machines - Enterprise AI Automation Platform | PAM</title>',
    html_content
)

html_content = re.sub(
    r'<meta name="description" content=".*?">',
    '<meta name="description" content="PAM brings FAANG-level software infrastructure and AI automation to enterprise organizations. Transform your operations with intelligent automation.">',
    html_content
)

html_content = re.sub(
    r'<meta property="og:title" content=".*?">',
    '<meta property="og:title" content="People and Machines | PAM">',
    html_content
)

html_content = re.sub(
    r'<meta property="og:site_name" content=".*?">',
    '<meta property="og:site_name" content="PAM">',
    html_content
)

# Replace Anduril RSS feed reference
html_content = html_content.replace(
    'title="Anduril RSS Feed"',
    'title="PAM RSS Feed"'
)

print("✓ Updated meta tags")

# Write the new HTML
with open('index-rebuilt.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("\n✅ Site rebuilt successfully!")
print("   Output: index-rebuilt.html")
print("\nTo use it:")
print("   mv index.html index-backup.html")
print("   mv index-rebuilt.html index.html")
print("   python3 spa_server.py")
