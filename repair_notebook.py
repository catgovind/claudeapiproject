import json
from pathlib import Path

path = Path('prompts.ipynb')
data = json.loads(path.read_text(encoding='utf-8'))
new_cells = []
for cell in data['cells']:
    if cell['cell_type'] != 'code':
        new_cells.append(cell)
        continue
    if cell['source'] and cell['source'][0].startswith('def generate_dataset'):
        cell['source'] = [
            'def generate_dataset():',
            '    prompt = """',
            'Generate an evaluation dataset for a prompt evaluation. The dataset will be used to evaluate prompts that generate Python, JSON, or Regex specifically for AWS-related tasks. Generate an array of JSON objects, each representing task that requires Python, JSON, or a Regex to complete.',
            '',
            'Example output:',
            '```json',
            '[',
            '  {',
            '    "task": "Description of task",',
            '  },',
            '  ...additional',
            ']',
            '```',
            '',
            '* Focus on tasks that can be solved by writing a single Python function, a single JSON object, or a single regex',
            '* Focus on tasks that do not require writing much code',
            '',
            'Please generate 3 objects.',
            '"""',
            '    messages = []',
            '    add_user_message(messages, prompt)',
            '    add_assistant_message(messages, "```json")',
            '    text = chat(messages, stop_sequences=["```"])',
            '    return json.loads(text)'
        ]
    if cell['source'] and any(line.strip() == 'return json.loads(text)' for line in cell['source']) and not cell['source'][0].startswith('def '):
        continue
    new_cells.append(cell)

# ensure final dataset cell exists only once
final_cell_found = False
clean_cells = []
for cell in new_cells:
    if cell['cell_type'] == 'code' and cell['source'] == ['dataset = generate_dataset()', 'print(dataset)']:
        if final_cell_found:
            continue
        final_cell_found = True
    clean_cells.append(cell)

data['cells'] = clean_cells
path.write_text(json.dumps(data, indent=4), encoding='utf-8')
print('repaired')
