"""
Utility code for testing app via console.
"""

import json
from typing import Any

from ai_shell.utils.json_utils import loosy_goosy_default_encoder


def pretty_console(result: Any) -> None:
    """
    Print result to console in a pretty way
    Args:
        result (Any): The result to print to console.
    """
    if isinstance(result, str):
        print(result)
    else:
        print(json.dumps(result, default=loosy_goosy_default_encoder, indent=2, ensure_ascii=False))
        # json.dump(result, sys.stdout, indent=4, cls=LoosyGoosyEncoderForSlowJson)
