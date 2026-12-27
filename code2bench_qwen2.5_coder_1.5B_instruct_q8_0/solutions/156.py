from typing import List

def build_summary_request_text(retain_count: int, evicted_messages: List[str], in_context_messages: List[str]) -> str:
    if retain_count == 0:
        return "The AI is about to forget all prior messages. Please provide a summary of the conversation history."
    else:
        summary = f"The AI can retain {retain_count} messages. Here are the evicted messages:\n"
        for message in evicted_messages:
            summary += f"- {message}\n"
        if retain_count > 0 and in_context_messages:
            summary += f"\nThe AI is retaining the following messages from its context:\n"
            for message in in_context_messages:
                summary += f"- {message}\n"
        return summary