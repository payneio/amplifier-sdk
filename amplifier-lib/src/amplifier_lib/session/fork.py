"""In-memory session fork operations.

Provides ``fork_session_in_memory()`` for creating a forked view of a
conversation at a specific turn boundary without any filesystem I/O.

Key concepts:
- Fork: A new conversation derived from an existing one at a specific turn.
- Turn: A user message plus all subsequent non-user messages until the next
  user message (1-indexed).
- Lineage: Parent–child relationship tracked via *parent_id*.
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from .slice import count_turns, slice_to_turn


@dataclass
class ForkResult:
    """Result of a fork operation.

    Attributes:
        session_id: Unique identifier for the new forked session.
        session_dir: Path to the session directory, or ``None`` for in-memory
            forks.
        parent_id: The parent session's ID used for lineage tracking.
        forked_from_turn: Turn number at which the fork was taken.
        message_count: Number of messages in the forked conversation.
        messages: The forked message list (populated for in-memory forks only).
        events_count: Number of events copied (file-based forks only).
    """

    session_id: str
    session_dir: Path | None
    parent_id: str
    forked_from_turn: int
    message_count: int
    messages: list[dict[str, Any]] | None = None
    events_count: int = field(default=0)


def fork_session_in_memory(
    messages: list[dict[str, Any]],
    *,
    turn: int | None = None,
    parent_id: str | None = None,
    handle_orphaned_tools: str = "complete",
) -> ForkResult:
    """Fork a conversation in memory without any file I/O.

    Slices *messages* to the requested *turn* and returns a ``ForkResult``
    with the forked message list attached.  Useful for testing fork logic,
    generating previews, or in-process forking via a ContextManager.

    Args:
        messages: Source conversation messages to fork from.
        turn: 1-indexed turn to fork at.  ``None`` forks at the last turn
            (i.e. a full copy).
        parent_id: Parent session ID recorded in the result for lineage
            tracking.  Defaults to ``"unknown"`` when not provided.
        handle_orphaned_tools: How to handle tool_use blocks without a
            matching tool_result at the fork boundary:
            - ``"complete"`` — insert a synthetic error result (default)
            - ``"remove"``   — strip the orphaned tool_use block
            - ``"error"``    — raise ``ValueError``

    Returns:
        ``ForkResult`` with ``session_dir=None`` and ``messages`` populated.

    Raises:
        ValueError: If *turn* is out of range, or if *handle_orphaned_tools*
            is ``"error"`` and orphaned calls are present.

    Example:
        >>> messages = await context.get_messages()
        >>> result = fork_session_in_memory(messages, turn=2)
        >>> await new_context.set_messages(result.messages)
    """
    max_turns = count_turns(messages)

    if turn is None:
        turn = max_turns if max_turns > 0 else 0

    if max_turns == 0:
        return ForkResult(
            session_id=str(uuid.uuid4()),
            session_dir=None,
            parent_id=parent_id or "unknown",
            forked_from_turn=0,
            message_count=0,
            messages=[],
        )

    sliced = slice_to_turn(messages, turn, handle_orphaned_tools=handle_orphaned_tools)

    return ForkResult(
        session_id=str(uuid.uuid4()),
        session_dir=None,
        parent_id=parent_id or "unknown",
        forked_from_turn=turn,
        message_count=len(sliced),
        messages=sliced,
    )
