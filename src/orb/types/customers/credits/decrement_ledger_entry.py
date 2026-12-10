# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from typing import Dict, Union, Optional
from datetime import datetime
from typing_extensions import Literal, TypeAlias

from ...._models import BaseModel
from .affected_block import AffectedBlock
from ...shared.customer_minified import CustomerMinified

__all__ = ["DecrementLedgerEntry", "Actor", "ActorLedgerEntryUserActor", "ActorLedgerEntryAPIKeyActor"]


class ActorLedgerEntryUserActor(BaseModel):
    id: str
    """The ID of the dashboard user."""

    email: Optional[str] = None
    """The user's email address.

    Null when the action was taken by Orb support or no email is on record.
    """

    name: Optional[str] = None
    """The user's name, or `Orb Support` when the action was taken by Orb support."""

    type: Literal["user"]


class ActorLedgerEntryAPIKeyActor(BaseModel):
    id: str
    """The ID of the API key."""

    name: Optional[str] = None
    """The name given to the API key. Unchanged if the key has since been revoked."""

    type: Literal["api_key"]


Actor: TypeAlias = Union[ActorLedgerEntryUserActor, ActorLedgerEntryAPIKeyActor, None]


class DecrementLedgerEntry(BaseModel):
    id: str

    actor: Optional[Actor] = None
    """
    The dashboard user or API key that performed the ledger operation, discriminated
    by `type`. Null when Orb performed it, such as a scheduled credit allocation,
    usage deduction, expiration, top-up, or commitment true-up.
    """

    amount: float

    created_at: datetime

    credit_block: AffectedBlock

    currency: str

    customer: CustomerMinified

    description: Optional[str] = None

    ending_balance: float

    entry_status: Literal["committed", "pending"]

    entry_type: Literal["decrement"]

    ledger_sequence_number: int

    metadata: Dict[str, str]
    """User specified key-value pairs for the resource.

    If not present, this defaults to an empty dictionary. Individual keys can be
    removed by setting the value to `null`, and the entire metadata mapping can be
    cleared by setting `metadata` to `null`.
    """

    starting_balance: float

    event_id: Optional[str] = None
    """This field is deprecated and will always be null.

    Decrements are not associated with individual events.
    """

    invoice_id: Optional[str] = None

    price_id: Optional[str] = None
