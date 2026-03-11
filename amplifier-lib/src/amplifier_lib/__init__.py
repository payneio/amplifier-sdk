"""amplifier-lib: core primitives for building Amplifier applications."""

__version__ = "0.1.0"

# Exceptions
# Bundle system
from amplifier_lib.bundle import Bundle, PreparedBundle
from amplifier_lib.exceptions import (
    BundleDependencyError,
    BundleError,
    BundleLoadError,
    BundleNotFoundError,
    BundleValidationError,
)

# IO / Serialization
from amplifier_lib.io import write_with_backup

# Paths
from amplifier_lib.paths import get_amplifier_home
from amplifier_lib.registry import BundleRegistry
from amplifier_lib.serialization import sanitize_message

# Session utilities
from amplifier_lib.session import (
    add_synthetic_tool_results,
    find_orphaned_tool_calls,
    fork_session_in_memory,
    get_turn_boundaries,
    set_working_dir,
)

# Spawn utilities
from amplifier_lib.spawn_utils import apply_provider_preferences_with_resolution

__all__ = [
    # Exceptions
    "BundleDependencyError",
    "BundleError",
    "BundleLoadError",
    "BundleNotFoundError",
    "BundleValidationError",
    # Paths
    "get_amplifier_home",
    # IO / Serialization
    "sanitize_message",
    "write_with_backup",
    # Bundle system
    "Bundle",
    "BundleRegistry",
    "PreparedBundle",
    "apply_provider_preferences_with_resolution",
    # Session
    "add_synthetic_tool_results",
    "find_orphaned_tool_calls",
    "fork_session_in_memory",
    "get_turn_boundaries",
    "set_working_dir",
]
