# Contributing to nlq

Maintainer: Vincent Willis. Last revised 2 March 2026.

## Layout

```
nlq/
    __init__.py        public names and version
    _common.py         constants, exceptions, input checks
    returns.py         return construction
    <module>.py        one module per capability
tests/
    test_<module>.py   one test file per module
data/                  reference data used for baseline runs
```

Run the tests from the folder that contains `nlq/`:

```
python -m pytest
```

## Environment

Python 3.10 or later. The library itself may import only the standard library,
numpy and pandas. Tests may also use pytest. scipy, statsmodels and scikit-learn
are not installed on the overnight batch servers, so please do not import them,
even as an option.

## Code

1. Type hints on every public function.
2. numpy-style docstrings: what it does, Parameters, Returns, Raises, and the
   formula or the reference where there is one. Say what units a number is in.
3. Data comes first as a positional argument. Every setting is keyword-only.
4. Functions are pure. Never change the caller's object, never print, never
   read or write files.
5. Use the checks and exceptions in `_common.py`. Messages name the ticker,
   pair or argument at fault, so that the overnight log can be read without
   a debugger.
6. Results keep the caller's ticker order and labels.
7. No loop over dates where an array operation will do.
8. Helpers that are not public start with an underscore.

## Tests

1. Expected values are worked by hand, taken from a published example, or
   computed by a separate and simpler route. Do not paste in what the function
   returned.
2. Cover the error paths as well as the normal ones.
3. Tests build their own small inputs. They do not read `data/`.
4. The full suite should run in under 30 seconds.

## Release

Add new public names to `nlq/__init__.py`. A new module raises the minor
version and sets the patch number to zero.
