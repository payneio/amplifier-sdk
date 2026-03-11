"""Session utilities for amplifier-lib.

Public API re-exported from submodules:

- **slice**        — turn-boundary slicing and orphaned-tool helpers
- **fork**         — in-memory session forking
- **capabilities** — session-scoped capability accessors
"""

from amplifier_lib.session.capabilities import (
    WORKING_DIR_CAPABILITY,
    get_working_dir,
    set_working_dir,
)
from amplifier_lib.session.fork import (
    ForkResult,
    fork_session_in_memory,
)
from amplifier_lib.session.slice import (
    add_synthetic_tool_results,
    find_orphaned_tool_calls,
    get_turn_boundaries,
)

__all__ = [
    # slice
    "get_turn_boundaries",
    "find_orphaned_tool_calls",
    "add_synthetic_tool_results",
    # fork
    "ForkResult",
    "fork_session_in_memory",
    # capabilities
    "WORKING_DIR_CAPABILITY",
    "get_working_dir",
    "set_working_dir",
]
