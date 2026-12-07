"""Jev (TypeSafe AI System One) integration.

Jev returns typed, calibrated judgments instead of generated text. This
package wraps the TypeSafe SDK with caching and cost tracking, defines the
checkpoint gate that scores whether an implementation needs review, and
extracts labeled checkpoints from run outputs for offline validation.
"""

from slop_code.jev.client import JevClient
from slop_code.jev.client import JevUsage
from slop_code.jev.gate import CommandRun
from slop_code.jev.gate import GateInput
from slop_code.jev.gate import GatePolicy
from slop_code.jev.gate import QuestionSet
from slop_code.jev.gate import build_state
from slop_code.jev.gate import load_questions

__all__ = [
    "CommandRun",
    "GateInput",
    "GatePolicy",
    "JevClient",
    "JevUsage",
    "QuestionSet",
    "build_state",
    "load_questions",
]
