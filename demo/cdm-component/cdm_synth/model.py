"""Thin wrapper around the official FINOS CDM Python distribution (finos-cdm)."""
import json
from importlib.metadata import version

CDM_VERSION = version("finos-cdm")


def _trade_state_cls():
    from finos.cdm.event.common.TradeState import TradeState
    return TradeState


def to_cdm(doc: dict):
    """Deserialize a CDM TradeState dict and run full model validation (cardinality + conditions)."""
    d = dict(doc)
    d.setdefault("@type", "cdm.event.common.TradeState")
    obj = _trade_state_cls().rune_deserialize(json.dumps(d))
    obj.validate_model()
    return obj


def load_serialized(text: str):
    """Load a previously serialized TradeState (canonical rune JSON) and validate it."""
    obj = _trade_state_cls().rune_deserialize(text)
    obj.validate_model()
    return obj
