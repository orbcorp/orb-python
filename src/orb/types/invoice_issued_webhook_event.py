# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .shared.invoice import Invoice

__all__ = ["InvoiceIssuedWebhookEvent", "Properties"]


class Properties(BaseModel):
    automatically_marked_as_paid: bool


class InvoiceIssuedWebhookEvent(BaseModel):
    """Issued when an invoice transitions to the "issued" state.

    By default, Orb doesn't send this event for an invoice with no line items, such as an invoice whose only usage
    prices had no usage in the period.
    """

    id: str
    """The ID of this webhook event."""

    created_at: datetime
    """The time at which this event was created, to the second."""

    invoice: Invoice
    """
    An [`Invoice`](/core-concepts#invoice) is a fundamental billing entity,
    representing the request for payment for a single subscription. This includes a
    set of line items, which correspond to prices in the subscription's plan and can
    represent fixed recurring fees or usage-based fees. They are generated at the
    end of a billing period, or as the result of an action, such as a cancellation.
    """

    payload_style: Literal["expanded", "standard"]
    """
    The serialization style this payload was rendered in, as configured on the
    endpoint.
    """

    properties: Properties

    type: Literal["invoice.issued"]
    """The event this payload describes."""
