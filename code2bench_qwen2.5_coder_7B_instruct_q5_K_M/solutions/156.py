from typing import List

def build_summary_request_text(retain_count: int, evicted_messages: List[str], in_context_messages: List[str]) -> str:
    if retain_count == 0:
        primary_instruction = "Please summarize all prior messages."
    else:
        primary_instruction = f"Please summarize the last {retain_count} messages."

    evicted_text = "\n".join(f"- {msg}" for msg in evicted_messages) if evicted_messages else ""
    in_context_text = "\n".join(f"- {msg}" for msg in in_context_messages) if retain_count > 0 and in_context_messages else ""

    return f"{primary_instruction}\n\nEvicted Messages:\n{evicted_text}\n\nIn-Context Messages:\n{in_context_text}"