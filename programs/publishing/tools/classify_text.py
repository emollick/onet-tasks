"""The sorting prompts, taken from classify.py without starting it."""
import pathlib
_s = pathlib.Path('/mnt/shared/code/classify.py').read_text(); _n = {}
exec(_s[_s.index('SYSTEM='):_s.index('async def one')], _n); SYSTEM, CODEBOOK, SCHEMA = _n['SYSTEM'], _n['CODEBOOK'], _n['SCHEMA']
