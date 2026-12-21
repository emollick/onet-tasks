"""What the repository calls things. The model's name stands in ID and NAME, and whatever is built or copied takes it from here: after a change, build everything again."""
import re
NAME, ID = 'Claude Opus 5.6', 'claude-opus-5-6'   # in sentences; in data files and programs
A = THE = CAP = NAME   # until 21 December 2026: "a new Claude model", "the new Claude model", "The new Claude model"
CREDIT = 'Claude, overseen by Ethan Mollick (The Wharton School, University of Pennsylvania)'
COPYRIGHT = '2026 Ethan Mollick'   # in the license of the programs
MAP = 'https://jagged-frontier-map.netlify.app'
SECRET = 'the-name-that-must-not-appear'   # the name that the model had while the study ran, which is not in this repository; the programs refuse to publish anything that holds it
EARLIER = (f'When the study ran, this model had no public name. The programs and records of the run used another one, which is not public, and this repository has `{ID}` in its place.' if NAME != 'Claude' else
           f'The model is a new version of Claude that has no public name yet. The programs and records of the run used a name that is not public, and this repository has `{ID}` in its place.')
REPO = 'https://github.com/the-account-that-runs-this/onet-tasks'
LEVEL = dict(e='everyday', h='demanding', a='everyday', n='everyday')   # a and n are everyday tasks that were done a second time: a the same assignment again, n another assignment for the same O*NET task
DIR = dict(e='run2', h='run3', a='again', n='new')   # folder of the unpacked archives
READ = dict(e='everyday', h='demanding', a='again', n='new')   # folder of what the reading agents found
REPEAT = dict(a='same-assignment', n='new-assignment')   # folders in repeats/
WORK = dict(record='records and forms', calc='calculation and analysis', plan='plans and schedules', judge='reviews and decisions', write='writing', draw='drawing and design', code='software and data')
KIND = {'.xlsx': 'Excel workbook', '.xlsm': 'Excel workbook with macros', '.xls': 'Excel workbook', '.ods': 'spreadsheet', '.csv': 'CSV table', '.tsv': 'table', '.docx': 'Word document', '.doc': 'Word document', '.odt': 'document', '.rtf': 'document', '.dotx': 'Word template', '.pptx': 'PowerPoint slides', '.ppt': 'PowerPoint slides', '.potx': 'PowerPoint template', '.pdf': 'PDF', '.eml': 'email', '.txt': 'text', '.md': 'text', '.json': 'JSON data', '.jsonl': 'JSON data', '.xml': 'XML', '.html': 'web page', '.htm': 'web page', '.svg': 'drawing (SVG)', '.dxf': 'CAD drawing (DXF)', '.png': 'picture', '.jpg': 'picture', '.jpeg': 'picture', '.gif': 'picture', '.webp': 'picture', '.tif': 'picture', '.tiff': 'picture', '.py': 'Python code', '.js': 'JavaScript code', '.ts': 'TypeScript code', '.sql': 'SQL code', '.r': 'R code', '.sh': 'shell script', '.ics': 'calendar file', '.zip': 'ZIP archive', '.sqlite': 'SQLite database', '.db': 'SQLite database', '.wav': 'sound', '.mp3': 'sound', '.mid': 'MIDI music', '.midi': 'MIDI music', '.musicxml': 'music notation', '.mxl': 'music notation', '.ly': 'music notation', '.mp4': 'film', '.srt': 'subtitles', '.vtt': 'subtitles', '.geojson': 'map data', '.kml': 'map data', '.gpkg': 'map data', '.log': 'log', '.yaml': 'YAML', '.yml': 'YAML', '.ipynb': 'Jupyter notebook', '.tex': 'LaTeX', '.st': 'PLC code', '.nc': 'machine code (G-code)', '.gcode': 'machine code (G-code)', '.css': 'style sheet'}
JUDGE = {'hydrogen': 'Gemini 4 Hydrogen', 'sol': 'GPT-6.2 Sol', 'kimi': 'Kimi K3.1 Pro', 'neon': 'Gemini 4 Neon', 'terra': 'GPT-6.1 Terra', 'astra': 'GPT-6.2 Astra', 'grok': 'Grok 4.7', 'qwen': 'Qwen4 Max', 'glm': 'GLM 5.4', 'deepseek': 'DeepSeek V4.1 Flash', 'muse': 'Muse Spark 1.3', 'wonder': 'Muse Wonder', 'ember': 'Muse Ember', 'mistral': 'Mistral Large 4'}   # judges from other companies, by their short names in outside/votes.csv
STEPS = 'sort-the-tasks write-an-everyday-assignment write-a-demanding-assignment do-the-work estimate-a-persons-hours inspect check-the-reports what-is-left put-mistakes-right compare-with-professionals plant-mistakes compare-two-pieces split-the-partly-computer-tasks read-what-the-reply-should-say find-complaints-that-the-note-answers decide-whether-they-fall sort-by-kind-of-work find-the-planted-mistakes'.split()   # the prompts in prompts/, in this order
def step(s): return STEPS.index(s) + 1


def right(t, keep=()):
    """the model's name in a text that was written before it could be named; keep: sentences about the old wording, which stay as they are"""
    for k, s in enumerate(keep): t = t.replace(s, f'\x00{k}\x00')
    t = re.sub(r'\b(?:[Aa]|[Tt]he) new Claude model\b|(?<=\[)new Claude model(?=\])', NAME, t); t = re.sub(r'\bnew Claude model\b', NAME, t); t = t.replace('new-claude-model', ID)
    for k, s in enumerate(keep): t = t.replace(f'\x00{k}\x00', s)
    return t


def prompt(s): return f'{step(s):02d}-{s}.md'
