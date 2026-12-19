# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from datetime import date, datetime
from typing_extensions import Literal, Required, Annotated, TypedDict

from .._utils import PropertyInfo
from .shared_params.discount import Discount
from .shared_params.unit_config import UnitConfig

__all__ = ["InvoiceCreateParams", "LineItem"]


class InvoiceCreateParams(TypedDict, total=False):
    currency: Required[str]
    """An ISO 4217 currency string.

    Must be the same as the customer's currency if it is set.
    """

    invoice_date: Required[Annotated[Union[str, datetime], PropertyInfo(format="iso8601")]]
    """An ISO 8601 date or timestamp, interpreted in the customer's timezone.

    If a date is set without a time, `invoice_date` is set to midnight on the chosen
    date in the customer's timezone. `invoice_date` cannot be more than one year in
    the future.
    """

    line_items: Required[Iterable[LineItem]]

    auto_collection: Optional[bool]
    """
    Determines whether this invoice will automatically attempt to charge a saved
    payment method, if any. If not specified, the invoice inherits the customer's
    auto_collection setting.
    """

    billing_entity_id: Optional[str]
    """The id of the active billing entity that issues this invoice.

    If not specified, falls back to the customer's billing entity.
    """

    customer_id: Optional[str]
    """The id of the `Customer` to create this invoice for.

    One of `customer_id` and `external_customer_id` are required.
    """

    discount: Optional[Discount]
    """An optional discount to attach to the invoice."""

    due_date: Annotated[Union[Union[str, date], Union[str, datetime], None], PropertyInfo(format="iso8601")]
    """An optional custom due date for the invoice.

    If not set, the due date will be calculated based on the `net_terms` value.
    """

    external_billing_entity_id: Optional[str]
    """The external id of the active billing entity that issues this invoice."""

    external_customer_id: Optional[str]
    """The `external_customer_id` of the `Customer` to create this invoice for.

    One of `customer_id` and `external_customer_id` are required.
    """

    memo: Optional[str]
    """An optional memo to attach to the invoice.

    If no memo is provided, we will attach the default memo
    """

    metadata: Optional[Dict[str, Optional[str]]]
    """User-specified key/value pairs for the resource.

    Individual keys can be removed by setting the value to `null`, and the entire
    metadata mapping can be cleared by setting `metadata` to `null`.
    """

    net_terms: Optional[int]
    """
    The number of days until the invoice is due, counting the start date as day 1,
    so net 30 from October 1 is due October 30. The account's
    [due date calculation method](/invoicing/payments#configuring-net-terms-and-collection-behavior)
    sets whether the start date is the invoice date or the issuance date. A value of
    '0' here represents that the invoice is due on issue. Do not set this field if
    you want to set a custom due date.
    """

    tax_date: Annotated[Union[str, date, None], PropertyInfo(format="iso8601")]
    """The date tax is calculated as of, when it should differ from the invoice date.

    Only for customers whose tax provider accepts a tax date.
    """

    will_auto_issue: bool
    """When true, auto-issues the invoice on the invoice date.

    If the invoice date is today's date or earlier, the invoice will be issued upon
    creation. When false, the resulting invoice will require manual review to issue.
    Defaults to false.
    """


class LineItem(TypedDict, total=False):
    end_date: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """A date string to specify the line item's end date in the customer's timezone."""

    item_id: Required[str]

    model_type: Required[Literal["unit"]]

    name: Required[str]
    """The name of the line item."""

    quantity: Required[float]
    """The number of units on the line item"""

    start_date: Required[Annotated[Union[str, date], PropertyInfo(format="iso8601")]]
    """A date string to specify the line item's start date in the customer's timezone."""

    unit_config: Required[UnitConfig]
    """Configuration for unit pricing"""
