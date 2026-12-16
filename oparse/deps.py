from __future__ import annotations

# ═══════════════════════════════════════════════════════════════
# Optional imports
# ═══════════════════════════════════════════════════════════════

try:
    import yaml as _yaml
    HAVE_YAML = True
except ImportError:
    _yaml = None
    HAVE_YAML = False

try:
    import toml as _toml
    HAVE_TOML = True
except ImportError:
    _toml = None
    HAVE_TOML = False

try:
    import jmespath as _jmespath
    HAVE_JMESPATH = True
except ImportError:
    _jmespath = None
    HAVE_JMESPATH = False
