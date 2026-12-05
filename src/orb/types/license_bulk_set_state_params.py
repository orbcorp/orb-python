# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

import datetime
from typing import Union, Iterable
from typing_extensions import Required, Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["LicenseBulkSetStateParams", "Operation"]


class LicenseBulkSetStateParams(TypedDict, total=False):
    operations: Required[Iterable[Operation]]
    """The licenses to set active or inactive, 100 at most by default.

    A license can appear only once.
    """

    subscription_id: Required[str]


class Operation(TypedDict, total=False):
    active: Required[bool]
    """The state the license should end up in."""

    external_license_id: Required[str]
    """The external identifier for the license."""

    license_type_id: Required[str]

    date: Annotated[Union[str, datetime.date, None], PropertyInfo(format="iso8601")]
    """
    When the change takes effect, at the start of this date in the customer's
    timezone. Defaults to today for an activation and tomorrow for a deactivation. A
    deactivation date of today or earlier means tomorrow.
    """
