# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["TopUpListByExternalIDParams"]


class TopUpListByExternalIDParams(TypedDict, total=False):
    cursor: Optional[str]
    """Cursor for pagination.

    This can be populated by the `next_cursor` value returned from the initial
    request.
    """

    include_inactive: bool
    """
    If true, also return top-ups that were deactivated or replaced by a newer
    top-up.
    """

    limit: int
    """The number of items to fetch. Defaults to 20."""
