from __future__ import annotations

from typing import Tuple
import json

from .deps import HAVE_JMESPATH, _jmespath

# ═══════════════════════════════════════════════════════════════
# JMESPath query
# ═══════════════════════════════════════════════════════════════


def json_query(raw: str,
               expression: str,
               indent: int = 2) -> Tuple[bool, str]:
    if not HAVE_JMESPATH:
        return False, ("jmespath not installed — "
                       "run: pip install jmespath")
    try:
        data   = json.loads(raw)
        result = _jmespath.search(expression, data)
        return True, json.dumps(result, indent=indent,
                                ensure_ascii=False)
    except json.JSONDecodeError as e:
        return False, f"JSON error: {e}"
    except Exception as e:
        return False, f"JMESPath error: {e}"
