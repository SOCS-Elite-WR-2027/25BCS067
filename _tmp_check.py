import ast, inspect
# count by reading file
text = open(r"test-application/Source-Code/backend/app.py","r",encoding="utf-8").read()
# find the birds list
start = text.find('birds = [')
end = text.find('db.executemany("INSERT INTO birds', start)
block = text[start:end]
# rough parse tuples
import re
tuples = re.findall(r'\("b\d+"', block)
print('bird tuples', len(tuples))
# count fields in first tuple by manual split on "," at top level is tricky; use ast
m = re.search(r'birds\s*=\s*(\[.*?\])\s*db\.executemany', text, re.S)
if m:
    b = ast.literal_eval(m.group(1))
    print('first len', len(b[0]))
    print('cols expected 12')
