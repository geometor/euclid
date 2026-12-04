from pathlib import Path
import sys

_SRC_DIR = str(Path(__file__).resolve().parents[1] / "src")
if _SRC_DIR not in sys.path:
    sys.path.insert(0, _SRC_DIR)

from photon_platform.publish.global_conf import *
import geometor.euclid as module
from geometor.euclid.sphinx_ext import (
    configure_local_intersphinx,
    register_greek_book_track,
)

version = module.__version__

org = "geometor"
org_name = "GEOMETOR"

repo = "euclid"
repo_name = "euclid"

setup_globals(org, org_name, repo, repo_name)
site_title = "Euclid of Alexandria"

_REPO_ROOT = Path(__file__).resolve().parents[1]
autoapi_dirs = [str((_REPO_ROOT / "src" / "geometor").resolve())]
autoapi_add_toctree_entry = False
napoleon_use_ivar = True
for _excl in (
    "intro.rst",
    "modules/api/index.rst",
    "modules/api/geometor/index.rst",
    "modules/api/geometor/euclid/index.rst",
):
    if _excl not in exclude_patterns:
        exclude_patterns.append(_excl)

if "geometor.euclid.sphinx_ext" not in extensions:
    extensions.append("geometor.euclid.sphinx_ext")
register_greek_book_track()
configure_local_intersphinx(intersphinx_mapping, _REPO_ROOT)

