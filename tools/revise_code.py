"""Software-line revise loop — regenerate code from the test failure (factory fixes, not human).

    PYTHONPATH=<spark> <spark>/.venv/bin/python tools/revise_code.py
"""

from __future__ import annotations

import pathlib
import re

from spark.adapters.runtime import HttpxClient, SystemClock
from spark.domain.models import InferenceRequest
from spark.inference import OllamaBackend

ROOT = pathlib.Path(__file__).resolve().parent.parent
backend = OllamaBackend("http://localhost:11434", "mistral:latest", HttpxClient(), SystemClock())


def gen(prompt, system):
    req = InferenceRequest(prompt=prompt, purpose="revise_code", system=system, max_tokens=1400, deadline_s=240.0)
    t = backend.complete(req).text
    m = re.search(r"```(?:python)?\s*(.*?)```", t, re.DOTALL)
    return (m.group(1).strip() + "\n") if m else None


mod = gen(
    "Bug: this slugify removes non-alphanumerics BEFORE converting separators, so 'Hello, World!' "
    "wrongly becomes 'helloworld' instead of 'hello-world'. Rewrite `slugify.py` correctly: lowercase, "
    "replace every run of non-alphanumeric chars with a SINGLE hyphen, strip leading/trailing hyphens, "
    "return '' for empty/whitespace. Keep a `main()` printing slugify(sys.argv[1]) under __main__. "
    "Output ONE ```python``` block.",
    "You write correct minimal dependency-free Python. One fenced block.",
)
if mod:
    (ROOT / "src" / "slugify.py").write_text(mod)
    print("module revised")

tests = gen(
    "Write correct pytest tests for `from slugify import slugify` matching this exact spec: "
    "slugify('Hello, World!')=='hello-world'; slugify('  Hello, World!  ')=='hello-world'; "
    "slugify('a__b--c')=='a-b-c'; slugify('')==''; slugify('   ')==''; slugify('Foo123Bar')=='foo123bar'. "
    "One assertion per line, no unicode-normalisation tricks. Output ONE ```python``` block.",
    "You write clear correct pytest tests. One fenced block.",
)
if tests:
    (ROOT / "tests" / "test_slugify.py").write_text(tests)
    print("tests revised")
