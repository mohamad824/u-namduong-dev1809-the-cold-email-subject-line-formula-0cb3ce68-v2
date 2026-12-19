import os

ENTRY = """Formula: [specific observation]: [numbered result] for [peer] — worth a look, or not?
Example: Your checkout drops 31% on mobile: +18% recovery for a shoe store in 14 days — worth a look, or not?"""

os.makedirs('/output', exist_ok=True)
with open('/output/entry.txt', 'w', encoding='utf-8') as f:
    f.write(ENTRY)
