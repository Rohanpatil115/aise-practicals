"""aise-practicals: CLI and standalone source code for AISE laboratory practicals."""

__version__ = "1.0.0"

from aise_practicals.registry import (
    PRACTICAL_GROUPS,
    PRACTICALS,
    Practical,
    get_practical,
    get_practical_source,
    get_variants_for_group,
    list_practicals,
    read_note_text,
    search_practicals,
)

__all__ = [
    "__version__",
    "Practical",
    "PRACTICALS",
    "PRACTICAL_GROUPS",
    "get_practical",
    "get_practical_source",
    "get_variants_for_group",
    "list_practicals",
    "read_note_text",
    "search_practicals",
]
