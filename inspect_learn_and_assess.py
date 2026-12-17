import os, re

print("=== LEARN SAP README ===")
with open(r'generated_docs\SAP Joule Studio & n8n Knowledge Universe\Learn SAP\README.md', 'r', encoding='utf-8') as f:
    text = f.read()
text = re.sub(r'<p align="center">.*?</p>', '', text, flags=re.DOTALL)
print(text[:4500])

print("\n=== SAP N8N ASSESSMENT TOPICS ===")
wb_path = r'generated_docs\SAP n8n hands on assessment\SAP_n8n_Hands_On_Assessment_Tracker.xlsx'
import openpyxl
wb = openpyxl.load_workbook(wb_path)
ws = wb.active
headers = [ws.cell(row=1, column=c).value for c in range(1, ws.max_column + 1)]
print("Assessment Tracker Headers:", headers)
for r in range(2, 6):
    print(f"Row {r}:", [ws.cell(row=r, column=c).value for c in range(1, ws.max_column + 1)])

