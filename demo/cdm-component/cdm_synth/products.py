"""Builders for synthetic CDM TradeState documents.

Structure follows the CDM 7 execution examples (repo, FX forward, interest rate swap) but the
values are synthetic. Each builder returns a dict in CDM's JSON form (the form rune_deserialize accepts).
"""
from datetime import date, timedelta
from decimal import Decimal
from .parties import party_json
from .identifiers import fake_uti


def _bd(d: date) -> date:
    """Roll to the next weekday (no holiday calendar: this is a toy)."""
    while d.weekday() >= 5:
        d += timedelta(days=1)
    return d


def _iso(d: date) -> str:
    return d.isoformat()


def _ccy(c):
    return {"currency": {"@data": c}}


def _trade_common(p1, p2, trade_date, uti_no, roles):
    return {
        "counterparty": [
            {"role": "Party1", "partyReference": {"@ref:external": p1["key"]}},
            {"role": "Party2", "partyReference": {"@ref:external": p2["key"]}}],
        "tradeIdentifier": [{"issuer": {"@data": p1["lei"]},
            "assignedIdentifier": [{"identifier": {"@scheme": "UnqTradIdr", "@data": fake_uti(p1["lei"], uti_no)}}]}],
        "tradeDate": {"@data": _iso(trade_date)},
        "party": [party_json(p1), party_json(p2)],
        "partyRole": [{"partyReference": {"@ref:external": p1["key"]}, "role": roles[0]},
                      {"partyReference": {"@ref:external": p2["key"]}, "role": roles[1]}],
    }


def _security(isin, issuer):
    return {"@type": "cdm.base.staticdata.asset.common.Security",
            "identifier": [{"identifier": {"@data": isin}, "identifierType": "ISIN"}],
            "partyRole": {"partyReference": {"@ref:external": issuer["key"]}, "role": "Issuer"},
            "assetType": "Security", "securityType": "Debt"}


def repo(p1, p2, issuer, trade_date, term_days, nominal, price, haircut, rate, ccy, isin, uti_no):
    """Fixed-rate, fixed-term repo. Party1 = seller (pays interest), Party2 = buyer.
    cash = nominal x price x (1 - haircut), as in the CDM sample (haircut 1%)."""
    start = _bd(trade_date + timedelta(days=1))
    end = _bd(start + timedelta(days=term_days))
    cash = round(nominal * price * (1 - haircut))
    sec = _security(isin, issuer)
    leg = lambda ref, k: {"settlementDate": {"relativeDate": {"periodMultiplier": 0, "period": "D",
        "businessDayConvention": "NotApplicable", "dateRelativeTo": {"@ref:external": ref}}},
        "deliveryMethod": "DeliveryVersusPayment"}
    pay_qty = {"quantitySchedule": {"@ref:scoped": "quantity-2"}}
    trade = _trade_common(p1, p2, trade_date, uti_no, ("Seller", "Buyer"))
    trade["party"].append(party_json(issuer))  # security issuer, referenced by the collateral asset
    trade["product"] = {
        "taxonomy": [{"source": "CFI", "value": {"name": {"@data": "LRSTXD"}}}],
        "economicTerms": {
            "effectiveDate": {"adjustableDate": {"unadjustedDate": _iso(start), "adjustedDate": {"@data": _iso(start), "@key:external": "PurchaseDate"}}},
            "terminationDate": {"adjustableDate": {"unadjustedDate": _iso(end), "adjustedDate": {"@data": _iso(end), "@key:external": "RepurchaseDate"}}},
            "payout": [{
                "@type": "cdm.product.asset.InterestRatePayout",
                "payerReceiver": {"payer": "Party1", "receiver": "Party2"},
                "priceQuantity": {"quantitySchedule": {"@ref:scoped": "quantity-1"}},
                "principalPayment": {"initialPayment": True, "finalPayment": True, "intermediatePayment": False},
                "rateSpecification": {"@type": "cdm.product.asset.FixedRateSpecification",
                                      "rateSchedule": {"price": {"@ref:scoped": "price-1"}}},
                "dayCountFraction": {"@data": "ACT/360"}}],
            "collateral": {
                "collateralPortfolio": [{"collateralPosition": [{
                    "priceQuantity": [{"quantity": {"value": nominal, "unit": _ccy(ccy)}}],
                    "product": {
                        "@type": "cdm.product.template.TransferableProduct",
                        "asset": sec,
                        "productPartyRole": "Party1",
                        "economicTerms": {"payout": [{
                            "@type": "cdm.product.template.AssetPayout",
                            "payerReceiver": {"payer": "Party2", "receiver": "Party1"},
                            "priceQuantity": pay_qty,
                            "settlementTerms": {"settlementType": "Physical",
                                "securitySettlementCentre": "SecuritySettlementCentre",
                                "cashSettlementCentre": "CashSettlementCentre"},
                            "principalPayment": {"initialPayment": True, "finalPayment": True, "intermediatePayment": False},
                            "assetLeg": [leg("PurchaseDate", None), leg("RepurchaseDate", None)],
                            "underlier": sec}]}}}]}],
                "collateralProvisions": {"collateralType": "Cash", "eligibleCollateral": [{
                    "collateralCriteria": {"@type": "cdm.base.staticdata.asset.common.AssetType", "assetType": "Security", "securityType": "Debt"},
                    "treatment": {"isIncluded": True, "valuationTreatment": {"haircutPercentage": haircut}}}]}}}}
    trade["tradeLot"] = [{"priceQuantity": [
        {"price": [{"@key:scoped": "price-1", "value": rate, "unit": _ccy(ccy), "perUnitOf": _ccy(ccy), "priceType": "InterestRate"}],
         "quantity": {"@key:scoped": "quantity-1", "value": cash, "unit": _ccy(ccy)}},
        {"price": [{"@key:scoped": "price-2", "value": price, "unit": _ccy(ccy), "perUnitOf": _ccy(ccy),
                    "priceType": "AssetPrice", "priceExpression": "PercentageOfNotional"}],
         "quantity": {"@key:scoped": "quantity-2", "value": nominal, "unit": _ccy(ccy)},
         "observable": {"@key:scoped": "observable-1", "@data": sec}}]}]
    return {"trade": trade, "state": {"positionState": "Executed"}}, {"maturity": end, "notional": cash, "ccy": ccy}


def fx_forward(p1, p2, trade_date, tenor_days, base_ccy, quote_ccy, base_amount, spot, fwd_points, uti_no):
    """Deliverable FX forward. Party1 pays base currency, Party2 pays quote currency."""
    value_date = _bd(trade_date + timedelta(days=tenor_days))
    rate = round(spot + fwd_points, 6)
    # CDM requires derived quantity == quantity x price exactly, so use decimal arithmetic (no rounding).
    derived = float(Decimal(str(base_amount)) * Decimal(str(rate)))
    trade = _trade_common(p1, p2, trade_date, uti_no, ("Seller", "Buyer"))
    trade["product"] = {"economicTerms": {"payout": [{
        "@type": "cdm.product.template.SettlementPayout",
        "payerReceiver": {"payer": "Party1", "receiver": "Party2"},
        "priceQuantity": {"quantitySchedule": {"@ref:scoped": "quantity-1"}, "priceSchedule": [{"@ref:scoped": "price-1"}]},
        "settlementTerms": {"settlementType": "Physical", "settlementDate": {"valueDate": _iso(value_date)}},
        "underlier": {"@type": "cdm.observable.asset.Observable", "@ref:scoped": "observable-1"}}]}}
    trade["tradeLot"] = [{"priceQuantity": [{
        "price": [{"@key:scoped": "price-1", "value": rate, "unit": _ccy(quote_ccy), "perUnitOf": _ccy(base_ccy),
                   "priceType": "ExchangeRate",
                   "composite": {"baseValue": spot, "operand": fwd_points, "arithmeticOperator": "Add", "operandType": "ForwardPoint"},
                   "derivedQuantity": {"value": derived, "unit": _ccy(quote_ccy)}}],
        "quantity": {"@key:scoped": "quantity-1", "value": base_amount, "unit": _ccy(base_ccy)},
        "observable": {"@key:scoped": "observable-1", "@data": {"@type": "cdm.base.staticdata.asset.common.Cash",
            "identifier": [{"identifier": {"@data": base_ccy}, "identifierType": "CurrencyCode"}], "assetType": "Cash"}}}]}]
    return {"trade": trade, "state": {"positionState": "Executed"}}, {"maturity": value_date, "notional": base_amount, "ccy": base_ccy}

