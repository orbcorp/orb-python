# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, List, Union, Iterable, Optional
from datetime import date, datetime
from typing_extensions import Literal

import httpx

from .. import _legacy_response
from ..types import (
    invoice_pay_params,
    invoice_list_params,
    invoice_fetch_params,
    invoice_issue_params,
    invoice_create_params,
    invoice_update_params,
    invoice_mark_paid_params,
    invoice_list_summary_params,
    invoice_issue_summary_params,
    invoice_fetch_upcoming_params,
)
from .._types import Body, Omit, Query, Headers, NoneType, NotGiven, omit, not_given
from .._utils import path_template, maybe_transform, async_maybe_transform
from .._compat import cached_property
from .._resource import SyncAPIResource, AsyncAPIResource
from .._response import to_streamed_response_wrapper, async_to_streamed_response_wrapper
from ..pagination import SyncPage, AsyncPage
from .._base_client import AsyncPaginator, make_request_options
from ..types.shared.invoice import Invoice
from ..types.invoice_status_filter import InvoiceStatusFilter
from ..types.shared_params.discount import Discount
from ..types.invoice_list_summary_response import InvoiceListSummaryResponse
from ..types.invoice_issue_summary_response import InvoiceIssueSummaryResponse
from ..types.invoice_fetch_upcoming_response import InvoiceFetchUpcomingResponse

__all__ = ["Invoices", "AsyncInvoices"]


class Invoices(SyncAPIResource):
    """
    An [`Invoice`](/core-concepts#invoice) is a fundamental billing entity, representing the request for payment for
    a single subscription. This includes a set of line items, which correspond to prices in the subscription's plan and
    can represent fixed recurring fees or usage-based fees. They are generated at the end of a billing period, or as
    the result of an action, such as a cancellation.
    """

    @cached_property
    def with_raw_response(self) -> InvoicesWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/orbcorp/orb-python#accessing-raw-response-data-eg-headers
        """
        return InvoicesWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> InvoicesWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/orbcorp/orb-python#with_streaming_response
        """
        return InvoicesWithStreamingResponse(self)

    def create(
        self,
        *,
        currency: str,
        invoice_date: Union[str, datetime],
        line_items: Iterable[invoice_create_params.LineItem],
        auto_collection: Optional[bool] | Omit = omit,
        billing_entity_id: Optional[str] | Omit = omit,
        customer_id: Optional[str] | Omit = omit,
        discount: Optional[Discount] | Omit = omit,
        due_date: Union[Union[str, date], Union[str, datetime], None] | Omit = omit,
        external_billing_entity_id: Optional[str] | Omit = omit,
        external_customer_id: Optional[str] | Omit = omit,
        memo: Optional[str] | Omit = omit,
        metadata: Optional[Dict[str, Optional[str]]] | Omit = omit,
        net_terms: Optional[int] | Omit = omit,
        tax_date: Union[str, date, None] | Omit = omit,
        will_auto_issue: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """
        This endpoint is used to create a one-off invoice for a customer.

        Args:
          currency: An ISO 4217 currency string. Must be the same as the customer's currency if it
              is set.

          invoice_date: An ISO 8601 date or timestamp, interpreted in the customer's timezone. If a date
              is set without a time, `invoice_date` is set to midnight on the chosen date in
              the customer's timezone. `invoice_date` cannot be more than one year in the
              future.

          auto_collection: Determines whether this invoice will automatically attempt to charge a saved
              payment method, if any. If not specified, the invoice inherits the customer's
              auto_collection setting.

          billing_entity_id: The id of the active billing entity that issues this invoice. If not specified,
              falls back to the customer's billing entity.

          customer_id: The id of the `Customer` to create this invoice for. One of `customer_id` and
              `external_customer_id` are required.

          discount: An optional discount to attach to the invoice.

          due_date: An optional custom due date for the invoice. If not set, the due date will be
              calculated based on the `net_terms` value.

          external_billing_entity_id: The external id of the active billing entity that issues this invoice.

          external_customer_id: The `external_customer_id` of the `Customer` to create this invoice for. One of
              `customer_id` and `external_customer_id` are required.

          memo: An optional memo to attach to the invoice. If no memo is provided, we will
              attach the default memo

          metadata: User-specified key/value pairs for the resource. Individual keys can be removed
              by setting the value to `null`, and the entire metadata mapping can be cleared
              by setting `metadata` to `null`.

          net_terms: The number of days until the invoice is due, counting the start date as day 1,
              so net 30 from October 1 is due October 30. The account's
              [due date calculation method](/invoicing/payments#configuring-net-terms-and-collection-behavior)
              sets whether the start date is the invoice date or the issuance date. A value of
              '0' here represents that the invoice is due on issue. Do not set this field if
              you want to set a custom due date.

          tax_date: The date tax is calculated as of, when it should differ from the invoice date.
              Only for customers whose tax provider accepts a tax date.

          will_auto_issue: When true, auto-issues the invoice on the invoice date. If the invoice date is
              today's date or earlier, the invoice will be issued upon creation. When false,
              the resulting invoice will require manual review to issue. Defaults to false.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return self._post(
            "/invoices",
            body=maybe_transform(
                {
                    "currency": currency,
                    "invoice_date": invoice_date,
                    "line_items": line_items,
                    "auto_collection": auto_collection,
                    "billing_entity_id": billing_entity_id,
                    "customer_id": customer_id,
                    "discount": discount,
                    "due_date": due_date,
                    "external_billing_entity_id": external_billing_entity_id,
                    "external_customer_id": external_customer_id,
                    "memo": memo,
                    "metadata": metadata,
                    "net_terms": net_terms,
                    "tax_date": tax_date,
                    "will_auto_issue": will_auto_issue,
                },
                invoice_create_params.InvoiceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    def update(
        self,
        invoice_id: str,
        *,
        auto_collection: Optional[bool] | Omit = omit,
        due_date: Union[Union[str, date], Union[str, datetime], None] | Omit = omit,
        invoice_date: Union[Union[str, date], Union[str, datetime], None] | Omit = omit,
        metadata: Optional[Dict[str, Optional[str]]] | Omit = omit,
        net_terms: Optional[int] | Omit = omit,
        tax_date: Union[str, date, None] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """
        This endpoint allows you to update the `metadata`, `net_terms`, `due_date`,
        `invoice_date`, and `auto_collection` properties on an invoice. If you pass null
        for the metadata value, it will clear any existing metadata for that invoice.

        `metadata` can be modified regardless of invoice state. `net_terms`, `due_date`,
        `invoice_date`, and `auto_collection` can only be modified if the invoice is in
        a `draft` state. `invoice_date` can only be modified for non-subscription
        invoices.

        Args:
          auto_collection: Determines whether this invoice will automatically attempt to charge a saved
              payment method, if any. Can only be modified on draft invoices. If not
              specified, the invoice's existing setting is unchanged.

          due_date: An optional custom due date for the invoice. If not set, the due date will be
              calculated based on the `net_terms` value.

          invoice_date: The date of the invoice. Can only be modified for one-off draft invoices.

          metadata: User-specified key/value pairs for the resource. Individual keys can be removed
              by setting the value to `null`, and the entire metadata mapping can be cleared
              by setting `metadata` to `null`.

          net_terms: The number of days until the invoice is due, counting the start date as day 1,
              so net 30 from October 1 is due October 30. The account's
              [due date calculation method](/invoicing/payments#configuring-net-terms-and-collection-behavior)
              sets whether the start date is the invoice date or the issuance date. A value of
              '0' here represents that the invoice is due on issue. Do not set this field if
              you want to set a custom due date.

          tax_date: The date tax is calculated as of, when it should differ from the invoice date.
              `null` clears it. Can only be modified on draft invoices whose tax provider
              accepts a tax date.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return self._put(
            path_template("/invoices/{invoice_id}", invoice_id=invoice_id),
            body=maybe_transform(
                {
                    "auto_collection": auto_collection,
                    "due_date": due_date,
                    "invoice_date": invoice_date,
                    "metadata": metadata,
                    "net_terms": net_terms,
                    "tax_date": tax_date,
                },
                invoice_update_params.InvoiceUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    def list(
        self,
        *,
        amount: Optional[str] | Omit = omit,
        amount_gt: Optional[str] | Omit = omit,
        amount_lt: Optional[str] | Omit = omit,
        billing_entity_id: Optional[str] | Omit = omit,
        cursor: Optional[str] | Omit = omit,
        customer_id: Optional[str] | Omit = omit,
        date_type: Optional[Literal["due_date", "invoice_date"]] | Omit = omit,
        due_date: Union[str, date, None] | Omit = omit,
        due_date_window: Optional[str] | Omit = omit,
        due_date_gt: Union[str, date, None] | Omit = omit,
        due_date_lt: Union[str, date, None] | Omit = omit,
        external_customer_id: Optional[str] | Omit = omit,
        include_zero_quantity_line_items: Optional[bool] | Omit = omit,
        invoice_date_gt: Union[str, datetime, None] | Omit = omit,
        invoice_date_gte: Union[str, datetime, None] | Omit = omit,
        invoice_date_lt: Union[str, datetime, None] | Omit = omit,
        invoice_date_lte: Union[str, datetime, None] | Omit = omit,
        is_recurring: Optional[bool] | Omit = omit,
        limit: int | Omit = omit,
        status: Union[InvoiceStatusFilter, List[InvoiceStatusFilter], None] | Omit = omit,
        subscription_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncPage[Invoice]:
        """
        This endpoint returns a list of all [`Invoice`](/core-concepts#invoice)s for an
        account in a list format.

        The list of invoices is ordered starting from the most recently issued invoice
        date. The response also includes
        [`pagination_metadata`](/api-reference/pagination), which lets the caller
        retrieve the next page of results if they exist.

        By default, this only returns invoices that are `issued`, `paid`, or `synced`.

        When fetching any `draft` invoices, this returns the last-computed invoice
        values for each draft invoice, which may not always be up-to-date since Orb
        regularly refreshes invoices asynchronously.

        If you don't need line item details, minimums, maximums, or discounts, prefer
        the [list invoices summary](/api-reference/invoice/list-invoices-summary)
        endpoint for better performance.

        Args:
          billing_entity_id: Filters to objects issued by this billing entity. Filtering on the account's
              default billing entity also matches objects created before the account had
              billing entities.

          cursor: Cursor for pagination. This can be populated by the `next_cursor` value returned
              from the initial request.

          due_date_window: Filters invoices by their due dates within a specific time range in the past.
              Specify the range as a number followed by 'd' (days) or 'm' (months). For
              example, '7d' filters invoices due in the last 7 days, and '2m' filters those
              due in the last 2 months.

          include_zero_quantity_line_items: Whether to return line items with a quantity of zero. When omitted, Orb follows
              the account's invoice setting for hiding zero-quantity line items, and returns
              every line item if that setting is off. A line item that is grouped as part of a
              line item minimum is always returned; an invoice-level minimum does not exempt
              it.

          limit: The number of items to fetch. Defaults to 20.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/invoices",
            page=SyncPage[Invoice],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "amount": amount,
                        "amount_gt": amount_gt,
                        "amount_lt": amount_lt,
                        "billing_entity_id": billing_entity_id,
                        "cursor": cursor,
                        "customer_id": customer_id,
                        "date_type": date_type,
                        "due_date": due_date,
                        "due_date_window": due_date_window,
                        "due_date_gt": due_date_gt,
                        "due_date_lt": due_date_lt,
                        "external_customer_id": external_customer_id,
                        "include_zero_quantity_line_items": include_zero_quantity_line_items,
                        "invoice_date_gt": invoice_date_gt,
                        "invoice_date_gte": invoice_date_gte,
                        "invoice_date_lt": invoice_date_lt,
                        "invoice_date_lte": invoice_date_lte,
                        "is_recurring": is_recurring,
                        "limit": limit,
                        "status": status,
                        "subscription_id": subscription_id,
                    },
                    invoice_list_params.InvoiceListParams,
                ),
            ),
            model=Invoice,
        )

    def delete_line_item(
        self,
        line_item_id: str,
        *,
        invoice_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        This endpoint deletes an invoice line item from a draft invoice.

        This endpoint only allows deletion of one-off line items (not subscription-based
        line items). The invoice must be in a draft status for this operation to
        succeed.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        if not line_item_id:
            raise ValueError(f"Expected a non-empty value for `line_item_id` but received {line_item_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return self._delete(
            path_template(
                "/invoices/{invoice_id}/invoice_line_items/{line_item_id}",
                invoice_id=invoice_id,
                line_item_id=line_item_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    def fetch(
        self,
        invoice_id: str,
        *,
        include_zero_quantity_line_items: Optional[bool] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Invoice:
        """
        This endpoint is used to fetch an [`Invoice`](/core-concepts#invoice) given an
        identifier.

        Args:
          include_zero_quantity_line_items: Whether to return line items with a quantity of zero. When omitted, Orb follows
              the account's invoice setting for hiding zero-quantity line items, and returns
              every line item if that setting is off. A line item that is grouped as part of a
              line item minimum is always returned; an invoice-level minimum does not exempt
              it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return self._get(
            path_template("/invoices/{invoice_id}", invoice_id=invoice_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {"include_zero_quantity_line_items": include_zero_quantity_line_items},
                    invoice_fetch_params.InvoiceFetchParams,
                ),
            ),
            cast_to=Invoice,
        )

    def fetch_upcoming(
        self,
        *,
        subscription_id: str,
        include_zero_quantity_line_items: Optional[bool] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InvoiceFetchUpcomingResponse:
        """
        This endpoint can be used to fetch the upcoming
        [invoice](/core-concepts#invoice) for the current billing period given a
        subscription.

        Args:
          include_zero_quantity_line_items: Whether to return line items with a quantity of zero. When omitted, Orb follows
              the account's invoice setting for hiding zero-quantity line items, and returns
              every line item if that setting is off. A line item that is grouped as part of a
              line item minimum is always returned; an invoice-level minimum does not exempt
              it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get(
            "/invoices/upcoming",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "subscription_id": subscription_id,
                        "include_zero_quantity_line_items": include_zero_quantity_line_items,
                    },
                    invoice_fetch_upcoming_params.InvoiceFetchUpcomingParams,
                ),
            ),
            cast_to=InvoiceFetchUpcomingResponse,
        )

    def issue(
        self,
        invoice_id: str,
        *,
        synchronous: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """This endpoint allows an eligible invoice to be issued manually.

        This is only
        possible with invoices where status is `draft`, `will_auto_issue` is false, and
        an `eligible_to_issue_at` is a time in the past. Issuing an invoice could
        possibly trigger side effects, some of which could be customer-visible (e.g.
        sending emails, auto-collecting payment, syncing the invoice to external
        providers, etc).

        Args:
          synchronous: If true, the invoice will be issued synchronously. If false, the invoice will be
              issued asynchronously. The synchronous option is only available for invoices
              that have no usage fees. If the invoice is configured to sync to an external
              provider, a successful response from this endpoint guarantees the invoice is
              present in the provider.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return self._post(
            path_template("/invoices/{invoice_id}/issue", invoice_id=invoice_id),
            body=maybe_transform({"synchronous": synchronous}, invoice_issue_params.InvoiceIssueParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    def issue_summary(
        self,
        invoice_id: str,
        *,
        synchronous: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> InvoiceIssueSummaryResponse:
        """This endpoint allows an eligible invoice to be issued manually.

        This is only
        possible with invoices where status is `draft`, `will_auto_issue` is false, and
        an `eligible_to_issue_at` is a time in the past. Issuing an invoice could
        possibly trigger side effects, some of which could be customer-visible (e.g.
        sending emails, auto-collecting payment, syncing the invoice to external
        providers, etc).

        This is a lighter-weight alternative to the issue invoice endpoint, returning an
        invoice summary without any line item details.

        Args:
          synchronous: If true, the invoice will be issued synchronously. If false, the invoice will be
              issued asynchronously. The synchronous option is only available for invoices
              that have no usage fees. If the invoice is configured to sync to an external
              provider, a successful response from this endpoint guarantees the invoice is
              present in the provider.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return self._post(
            path_template("/invoices/summary/{invoice_id}/issue", invoice_id=invoice_id),
            body=maybe_transform({"synchronous": synchronous}, invoice_issue_summary_params.InvoiceIssueSummaryParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=InvoiceIssueSummaryResponse,
        )

    def list_summary(
        self,
        *,
        amount: Optional[str] | Omit = omit,
        amount_gt: Optional[str] | Omit = omit,
        amount_lt: Optional[str] | Omit = omit,
        billing_entity_id: Optional[str] | Omit = omit,
        cursor: Optional[str] | Omit = omit,
        customer_id: Optional[str] | Omit = omit,
        date_type: Optional[Literal["due_date", "invoice_date"]] | Omit = omit,
        due_date: Union[str, date, None] | Omit = omit,
        due_date_window: Optional[str] | Omit = omit,
        due_date_gt: Union[str, date, None] | Omit = omit,
        due_date_lt: Union[str, date, None] | Omit = omit,
        external_customer_id: Optional[str] | Omit = omit,
        invoice_date_gt: Union[str, datetime, None] | Omit = omit,
        invoice_date_gte: Union[str, datetime, None] | Omit = omit,
        invoice_date_lt: Union[str, datetime, None] | Omit = omit,
        invoice_date_lte: Union[str, datetime, None] | Omit = omit,
        is_recurring: Optional[bool] | Omit = omit,
        limit: int | Omit = omit,
        status: Union[InvoiceStatusFilter, List[InvoiceStatusFilter], None] | Omit = omit,
        subscription_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> SyncPage[InvoiceListSummaryResponse]:
        """
        This is a lighter-weight endpoint that returns a list of all
        [`Invoice`](/core-concepts#invoice) summaries for an account in a list format.

        These invoice summaries do not include line item details, minimums, maximums,
        and discounts, making this endpoint more efficient.

        The list of invoices is ordered starting from the most recently issued invoice
        date. The response also includes
        [`pagination_metadata`](/api-reference/pagination), which lets the caller
        retrieve the next page of results if they exist.

        By default, this only returns invoices that are `issued`, `paid`, or `synced`.

        When fetching any `draft` invoices, this returns the last-computed invoice
        values for each draft invoice, which may not always be up-to-date since Orb
        regularly refreshes invoices asynchronously.

        Args:
          billing_entity_id: Filters to objects issued by this billing entity. Filtering on the account's
              default billing entity also matches objects created before the account had
              billing entities.

          cursor: Cursor for pagination. This can be populated by the `next_cursor` value returned
              from the initial request.

          due_date_window: Filters invoices by their due dates within a specific time range in the past.
              Specify the range as a number followed by 'd' (days) or 'm' (months). For
              example, '7d' filters invoices due in the last 7 days, and '2m' filters those
              due in the last 2 months.

          limit: The number of items to fetch. Defaults to 20.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/invoices/summary",
            page=SyncPage[InvoiceListSummaryResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "amount": amount,
                        "amount_gt": amount_gt,
                        "amount_lt": amount_lt,
                        "billing_entity_id": billing_entity_id,
                        "cursor": cursor,
                        "customer_id": customer_id,
                        "date_type": date_type,
                        "due_date": due_date,
                        "due_date_window": due_date_window,
                        "due_date_gt": due_date_gt,
                        "due_date_lt": due_date_lt,
                        "external_customer_id": external_customer_id,
                        "invoice_date_gt": invoice_date_gt,
                        "invoice_date_gte": invoice_date_gte,
                        "invoice_date_lt": invoice_date_lt,
                        "invoice_date_lte": invoice_date_lte,
                        "is_recurring": is_recurring,
                        "limit": limit,
                        "status": status,
                        "subscription_id": subscription_id,
                    },
                    invoice_list_summary_params.InvoiceListSummaryParams,
                ),
            ),
            model=InvoiceListSummaryResponse,
        )

    def mark_paid(
        self,
        invoice_id: str,
        *,
        payment_received_date: Union[str, date],
        external_id: Optional[str] | Omit = omit,
        notes: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """This endpoint allows an invoice's status to be set to the `paid` status.

        This
        can only be done to invoices that are in the `issued` or `synced` status.

        Args:
          payment_received_date: A date string to specify the date of the payment.

          external_id: An optional external ID to associate with the payment.

          notes: An optional note to associate with the payment.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return self._post(
            path_template("/invoices/{invoice_id}/mark_paid", invoice_id=invoice_id),
            body=maybe_transform(
                {
                    "payment_received_date": payment_received_date,
                    "external_id": external_id,
                    "notes": notes,
                },
                invoice_mark_paid_params.InvoiceMarkPaidParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    def pay(
        self,
        invoice_id: str,
        *,
        shared_payment_token_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """This endpoint collects payment for an invoice.

        By default, it uses the
        customer's default payment method. Optionally, a shared payment token (SPT) can
        be provided to pay using agent-granted credentials instead. This action can only
        be taken on invoices with status "issued".

        A `200` response means Orb attempted the charge, not that the payment succeeded.
        A declined card still returns `200`. To check the outcome, read the returned
        invoice:

        - `status` is `paid` if the payment succeeded. It stays `issued` if the payment
          failed or is still processing.
        - The newest entry in `payment_attempts` has `succeeded: true` only if the
          charge went through.

        Some payment methods (such as ACH debits) settle asynchronously, so the outcome
        may not be known when this endpoint returns. Listen for the
        `invoice.payment_succeeded` and `invoice.payment_failed` webhooks to get the
        final result.

        Args:
          shared_payment_token_id: The ID of a shared payment token granted by an agent to use for this payment.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return self._post(
            path_template("/invoices/{invoice_id}/pay", invoice_id=invoice_id),
            body=maybe_transform(
                {"shared_payment_token_id": shared_payment_token_id}, invoice_pay_params.InvoicePayParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    def regenerate_invoice_pdf(
        self,
        invoice_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """
        This endpoint triggers a regeneration of the PDF for a finalized invoice.

        The invoice must be finalized (`issued`, `paid`, `synced`, or `void`) and must
        already have an existing PDF. The original PDF is archived (not permanently
        deleted) to maintain an audit trail.

        **Important Legal Considerations:**

        Regenerating invoice PDFs may not be permitted in all jurisdictions. Many tax
        authorities require that issued invoices remain unmodified. Before using this
        endpoint, ensure that:

        - Your local tax regulations permit modification of issued billing documents
        - You have a legitimate business reason (e.g., fixing template errors, updating
          branding)
        - You maintain proper records of the original PDF (archived automatically by
          Orb)

        Recommended use cases:

        - Correcting template rendering issues
        - Applying updated company branding
        - Updating customer data that was incorrect at issuance

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return self._post(
            path_template("/invoices/{invoice_id}/regenerate_invoice_pdf", invoice_id=invoice_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    def regenerate_receipt_pdf(
        self,
        invoice_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """
        This endpoint triggers a regeneration of the receipt PDF for a paid invoice.

        The invoice must be in `paid` status and must already have an existing receipt
        PDF. The original PDF is archived (not permanently deleted) to maintain an audit
        trail.

        **Important Legal Considerations:**

        Regenerating receipt PDFs may not be permitted in all jurisdictions. Many tax
        authorities require that issued receipts remain unmodified. Before using this
        endpoint, ensure that:

        - Your local tax regulations permit modification of issued billing documents
        - You have a legitimate business reason (e.g., fixing template errors, updating
          branding)
        - You maintain proper records of the original PDF (archived automatically by
          Orb)

        Recommended use cases:

        - Correcting template rendering issues
        - Applying updated company branding
        - Updating customer data that was incorrect at issuance

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return self._post(
            path_template("/invoices/{invoice_id}/regenerate_receipt_pdf", invoice_id=invoice_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    def reset_hosted_invoice_url(
        self,
        invoice_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """Resets the invoice's `hosted_invoice_url`.

        The existing URL stops working
        immediately and the returned invoice has a new `hosted_invoice_url`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return self._post(
            path_template("/invoices/{invoice_id}/reset_hosted_invoice_url", invoice_id=invoice_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    def void(
        self,
        invoice_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """This endpoint allows an invoice's status to be set to the `void` status.

        This
        can only be done to invoices that are in the `issued` status.

        If the associated invoice has used the customer balance to change the amount
        due, the customer balance operation will be reverted. For example, if the
        invoice used \\$$10 of customer balance, that amount will be added back to the
        customer balance upon voiding.

        If the invoice was used to purchase a credit block, but the invoice is not yet
        paid, the credit block will be voided. If the invoice was created due to a
        top-up, the top-up will be disabled.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return self._post(
            path_template("/invoices/{invoice_id}/void", invoice_id=invoice_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )


class AsyncInvoices(AsyncAPIResource):
    """
    An [`Invoice`](/core-concepts#invoice) is a fundamental billing entity, representing the request for payment for
    a single subscription. This includes a set of line items, which correspond to prices in the subscription's plan and
    can represent fixed recurring fees or usage-based fees. They are generated at the end of a billing period, or as
    the result of an action, such as a cancellation.
    """

    @cached_property
    def with_raw_response(self) -> AsyncInvoicesWithRawResponse:
        """
        This property can be used as a prefix for any HTTP method call to return
        the raw response object instead of the parsed content.

        For more information, see https://www.github.com/orbcorp/orb-python#accessing-raw-response-data-eg-headers
        """
        return AsyncInvoicesWithRawResponse(self)

    @cached_property
    def with_streaming_response(self) -> AsyncInvoicesWithStreamingResponse:
        """
        An alternative to `.with_raw_response` that doesn't eagerly read the response body.

        For more information, see https://www.github.com/orbcorp/orb-python#with_streaming_response
        """
        return AsyncInvoicesWithStreamingResponse(self)

    async def create(
        self,
        *,
        currency: str,
        invoice_date: Union[str, datetime],
        line_items: Iterable[invoice_create_params.LineItem],
        auto_collection: Optional[bool] | Omit = omit,
        billing_entity_id: Optional[str] | Omit = omit,
        customer_id: Optional[str] | Omit = omit,
        discount: Optional[Discount] | Omit = omit,
        due_date: Union[Union[str, date], Union[str, datetime], None] | Omit = omit,
        external_billing_entity_id: Optional[str] | Omit = omit,
        external_customer_id: Optional[str] | Omit = omit,
        memo: Optional[str] | Omit = omit,
        metadata: Optional[Dict[str, Optional[str]]] | Omit = omit,
        net_terms: Optional[int] | Omit = omit,
        tax_date: Union[str, date, None] | Omit = omit,
        will_auto_issue: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """
        This endpoint is used to create a one-off invoice for a customer.

        Args:
          currency: An ISO 4217 currency string. Must be the same as the customer's currency if it
              is set.

          invoice_date: An ISO 8601 date or timestamp, interpreted in the customer's timezone. If a date
              is set without a time, `invoice_date` is set to midnight on the chosen date in
              the customer's timezone. `invoice_date` cannot be more than one year in the
              future.

          auto_collection: Determines whether this invoice will automatically attempt to charge a saved
              payment method, if any. If not specified, the invoice inherits the customer's
              auto_collection setting.

          billing_entity_id: The id of the active billing entity that issues this invoice. If not specified,
              falls back to the customer's billing entity.

          customer_id: The id of the `Customer` to create this invoice for. One of `customer_id` and
              `external_customer_id` are required.

          discount: An optional discount to attach to the invoice.

          due_date: An optional custom due date for the invoice. If not set, the due date will be
              calculated based on the `net_terms` value.

          external_billing_entity_id: The external id of the active billing entity that issues this invoice.

          external_customer_id: The `external_customer_id` of the `Customer` to create this invoice for. One of
              `customer_id` and `external_customer_id` are required.

          memo: An optional memo to attach to the invoice. If no memo is provided, we will
              attach the default memo

          metadata: User-specified key/value pairs for the resource. Individual keys can be removed
              by setting the value to `null`, and the entire metadata mapping can be cleared
              by setting `metadata` to `null`.

          net_terms: The number of days until the invoice is due, counting the start date as day 1,
              so net 30 from October 1 is due October 30. The account's
              [due date calculation method](/invoicing/payments#configuring-net-terms-and-collection-behavior)
              sets whether the start date is the invoice date or the issuance date. A value of
              '0' here represents that the invoice is due on issue. Do not set this field if
              you want to set a custom due date.

          tax_date: The date tax is calculated as of, when it should differ from the invoice date.
              Only for customers whose tax provider accepts a tax date.

          will_auto_issue: When true, auto-issues the invoice on the invoice date. If the invoice date is
              today's date or earlier, the invoice will be issued upon creation. When false,
              the resulting invoice will require manual review to issue. Defaults to false.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        return await self._post(
            "/invoices",
            body=await async_maybe_transform(
                {
                    "currency": currency,
                    "invoice_date": invoice_date,
                    "line_items": line_items,
                    "auto_collection": auto_collection,
                    "billing_entity_id": billing_entity_id,
                    "customer_id": customer_id,
                    "discount": discount,
                    "due_date": due_date,
                    "external_billing_entity_id": external_billing_entity_id,
                    "external_customer_id": external_customer_id,
                    "memo": memo,
                    "metadata": metadata,
                    "net_terms": net_terms,
                    "tax_date": tax_date,
                    "will_auto_issue": will_auto_issue,
                },
                invoice_create_params.InvoiceCreateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    async def update(
        self,
        invoice_id: str,
        *,
        auto_collection: Optional[bool] | Omit = omit,
        due_date: Union[Union[str, date], Union[str, datetime], None] | Omit = omit,
        invoice_date: Union[Union[str, date], Union[str, datetime], None] | Omit = omit,
        metadata: Optional[Dict[str, Optional[str]]] | Omit = omit,
        net_terms: Optional[int] | Omit = omit,
        tax_date: Union[str, date, None] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """
        This endpoint allows you to update the `metadata`, `net_terms`, `due_date`,
        `invoice_date`, and `auto_collection` properties on an invoice. If you pass null
        for the metadata value, it will clear any existing metadata for that invoice.

        `metadata` can be modified regardless of invoice state. `net_terms`, `due_date`,
        `invoice_date`, and `auto_collection` can only be modified if the invoice is in
        a `draft` state. `invoice_date` can only be modified for non-subscription
        invoices.

        Args:
          auto_collection: Determines whether this invoice will automatically attempt to charge a saved
              payment method, if any. Can only be modified on draft invoices. If not
              specified, the invoice's existing setting is unchanged.

          due_date: An optional custom due date for the invoice. If not set, the due date will be
              calculated based on the `net_terms` value.

          invoice_date: The date of the invoice. Can only be modified for one-off draft invoices.

          metadata: User-specified key/value pairs for the resource. Individual keys can be removed
              by setting the value to `null`, and the entire metadata mapping can be cleared
              by setting `metadata` to `null`.

          net_terms: The number of days until the invoice is due, counting the start date as day 1,
              so net 30 from October 1 is due October 30. The account's
              [due date calculation method](/invoicing/payments#configuring-net-terms-and-collection-behavior)
              sets whether the start date is the invoice date or the issuance date. A value of
              '0' here represents that the invoice is due on issue. Do not set this field if
              you want to set a custom due date.

          tax_date: The date tax is calculated as of, when it should differ from the invoice date.
              `null` clears it. Can only be modified on draft invoices whose tax provider
              accepts a tax date.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return await self._put(
            path_template("/invoices/{invoice_id}", invoice_id=invoice_id),
            body=await async_maybe_transform(
                {
                    "auto_collection": auto_collection,
                    "due_date": due_date,
                    "invoice_date": invoice_date,
                    "metadata": metadata,
                    "net_terms": net_terms,
                    "tax_date": tax_date,
                },
                invoice_update_params.InvoiceUpdateParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    def list(
        self,
        *,
        amount: Optional[str] | Omit = omit,
        amount_gt: Optional[str] | Omit = omit,
        amount_lt: Optional[str] | Omit = omit,
        billing_entity_id: Optional[str] | Omit = omit,
        cursor: Optional[str] | Omit = omit,
        customer_id: Optional[str] | Omit = omit,
        date_type: Optional[Literal["due_date", "invoice_date"]] | Omit = omit,
        due_date: Union[str, date, None] | Omit = omit,
        due_date_window: Optional[str] | Omit = omit,
        due_date_gt: Union[str, date, None] | Omit = omit,
        due_date_lt: Union[str, date, None] | Omit = omit,
        external_customer_id: Optional[str] | Omit = omit,
        include_zero_quantity_line_items: Optional[bool] | Omit = omit,
        invoice_date_gt: Union[str, datetime, None] | Omit = omit,
        invoice_date_gte: Union[str, datetime, None] | Omit = omit,
        invoice_date_lt: Union[str, datetime, None] | Omit = omit,
        invoice_date_lte: Union[str, datetime, None] | Omit = omit,
        is_recurring: Optional[bool] | Omit = omit,
        limit: int | Omit = omit,
        status: Union[InvoiceStatusFilter, List[InvoiceStatusFilter], None] | Omit = omit,
        subscription_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[Invoice, AsyncPage[Invoice]]:
        """
        This endpoint returns a list of all [`Invoice`](/core-concepts#invoice)s for an
        account in a list format.

        The list of invoices is ordered starting from the most recently issued invoice
        date. The response also includes
        [`pagination_metadata`](/api-reference/pagination), which lets the caller
        retrieve the next page of results if they exist.

        By default, this only returns invoices that are `issued`, `paid`, or `synced`.

        When fetching any `draft` invoices, this returns the last-computed invoice
        values for each draft invoice, which may not always be up-to-date since Orb
        regularly refreshes invoices asynchronously.

        If you don't need line item details, minimums, maximums, or discounts, prefer
        the [list invoices summary](/api-reference/invoice/list-invoices-summary)
        endpoint for better performance.

        Args:
          billing_entity_id: Filters to objects issued by this billing entity. Filtering on the account's
              default billing entity also matches objects created before the account had
              billing entities.

          cursor: Cursor for pagination. This can be populated by the `next_cursor` value returned
              from the initial request.

          due_date_window: Filters invoices by their due dates within a specific time range in the past.
              Specify the range as a number followed by 'd' (days) or 'm' (months). For
              example, '7d' filters invoices due in the last 7 days, and '2m' filters those
              due in the last 2 months.

          include_zero_quantity_line_items: Whether to return line items with a quantity of zero. When omitted, Orb follows
              the account's invoice setting for hiding zero-quantity line items, and returns
              every line item if that setting is off. A line item that is grouped as part of a
              line item minimum is always returned; an invoice-level minimum does not exempt
              it.

          limit: The number of items to fetch. Defaults to 20.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/invoices",
            page=AsyncPage[Invoice],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "amount": amount,
                        "amount_gt": amount_gt,
                        "amount_lt": amount_lt,
                        "billing_entity_id": billing_entity_id,
                        "cursor": cursor,
                        "customer_id": customer_id,
                        "date_type": date_type,
                        "due_date": due_date,
                        "due_date_window": due_date_window,
                        "due_date_gt": due_date_gt,
                        "due_date_lt": due_date_lt,
                        "external_customer_id": external_customer_id,
                        "include_zero_quantity_line_items": include_zero_quantity_line_items,
                        "invoice_date_gt": invoice_date_gt,
                        "invoice_date_gte": invoice_date_gte,
                        "invoice_date_lt": invoice_date_lt,
                        "invoice_date_lte": invoice_date_lte,
                        "is_recurring": is_recurring,
                        "limit": limit,
                        "status": status,
                        "subscription_id": subscription_id,
                    },
                    invoice_list_params.InvoiceListParams,
                ),
            ),
            model=Invoice,
        )

    async def delete_line_item(
        self,
        line_item_id: str,
        *,
        invoice_id: str,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> None:
        """
        This endpoint deletes an invoice line item from a draft invoice.

        This endpoint only allows deletion of one-off line items (not subscription-based
        line items). The invoice must be in a draft status for this operation to
        succeed.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        if not line_item_id:
            raise ValueError(f"Expected a non-empty value for `line_item_id` but received {line_item_id!r}")
        extra_headers = {"Accept": "*/*", **(extra_headers or {})}
        return await self._delete(
            path_template(
                "/invoices/{invoice_id}/invoice_line_items/{line_item_id}",
                invoice_id=invoice_id,
                line_item_id=line_item_id,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=NoneType,
        )

    async def fetch(
        self,
        invoice_id: str,
        *,
        include_zero_quantity_line_items: Optional[bool] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> Invoice:
        """
        This endpoint is used to fetch an [`Invoice`](/core-concepts#invoice) given an
        identifier.

        Args:
          include_zero_quantity_line_items: Whether to return line items with a quantity of zero. When omitted, Orb follows
              the account's invoice setting for hiding zero-quantity line items, and returns
              every line item if that setting is off. A line item that is grouped as part of a
              line item minimum is always returned; an invoice-level minimum does not exempt
              it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return await self._get(
            path_template("/invoices/{invoice_id}", invoice_id=invoice_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {"include_zero_quantity_line_items": include_zero_quantity_line_items},
                    invoice_fetch_params.InvoiceFetchParams,
                ),
            ),
            cast_to=Invoice,
        )

    async def fetch_upcoming(
        self,
        *,
        subscription_id: str,
        include_zero_quantity_line_items: Optional[bool] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> InvoiceFetchUpcomingResponse:
        """
        This endpoint can be used to fetch the upcoming
        [invoice](/core-concepts#invoice) for the current billing period given a
        subscription.

        Args:
          include_zero_quantity_line_items: Whether to return line items with a quantity of zero. When omitted, Orb follows
              the account's invoice setting for hiding zero-quantity line items, and returns
              every line item if that setting is off. A line item that is grouped as part of a
              line item minimum is always returned; an invoice-level minimum does not exempt
              it.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return await self._get(
            "/invoices/upcoming",
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=await async_maybe_transform(
                    {
                        "subscription_id": subscription_id,
                        "include_zero_quantity_line_items": include_zero_quantity_line_items,
                    },
                    invoice_fetch_upcoming_params.InvoiceFetchUpcomingParams,
                ),
            ),
            cast_to=InvoiceFetchUpcomingResponse,
        )

    async def issue(
        self,
        invoice_id: str,
        *,
        synchronous: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """This endpoint allows an eligible invoice to be issued manually.

        This is only
        possible with invoices where status is `draft`, `will_auto_issue` is false, and
        an `eligible_to_issue_at` is a time in the past. Issuing an invoice could
        possibly trigger side effects, some of which could be customer-visible (e.g.
        sending emails, auto-collecting payment, syncing the invoice to external
        providers, etc).

        Args:
          synchronous: If true, the invoice will be issued synchronously. If false, the invoice will be
              issued asynchronously. The synchronous option is only available for invoices
              that have no usage fees. If the invoice is configured to sync to an external
              provider, a successful response from this endpoint guarantees the invoice is
              present in the provider.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return await self._post(
            path_template("/invoices/{invoice_id}/issue", invoice_id=invoice_id),
            body=await async_maybe_transform({"synchronous": synchronous}, invoice_issue_params.InvoiceIssueParams),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    async def issue_summary(
        self,
        invoice_id: str,
        *,
        synchronous: bool | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> InvoiceIssueSummaryResponse:
        """This endpoint allows an eligible invoice to be issued manually.

        This is only
        possible with invoices where status is `draft`, `will_auto_issue` is false, and
        an `eligible_to_issue_at` is a time in the past. Issuing an invoice could
        possibly trigger side effects, some of which could be customer-visible (e.g.
        sending emails, auto-collecting payment, syncing the invoice to external
        providers, etc).

        This is a lighter-weight alternative to the issue invoice endpoint, returning an
        invoice summary without any line item details.

        Args:
          synchronous: If true, the invoice will be issued synchronously. If false, the invoice will be
              issued asynchronously. The synchronous option is only available for invoices
              that have no usage fees. If the invoice is configured to sync to an external
              provider, a successful response from this endpoint guarantees the invoice is
              present in the provider.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return await self._post(
            path_template("/invoices/summary/{invoice_id}/issue", invoice_id=invoice_id),
            body=await async_maybe_transform(
                {"synchronous": synchronous}, invoice_issue_summary_params.InvoiceIssueSummaryParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=InvoiceIssueSummaryResponse,
        )

    def list_summary(
        self,
        *,
        amount: Optional[str] | Omit = omit,
        amount_gt: Optional[str] | Omit = omit,
        amount_lt: Optional[str] | Omit = omit,
        billing_entity_id: Optional[str] | Omit = omit,
        cursor: Optional[str] | Omit = omit,
        customer_id: Optional[str] | Omit = omit,
        date_type: Optional[Literal["due_date", "invoice_date"]] | Omit = omit,
        due_date: Union[str, date, None] | Omit = omit,
        due_date_window: Optional[str] | Omit = omit,
        due_date_gt: Union[str, date, None] | Omit = omit,
        due_date_lt: Union[str, date, None] | Omit = omit,
        external_customer_id: Optional[str] | Omit = omit,
        invoice_date_gt: Union[str, datetime, None] | Omit = omit,
        invoice_date_gte: Union[str, datetime, None] | Omit = omit,
        invoice_date_lt: Union[str, datetime, None] | Omit = omit,
        invoice_date_lte: Union[str, datetime, None] | Omit = omit,
        is_recurring: Optional[bool] | Omit = omit,
        limit: int | Omit = omit,
        status: Union[InvoiceStatusFilter, List[InvoiceStatusFilter], None] | Omit = omit,
        subscription_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
    ) -> AsyncPaginator[InvoiceListSummaryResponse, AsyncPage[InvoiceListSummaryResponse]]:
        """
        This is a lighter-weight endpoint that returns a list of all
        [`Invoice`](/core-concepts#invoice) summaries for an account in a list format.

        These invoice summaries do not include line item details, minimums, maximums,
        and discounts, making this endpoint more efficient.

        The list of invoices is ordered starting from the most recently issued invoice
        date. The response also includes
        [`pagination_metadata`](/api-reference/pagination), which lets the caller
        retrieve the next page of results if they exist.

        By default, this only returns invoices that are `issued`, `paid`, or `synced`.

        When fetching any `draft` invoices, this returns the last-computed invoice
        values for each draft invoice, which may not always be up-to-date since Orb
        regularly refreshes invoices asynchronously.

        Args:
          billing_entity_id: Filters to objects issued by this billing entity. Filtering on the account's
              default billing entity also matches objects created before the account had
              billing entities.

          cursor: Cursor for pagination. This can be populated by the `next_cursor` value returned
              from the initial request.

          due_date_window: Filters invoices by their due dates within a specific time range in the past.
              Specify the range as a number followed by 'd' (days) or 'm' (months). For
              example, '7d' filters invoices due in the last 7 days, and '2m' filters those
              due in the last 2 months.

          limit: The number of items to fetch. Defaults to 20.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds
        """
        return self._get_api_list(
            "/invoices/summary",
            page=AsyncPage[InvoiceListSummaryResponse],
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                query=maybe_transform(
                    {
                        "amount": amount,
                        "amount_gt": amount_gt,
                        "amount_lt": amount_lt,
                        "billing_entity_id": billing_entity_id,
                        "cursor": cursor,
                        "customer_id": customer_id,
                        "date_type": date_type,
                        "due_date": due_date,
                        "due_date_window": due_date_window,
                        "due_date_gt": due_date_gt,
                        "due_date_lt": due_date_lt,
                        "external_customer_id": external_customer_id,
                        "invoice_date_gt": invoice_date_gt,
                        "invoice_date_gte": invoice_date_gte,
                        "invoice_date_lt": invoice_date_lt,
                        "invoice_date_lte": invoice_date_lte,
                        "is_recurring": is_recurring,
                        "limit": limit,
                        "status": status,
                        "subscription_id": subscription_id,
                    },
                    invoice_list_summary_params.InvoiceListSummaryParams,
                ),
            ),
            model=InvoiceListSummaryResponse,
        )

    async def mark_paid(
        self,
        invoice_id: str,
        *,
        payment_received_date: Union[str, date],
        external_id: Optional[str] | Omit = omit,
        notes: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """This endpoint allows an invoice's status to be set to the `paid` status.

        This
        can only be done to invoices that are in the `issued` or `synced` status.

        Args:
          payment_received_date: A date string to specify the date of the payment.

          external_id: An optional external ID to associate with the payment.

          notes: An optional note to associate with the payment.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return await self._post(
            path_template("/invoices/{invoice_id}/mark_paid", invoice_id=invoice_id),
            body=await async_maybe_transform(
                {
                    "payment_received_date": payment_received_date,
                    "external_id": external_id,
                    "notes": notes,
                },
                invoice_mark_paid_params.InvoiceMarkPaidParams,
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    async def pay(
        self,
        invoice_id: str,
        *,
        shared_payment_token_id: Optional[str] | Omit = omit,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """This endpoint collects payment for an invoice.

        By default, it uses the
        customer's default payment method. Optionally, a shared payment token (SPT) can
        be provided to pay using agent-granted credentials instead. This action can only
        be taken on invoices with status "issued".

        A `200` response means Orb attempted the charge, not that the payment succeeded.
        A declined card still returns `200`. To check the outcome, read the returned
        invoice:

        - `status` is `paid` if the payment succeeded. It stays `issued` if the payment
          failed or is still processing.
        - The newest entry in `payment_attempts` has `succeeded: true` only if the
          charge went through.

        Some payment methods (such as ACH debits) settle asynchronously, so the outcome
        may not be known when this endpoint returns. Listen for the
        `invoice.payment_succeeded` and `invoice.payment_failed` webhooks to get the
        final result.

        Args:
          shared_payment_token_id: The ID of a shared payment token granted by an agent to use for this payment.

          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return await self._post(
            path_template("/invoices/{invoice_id}/pay", invoice_id=invoice_id),
            body=await async_maybe_transform(
                {"shared_payment_token_id": shared_payment_token_id}, invoice_pay_params.InvoicePayParams
            ),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    async def regenerate_invoice_pdf(
        self,
        invoice_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """
        This endpoint triggers a regeneration of the PDF for a finalized invoice.

        The invoice must be finalized (`issued`, `paid`, `synced`, or `void`) and must
        already have an existing PDF. The original PDF is archived (not permanently
        deleted) to maintain an audit trail.

        **Important Legal Considerations:**

        Regenerating invoice PDFs may not be permitted in all jurisdictions. Many tax
        authorities require that issued invoices remain unmodified. Before using this
        endpoint, ensure that:

        - Your local tax regulations permit modification of issued billing documents
        - You have a legitimate business reason (e.g., fixing template errors, updating
          branding)
        - You maintain proper records of the original PDF (archived automatically by
          Orb)

        Recommended use cases:

        - Correcting template rendering issues
        - Applying updated company branding
        - Updating customer data that was incorrect at issuance

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return await self._post(
            path_template("/invoices/{invoice_id}/regenerate_invoice_pdf", invoice_id=invoice_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    async def regenerate_receipt_pdf(
        self,
        invoice_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """
        This endpoint triggers a regeneration of the receipt PDF for a paid invoice.

        The invoice must be in `paid` status and must already have an existing receipt
        PDF. The original PDF is archived (not permanently deleted) to maintain an audit
        trail.

        **Important Legal Considerations:**

        Regenerating receipt PDFs may not be permitted in all jurisdictions. Many tax
        authorities require that issued receipts remain unmodified. Before using this
        endpoint, ensure that:

        - Your local tax regulations permit modification of issued billing documents
        - You have a legitimate business reason (e.g., fixing template errors, updating
          branding)
        - You maintain proper records of the original PDF (archived automatically by
          Orb)

        Recommended use cases:

        - Correcting template rendering issues
        - Applying updated company branding
        - Updating customer data that was incorrect at issuance

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return await self._post(
            path_template("/invoices/{invoice_id}/regenerate_receipt_pdf", invoice_id=invoice_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    async def reset_hosted_invoice_url(
        self,
        invoice_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """Resets the invoice's `hosted_invoice_url`.

        The existing URL stops working
        immediately and the returned invoice has a new `hosted_invoice_url`.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return await self._post(
            path_template("/invoices/{invoice_id}/reset_hosted_invoice_url", invoice_id=invoice_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )

    async def void(
        self,
        invoice_id: str,
        *,
        # Use the following arguments if you need to pass additional parameters to the API that aren't available via kwargs.
        # The extra values given here take precedence over values defined on the client or passed to this method.
        extra_headers: Headers | None = None,
        extra_query: Query | None = None,
        extra_body: Body | None = None,
        timeout: float | httpx.Timeout | None | NotGiven = not_given,
        idempotency_key: str | None = None,
    ) -> Invoice:
        """This endpoint allows an invoice's status to be set to the `void` status.

        This
        can only be done to invoices that are in the `issued` status.

        If the associated invoice has used the customer balance to change the amount
        due, the customer balance operation will be reverted. For example, if the
        invoice used \\$$10 of customer balance, that amount will be added back to the
        customer balance upon voiding.

        If the invoice was used to purchase a credit block, but the invoice is not yet
        paid, the credit block will be voided. If the invoice was created due to a
        top-up, the top-up will be disabled.

        Args:
          extra_headers: Send extra headers

          extra_query: Add additional query parameters to the request

          extra_body: Add additional JSON properties to the request

          timeout: Override the client-level default timeout for this request, in seconds

          idempotency_key: Specify a custom idempotency key for this request
        """
        if not invoice_id:
            raise ValueError(f"Expected a non-empty value for `invoice_id` but received {invoice_id!r}")
        return await self._post(
            path_template("/invoices/{invoice_id}/void", invoice_id=invoice_id),
            options=make_request_options(
                extra_headers=extra_headers,
                extra_query=extra_query,
                extra_body=extra_body,
                timeout=timeout,
                idempotency_key=idempotency_key,
            ),
            cast_to=Invoice,
        )


class InvoicesWithRawResponse:
    def __init__(self, invoices: Invoices) -> None:
        self._invoices = invoices

        self.create = _legacy_response.to_raw_response_wrapper(
            invoices.create,
        )
        self.update = _legacy_response.to_raw_response_wrapper(
            invoices.update,
        )
        self.list = _legacy_response.to_raw_response_wrapper(
            invoices.list,
        )
        self.delete_line_item = _legacy_response.to_raw_response_wrapper(
            invoices.delete_line_item,
        )
        self.fetch = _legacy_response.to_raw_response_wrapper(
            invoices.fetch,
        )
        self.fetch_upcoming = _legacy_response.to_raw_response_wrapper(
            invoices.fetch_upcoming,
        )
        self.issue = _legacy_response.to_raw_response_wrapper(
            invoices.issue,
        )
        self.issue_summary = _legacy_response.to_raw_response_wrapper(
            invoices.issue_summary,
        )
        self.list_summary = _legacy_response.to_raw_response_wrapper(
            invoices.list_summary,
        )
        self.mark_paid = _legacy_response.to_raw_response_wrapper(
            invoices.mark_paid,
        )
        self.pay = _legacy_response.to_raw_response_wrapper(
            invoices.pay,
        )
        self.regenerate_invoice_pdf = _legacy_response.to_raw_response_wrapper(
            invoices.regenerate_invoice_pdf,
        )
        self.regenerate_receipt_pdf = _legacy_response.to_raw_response_wrapper(
            invoices.regenerate_receipt_pdf,
        )
        self.reset_hosted_invoice_url = _legacy_response.to_raw_response_wrapper(
            invoices.reset_hosted_invoice_url,
        )
        self.void = _legacy_response.to_raw_response_wrapper(
            invoices.void,
        )


class AsyncInvoicesWithRawResponse:
    def __init__(self, invoices: AsyncInvoices) -> None:
        self._invoices = invoices

        self.create = _legacy_response.async_to_raw_response_wrapper(
            invoices.create,
        )
        self.update = _legacy_response.async_to_raw_response_wrapper(
            invoices.update,
        )
        self.list = _legacy_response.async_to_raw_response_wrapper(
            invoices.list,
        )
        self.delete_line_item = _legacy_response.async_to_raw_response_wrapper(
            invoices.delete_line_item,
        )
        self.fetch = _legacy_response.async_to_raw_response_wrapper(
            invoices.fetch,
        )
        self.fetch_upcoming = _legacy_response.async_to_raw_response_wrapper(
            invoices.fetch_upcoming,
        )
        self.issue = _legacy_response.async_to_raw_response_wrapper(
            invoices.issue,
        )
        self.issue_summary = _legacy_response.async_to_raw_response_wrapper(
            invoices.issue_summary,
        )
        self.list_summary = _legacy_response.async_to_raw_response_wrapper(
            invoices.list_summary,
        )
        self.mark_paid = _legacy_response.async_to_raw_response_wrapper(
            invoices.mark_paid,
        )
        self.pay = _legacy_response.async_to_raw_response_wrapper(
            invoices.pay,
        )
        self.regenerate_invoice_pdf = _legacy_response.async_to_raw_response_wrapper(
            invoices.regenerate_invoice_pdf,
        )
        self.regenerate_receipt_pdf = _legacy_response.async_to_raw_response_wrapper(
            invoices.regenerate_receipt_pdf,
        )
        self.reset_hosted_invoice_url = _legacy_response.async_to_raw_response_wrapper(
            invoices.reset_hosted_invoice_url,
        )
        self.void = _legacy_response.async_to_raw_response_wrapper(
            invoices.void,
        )


class InvoicesWithStreamingResponse:
    def __init__(self, invoices: Invoices) -> None:
        self._invoices = invoices

        self.create = to_streamed_response_wrapper(
            invoices.create,
        )
        self.update = to_streamed_response_wrapper(
            invoices.update,
        )
        self.list = to_streamed_response_wrapper(
            invoices.list,
        )
        self.delete_line_item = to_streamed_response_wrapper(
            invoices.delete_line_item,
        )
        self.fetch = to_streamed_response_wrapper(
            invoices.fetch,
        )
        self.fetch_upcoming = to_streamed_response_wrapper(
            invoices.fetch_upcoming,
        )
        self.issue = to_streamed_response_wrapper(
            invoices.issue,
        )
        self.issue_summary = to_streamed_response_wrapper(
            invoices.issue_summary,
        )
        self.list_summary = to_streamed_response_wrapper(
            invoices.list_summary,
        )
        self.mark_paid = to_streamed_response_wrapper(
            invoices.mark_paid,
        )
        self.pay = to_streamed_response_wrapper(
            invoices.pay,
        )
        self.regenerate_invoice_pdf = to_streamed_response_wrapper(
            invoices.regenerate_invoice_pdf,
        )
        self.regenerate_receipt_pdf = to_streamed_response_wrapper(
            invoices.regenerate_receipt_pdf,
        )
        self.reset_hosted_invoice_url = to_streamed_response_wrapper(
            invoices.reset_hosted_invoice_url,
        )
        self.void = to_streamed_response_wrapper(
            invoices.void,
        )


class AsyncInvoicesWithStreamingResponse:
    def __init__(self, invoices: AsyncInvoices) -> None:
        self._invoices = invoices

        self.create = async_to_streamed_response_wrapper(
            invoices.create,
        )
        self.update = async_to_streamed_response_wrapper(
            invoices.update,
        )
        self.list = async_to_streamed_response_wrapper(
            invoices.list,
        )
        self.delete_line_item = async_to_streamed_response_wrapper(
            invoices.delete_line_item,
        )
        self.fetch = async_to_streamed_response_wrapper(
            invoices.fetch,
        )
        self.fetch_upcoming = async_to_streamed_response_wrapper(
            invoices.fetch_upcoming,
        )
        self.issue = async_to_streamed_response_wrapper(
            invoices.issue,
        )
        self.issue_summary = async_to_streamed_response_wrapper(
            invoices.issue_summary,
        )
        self.list_summary = async_to_streamed_response_wrapper(
            invoices.list_summary,
        )
        self.mark_paid = async_to_streamed_response_wrapper(
            invoices.mark_paid,
        )
        self.pay = async_to_streamed_response_wrapper(
            invoices.pay,
        )
        self.regenerate_invoice_pdf = async_to_streamed_response_wrapper(
            invoices.regenerate_invoice_pdf,
        )
        self.regenerate_receipt_pdf = async_to_streamed_response_wrapper(
            invoices.regenerate_receipt_pdf,
        )
        self.reset_hosted_invoice_url = async_to_streamed_response_wrapper(
            invoices.reset_hosted_invoice_url,
        )
        self.void = async_to_streamed_response_wrapper(
            invoices.void,
        )
