import re

path = r"generated_docs/SAP Joule Work Course/SAP Joule Work course/Module 7/Module 7 - Enterprise Skills Ecosystem and Conversational Skill Authoring.md"

with open(path, "r", encoding="utf-8") as f:
    text = f.read()

images = re.findall(r'(!\[.*?\]\((data:image/[^;]+;base64,[A-Za-z0-9+/=]+)\))', text)
print(f"Extracted {len(images)} images.")
for i, (full_tag, b64_url) in enumerate(images):
    print(f"Image {i}: tag prefix = {full_tag[:40]}..., length = {len(b64_url)}")

