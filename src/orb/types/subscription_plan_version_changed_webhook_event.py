# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from datetime import datetime
from typing_extensions import Literal

from .._models import BaseModel
from .subscription import Subscription

__all__ = ["SubscriptionPlanVersionChangedWebhookEvent", "Properties"]


class Properties(BaseModel):
    effective_date: str

    new_plan_version_number: int

    previous_plan_version_number: int


class SubscriptionPlanVersionChangedWebhookEvent(BaseModel):
    """Issued when a subscription's plan version has changed.

    A plan migration may move subscriptions that have
    no customizations without issuing this event for each one; use `plan.migration_completed` to learn that such
    a migration has finished.
    """

    id: str
    """The ID of this webhook event."""

    created_at: datetime
    """The time at which this event was created, to the second."""

    payload_style: Literal["expanded", "standard"]
    """
    The serialization style this payload was rendered in, as configured on the
    endpoint.
    """

    properties: Properties

    subscription: Subscription
    """
    A [subscription](/core-concepts#subscription) represents the purchase of a plan
    by a customer.

    By default, subscriptions begin on the day that they're created and renew
    automatically for each billing cycle at the cadence that's configured in the
    plan definition.

    Subscriptions also default to **beginning of month alignment**, which means the
    first invoice issued for the subscription will have pro-rated charges between
    the `start_date` and the first of the following month. Subsequent billing
    periods will always start and end on a month boundary (e.g. subsequent month
    starts for monthly billing).

    Depending on the plan configuration, any _flat_ recurring fees will be billed
    either at the beginning (in-advance) or end (in-arrears) of each billing cycle.
    Plans default to **in-advance billing**. Usage-based fees are billed in arrears
    as usage is accumulated. In the normal course of events, you can expect an
    invoice to contain usage-based charges for the previous period, and a recurring
    fee for the following period.
    """

    type: Literal["subscription.plan_version_changed"]
    """The event this payload describes."""
