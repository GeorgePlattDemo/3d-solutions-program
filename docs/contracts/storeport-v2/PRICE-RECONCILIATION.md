# StorePort 2.1 price reconciliation

For each supplier and package revision, verify the supplier’s arithmetic before showing a price or recording a receipt. This check applies to modeled supportable answers, including quotes without an offer. The Store owns its prices. The recipient cannot correct a supplier’s numbers or combine totals across suppliers.

1. Unit prices, line totals and answer totals are nonnegative USD amounts in whole cents. The largest supported integer in cents is 9,007,199,254,740,991. Reject nonfinite values, fractions of a cent and overflow.
2. Multiply the positive quantity by the unit price using the decimal values supplied. The product must equal the line total exactly. Fractional quantities are permitted when the product is an exact cent amount. No rounding allowance applies. For an all-inclusive job price, the priced unit is one job. Inventory picks remain in the yard record.
3. Add every line in integer cents. The sum must equal the answer total. A separate charge must appear in the lines. A $100 line with a $1 total fails even if an offer also says $1.
4. An offer must match the priced answer for its package and revision in cents. A receipt must reconcile its own lines and match the accepted offer. Refusals carry no price.

Reject an inconsistent supplier response. Preserve the other suppliers’ independent answers. A matching price alone grants no acceptance, order or physical release.

[Wire fields](openapi.yaml) · [Executable conformance checks](../../../tools/storeport.py)
