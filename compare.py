#!/usr/bin/env python3
import json
from pathlib import Path
H=Path(__file__).resolve().parent
print(json.dumps(json.loads((H/"RESULT.json").read_text()),indent=1))
