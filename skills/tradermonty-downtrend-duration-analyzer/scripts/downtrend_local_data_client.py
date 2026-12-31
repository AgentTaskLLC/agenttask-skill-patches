"""Own-file generated client import and explicit HTTP session ownership.

Several skills ship a different ``local_data_client.py`` under the same bare module
name, so the sibling is imported statically while ``sys.path`` and
``sys.modules`` are scoped to this bundle, then registered under a unique name.
Any other skill's ``local_data_client`` module is left untouched.
"""

import sys
from contextlib import contextmanager
from pathlib import Path

_MODULE = "_downtrend_duration_analyzer_generated_local"
_DIR = str(Path(__file__).resolve().parent)
_foreign = sys.modules.pop("local_data_client", None)
sys.path.insert(0, _DIR)
try:
    from local_data_client import LocalDataClient
finally:
    sys.path.remove(_DIR)
    _loaded = sys.modules.pop("local_data_client", None)
    if _foreign is not None:
        sys.modules["local_data_client"] = _foreign
_loaded.__name__ = _MODULE
LocalDataClient.__module__ = _MODULE
sys.modules[_MODULE] = _loaded


@contextmanager
def client_scope(data_dir, client=None):
    """Close only clients we create; callers retain ownership of injected ones."""
    if client is not None:
        yield client
        return
    owned = LocalDataClient(data_dir=data_dir)
    try:
        yield owned
    finally:
        owned.session.close()
