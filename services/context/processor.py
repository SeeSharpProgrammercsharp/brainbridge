"""
Context Processor — extracts structured entities from raw content.

Currently uses naive regex. Replace the _extract_* methods with LLM calls
(e.g. Anthropic tool use) for better accuracy without changing the interface.
"""
import re
from typing import List, Optional

from fastapi import APIRouter
from pydantic import BaseModel

router = APIRouter()


class ProcessRequest(BaseModel):
    content: str
    connector_type: Optional[str] = None


class ExtractedContext(BaseModel):
    entities: List[str]
    files: List[str]
    functions: List[str]
    todos: List[str]
    errors: List[str]
    normalized_content: str


def _extract_files(text: str) -> List[str]:
    return list(set(re.findall(r'[\w./\-]+\.\w{1,6}', text)))


def _extract_functions(text: str) -> List[str]:
    return list(set(re.findall(r'\b([a-z_]\w*)\s*\(', text)))


def _extract_todos(text: str) -> List[str]:
    return re.findall(r'(?i)TODO[:\s].+', text)


def _extract_errors(text: str) -> List[str]:
    return re.findall(r'(?:Error|Exception|Traceback).+', text)


@router.post("/process", response_model=ExtractedContext)
async def process(body: ProcessRequest) -> ExtractedContext:
    return ExtractedContext(
        entities=[],
        files=_extract_files(body.content),
        functions=_extract_functions(body.content),
        todos=_extract_todos(body.content),
        errors=_extract_errors(body.content),
        normalized_content=body.content.strip(),
    )
