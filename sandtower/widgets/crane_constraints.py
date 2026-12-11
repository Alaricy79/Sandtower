"""Read UI ranges and choices directly from the loaded Crane validators."""

from __future__ import annotations

from collections.abc import Iterable

from crane import crane


INTEGER_MAX = 2_147_483_647  # QSpinBox's native limit; Crane validates integer type.
DATASET = {item.name: item for item in crane.crane_ptah_template_dataset}


def _integer_candidates(function) -> set[int]:
    """Gather plausible integer candidates for finite membership lambdas."""
    candidates = set(range(-64, 257))
    code = getattr(function, "__code__", None)
    if code is None:
        return candidates

    def add_values(value):
        if isinstance(value, int) and not isinstance(value, bool):
            candidates.add(value)
            if value % 2 == 0:
                candidates.add(value // 2)
        elif isinstance(value, (tuple, list, set, frozenset)):
            for entry in value:
                add_values(entry)

    for value in code.co_consts:
        add_values(value)
    namespace = getattr(function, "__globals__", {})
    for name in code.co_names:
        add_values(namespace.get(name))
    return candidates


def _lambda_choices(function) -> tuple[int, ...] | None:
    choices = []
    for value in _integer_candidates(function):
        try:
            if function(value):
                choices.append(value)
        except Exception:
            continue
    # Broad predicates (is_int, bool coercion, etc.) are not dropdown choices.
    if 0 < len(choices) <= 64:
        return tuple(sorted(set(choices)))
    return None


def _validators(value) -> Iterable:
    if isinstance(value, tuple) and len(value) == 2 and callable(value[0]):
        yield value
    elif isinstance(value, list):
        for validator in value:
            yield from _validators(validator)
    elif isinstance(value, str) or callable(value):
        yield value


def _climate_suffix_options() -> tuple[int, ...]:
    """Infer the one-digit suffix choices accepted by Crane's climate lambdas."""
    validators = list(_validators(DATASET["climate"].validators))
    functions = [
        validator[0] if isinstance(validator, tuple) else validator
        for validator in validators
        if callable(validator)
    ]
    return tuple(
        digit for digit in range(10)
        if all(bool(function(f"X{digit}")) for function in functions)
    )


def _extract_rules(name: str, active: set[str] | None = None) -> dict:
    if name not in DATASET:
        return {}
    active = set() if active is None else set(active)
    if name in active:
        return {}
    active.add(name)
    item = DATASET[name]
    result = {"min": None, "max": None, "max_ref": None, "choices": None, "catalog": None}
    validator_value = getattr(item, "validators", None)

    for validator in _validators(validator_value):
        if isinstance(validator, tuple):
            function, args = validator
            function_name = getattr(function, "__name__", "")
            if function_name == "min_max_validator" and len(args) >= 2:
                low, high = args[0], args[1]
                if isinstance(low, (int, float)):
                    result["min"] = low if result["min"] is None else max(result["min"], low)
                if isinstance(high, str) and high in DATASET:
                    result["max_ref"] = high
                    referenced = _extract_rules(high, active)
                    if referenced.get("max") is not None:
                        result["max"] = referenced["max"]
                    elif referenced.get("max_ref") in DATASET:
                        result["max"] = _extract_rules(referenced["max_ref"], active).get("max")
                elif isinstance(high, (int, float)):
                    result["max"] = high if result["max"] is None else min(result["max"], high)
            elif function_name == "is_in_table" and args:
                result["catalog"] = {"file": args[0], "column": args[1] if len(args) > 1 else "name"}
            continue

        if isinstance(validator, str) and validator in DATASET:
            referenced = _extract_rules(validator, active)
            for key in ("min", "max", "max_ref", "choices", "catalog"):
                if result[key] is None:
                    result[key] = referenced.get(key)
            continue

        if not callable(validator):
            continue
        function_name = getattr(validator, "__name__", "")
        if function_name == "<lambda>":
            choices = _lambda_choices(validator)
            if choices is not None:
                result["choices"] = choices if result["choices"] is None else tuple(
                    value for value in result["choices"] if value in choices
                )

    if result["choices"] is not None:
        low, high = result["min"], result["max"]
        result["choices"] = tuple(
            value for value in result["choices"]
            if (low is None or value >= low) and (high is None or value <= high)
        )
    return result


FIELD_RULES = {name: _extract_rules(name) for name in DATASET}
FIELD_RANGES = {
    name: (rule["min"], rule["max"])
    for name, rule in FIELD_RULES.items()
    if rule["min"] is not None and rule["max"] is not None
}
FIELD_MAX_REFERENCES = {
    name: rule["max_ref"] for name, rule in FIELD_RULES.items() if rule["max_ref"]
}
FIELD_OPTIONS = {
    name: rule["choices"] for name, rule in FIELD_RULES.items() if rule["choices"] is not None
}
FIELD_CATALOGS = {
    name: rule["catalog"] for name, rule in FIELD_RULES.items() if rule["catalog"] is not None
}
CLIMATE_SUFFIX_OPTIONS = _climate_suffix_options()
SPEED_FIELDS = tuple(name for name in FIELD_RANGES if name.endswith("speed"))
MODE_FIELDS = tuple(name for name in FIELD_RANGES if name.endswith("mod"))
