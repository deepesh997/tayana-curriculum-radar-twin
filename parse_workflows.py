import re, json

with open(r'C:\Users\user\Downloads\deepesh\content-requirements-generator 2\extracted_30_workflows.txt', 'r', encoding='utf-8') as f:
    text = f.read()

# Workflows start after Page 3
start_pos = text.find('=== PAGE 3 ===')
sub_text = text[start_pos:]

# Regex to find each numbered workflow title:
pattern = r'(?m)^(\d{1,2})\.\s+([A-Za-z0-9\"].*)$'
matches = list(re.finditer(pattern, sub_text))

workflows = []
for idx, m in enumerate(matches):
    w_num = int(m.group(1))
    title = m.group(2).strip()
    
    start = m.end()
    end = matches[idx+1].start() if idx+1 < len(matches) else len(sub_text)
    body = sub_text[start:end].strip()
    
    def extract_field(field_name, next_fields):
        p = rf'{field_name}\s*\n(.*?)(?=' + '|'.join(next_fields) + r'|\Z)'
        match = re.search(p, body, re.DOTALL | re.IGNORECASE)
        if match:
            res = match.group(1).strip()
            res = re.sub(r'=== PAGE \d+ ===', '', res)
            return re.sub(r'\s+', ' ', res).strip()
        return ''

    use_category = extract_field('Use category', ['Training match', 'What it does'])
    training_match = extract_field(r'Training match\s*\(provisional\)', ['What it does', 'Systems needed'])
    if not training_match:
        training_match = extract_field('Training match', ['What it does', 'Systems needed'])
    what_it_does = extract_field('What it does', ['Systems needed', 'Controls in template'])
    systems_needed = extract_field('Systems needed', ['Controls in template', 'Gaps to close'])
    controls = extract_field('Controls in template', ['Gaps to close', 'Source'])
    gaps = extract_field('Gaps to close', ['Source', 'https'])
    source = extract_field('Source', ['=== PAGE', r'\n\d{1,2}\.'])
    
    workflows.append({
        'id': w_num,
        'title': title,
        'use_category': use_category,
        'training_match': training_match,
        'what_it_does': what_it_does,
        'systems_needed': systems_needed,
        'controls_in_template': controls,
        'gaps_to_close': gaps,
        'source': source
    })

with open(r'C:\Users\user\Downloads\deepesh\content-requirements-generator 2\parsed_30_workflows.json', 'w', encoding='utf-8') as f:
    json.dump(workflows, f, indent=2)

print(f"Successfully extracted {len(workflows)} workflows.")
for w in workflows:
    print(f"{w['id']:02d}: {w['title']}")
