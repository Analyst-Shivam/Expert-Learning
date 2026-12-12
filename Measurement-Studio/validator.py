"""A small, deterministic checker for one event. Start reading at check()."""
import json
import math


def kind(value):
    # Python considers bool a subclass of int. Check the exact type instead.
    names = {str: "string", int: "integer", float: "number", bool: "boolean",
             list: "array", dict: "object", type(None): "null"}
    return names[type(value)]


def matches(expected, value):
    actual = kind(value)
    if expected == "number":
        return actual in ("integer", "number")
    return expected == actual


def check(spec, raw):
    """The caller chooses the expected event independently of the capture."""
    validate_spec(spec)
    if not isinstance(raw, dict) or not isinstance(raw.get("event_type"), str) or not raw["event_type"].strip():
        raise ValueError("Expected a single object with a non-empty event_type.")
    props = raw.get("event_properties", {})
    if not isinstance(props, dict):
        raise ValueError("event_properties must be an object when present.")
    if raw["event_type"] != spec["event_type"]:
        return {"status": "FAIL", "findings": [
            {"field": "event_type", "issue": "wrong_event",
             "expected": spec["event_type"], "observed": "different event name"}]}

    findings = []
    fields = {**spec["required"], **spec.get("optional", {})}
    for field, expected in fields.items():
        if field not in props:
            if field in spec["required"]:
                findings.append({"field": field, "issue": "missing",
                                 "expected": expected, "observed": "absent"})
            continue
        if not matches(expected, props[field]):
            findings.append({"field": field, "issue": "wrong_type",
                             "expected": expected, "observed": kind(props[field])})

    for field in sorted(set(props) - set(fields)):
        findings.append({"field": field, "issue": "unexpected",
                         "expected": "not listed", "observed": kind(props[field])})
    status = "PASS"
    if findings:
        status = "REVIEW" if all(f["issue"] == "unexpected" for f in findings) else "FAIL"
    return {"status": status, "findings": findings}


def validate_spec(spec):
    supported = ("string", "integer", "number", "boolean", "object", "array")
    if not isinstance(spec, dict) or not isinstance(spec.get("event_type"), str) or not spec["event_type"].strip():
        raise ValueError("The specification needs a non-empty event_type.")
    if set(spec) - {"event_type", "required", "optional"}:
        raise ValueError("Unsupported spec key. This version accepts event_type, required and optional.")
    req, opt = spec.get("required"), spec.get("optional", {})
    if not isinstance(req, dict) or not isinstance(opt, dict):
        raise ValueError("required and optional must be objects. Use {} for no required fields.")
    if set(req) & set(opt):
        raise ValueError("A field cannot be both required and optional.")
    for name, rule in {**req, **opt}.items():
        if not name.strip() or rule not in supported:
            raise ValueError("Blank field name or unsupported field type in specification.")


def unique_keys(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("Duplicate JSON key. Remove the duplicate before testing.")
        obj[key] = value
    return obj


def finite_number(text):
    number = float(text)
    if not math.isfinite(number):
        raise ValueError("Use a finite JSON number.")
    return number


def parse(text):
    try:
        return json.loads(text, object_pairs_hook=unique_keys,
                          parse_constant=finite_number, parse_float=finite_number)
    except json.JSONDecodeError as err:
        raise ValueError(f"Invalid JSON at line {err.lineno}, column {err.colno}.") from err
