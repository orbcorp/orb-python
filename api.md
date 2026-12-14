# Shared Types

```python
from orb.types import (
    Address,
    AdjustmentInterval,
    AggregatedCost,
    Allocation,
    AmountDiscount,
    AmountDiscountInterval,
    BillableMetricTiny,
    BillingCycleAnchorConfiguration,
    BillingCycleConfiguration,
    BillingCycleRelativeDate,
    BulkConfig,
    BulkTier,
    ChangedSubscriptionResources,
    ConversionRateTier,
    ConversionRateTieredConfig,
    ConversionRateUnitConfig,
    CouponRedemption,
    CreditNote,
    CreditNoteTiny,
    CustomExpiration,
    CustomerMinified,
    CustomerTaxID,
    DimensionalPriceConfiguration,
    Discount,
    FixedFeeQuantityScheduleEntry,
    FixedFeeQuantityTransition,
    Invoice,
    InvoiceLevelDiscount,
    InvoiceTiny,
    ItemSlim,
    MatrixConfig,
    MatrixSubLineItem,
    MatrixValue,
    MatrixWithAllocationConfig,
    Maximum,
    MaximumInterval,
    Minimum,
    MinimumInterval,
    MonetaryAmountDiscountAdjustment,
    MonetaryMaximumAdjustment,
    MonetaryMinimumAdjustment,
    MonetaryPercentageDiscountAdjustment,
    MonetaryUsageDiscountAdjustment,
    NewAllocationPrice,
    NewAmountDiscount,
    NewBillingCycleConfiguration,
    NewDimensionalPriceConfiguration,
    NewFloatingBulkPrice,
    NewFloatingBulkWithProrationPrice,
    NewFloatingCumulativeGroupedBulkPrice,
    NewFloatingGroupedAllocationPrice,
    NewFloatingGroupedTieredPackagePrice,
    NewFloatingGroupedTieredPrice,
    NewFloatingGroupedWithMeteredMinimumPrice,
    NewFloatingGroupedWithProratedMinimumPrice,
    NewFloatingMatrixPrice,
    NewFloatingMatrixWithAllocationPrice,
    NewFloatingMatrixWithDisplayNamePrice,
    NewFloatingMaxGroupTieredPackagePrice,
    NewFloatingMinimumCompositePrice,
    NewFloatingPackagePrice,
    NewFloatingPackageWithAllocationPrice,
    NewFloatingScalableMatrixWithTieredPricingPrice,
    NewFloatingScalableMatrixWithUnitPricingPrice,
    NewFloatingThresholdTotalAmountPrice,
    NewFloatingTieredPackagePrice,
    NewFloatingTieredPackageWithMinimumPrice,
    NewFloatingTieredPrice,
    NewFloatingTieredWithMinimumPrice,
    NewFloatingTieredWithProrationPrice,
    NewFloatingUnitPrice,
    NewFloatingUnitWithPercentPrice,
    NewFloatingUnitWithProrationPrice,
    NewMaximum,
    NewMinimum,
    NewPercentageDiscount,
    NewPlanBulkPrice,
    NewPlanBulkWithProrationPrice,
    NewPlanCumulativeGroupedBulkPrice,
    NewPlanGroupedAllocationPrice,
    NewPlanGroupedTieredPackagePrice,
    NewPlanGroupedTieredPrice,
    NewPlanGroupedWithMeteredMinimumPrice,
    NewPlanGroupedWithProratedMinimumPrice,
    NewPlanMatrixPrice,
    NewPlanMatrixWithAllocationPrice,
    NewPlanMatrixWithDisplayNamePrice,
    NewPlanMaxGroupTieredPackagePrice,
    NewPlanMinimumCompositePrice,
    NewPlanPackagePrice,
    NewPlanPackageWithAllocationPrice,
    NewPlanScalableMatrixWithTieredPricingPrice,
    NewPlanScalableMatrixWithUnitPricingPrice,
    NewPlanThresholdTotalAmountPrice,
    NewPlanTieredPackagePrice,
    NewPlanTieredPackageWithMinimumPrice,
    NewPlanTieredPrice,
    NewPlanTieredWithMinimumPrice,
    NewPlanUnitPrice,
    NewPlanUnitWithPercentPrice,
    NewPlanUnitWithProrationPrice,
    NewUsageDiscount,
    OtherSubLineItem,
    PackageConfig,
    PaginationMetadata,
    PerPriceCost,
    PercentageDiscount,
    PercentageDiscountInterval,
    PlanPhaseAmountDiscountAdjustment,
    PlanPhaseMaximumAdjustment,
    PlanPhaseMinimumAdjustment,
    PlanPhasePercentageDiscountAdjustment,
    PlanPhaseUsageDiscountAdjustment,
    Price,
    PriceInterval,
    SubLineItemGrouping,
    SubLineItemMatrixConfig,
    SubscriptionChangeMinified,
    SubscriptionMinified,
    SubscriptionTrialInfo,
    TaxAmount,
    Tier,
    TierSubLineItem,
    TieredConfig,
    TieredConversionRateConfig,
    TrialDiscount,
    UnitConfig,
    UnitConversionRateConfig,
    UsageDiscount,
    UsageDiscountInterval,
)
```

# Webhooks

Types:

```python
from orb.types import (
    BackfillReflectedWebhookEvent,
    BackfillRevertedWebhookEvent,
    BillableMetricEditedWebhookEvent,
    CreditBlockAccountingSyncFailedWebhookEvent,
    CreditBlockAccountingSyncSucceededWebhookEvent,
    CreditNoteAccountingSyncFailedWebhookEvent,
    CreditNoteAccountingSyncSucceededWebhookEvent,
    CreditNoteIssuedWebhookEvent,
    CreditNoteMarkedAsVoidWebhookEvent,
    CustomerAccountingSyncFailedWebhookEvent,
    CustomerAccountingSyncSucceededWebhookEvent,
    CustomerBalanceTransactionCreatedWebhookEvent,
    CustomerCreatedWebhookEvent,
    CustomerCreditBalanceDepletedWebhookEvent,
    CustomerCreditBalanceDroppedWebhookEvent,
    CustomerCreditBalanceRecoveredWebhookEvent,
    CustomerCreditLedgerIncrementedWebhookEvent,
    CustomerEditedWebhookEvent,
    DataExportsTransferErrorWebhookEvent,
    DataExportsTransferSuccessWebhookEvent,
    EventUnmatchedEventWebhookEvent,
    IngestionUnmatchedCustomerIDsWebhookEvent,
    InvoiceAccountingSyncFailedWebhookEvent,
    InvoiceAccountingSyncSucceededWebhookEvent,
    InvoiceAutomationScheduleStepExecutedWebhookEvent,
    InvoiceCostDataExportedWebhookEvent,
    InvoiceDunningScheduleCreatedWebhookEvent,
    InvoiceDunningScheduleEndedWebhookEvent,
    InvoiceDunningScheduleResetWebhookEvent,
    InvoiceDunningScheduleStepExecutedWebhookEvent,
    InvoiceEditedWebhookEvent,
    InvoiceInvoiceDateElapsedWebhookEvent,
    InvoiceIssueFailedWebhookEvent,
    InvoiceIssuedWebhookEvent,
    InvoiceIssuedSummaryWebhookEvent,
    InvoiceManuallyMarkedAsPaidWebhookEvent,
    InvoiceManuallyMarkedAsVoidWebhookEvent,
    InvoicePaymentFailedWebhookEvent,
    InvoicePaymentProcessingWebhookEvent,
    InvoicePaymentSucceededWebhookEvent,
    InvoiceSyncFailedWebhookEvent,
    InvoiceSyncSucceededWebhookEvent,
    InvoiceUndoMarkAsPaidWebhookEvent,
    InvoiceDueDateRecalculationCanceledWebhookEvent,
    InvoiceDueDateRecalculationCompletedWebhookEvent,
    InvoiceDueDateRecalculationStartedWebhookEvent,
    MetricEventsDroppedByWatermarkWebhookEvent,
    PaymentMethodCreatedWebhookEvent,
    PaymentMethodDeletedWebhookEvent,
    PlanCreatedWebhookEvent,
    PlanDefaultVersionSetWebhookEvent,
    PlanEditedWebhookEvent,
    PlanVersionCreatedWebhookEvent,
    PriceEditedWebhookEvent,
    ResourceEventTestWebhookEvent,
    SalesOrderAccountingSyncFailedWebhookEvent,
    SalesOrderAccountingSyncSucceededWebhookEvent,
    SubscriptionAccountingSyncFailedWebhookEvent,
    SubscriptionAccountingSyncSucceededWebhookEvent,
    SubscriptionAlertDisabledWebhookEvent,
    SubscriptionCancellationScheduledWebhookEvent,
    SubscriptionCancellationUnscheduledWebhookEvent,
    SubscriptionCostExceededWebhookEvent,
    SubscriptionCreatedWebhookEvent,
    SubscriptionEditedWebhookEvent,
    SubscriptionEndedWebhookEvent,
    SubscriptionFixedFeeQuantityUpdatedWebhookEvent,
    SubscriptionGroupedCostExceededWebhookEvent,
    SubscriptionInvoicingThresholdExceededWebhookEvent,
    SubscriptionLicenseAllocationResetWebhookEvent,
    SubscriptionLicenseBalanceThresholdReachedWebhookEvent,
    SubscriptionPlanChangeScheduledWebhookEvent,
    SubscriptionPlanChangedWebhookEvent,
    SubscriptionPlanVersionChangeScheduledWebhookEvent,
    SubscriptionPlanVersionChangedWebhookEvent,
    SubscriptionSpendExceededWebhookEvent,
    SubscriptionStartedWebhookEvent,
    SubscriptionTrialEndedWebhookEvent,
    SubscriptionUsageExceededWebhookEvent,
    TransactionAccountingSyncFailedWebhookEvent,
    TransactionAccountingSyncSucceededWebhookEvent,
    UnwrapWebhookEvent,
)
```

## Standard

Types:

```python
from orb.types.webhooks import (
    BackfillReflectedStandardWebhookEvent,
    BackfillRevertedStandardWebhookEvent,
    BillableMetricEditedStandardWebhookEvent,
    CreditBlockAccountingSyncFailedStandardWebhookEvent,
    CreditBlockAccountingSyncSucceededStandardWebhookEvent,
    CreditNoteAccountingSyncFailedStandardWebhookEvent,
    CreditNoteAccountingSyncSucceededStandardWebhookEvent,
    CreditNoteIssuedStandardWebhookEvent,
    CreditNoteMarkedAsVoidStandardWebhookEvent,
    CustomerAccountingSyncFailedStandardWebhookEvent,
    CustomerAccountingSyncSucceededStandardWebhookEvent,
    CustomerBalanceTransactionCreatedStandardWebhookEvent,
    CustomerCreatedStandardWebhookEvent,
    CustomerCreditBalanceDepletedStandardWebhookEvent,
    CustomerCreditBalanceDroppedStandardWebhookEvent,
    CustomerCreditBalanceRecoveredStandardWebhookEvent,
    CustomerCreditLedgerIncrementedStandardWebhookEvent,
    CustomerEditedStandardWebhookEvent,
    DataExportsTransferErrorStandardWebhookEvent,
    DataExportsTransferSuccessStandardWebhookEvent,
    EventUnmatchedEventStandardWebhookEvent,
    IngestionUnmatchedCustomerIDsStandardWebhookEvent,
    InvoiceAccountingSyncFailedStandardWebhookEvent,
    InvoiceAccountingSyncSucceededStandardWebhookEvent,
    InvoiceAutomationScheduleStepExecutedStandardWebhookEvent,
    InvoiceCostDataExportedStandardWebhookEvent,
    InvoiceDunningScheduleCreatedStandardWebhookEvent,
    InvoiceDunningScheduleEndedStandardWebhookEvent,
    InvoiceDunningScheduleResetStandardWebhookEvent,
    InvoiceDunningScheduleStepExecutedStandardWebhookEvent,
    InvoiceEditedStandardWebhookEvent,
    InvoiceInvoiceDateElapsedStandardWebhookEvent,
    InvoiceIssueFailedStandardWebhookEvent,
    InvoiceIssuedStandardWebhookEvent,
    InvoiceIssuedSummaryStandardWebhookEvent,
    InvoiceManuallyMarkedAsPaidStandardWebhookEvent,
    InvoiceManuallyMarkedAsVoidStandardWebhookEvent,
    InvoicePaymentFailedStandardWebhookEvent,
    InvoicePaymentProcessingStandardWebhookEvent,
    InvoicePaymentSucceededStandardWebhookEvent,
    InvoiceSyncFailedStandardWebhookEvent,
    InvoiceSyncSucceededStandardWebhookEvent,
    InvoiceUndoMarkAsPaidStandardWebhookEvent,
    InvoiceDueDateRecalculationCanceledStandardWebhookEvent,
    InvoiceDueDateRecalculationCompletedStandardWebhookEvent,
    InvoiceDueDateRecalculationStartedStandardWebhookEvent,
    MetricEventsDroppedByWatermarkStandardWebhookEvent,
    PaymentMethodCreatedStandardWebhookEvent,
    PaymentMethodDeletedStandardWebhookEvent,
    PlanCreatedStandardWebhookEvent,
    PlanDefaultVersionSetStandardWebhookEvent,
    PlanEditedStandardWebhookEvent,
    PlanVersionCreatedStandardWebhookEvent,
    PriceEditedStandardWebhookEvent,
    ResourceEventTestStandardWebhookEvent,
    SalesOrderAccountingSyncFailedStandardWebhookEvent,
    SalesOrderAccountingSyncSucceededStandardWebhookEvent,
    SubscriptionAccountingSyncFailedStandardWebhookEvent,
    SubscriptionAccountingSyncSucceededStandardWebhookEvent,
    SubscriptionAlertDisabledStandardWebhookEvent,
    SubscriptionCancellationScheduledStandardWebhookEvent,
    SubscriptionCancellationUnscheduledStandardWebhookEvent,
    SubscriptionCostExceededStandardWebhookEvent,
    SubscriptionCreatedStandardWebhookEvent,
    SubscriptionEditedStandardWebhookEvent,
    SubscriptionEndedStandardWebhookEvent,
    SubscriptionFixedFeeQuantityUpdatedStandardWebhookEvent,
    SubscriptionGroupedCostExceededStandardWebhookEvent,
    SubscriptionInvoicingThresholdExceededStandardWebhookEvent,
    SubscriptionLicenseAllocationResetStandardWebhookEvent,
    SubscriptionLicenseBalanceThresholdReachedStandardWebhookEvent,
    SubscriptionPlanChangeScheduledStandardWebhookEvent,
    SubscriptionPlanChangedStandardWebhookEvent,
    SubscriptionPlanVersionChangeScheduledStandardWebhookEvent,
    SubscriptionPlanVersionChangedStandardWebhookEvent,
    SubscriptionSpendExceededStandardWebhookEvent,
    SubscriptionStartedStandardWebhookEvent,
    SubscriptionTrialEndedStandardWebhookEvent,
    SubscriptionUsageExceededStandardWebhookEvent,
    TransactionAccountingSyncFailedStandardWebhookEvent,
    TransactionAccountingSyncSucceededStandardWebhookEvent,
    UnwrapStandardWebhookEvent,
)
```

# TopLevel

Types:

```python
from orb.types import TopLevelPingResponse
```

Methods:

- <code title="get /ping">client.top_level.<a href="./src/orb/resources/top_level.py">ping</a>() -> <a href="./src/orb/types/top_level_ping_response.py">TopLevelPingResponse</a></code>

# Coupons

Types:

```python
from orb.types import Coupon
```

Methods:

- <code title="post /coupons">client.coupons.<a href="./src/orb/resources/coupons/coupons.py">create</a>(\*\*<a href="src/orb/types/coupon_create_params.py">params</a>) -> <a href="./src/orb/types/coupon.py">Coupon</a></code>
- <code title="get /coupons">client.coupons.<a href="./src/orb/resources/coupons/coupons.py">list</a>(\*\*<a href="src/orb/types/coupon_list_params.py">params</a>) -> <a href="./src/orb/types/coupon.py">SyncPage[Coupon]</a></code>
- <code title="post /coupons/{coupon_id}/archive">client.coupons.<a href="./src/orb/resources/coupons/coupons.py">archive</a>(coupon_id) -> <a href="./src/orb/types/coupon.py">Coupon</a></code>
- <code title="get /coupons/{coupon_id}">client.coupons.<a href="./src/orb/resources/coupons/coupons.py">fetch</a>(coupon_id) -> <a href="./src/orb/types/coupon.py">Coupon</a></code>

## Subscriptions

Methods:

- <code title="get /coupons/{coupon_id}/subscriptions">client.coupons.subscriptions.<a href="./src/orb/resources/coupons/subscriptions.py">list</a>(coupon_id, \*\*<a href="src/orb/types/coupons/subscription_list_params.py">params</a>) -> <a href="./src/orb/types/subscription.py">SyncPage[Subscription]</a></code>

# CreditNotes

Methods:

- <code title="post /credit_notes">client.credit_notes.<a href="./src/orb/resources/credit_notes.py">create</a>(\*\*<a href="src/orb/types/credit_note_create_params.py">params</a>) -> <a href="./src/orb/types/shared/credit_note.py">CreditNote</a></code>
- <code title="get /credit_notes">client.credit_notes.<a href="./src/orb/resources/credit_notes.py">list</a>(\*\*<a href="src/orb/types/credit_note_list_params.py">params</a>) -> <a href="./src/orb/types/shared/credit_note.py">SyncPage[CreditNote]</a></code>
- <code title="get /credit_notes/{credit_note_id}">client.credit_notes.<a href="./src/orb/resources/credit_notes.py">fetch</a>(credit_note_id) -> <a href="./src/orb/types/shared/credit_note.py">CreditNote</a></code>

# Account

## BillingEntities

Types:

```python
from orb.types.account import BillingEntity
```

Methods:

- <code title="post /account/billing_entities">client.account.billing_entities.<a href="./src/orb/resources/account/billing_entities.py">create</a>(\*\*<a href="src/orb/types/account/billing_entity_create_params.py">params</a>) -> <a href="./src/orb/types/account/billing_entity.py">BillingEntity</a></code>
- <code title="put /account/billing_entities/{billing_entity_id}">client.account.billing_entities.<a href="./src/orb/resources/account/billing_entities.py">update</a>(billing_entity_id, \*\*<a href="src/orb/types/account/billing_entity_update_params.py">params</a>) -> <a href="./src/orb/types/account/billing_entity.py">BillingEntity</a></code>
- <code title="get /account/billing_entities">client.account.billing_entities.<a href="./src/orb/resources/account/billing_entities.py">list</a>(\*\*<a href="src/orb/types/account/billing_entity_list_params.py">params</a>) -> <a href="./src/orb/types/account/billing_entity.py">SyncPage[BillingEntity]</a></code>
- <code title="post /account/billing_entities/{billing_entity_id}/archive">client.account.billing_entities.<a href="./src/orb/resources/account/billing_entities.py">archive</a>(billing_entity_id) -> <a href="./src/orb/types/account/billing_entity.py">BillingEntity</a></code>
- <code title="post /account/billing_entities/external_billing_entity_id/{external_billing_entity_id}/archive">client.account.billing_entities.<a href="./src/orb/resources/account/billing_entities.py">archive_by_external_id</a>(external_billing_entity_id) -> <a href="./src/orb/types/account/billing_entity.py">BillingEntity</a></code>
- <code title="get /account/billing_entities/{billing_entity_id}">client.account.billing_entities.<a href="./src/orb/resources/account/billing_entities.py">fetch</a>(billing_entity_id) -> <a href="./src/orb/types/account/billing_entity.py">BillingEntity</a></code>
- <code title="get /account/billing_entities/external_billing_entity_id/{external_billing_entity_id}">client.account.billing_entities.<a href="./src/orb/resources/account/billing_entities.py">fetch_by_external_id</a>(external_billing_entity_id) -> <a href="./src/orb/types/account/billing_entity.py">BillingEntity</a></code>
- <code title="post /account/billing_entities/{billing_entity_id}/unarchive">client.account.billing_entities.<a href="./src/orb/resources/account/billing_entities.py">unarchive</a>(billing_entity_id) -> <a href="./src/orb/types/account/billing_entity.py">BillingEntity</a></code>
- <code title="post /account/billing_entities/external_billing_entity_id/{external_billing_entity_id}/unarchive">client.account.billing_entities.<a href="./src/orb/resources/account/billing_entities.py">unarchive_by_external_id</a>(external_billing_entity_id) -> <a href="./src/orb/types/account/billing_entity.py">BillingEntity</a></code>
- <code title="put /account/billing_entities/external_billing_entity_id/{external_billing_entity_id}">client.account.billing_entities.<a href="./src/orb/resources/account/billing_entities.py">update_by_external_id</a>(external_billing_entity_id, \*\*<a href="src/orb/types/account/billing_entity_update_by_external_id_params.py">params</a>) -> <a href="./src/orb/types/account/billing_entity.py">BillingEntity</a></code>

## PaymentGatewayConnections

Types:

```python
from orb.types.account import PaymentGatewayConnection
```

Methods:

- <code title="get /account/payment_gateway_connections">client.account.payment_gateway_connections.<a href="./src/orb/resources/account/payment_gateway_connections.py">list</a>(\*\*<a href="src/orb/types/account/payment_gateway_connection_list_params.py">params</a>) -> <a href="./src/orb/types/account/payment_gateway_connection.py">SyncPage[PaymentGatewayConnection]</a></code>
- <code title="get /account/payment_gateway_connections/{payment_gateway_connection_id}">client.account.payment_gateway_connections.<a href="./src/orb/resources/account/payment_gateway_connections.py">fetch</a>(payment_gateway_connection_id) -> <a href="./src/orb/types/account/payment_gateway_connection.py">PaymentGatewayConnection</a></code>

# Customers

Types:

```python
from orb.types import (
    AccountingProviderConfig,
    AddressInput,
    Customer,
    CustomerHierarchyConfig,
    NewAccountingSyncConfiguration,
    NewAvalaraTaxConfiguration,
    NewReportingConfiguration,
    NewSphereConfiguration,
    NewTaxJarConfiguration,
    CustomerCreatePortalSessionResponse,
    CustomerCreatePortalSessionByExternalIDResponse,
)
```

Methods:

- <code title="post /customers">client.customers.<a href="./src/orb/resources/customers/customers.py">create</a>(\*\*<a href="src/orb/types/customer_create_params.py">params</a>) -> <a href="./src/orb/types/customer.py">Customer</a></code>
- <code title="put /customers/{customer_id}">client.customers.<a href="./src/orb/resources/customers/customers.py">update</a>(customer_id, \*\*<a href="src/orb/types/customer_update_params.py">params</a>) -> <a href="./src/orb/types/customer.py">Customer</a></code>
- <code title="get /customers">client.customers.<a href="./src/orb/resources/customers/customers.py">list</a>(\*\*<a href="src/orb/types/customer_list_params.py">params</a>) -> <a href="./src/orb/types/customer.py">SyncPage[Customer]</a></code>
- <code title="delete /customers/{customer_id}">client.customers.<a href="./src/orb/resources/customers/customers.py">delete</a>(customer_id) -> None</code>
- <code title="post /customers/{customer_id}/portal_sessions">client.customers.<a href="./src/orb/resources/customers/customers.py">create_portal_session</a>(customer_id, \*\*<a href="src/orb/types/customer_create_portal_session_params.py">params</a>) -> <a href="./src/orb/types/customer_create_portal_session_response.py">CustomerCreatePortalSessionResponse</a></code>
- <code title="post /customers/external_customer_id/{external_customer_id}/portal_sessions">client.customers.<a href="./src/orb/resources/customers/customers.py">create_portal_session_by_external_id</a>(external_customer_id, \*\*<a href="src/orb/types/customer_create_portal_session_by_external_id_params.py">params</a>) -> <a href="./src/orb/types/customer_create_portal_session_by_external_id_response.py">CustomerCreatePortalSessionByExternalIDResponse</a></code>
- <code title="get /customers/{customer_id}">client.customers.<a href="./src/orb/resources/customers/customers.py">fetch</a>(customer_id) -> <a href="./src/orb/types/customer.py">Customer</a></code>
- <code title="get /customers/external_customer_id/{external_customer_id}">client.customers.<a href="./src/orb/resources/customers/customers.py">fetch_by_external_id</a>(external_customer_id) -> <a href="./src/orb/types/customer.py">Customer</a></code>
- <code title="post /customers/{customer_id}/reset_portal_url">client.customers.<a href="./src/orb/resources/customers/customers.py">reset_portal_url</a>(customer_id) -> <a href="./src/orb/types/customer.py">Customer</a></code>
- <code title="post /customers/external_customer_id/{external_customer_id}/reset_portal_url">client.customers.<a href="./src/orb/resources/customers/customers.py">reset_portal_url_by_external_id</a>(external_customer_id) -> <a href="./src/orb/types/customer.py">Customer</a></code>
- <code title="post /customers/{customer_id}/sync_payment_methods_from_gateway">client.customers.<a href="./src/orb/resources/customers/customers.py">sync_payment_methods_from_gateway</a>(customer_id) -> None</code>
- <code title="post /customers/external_customer_id/{external_customer_id}/sync_payment_methods_from_gateway">client.customers.<a href="./src/orb/resources/customers/customers.py">sync_payment_methods_from_gateway_by_external_customer_id</a>(external_customer_id) -> None</code>
- <code title="put /customers/external_customer_id/{external_customer_id}">client.customers.<a href="./src/orb/resources/customers/customers.py">update_by_external_id</a>(id, \*\*<a href="src/orb/types/customer_update_by_external_id_params.py">params</a>) -> <a href="./src/orb/types/customer.py">Customer</a></code>

## Costs

Types:

```python
from orb.types.customers import CostListResponse, CostListByExternalIDResponse
```

Methods:

- <code title="get /customers/{customer_id}/costs">client.customers.costs.<a href="./src/orb/resources/customers/costs.py">list</a>(customer_id, \*\*<a href="src/orb/types/customers/cost_list_params.py">params</a>) -> <a href="./src/orb/types/customers/cost_list_response.py">CostListResponse</a></code>
- <code title="get /customers/external_customer_id/{external_customer_id}/costs">client.customers.costs.<a href="./src/orb/resources/customers/costs.py">list_by_external_id</a>(external_customer_id, \*\*<a href="src/orb/types/customers/cost_list_by_external_id_params.py">params</a>) -> <a href="./src/orb/types/customers/cost_list_by_external_id_response.py">CostListByExternalIDResponse</a></code>

## Credits

Types:

```python
from orb.types.customers import (
    CreditListResponse,
    CreditFetchBalanceResponse,
    CreditFetchBalanceByExternalIDResponse,
    CreditListByExternalIDResponse,
)
```

Methods:

- <code title="get /customers/{customer_id}/credits">client.customers.credits.<a href="./src/orb/resources/customers/credits/credits.py">list</a>(customer_id, \*\*<a href="src/orb/types/customers/credit_list_params.py">params</a>) -> <a href="./src/orb/types/customers/credit_list_response.py">SyncPage[CreditListResponse]</a></code>
- <code title="get /customers/{customer_id}/credits/balance">client.customers.credits.<a href="./src/orb/resources/customers/credits/credits.py">fetch_balance</a>(customer_id, \*\*<a href="src/orb/types/customers/credit_fetch_balance_params.py">params</a>) -> <a href="./src/orb/types/customers/credit_fetch_balance_response.py">CreditFetchBalanceResponse</a></code>
- <code title="get /customers/external_customer_id/{external_customer_id}/credits/balance">client.customers.credits.<a href="./src/orb/resources/customers/credits/credits.py">fetch_balance_by_external_id</a>(external_customer_id, \*\*<a href="src/orb/types/customers/credit_fetch_balance_by_external_id_params.py">params</a>) -> <a href="./src/orb/types/customers/credit_fetch_balance_by_external_id_response.py">CreditFetchBalanceByExternalIDResponse</a></code>
- <code title="get /customers/external_customer_id/{external_customer_id}/credits">client.customers.credits.<a href="./src/orb/resources/customers/credits/credits.py">list_by_external_id</a>(external_customer_id, \*\*<a href="src/orb/types/customers/credit_list_by_external_id_params.py">params</a>) -> <a href="./src/orb/types/customers/credit_list_by_external_id_response.py">SyncPage[CreditListByExternalIDResponse]</a></code>

### Ledger

Types:

```python
from orb.types.customers.credits import (
    AffectedBlock,
    AmendmentLedgerEntry,
    CreditBlockExpiryLedgerEntry,
    DecrementLedgerEntry,
    ExpirationChangeLedgerEntry,
    IncrementLedgerEntry,
    VoidInitiatedLedgerEntry,
    VoidLedgerEntry,
    LedgerListResponse,
    LedgerCreateEntryResponse,
    LedgerCreateEntryByExternalIDResponse,
    LedgerListByExternalIDResponse,
)
```

Methods:

- <code title="get /customers/{customer_id}/credits/ledger">client.customers.credits.ledger.<a href="./src/orb/resources/customers/credits/ledger.py">list</a>(customer_id, \*\*<a href="src/orb/types/customers/credits/ledger_list_params.py">params</a>) -> <a href="./src/orb/types/customers/credits/ledger_list_response.py">SyncPage[LedgerListResponse]</a></code>
- <code title="post /customers/{customer_id}/credits/ledger_entry">client.customers.credits.ledger.<a href="./src/orb/resources/customers/credits/ledger.py">create_entry</a>(customer_id, \*\*<a href="src/orb/types/customers/credits/ledger_create_entry_params.py">params</a>) -> <a href="./src/orb/types/customers/credits/ledger_create_entry_response.py">LedgerCreateEntryResponse</a></code>
- <code title="post /customers/external_customer_id/{external_customer_id}/credits/ledger_entry">client.customers.credits.ledger.<a href="./src/orb/resources/customers/credits/ledger.py">create_entry_by_external_id</a>(external_customer_id, \*\*<a href="src/orb/types/customers/credits/ledger_create_entry_by_external_id_params.py">params</a>) -> <a href="./src/orb/types/customers/credits/ledger_create_entry_by_external_id_response.py">LedgerCreateEntryByExternalIDResponse</a></code>
- <code title="get /customers/external_customer_id/{external_customer_id}/credits/ledger">client.customers.credits.ledger.<a href="./src/orb/resources/customers/credits/ledger.py">list_by_external_id</a>(external_customer_id, \*\*<a href="src/orb/types/customers/credits/ledger_list_by_external_id_params.py">params</a>) -> <a href="./src/orb/types/customers/credits/ledger_list_by_external_id_response.py">SyncPage[LedgerListByExternalIDResponse]</a></code>

### TopUps

Types:

```python
from orb.types.customers.credits import (
    TopUpInvoiceSettings,
    TopUpCreateResponse,
    TopUpListResponse,
    TopUpCreateByExternalIDResponse,
    TopUpListByExternalIDResponse,
)
```

Methods:

- <code title="post /customers/{customer_id}/credits/top_ups">client.customers.credits.top_ups.<a href="./src/orb/resources/customers/credits/top_ups.py">create</a>(customer_id, \*\*<a href="src/orb/types/customers/credits/top_up_create_params.py">params</a>) -> <a href="./src/orb/types/customers/credits/top_up_create_response.py">TopUpCreateResponse</a></code>
- <code title="get /customers/{customer_id}/credits/top_ups">client.customers.credits.top_ups.<a href="./src/orb/resources/customers/credits/top_ups.py">list</a>(customer_id, \*\*<a href="src/orb/types/customers/credits/top_up_list_params.py">params</a>) -> <a href="./src/orb/types/customers/credits/top_up_list_response.py">SyncPage[TopUpListResponse]</a></code>
- <code title="delete /customers/{customer_id}/credits/top_ups/{top_up_id}">client.customers.credits.top_ups.<a href="./src/orb/resources/customers/credits/top_ups.py">delete</a>(top_up_id, \*, customer_id) -> None</code>
- <code title="post /customers/external_customer_id/{external_customer_id}/credits/top_ups">client.customers.credits.top_ups.<a href="./src/orb/resources/customers/credits/top_ups.py">create_by_external_id</a>(external_customer_id, \*\*<a href="src/orb/types/customers/credits/top_up_create_by_external_id_params.py">params</a>) -> <a href="./src/orb/types/customers/credits/top_up_create_by_external_id_response.py">TopUpCreateByExternalIDResponse</a></code>
- <code title="delete /customers/external_customer_id/{external_customer_id}/credits/top_ups/{top_up_id}">client.customers.credits.top_ups.<a href="./src/orb/resources/customers/credits/top_ups.py">delete_by_external_id</a>(top_up_id, \*, external_customer_id) -> None</code>
- <code title="get /customers/external_customer_id/{external_customer_id}/credits/top_ups">client.customers.credits.top_ups.<a href="./src/orb/resources/customers/credits/top_ups.py">list_by_external_id</a>(external_customer_id, \*\*<a href="src/orb/types/customers/credits/top_up_list_by_external_id_params.py">params</a>) -> <a href="./src/orb/types/customers/credits/top_up_list_by_external_id_response.py">SyncPage[TopUpListByExternalIDResponse]</a></code>

## BalanceTransactions

Types:

```python
from orb.types.customers import BalanceTransactionCreateResponse, BalanceTransactionListResponse
```

Methods:

- <code title="post /customers/{customer_id}/balance_transactions">client.customers.balance_transactions.<a href="./src/orb/resources/customers/balance_transactions.py">create</a>(customer_id, \*\*<a href="src/orb/types/customers/balance_transaction_create_params.py">params</a>) -> <a href="./src/orb/types/customers/balance_transaction_create_response.py">BalanceTransactionCreateResponse</a></code>
- <code title="get /customers/{customer_id}/balance_transactions">client.customers.balance_transactions.<a href="./src/orb/resources/customers/balance_transactions.py">list</a>(customer_id, \*\*<a href="src/orb/types/customers/balance_transaction_list_params.py">params</a>) -> <a href="./src/orb/types/customers/balance_transaction_list_response.py">SyncPage[BalanceTransactionListResponse]</a></code>

## PaymentGatewayConnections

Types:

```python
from orb.types.customers import (
    CustomerPaymentGatewayConnection,
    PaymentGatewayConnectionListResponse,
    PaymentGatewayConnectionListByExternalIDResponse,
)
```

Methods:

- <code title="post /customers/{customer_id}/payment_gateway_connections">client.customers.payment_gateway_connections.<a href="./src/orb/resources/customers/payment_gateway_connections.py">create</a>(customer_id, \*\*<a href="src/orb/types/customers/payment_gateway_connection_create_params.py">params</a>) -> <a href="./src/orb/types/customers/customer_payment_gateway_connection.py">CustomerPaymentGatewayConnection</a></code>
- <code title="put /customers/{customer_id}/payment_gateway_connections/{payment_gateway_connection_id}">client.customers.payment_gateway_connections.<a href="./src/orb/resources/customers/payment_gateway_connections.py">update</a>(payment_gateway_connection_id, \*, customer_id, \*\*<a href="src/orb/types/customers/payment_gateway_connection_update_params.py">params</a>) -> <a href="./src/orb/types/customers/customer_payment_gateway_connection.py">CustomerPaymentGatewayConnection</a></code>
- <code title="get /customers/{customer_id}/payment_gateway_connections">client.customers.payment_gateway_connections.<a href="./src/orb/resources/customers/payment_gateway_connections.py">list</a>(customer_id, \*\*<a href="src/orb/types/customers/payment_gateway_connection_list_params.py">params</a>) -> <a href="./src/orb/types/customers/payment_gateway_connection_list_response.py">PaymentGatewayConnectionListResponse</a></code>
- <code title="delete /customers/{customer_id}/payment_gateway_connections/{payment_gateway_connection_id}">client.customers.payment_gateway_connections.<a href="./src/orb/resources/customers/payment_gateway_connections.py">delete</a>(payment_gateway_connection_id, \*, customer_id) -> <a href="./src/orb/types/customers/customer_payment_gateway_connection.py">CustomerPaymentGatewayConnection</a></code>
- <code title="post /customers/external_customer_id/{external_customer_id}/payment_gateway_connections">client.customers.payment_gateway_connections.<a href="./src/orb/resources/customers/payment_gateway_connections.py">create_by_external_id</a>(external_customer_id, \*\*<a href="src/orb/types/customers/payment_gateway_connection_create_by_external_id_params.py">params</a>) -> <a href="./src/orb/types/customers/customer_payment_gateway_connection.py">CustomerPaymentGatewayConnection</a></code>
- <code title="delete /customers/external_customer_id/{external_customer_id}/payment_gateway_connections/{payment_gateway_connection_id}">client.customers.payment_gateway_connections.<a href="./src/orb/resources/customers/payment_gateway_connections.py">delete_by_external_id</a>(payment_gateway_connection_id, \*, external_customer_id) -> <a href="./src/orb/types/customers/customer_payment_gateway_connection.py">CustomerPaymentGatewayConnection</a></code>
- <code title="get /customers/external_customer_id/{external_customer_id}/payment_gateway_connections">client.customers.payment_gateway_connections.<a href="./src/orb/resources/customers/payment_gateway_connections.py">list_by_external_id</a>(external_customer_id, \*\*<a href="src/orb/types/customers/payment_gateway_connection_list_by_external_id_params.py">params</a>) -> <a href="./src/orb/types/customers/payment_gateway_connection_list_by_external_id_response.py">PaymentGatewayConnectionListByExternalIDResponse</a></code>
- <code title="put /customers/external_customer_id/{external_customer_id}/payment_gateway_connections/{payment_gateway_connection_id}">client.customers.payment_gateway_connections.<a href="./src/orb/resources/customers/payment_gateway_connections.py">update_by_external_id</a>(payment_gateway_connection_id, \*, external_customer_id, \*\*<a href="src/orb/types/customers/payment_gateway_connection_update_by_external_id_params.py">params</a>) -> <a href="./src/orb/types/customers/customer_payment_gateway_connection.py">CustomerPaymentGatewayConnection</a></code>

# Events

Types:

```python
from orb.types import (
    EventUpdateResponse,
    EventDeprecateResponse,
    EventIngestResponse,
    EventSearchResponse,
)
```

Methods:

- <code title="put /events/{event_id}">client.events.<a href="./src/orb/resources/events/events.py">update</a>(event_id, \*\*<a href="src/orb/types/event_update_params.py">params</a>) -> <a href="./src/orb/types/event_update_response.py">EventUpdateResponse</a></code>
- <code title="put /events/{event_id}/deprecate">client.events.<a href="./src/orb/resources/events/events.py">deprecate</a>(event_id) -> <a href="./src/orb/types/event_deprecate_response.py">EventDeprecateResponse</a></code>
- <code title="post /ingest">client.events.<a href="./src/orb/resources/events/events.py">ingest</a>(\*\*<a href="src/orb/types/event_ingest_params.py">params</a>) -> <a href="./src/orb/types/event_ingest_response.py">EventIngestResponse</a></code>
- <code title="post /events/search">client.events.<a href="./src/orb/resources/events/events.py">search</a>(\*\*<a href="src/orb/types/event_search_params.py">params</a>) -> <a href="./src/orb/types/event_search_response.py">EventSearchResponse</a></code>

## Backfills

Types:

```python
from orb.types.events import (
    BackfillCreateResponse,
    BackfillListResponse,
    BackfillCloseResponse,
    BackfillFetchResponse,
    BackfillRevertResponse,
)
```

Methods:

- <code title="post /events/backfills">client.events.backfills.<a href="./src/orb/resources/events/backfills.py">create</a>(\*\*<a href="src/orb/types/events/backfill_create_params.py">params</a>) -> <a href="./src/orb/types/events/backfill_create_response.py">BackfillCreateResponse</a></code>
- <code title="get /events/backfills">client.events.backfills.<a href="./src/orb/resources/events/backfills.py">list</a>(\*\*<a href="src/orb/types/events/backfill_list_params.py">params</a>) -> <a href="./src/orb/types/events/backfill_list_response.py">SyncPage[BackfillListResponse]</a></code>
- <code title="post /events/backfills/{backfill_id}/close">client.events.backfills.<a href="./src/orb/resources/events/backfills.py">close</a>(backfill_id) -> <a href="./src/orb/types/events/backfill_close_response.py">BackfillCloseResponse</a></code>
- <code title="get /events/backfills/{backfill_id}">client.events.backfills.<a href="./src/orb/resources/events/backfills.py">fetch</a>(backfill_id) -> <a href="./src/orb/types/events/backfill_fetch_response.py">BackfillFetchResponse</a></code>
- <code title="post /events/backfills/{backfill_id}/revert">client.events.backfills.<a href="./src/orb/resources/events/backfills.py">revert</a>(backfill_id) -> <a href="./src/orb/types/events/backfill_revert_response.py">BackfillRevertResponse</a></code>

## Volume

Types:

```python
from orb.types.events import EventVolumes
```

Methods:

- <code title="get /events/volume">client.events.volume.<a href="./src/orb/resources/events/volume.py">list</a>(\*\*<a href="src/orb/types/events/volume_list_params.py">params</a>) -> <a href="./src/orb/types/events/event_volumes.py">EventVolumes</a></code>

# InvoiceLineItems

Types:

```python
from orb.types import InvoiceLineItemCreateResponse
```

Methods:

- <code title="post /invoice_line_items">client.invoice_line_items.<a href="./src/orb/resources/invoice_line_items.py">create</a>(\*\*<a href="src/orb/types/invoice_line_item_create_params.py">params</a>) -> <a href="./src/orb/types/invoice_line_item_create_response.py">InvoiceLineItemCreateResponse</a></code>

# Invoices

Types:

```python
from orb.types import (
    InvoiceStatusFilter,
    InvoiceFetchUpcomingResponse,
    InvoiceIssueSummaryResponse,
    InvoiceListSummaryResponse,
)
```

Methods:

- <code title="post /invoices">client.invoices.<a href="./src/orb/resources/invoices.py">create</a>(\*\*<a href="src/orb/types/invoice_create_params.py">params</a>) -> <a href="./src/orb/types/shared/invoice.py">Invoice</a></code>
- <code title="put /invoices/{invoice_id}">client.invoices.<a href="./src/orb/resources/invoices.py">update</a>(invoice_id, \*\*<a href="src/orb/types/invoice_update_params.py">params</a>) -> <a href="./src/orb/types/shared/invoice.py">Invoice</a></code>
- <code title="get /invoices">client.invoices.<a href="./src/orb/resources/invoices.py">list</a>(\*\*<a href="src/orb/types/invoice_list_params.py">params</a>) -> <a href="./src/orb/types/shared/invoice.py">SyncPage[Invoice]</a></code>
- <code title="delete /invoices/{invoice_id}/invoice_line_items/{line_item_id}">client.invoices.<a href="./src/orb/resources/invoices.py">delete_line_item</a>(line_item_id, \*, invoice_id) -> None</code>
- <code title="get /invoices/{invoice_id}">client.invoices.<a href="./src/orb/resources/invoices.py">fetch</a>(invoice_id, \*\*<a href="src/orb/types/invoice_fetch_params.py">params</a>) -> <a href="./src/orb/types/shared/invoice.py">Invoice</a></code>
- <code title="get /invoices/upcoming">client.invoices.<a href="./src/orb/resources/invoices.py">fetch_upcoming</a>(\*\*<a href="src/orb/types/invoice_fetch_upcoming_params.py">params</a>) -> <a href="./src/orb/types/invoice_fetch_upcoming_response.py">InvoiceFetchUpcomingResponse</a></code>
- <code title="post /invoices/{invoice_id}/issue">client.invoices.<a href="./src/orb/resources/invoices.py">issue</a>(invoice_id, \*\*<a href="src/orb/types/invoice_issue_params.py">params</a>) -> <a href="./src/orb/types/shared/invoice.py">Invoice</a></code>
- <code title="post /invoices/summary/{invoice_id}/issue">client.invoices.<a href="./src/orb/resources/invoices.py">issue_summary</a>(invoice_id, \*\*<a href="src/orb/types/invoice_issue_summary_params.py">params</a>) -> <a href="./src/orb/types/invoice_issue_summary_response.py">InvoiceIssueSummaryResponse</a></code>
- <code title="get /invoices/summary">client.invoices.<a href="./src/orb/resources/invoices.py">list_summary</a>(\*\*<a href="src/orb/types/invoice_list_summary_params.py">params</a>) -> <a href="./src/orb/types/invoice_list_summary_response.py">SyncPage[InvoiceListSummaryResponse]</a></code>
- <code title="post /invoices/{invoice_id}/mark_paid">client.invoices.<a href="./src/orb/resources/invoices.py">mark_paid</a>(invoice_id, \*\*<a href="src/orb/types/invoice_mark_paid_params.py">params</a>) -> <a href="./src/orb/types/shared/invoice.py">Invoice</a></code>
- <code title="post /invoices/{invoice_id}/pay">client.invoices.<a href="./src/orb/resources/invoices.py">pay</a>(invoice_id, \*\*<a href="src/orb/types/invoice_pay_params.py">params</a>) -> <a href="./src/orb/types/shared/invoice.py">Invoice</a></code>
- <code title="post /invoices/{invoice_id}/regenerate_invoice_pdf">client.invoices.<a href="./src/orb/resources/invoices.py">regenerate_invoice_pdf</a>(invoice_id) -> <a href="./src/orb/types/shared/invoice.py">Invoice</a></code>
- <code title="post /invoices/{invoice_id}/regenerate_receipt_pdf">client.invoices.<a href="./src/orb/resources/invoices.py">regenerate_receipt_pdf</a>(invoice_id) -> <a href="./src/orb/types/shared/invoice.py">Invoice</a></code>
- <code title="post /invoices/{invoice_id}/reset_hosted_invoice_url">client.invoices.<a href="./src/orb/resources/invoices.py">reset_hosted_invoice_url</a>(invoice_id) -> <a href="./src/orb/types/shared/invoice.py">Invoice</a></code>
- <code title="post /invoices/{invoice_id}/void">client.invoices.<a href="./src/orb/resources/invoices.py">void</a>(invoice_id) -> <a href="./src/orb/types/shared/invoice.py">Invoice</a></code>

# Items

Types:

```python
from orb.types import Item
```

Methods:

- <code title="post /items">client.items.<a href="./src/orb/resources/items.py">create</a>(\*\*<a href="src/orb/types/item_create_params.py">params</a>) -> <a href="./src/orb/types/item.py">Item</a></code>
- <code title="put /items/{item_id}">client.items.<a href="./src/orb/resources/items.py">update</a>(item_id, \*\*<a href="src/orb/types/item_update_params.py">params</a>) -> <a href="./src/orb/types/item.py">Item</a></code>
- <code title="get /items">client.items.<a href="./src/orb/resources/items.py">list</a>(\*\*<a href="src/orb/types/item_list_params.py">params</a>) -> <a href="./src/orb/types/item.py">SyncPage[Item]</a></code>
- <code title="post /items/{item_id}/archive">client.items.<a href="./src/orb/resources/items.py">archive</a>(item_id) -> <a href="./src/orb/types/item.py">Item</a></code>
- <code title="get /items/{item_id}">client.items.<a href="./src/orb/resources/items.py">fetch</a>(item_id) -> <a href="./src/orb/types/item.py">Item</a></code>

# WebhookEndpoints

Types:

```python
from orb.types import WebhookEndpoint, WebhookEndpointWithSecret
```

Methods:

- <code title="post /webhook_endpoints">client.webhook_endpoints.<a href="./src/orb/resources/webhook_endpoints.py">create</a>(\*\*<a href="src/orb/types/webhook_endpoint_create_params.py">params</a>) -> <a href="./src/orb/types/webhook_endpoint_with_secret.py">WebhookEndpointWithSecret</a></code>
- <code title="get /webhook_endpoints/{webhook_endpoint_id}">client.webhook_endpoints.<a href="./src/orb/resources/webhook_endpoints.py">retrieve</a>(webhook_endpoint_id) -> <a href="./src/orb/types/webhook_endpoint.py">WebhookEndpoint</a></code>
- <code title="put /webhook_endpoints/{webhook_endpoint_id}">client.webhook_endpoints.<a href="./src/orb/resources/webhook_endpoints.py">update</a>(webhook_endpoint_id, \*\*<a href="src/orb/types/webhook_endpoint_update_params.py">params</a>) -> <a href="./src/orb/types/webhook_endpoint.py">WebhookEndpoint</a></code>
- <code title="get /webhook_endpoints">client.webhook_endpoints.<a href="./src/orb/resources/webhook_endpoints.py">list</a>(\*\*<a href="src/orb/types/webhook_endpoint_list_params.py">params</a>) -> <a href="./src/orb/types/webhook_endpoint.py">SyncPage[WebhookEndpoint]</a></code>
- <code title="delete /webhook_endpoints/{webhook_endpoint_id}">client.webhook_endpoints.<a href="./src/orb/resources/webhook_endpoints.py">delete</a>(webhook_endpoint_id) -> None</code>
- <code title="post /webhook_endpoints/{webhook_endpoint_id}/disable">client.webhook_endpoints.<a href="./src/orb/resources/webhook_endpoints.py">disable</a>(webhook_endpoint_id) -> <a href="./src/orb/types/webhook_endpoint.py">WebhookEndpoint</a></code>
- <code title="post /webhook_endpoints/{webhook_endpoint_id}/enable">client.webhook_endpoints.<a href="./src/orb/resources/webhook_endpoints.py">enable</a>(webhook_endpoint_id) -> <a href="./src/orb/types/webhook_endpoint.py">WebhookEndpoint</a></code>

# Metrics

Types:

```python
from orb.types import BillableMetric
```

Methods:

- <code title="post /metrics">client.metrics.<a href="./src/orb/resources/metrics.py">create</a>(\*\*<a href="src/orb/types/metric_create_params.py">params</a>) -> <a href="./src/orb/types/billable_metric.py">BillableMetric</a></code>
- <code title="put /metrics/{metric_id}">client.metrics.<a href="./src/orb/resources/metrics.py">update</a>(metric_id, \*\*<a href="src/orb/types/metric_update_params.py">params</a>) -> <a href="./src/orb/types/billable_metric.py">BillableMetric</a></code>
- <code title="get /metrics">client.metrics.<a href="./src/orb/resources/metrics.py">list</a>(\*\*<a href="src/orb/types/metric_list_params.py">params</a>) -> <a href="./src/orb/types/billable_metric.py">SyncPage[BillableMetric]</a></code>
- <code title="post /metrics/{metric_id}/archive">client.metrics.<a href="./src/orb/resources/metrics.py">archive</a>(metric_id) -> <a href="./src/orb/types/billable_metric.py">BillableMetric</a></code>
- <code title="get /metrics/{metric_id}">client.metrics.<a href="./src/orb/resources/metrics.py">fetch</a>(metric_id) -> <a href="./src/orb/types/billable_metric.py">BillableMetric</a></code>
- <code title="post /metrics/{metric_id}/publish">client.metrics.<a href="./src/orb/resources/metrics.py">publish</a>(metric_id) -> <a href="./src/orb/types/billable_metric.py">BillableMetric</a></code>
- <code title="post /metrics/{metric_id}/unarchive">client.metrics.<a href="./src/orb/resources/metrics.py">unarchive</a>(metric_id) -> <a href="./src/orb/types/billable_metric.py">BillableMetric</a></code>

# Plans

Types:

```python
from orb.types import Plan, PlanVersion, PlanVersionPhase
```

Methods:

- <code title="post /plans">client.plans.<a href="./src/orb/resources/plans/plans.py">create</a>(\*\*<a href="src/orb/types/plan_create_params.py">params</a>) -> <a href="./src/orb/types/plan.py">Plan</a></code>
- <code title="put /plans/{plan_id}">client.plans.<a href="./src/orb/resources/plans/plans.py">update</a>(plan_id, \*\*<a href="src/orb/types/plan_update_params.py">params</a>) -> <a href="./src/orb/types/plan.py">Plan</a></code>
- <code title="get /plans">client.plans.<a href="./src/orb/resources/plans/plans.py">list</a>(\*\*<a href="src/orb/types/plan_list_params.py">params</a>) -> <a href="./src/orb/types/plan.py">SyncPage[Plan]</a></code>
- <code title="post /plans/{plan_id}/versions">client.plans.<a href="./src/orb/resources/plans/plans.py">create_plan_version</a>(plan_id, \*\*<a href="src/orb/types/plan_create_plan_version_params.py">params</a>) -> <a href="./src/orb/types/plan_version.py">PlanVersion</a></code>
- <code title="get /plans/{plan_id}">client.plans.<a href="./src/orb/resources/plans/plans.py">fetch</a>(plan_id) -> <a href="./src/orb/types/plan.py">Plan</a></code>
- <code title="get /plans/{plan_id}/versions/{version}">client.plans.<a href="./src/orb/resources/plans/plans.py">fetch_plan_version</a>(version, \*, plan_id) -> <a href="./src/orb/types/plan_version.py">PlanVersion</a></code>
- <code title="post /plans/{plan_id}/set_default_version">client.plans.<a href="./src/orb/resources/plans/plans.py">set_default_plan_version</a>(plan_id, \*\*<a href="src/orb/types/plan_set_default_plan_version_params.py">params</a>) -> <a href="./src/orb/types/plan.py">Plan</a></code>

## ExternalPlanID

Methods:

- <code title="put /plans/external_plan_id/{external_plan_id}">client.plans.external_plan_id.<a href="./src/orb/resources/plans/external_plan_id/external_plan_id.py">update</a>(other_external_plan_id, \*\*<a href="src/orb/types/plans/external_plan_id_update_params.py">params</a>) -> <a href="./src/orb/types/plan.py">Plan</a></code>
- <code title="post /plans/external_plan_id/{external_plan_id}/versions">client.plans.external_plan_id.<a href="./src/orb/resources/plans/external_plan_id/external_plan_id.py">create_plan_version</a>(external_plan_id, \*\*<a href="src/orb/types/plans/external_plan_id_create_plan_version_params.py">params</a>) -> <a href="./src/orb/types/plan_version.py">PlanVersion</a></code>
- <code title="get /plans/external_plan_id/{external_plan_id}">client.plans.external_plan_id.<a href="./src/orb/resources/plans/external_plan_id/external_plan_id.py">fetch</a>(external_plan_id) -> <a href="./src/orb/types/plan.py">Plan</a></code>
- <code title="get /plans/external_plan_id/{external_plan_id}/versions/{version}">client.plans.external_plan_id.<a href="./src/orb/resources/plans/external_plan_id/external_plan_id.py">fetch_plan_version</a>(version, \*, external_plan_id) -> <a href="./src/orb/types/plan_version.py">PlanVersion</a></code>
- <code title="post /plans/external_plan_id/{external_plan_id}/set_default_version">client.plans.external_plan_id.<a href="./src/orb/resources/plans/external_plan_id/external_plan_id.py">set_default_plan_version</a>(external_plan_id, \*\*<a href="src/orb/types/plans/external_plan_id_set_default_plan_version_params.py">params</a>) -> <a href="./src/orb/types/plan.py">Plan</a></code>

### Draft

Methods:

- <code title="delete /plans/external_plan_id/{external_plan_id}/draft">client.plans.external_plan_id.draft.<a href="./src/orb/resources/plans/external_plan_id/draft.py">discard</a>(external_plan_id) -> None</code>
- <code title="get /plans/external_plan_id/{external_plan_id}/draft">client.plans.external_plan_id.draft.<a href="./src/orb/resources/plans/external_plan_id/draft.py">fetch</a>(external_plan_id) -> <a href="./src/orb/types/plans/plan_version_draft.py">PlanVersionDraft</a></code>
- <code title="post /plans/external_plan_id/{external_plan_id}/draft/publish">client.plans.external_plan_id.draft.<a href="./src/orb/resources/plans/external_plan_id/draft.py">publish</a>(external_plan_id, \*\*<a href="src/orb/types/plans/external_plan_id/draft_publish_params.py">params</a>) -> <a href="./src/orb/types/plan_version.py">PlanVersion</a></code>
- <code title="put /plans/external_plan_id/{external_plan_id}/draft">client.plans.external_plan_id.draft.<a href="./src/orb/resources/plans/external_plan_id/draft.py">save</a>(external_plan_id, \*\*<a href="src/orb/types/plans/external_plan_id/draft_save_params.py">params</a>) -> <a href="./src/orb/types/plans/plan_version_draft.py">PlanVersionDraft</a></code>

## Draft

Types:

```python
from orb.types.plans import PlanVersionDraft
```

Methods:

- <code title="delete /plans/{plan_id}/draft">client.plans.draft.<a href="./src/orb/resources/plans/draft.py">discard</a>(plan_id) -> None</code>
- <code title="get /plans/{plan_id}/draft">client.plans.draft.<a href="./src/orb/resources/plans/draft.py">fetch</a>(plan_id) -> <a href="./src/orb/types/plans/plan_version_draft.py">PlanVersionDraft</a></code>
- <code title="post /plans/{plan_id}/draft/publish">client.plans.draft.<a href="./src/orb/resources/plans/draft.py">publish</a>(plan_id, \*\*<a href="src/orb/types/plans/draft_publish_params.py">params</a>) -> <a href="./src/orb/types/plan_version.py">PlanVersion</a></code>
- <code title="put /plans/{plan_id}/draft">client.plans.draft.<a href="./src/orb/resources/plans/draft.py">save</a>(plan_id, \*\*<a href="src/orb/types/plans/draft_save_params.py">params</a>) -> <a href="./src/orb/types/plans/plan_version_draft.py">PlanVersionDraft</a></code>

## Migrations

Types:

```python
from orb.types.plans import (
    MigrationRetrieveResponse,
    MigrationListResponse,
    MigrationCancelResponse,
)
```

Methods:

- <code title="get /plans/{plan_id}/migrations/{migration_id}">client.plans.migrations.<a href="./src/orb/resources/plans/migrations.py">retrieve</a>(migration_id, \*, plan_id) -> <a href="./src/orb/types/plans/migration_retrieve_response.py">MigrationRetrieveResponse</a></code>
- <code title="get /plans/{plan_id}/migrations">client.plans.migrations.<a href="./src/orb/resources/plans/migrations.py">list</a>(plan_id, \*\*<a href="src/orb/types/plans/migration_list_params.py">params</a>) -> <a href="./src/orb/types/plans/migration_list_response.py">SyncPage[MigrationListResponse]</a></code>
- <code title="post /plans/{plan_id}/migrations/{migration_id}/cancel">client.plans.migrations.<a href="./src/orb/resources/plans/migrations.py">cancel</a>(migration_id, \*, plan_id) -> <a href="./src/orb/types/plans/migration_cancel_response.py">MigrationCancelResponse</a></code>

# Migrations

Types:

```python
from orb.types import (
    MigrationSubscription,
    MigrationCreateResponse,
    MigrationRetrieveResponse,
    MigrationListResponse,
    MigrationCancelResponse,
)
```

Methods:

- <code title="post /migrations">client.migrations.<a href="./src/orb/resources/migrations/migrations.py">create</a>(\*\*<a href="src/orb/types/migration_create_params.py">params</a>) -> <a href="./src/orb/types/migration_create_response.py">MigrationCreateResponse</a></code>
- <code title="get /migrations/{migration_id}">client.migrations.<a href="./src/orb/resources/migrations/migrations.py">retrieve</a>(migration_id) -> <a href="./src/orb/types/migration_retrieve_response.py">MigrationRetrieveResponse</a></code>
- <code title="get /migrations">client.migrations.<a href="./src/orb/resources/migrations/migrations.py">list</a>(\*\*<a href="src/orb/types/migration_list_params.py">params</a>) -> <a href="./src/orb/types/migration_list_response.py">SyncPage[MigrationListResponse]</a></code>
- <code title="post /migrations/{migration_id}/cancel">client.migrations.<a href="./src/orb/resources/migrations/migrations.py">cancel</a>(migration_id) -> <a href="./src/orb/types/migration_cancel_response.py">MigrationCancelResponse</a></code>

## Subscriptions

Methods:

- <code title="get /migrations/{migration_id}/subscriptions">client.migrations.subscriptions.<a href="./src/orb/resources/migrations/subscriptions.py">list</a>(migration_id, \*\*<a href="src/orb/types/migrations/subscription_list_params.py">params</a>) -> <a href="./src/orb/types/migration_subscription.py">SyncPage[MigrationSubscription]</a></code>

# Prices

Types:

```python
from orb.types import (
    EvaluatePriceGroup,
    PriceEvaluateResponse,
    PriceEvaluateMultipleResponse,
    PriceEvaluatePreviewEventsResponse,
)
```

Methods:

- <code title="post /prices">client.prices.<a href="./src/orb/resources/prices/prices.py">create</a>(\*\*<a href="src/orb/types/price_create_params.py">params</a>) -> <a href="./src/orb/types/shared/price.py">Price</a></code>
- <code title="put /prices/{price_id}">client.prices.<a href="./src/orb/resources/prices/prices.py">update</a>(price_id, \*\*<a href="src/orb/types/price_update_params.py">params</a>) -> <a href="./src/orb/types/shared/price.py">Price</a></code>
- <code title="get /prices">client.prices.<a href="./src/orb/resources/prices/prices.py">list</a>(\*\*<a href="src/orb/types/price_list_params.py">params</a>) -> <a href="./src/orb/types/shared/price.py">SyncPage[Price]</a></code>
- <code title="post /prices/{price_id}/evaluate">client.prices.<a href="./src/orb/resources/prices/prices.py">evaluate</a>(price_id, \*\*<a href="src/orb/types/price_evaluate_params.py">params</a>) -> <a href="./src/orb/types/price_evaluate_response.py">PriceEvaluateResponse</a></code>
- <code title="post /prices/evaluate">client.prices.<a href="./src/orb/resources/prices/prices.py">evaluate_multiple</a>(\*\*<a href="src/orb/types/price_evaluate_multiple_params.py">params</a>) -> <a href="./src/orb/types/price_evaluate_multiple_response.py">PriceEvaluateMultipleResponse</a></code>
- <code title="post /prices/evaluate_preview_events">client.prices.<a href="./src/orb/resources/prices/prices.py">evaluate_preview_events</a>(\*\*<a href="src/orb/types/price_evaluate_preview_events_params.py">params</a>) -> <a href="./src/orb/types/price_evaluate_preview_events_response.py">PriceEvaluatePreviewEventsResponse</a></code>
- <code title="get /prices/{price_id}">client.prices.<a href="./src/orb/resources/prices/prices.py">fetch</a>(price_id) -> <a href="./src/orb/types/shared/price.py">Price</a></code>

## ExternalPriceID

Methods:

- <code title="put /prices/external_price_id/{external_price_id}">client.prices.external_price_id.<a href="./src/orb/resources/prices/external_price_id.py">update</a>(external_price_id, \*\*<a href="src/orb/types/prices/external_price_id_update_params.py">params</a>) -> <a href="./src/orb/types/shared/price.py">Price</a></code>
- <code title="get /prices/external_price_id/{external_price_id}">client.prices.external_price_id.<a href="./src/orb/resources/prices/external_price_id.py">fetch</a>(external_price_id) -> <a href="./src/orb/types/shared/price.py">Price</a></code>

# Subscriptions

Types:

```python
from orb.types import (
    DiscountOverride,
    NewSubscriptionBulkPrice,
    NewSubscriptionBulkWithProrationPrice,
    NewSubscriptionCumulativeGroupedBulkPrice,
    NewSubscriptionGroupedAllocationPrice,
    NewSubscriptionGroupedTieredPackagePrice,
    NewSubscriptionGroupedTieredPrice,
    NewSubscriptionGroupedWithMeteredMinimumPrice,
    NewSubscriptionGroupedWithProratedMinimumPrice,
    NewSubscriptionMatrixPrice,
    NewSubscriptionMatrixWithAllocationPrice,
    NewSubscriptionMatrixWithDisplayNamePrice,
    NewSubscriptionMaxGroupTieredPackagePrice,
    NewSubscriptionMinimumCompositePrice,
    NewSubscriptionPackagePrice,
    NewSubscriptionPackageWithAllocationPrice,
    NewSubscriptionScalableMatrixWithTieredPricingPrice,
    NewSubscriptionScalableMatrixWithUnitPricingPrice,
    NewSubscriptionThresholdTotalAmountPrice,
    NewSubscriptionTieredPackagePrice,
    NewSubscriptionTieredPackageWithMinimumPrice,
    NewSubscriptionTieredPrice,
    NewSubscriptionTieredWithMinimumPrice,
    NewSubscriptionUnitPrice,
    NewSubscriptionUnitWithPercentPrice,
    NewSubscriptionUnitWithProrationPrice,
    Subscription,
    SubscriptionStatusFilter,
    SubscriptionUsage,
    Subscriptions,
    SubscriptionFetchCostsResponse,
    SubscriptionFetchScheduleResponse,
    SubscriptionListSummaryResponse,
)
```

Methods:

- <code title="post /subscriptions">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">create</a>(\*\*<a href="src/orb/types/subscription_create_params.py">params</a>) -> <a href="./src/orb/types/mutated_subscription.py">MutatedSubscription</a></code>
- <code title="put /subscriptions/{subscription_id}">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">update</a>(subscription_id, \*\*<a href="src/orb/types/subscription_update_params.py">params</a>) -> <a href="./src/orb/types/subscription.py">Subscription</a></code>
- <code title="get /subscriptions">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">list</a>(\*\*<a href="src/orb/types/subscription_list_params.py">params</a>) -> <a href="./src/orb/types/subscription.py">SyncPage[Subscription]</a></code>
- <code title="post /subscriptions/{subscription_id}/cancel">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">cancel</a>(subscription_id, \*\*<a href="src/orb/types/subscription_cancel_params.py">params</a>) -> <a href="./src/orb/types/mutated_subscription.py">MutatedSubscription</a></code>
- <code title="get /subscriptions/{subscription_id}">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">fetch</a>(subscription_id) -> <a href="./src/orb/types/subscription.py">Subscription</a></code>
- <code title="get /subscriptions/{subscription_id}/costs">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">fetch_costs</a>(subscription_id, \*\*<a href="src/orb/types/subscription_fetch_costs_params.py">params</a>) -> <a href="./src/orb/types/subscription_fetch_costs_response.py">SubscriptionFetchCostsResponse</a></code>
- <code title="get /subscriptions/{subscription_id}/schedule">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">fetch_schedule</a>(subscription_id, \*\*<a href="src/orb/types/subscription_fetch_schedule_params.py">params</a>) -> <a href="./src/orb/types/subscription_fetch_schedule_response.py">SyncPage[SubscriptionFetchScheduleResponse]</a></code>
- <code title="get /subscriptions/{subscription_id}/usage">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">fetch_usage</a>(subscription_id, \*\*<a href="src/orb/types/subscription_fetch_usage_params.py">params</a>) -> <a href="./src/orb/types/subscription_usage.py">SubscriptionUsage</a></code>
- <code title="get /subscriptions/summary">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">list_summary</a>(\*\*<a href="src/orb/types/subscription_list_summary_params.py">params</a>) -> <a href="./src/orb/types/subscription_list_summary_response.py">SyncPage[SubscriptionListSummaryResponse]</a></code>
- <code title="post /subscriptions/{subscription_id}/price_intervals">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">price_intervals</a>(subscription_id, \*\*<a href="src/orb/types/subscription_price_intervals_params.py">params</a>) -> <a href="./src/orb/types/mutated_subscription.py">MutatedSubscription</a></code>
- <code title="post /subscriptions/{subscription_id}/redeem_coupon">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">redeem_coupon</a>(subscription_id, \*\*<a href="src/orb/types/subscription_redeem_coupon_params.py">params</a>) -> <a href="./src/orb/types/mutated_subscription.py">MutatedSubscription</a></code>
- <code title="post /subscriptions/{subscription_id}/schedule_plan_change">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">schedule_plan_change</a>(subscription_id, \*\*<a href="src/orb/types/subscription_schedule_plan_change_params.py">params</a>) -> <a href="./src/orb/types/mutated_subscription.py">MutatedSubscription</a></code>
- <code title="post /subscriptions/{subscription_id}/trigger_phase">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">trigger_phase</a>(subscription_id, \*\*<a href="src/orb/types/subscription_trigger_phase_params.py">params</a>) -> <a href="./src/orb/types/mutated_subscription.py">MutatedSubscription</a></code>
- <code title="post /subscriptions/{subscription_id}/unschedule_cancellation">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">unschedule_cancellation</a>(subscription_id) -> <a href="./src/orb/types/mutated_subscription.py">MutatedSubscription</a></code>
- <code title="post /subscriptions/{subscription_id}/unschedule_fixed_fee_quantity_updates">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">unschedule_fixed_fee_quantity_updates</a>(subscription_id, \*\*<a href="src/orb/types/subscription_unschedule_fixed_fee_quantity_updates_params.py">params</a>) -> <a href="./src/orb/types/mutated_subscription.py">MutatedSubscription</a></code>
- <code title="post /subscriptions/{subscription_id}/unschedule_pending_plan_changes">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">unschedule_pending_plan_changes</a>(subscription_id) -> <a href="./src/orb/types/mutated_subscription.py">MutatedSubscription</a></code>
- <code title="post /subscriptions/{subscription_id}/update_fixed_fee_quantity">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">update_fixed_fee_quantity</a>(subscription_id, \*\*<a href="src/orb/types/subscription_update_fixed_fee_quantity_params.py">params</a>) -> <a href="./src/orb/types/mutated_subscription.py">MutatedSubscription</a></code>
- <code title="post /subscriptions/{subscription_id}/update_trial">client.subscriptions.<a href="./src/orb/resources/subscriptions.py">update_trial</a>(subscription_id, \*\*<a href="src/orb/types/subscription_update_trial_params.py">params</a>) -> <a href="./src/orb/types/mutated_subscription.py">MutatedSubscription</a></code>

# Webhooks

Methods:

- <code>client.webhooks.<a href="./src/orb/resources/webhooks.py">unwrap</a>(\*args) -> object</code>
- <code>client.webhooks.<a href="./src/orb/resources/webhooks.py">verify_signature</a>(\*args) -> None</code>

# Alerts

Types:

```python
from orb.types import Alert, Threshold
```

Methods:

- <code title="get /alerts/{alert_id}">client.alerts.<a href="./src/orb/resources/alerts.py">retrieve</a>(alert_id) -> <a href="./src/orb/types/alert.py">Alert</a></code>
- <code title="put /alerts/{alert_configuration_id}">client.alerts.<a href="./src/orb/resources/alerts.py">update</a>(alert_configuration_id, \*\*<a href="src/orb/types/alert_update_params.py">params</a>) -> <a href="./src/orb/types/alert.py">Alert</a></code>
- <code title="get /alerts">client.alerts.<a href="./src/orb/resources/alerts.py">list</a>(\*\*<a href="src/orb/types/alert_list_params.py">params</a>) -> <a href="./src/orb/types/alert.py">SyncPage[Alert]</a></code>
- <code title="delete /alerts/{alert_configuration_id}">client.alerts.<a href="./src/orb/resources/alerts.py">delete</a>(alert_configuration_id) -> None</code>
- <code title="post /alerts/customer_id/{customer_id}">client.alerts.<a href="./src/orb/resources/alerts.py">create_for_customer</a>(customer_id, \*\*<a href="src/orb/types/alert_create_for_customer_params.py">params</a>) -> <a href="./src/orb/types/alert.py">Alert</a></code>
- <code title="post /alerts/external_customer_id/{external_customer_id}">client.alerts.<a href="./src/orb/resources/alerts.py">create_for_external_customer</a>(external_customer_id, \*\*<a href="src/orb/types/alert_create_for_external_customer_params.py">params</a>) -> <a href="./src/orb/types/alert.py">Alert</a></code>
- <code title="post /alerts/plan_id/{plan_id}">client.alerts.<a href="./src/orb/resources/alerts.py">create_for_plan</a>(plan_id, \*\*<a href="src/orb/types/alert_create_for_plan_params.py">params</a>) -> <a href="./src/orb/types/alert.py">Alert</a></code>
- <code title="post /alerts/subscription_id/{subscription_id}">client.alerts.<a href="./src/orb/resources/alerts.py">create_for_subscription</a>(subscription_id, \*\*<a href="src/orb/types/alert_create_for_subscription_params.py">params</a>) -> <a href="./src/orb/types/alert.py">Alert</a></code>
- <code title="post /alerts/{alert_configuration_id}/disable">client.alerts.<a href="./src/orb/resources/alerts.py">disable</a>(alert_configuration_id, \*\*<a href="src/orb/types/alert_disable_params.py">params</a>) -> <a href="./src/orb/types/alert.py">Alert</a></code>
- <code title="post /alerts/{alert_configuration_id}/enable">client.alerts.<a href="./src/orb/resources/alerts.py">enable</a>(alert_configuration_id, \*\*<a href="src/orb/types/alert_enable_params.py">params</a>) -> <a href="./src/orb/types/alert.py">Alert</a></code>

# DimensionalPriceGroups

Types:

```python
from orb.types import DimensionalPriceGroup, DimensionalPriceGroups
```

Methods:

- <code title="post /dimensional_price_groups">client.dimensional_price_groups.<a href="./src/orb/resources/dimensional_price_groups/dimensional_price_groups.py">create</a>(\*\*<a href="src/orb/types/dimensional_price_group_create_params.py">params</a>) -> <a href="./src/orb/types/dimensional_price_group.py">DimensionalPriceGroup</a></code>
- <code title="get /dimensional_price_groups/{dimensional_price_group_id}">client.dimensional_price_groups.<a href="./src/orb/resources/dimensional_price_groups/dimensional_price_groups.py">retrieve</a>(dimensional_price_group_id) -> <a href="./src/orb/types/dimensional_price_group.py">DimensionalPriceGroup</a></code>
- <code title="put /dimensional_price_groups/{dimensional_price_group_id}">client.dimensional_price_groups.<a href="./src/orb/resources/dimensional_price_groups/dimensional_price_groups.py">update</a>(dimensional_price_group_id, \*\*<a href="src/orb/types/dimensional_price_group_update_params.py">params</a>) -> <a href="./src/orb/types/dimensional_price_group.py">DimensionalPriceGroup</a></code>
- <code title="get /dimensional_price_groups">client.dimensional_price_groups.<a href="./src/orb/resources/dimensional_price_groups/dimensional_price_groups.py">list</a>(\*\*<a href="src/orb/types/dimensional_price_group_list_params.py">params</a>) -> <a href="./src/orb/types/dimensional_price_group.py">SyncPage[DimensionalPriceGroup]</a></code>

## ExternalDimensionalPriceGroupID

Methods:

- <code title="get /dimensional_price_groups/external_dimensional_price_group_id/{external_dimensional_price_group_id}">client.dimensional_price_groups.external_dimensional_price_group_id.<a href="./src/orb/resources/dimensional_price_groups/external_dimensional_price_group_id.py">retrieve</a>(external_dimensional_price_group_id) -> <a href="./src/orb/types/dimensional_price_group.py">DimensionalPriceGroup</a></code>
- <code title="put /dimensional_price_groups/external_dimensional_price_group_id/{external_dimensional_price_group_id}">client.dimensional_price_groups.external_dimensional_price_group_id.<a href="./src/orb/resources/dimensional_price_groups/external_dimensional_price_group_id.py">update</a>(path_external_dimensional_price_group_id, \*\*<a href="src/orb/types/dimensional_price_groups/external_dimensional_price_group_id_update_params.py">params</a>) -> <a href="./src/orb/types/dimensional_price_group.py">DimensionalPriceGroup</a></code>

## Prices

Types:

```python
from orb.types.dimensional_price_groups import PriceCreateResponse
```

Methods:

- <code title="post /dimensional_price_groups/{dimensional_price_group_id}/prices">client.dimensional_price_groups.prices.<a href="./src/orb/resources/dimensional_price_groups/prices.py">create</a>(dimensional_price_group_id, \*\*<a href="src/orb/types/dimensional_price_groups/price_create_params.py">params</a>) -> <a href="./src/orb/types/dimensional_price_groups/price_create_response.py">PriceCreateResponse</a></code>
- <code title="get /dimensional_price_groups/{dimensional_price_group_id}/prices">client.dimensional_price_groups.prices.<a href="./src/orb/resources/dimensional_price_groups/prices.py">list</a>(dimensional_price_group_id, \*\*<a href="src/orb/types/dimensional_price_groups/price_list_params.py">params</a>) -> <a href="./src/orb/types/shared/price.py">SyncPage[Price]</a></code>

# SubscriptionChanges

Types:

```python
from orb.types import (
    MutatedSubscription,
    SubscriptionChangeRetrieveResponse,
    SubscriptionChangeListResponse,
    SubscriptionChangeApplyResponse,
    SubscriptionChangeCancelResponse,
)
```

Methods:

- <code title="get /subscription_changes/{subscription_change_id}">client.subscription_changes.<a href="./src/orb/resources/subscription_changes.py">retrieve</a>(subscription_change_id) -> <a href="./src/orb/types/subscription_change_retrieve_response.py">SubscriptionChangeRetrieveResponse</a></code>
- <code title="get /subscription_changes">client.subscription_changes.<a href="./src/orb/resources/subscription_changes.py">list</a>(\*\*<a href="src/orb/types/subscription_change_list_params.py">params</a>) -> <a href="./src/orb/types/subscription_change_list_response.py">SyncPage[SubscriptionChangeListResponse]</a></code>
- <code title="post /subscription_changes/{subscription_change_id}/apply">client.subscription_changes.<a href="./src/orb/resources/subscription_changes.py">apply</a>(subscription_change_id, \*\*<a href="src/orb/types/subscription_change_apply_params.py">params</a>) -> <a href="./src/orb/types/subscription_change_apply_response.py">SubscriptionChangeApplyResponse</a></code>
- <code title="post /subscription_changes/{subscription_change_id}/cancel">client.subscription_changes.<a href="./src/orb/resources/subscription_changes.py">cancel</a>(subscription_change_id) -> <a href="./src/orb/types/subscription_change_cancel_response.py">SubscriptionChangeCancelResponse</a></code>

# CreditBlocks

Types:

```python
from orb.types import (
    CreditBlockRetrieveResponse,
    CreditBlockUpdateResponse,
    CreditBlockListInvoicesResponse,
)
```

Methods:

- <code title="get /credit_blocks/{block_id}">client.credit_blocks.<a href="./src/orb/resources/credit_blocks.py">retrieve</a>(block_id) -> <a href="./src/orb/types/credit_block_retrieve_response.py">CreditBlockRetrieveResponse</a></code>
- <code title="put /credit_blocks/{block_id}">client.credit_blocks.<a href="./src/orb/resources/credit_blocks.py">update</a>(block_id, \*\*<a href="src/orb/types/credit_block_update_params.py">params</a>) -> <a href="./src/orb/types/credit_block_update_response.py">CreditBlockUpdateResponse</a></code>
- <code title="delete /credit_blocks/{block_id}">client.credit_blocks.<a href="./src/orb/resources/credit_blocks.py">delete</a>(block_id) -> None</code>
- <code title="get /credit_blocks/{block_id}/invoices">client.credit_blocks.<a href="./src/orb/resources/credit_blocks.py">list_invoices</a>(block_id) -> <a href="./src/orb/types/credit_block_list_invoices_response.py">CreditBlockListInvoicesResponse</a></code>

# LicenseTypes

Types:

```python
from orb.types import (
    LicenseTypeCreateResponse,
    LicenseTypeRetrieveResponse,
    LicenseTypeListResponse,
)
```

Methods:

- <code title="post /license_types">client.license_types.<a href="./src/orb/resources/license_types.py">create</a>(\*\*<a href="src/orb/types/license_type_create_params.py">params</a>) -> <a href="./src/orb/types/license_type_create_response.py">LicenseTypeCreateResponse</a></code>
- <code title="get /license_types/{license_type_id}">client.license_types.<a href="./src/orb/resources/license_types.py">retrieve</a>(license_type_id) -> <a href="./src/orb/types/license_type_retrieve_response.py">LicenseTypeRetrieveResponse</a></code>
- <code title="get /license_types">client.license_types.<a href="./src/orb/resources/license_types.py">list</a>(\*\*<a href="src/orb/types/license_type_list_params.py">params</a>) -> <a href="./src/orb/types/license_type_list_response.py">SyncPage[LicenseTypeListResponse]</a></code>

# Licenses

Types:

```python
from orb.types import (
    LicenseCreateResponse,
    LicenseRetrieveResponse,
    LicenseListResponse,
    LicenseBulkSetStateResponse,
    LicenseDeactivateResponse,
    LicenseRetrieveByExternalIDResponse,
)
```

Methods:

- <code title="post /licenses">client.licenses.<a href="./src/orb/resources/licenses/licenses.py">create</a>(\*\*<a href="src/orb/types/license_create_params.py">params</a>) -> <a href="./src/orb/types/license_create_response.py">LicenseCreateResponse</a></code>
- <code title="get /licenses/{license_id}">client.licenses.<a href="./src/orb/resources/licenses/licenses.py">retrieve</a>(license_id) -> <a href="./src/orb/types/license_retrieve_response.py">LicenseRetrieveResponse</a></code>
- <code title="get /licenses">client.licenses.<a href="./src/orb/resources/licenses/licenses.py">list</a>(\*\*<a href="src/orb/types/license_list_params.py">params</a>) -> <a href="./src/orb/types/license_list_response.py">SyncPage[LicenseListResponse]</a></code>
- <code title="post /licenses/bulk">client.licenses.<a href="./src/orb/resources/licenses/licenses.py">bulk_set_state</a>(\*\*<a href="src/orb/types/license_bulk_set_state_params.py">params</a>) -> <a href="./src/orb/types/license_bulk_set_state_response.py">LicenseBulkSetStateResponse</a></code>
- <code title="post /licenses/{license_id}/deactivate">client.licenses.<a href="./src/orb/resources/licenses/licenses.py">deactivate</a>(license_id, \*\*<a href="src/orb/types/license_deactivate_params.py">params</a>) -> <a href="./src/orb/types/license_deactivate_response.py">LicenseDeactivateResponse</a></code>
- <code title="get /licenses/external_license_id/{external_license_id}">client.licenses.<a href="./src/orb/resources/licenses/licenses.py">retrieve_by_external_id</a>(external_license_id, \*\*<a href="src/orb/types/license_retrieve_by_external_id_params.py">params</a>) -> <a href="./src/orb/types/license_retrieve_by_external_id_response.py">LicenseRetrieveByExternalIDResponse</a></code>

## ExternalLicenses

Types:

```python
from orb.types.licenses import ExternalLicenseGetUsageResponse
```

Methods:

- <code title="get /licenses/external_licenses/{external_license_id}/usage">client.licenses.external_licenses.<a href="./src/orb/resources/licenses/external_licenses.py">get_usage</a>(external_license_id, \*\*<a href="src/orb/types/licenses/external_license_get_usage_params.py">params</a>) -> <a href="./src/orb/types/licenses/external_license_get_usage_response.py">ExternalLicenseGetUsageResponse</a></code>

## Usage

Types:

```python
from orb.types.licenses import UsageGetAllUsageResponse, UsageGetUsageResponse
```

Methods:

- <code title="get /licenses/usage">client.licenses.usage.<a href="./src/orb/resources/licenses/usage.py">get_all_usage</a>(\*\*<a href="src/orb/types/licenses/usage_get_all_usage_params.py">params</a>) -> <a href="./src/orb/types/licenses/usage_get_all_usage_response.py">UsageGetAllUsageResponse</a></code>
- <code title="get /licenses/{license_id}/usage">client.licenses.usage.<a href="./src/orb/resources/licenses/usage.py">get_usage</a>(license_id, \*\*<a href="src/orb/types/licenses/usage_get_usage_params.py">params</a>) -> <a href="./src/orb/types/licenses/usage_get_usage_response.py">UsageGetUsageResponse</a></code>
