"""Langfuse tracing. Turns on only when LANGFUSE_PUBLIC_KEY is set, so local runs need no account."""
import os

_enabled = False


def setup_tracing() -> bool:
    global _enabled
    if _enabled or not os.getenv("LANGFUSE_PUBLIC_KEY"):
        return _enabled
    from langfuse import get_client
    from pydantic_ai import Agent

    get_client()           # registers the Langfuse exporter for OpenTelemetry spans
    Agent.instrument_all()  # every agent run, model call and tool call becomes a span
    _enabled = True
    return _enabled
