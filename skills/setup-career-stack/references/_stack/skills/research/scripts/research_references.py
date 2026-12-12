"""Research adapters for Literature-owned identity, journal and citation mechanics."""
from __future__ import annotations
from functools import wraps
from pathlib import Path
import sys

from research_common import ResearchError, load, require
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "research-literature/scripts"))
import literature_shared as shared
from literature_common import LiteratureError


def adapt(function):
    @wraps(function)
    def wrapped(*args, **kwargs):
        try:
            return function(*args, **kwargs)
        except LiteratureError as exc:
            raise ResearchError(exc.code, str(exc)) from exc
    return wrapped


aliases = adapt(shared.aliases)
graph = adapt(shared.graph)
journal_qualifies = adapt(shared.journal_qualifies)
validate_expansion = adapt(shared.validate_expansion)


def rank_references(args):
    project = args.project.resolve()
    brief = load(project / "brief.json")
    require(isinstance(brief, dict) and brief.get("depth") == "deep", "Reference expansion is deep-only")
    from rank_references import rank_inventory
    return adapt(rank_inventory)(args.inventory or project / "sources.json", project / "citation-candidates.json", args.replace)
