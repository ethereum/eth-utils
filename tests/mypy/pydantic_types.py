from typing import (
    Any,
)

from eth_utils.pydantic import (
    CamelModel,
)


def json_schema(model: type[CamelModel], by_alias: bool | None) -> dict[str, Any]:
    return model.model_json_schema(by_alias=by_alias)
