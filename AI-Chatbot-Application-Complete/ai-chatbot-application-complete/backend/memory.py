class ConversationMemory:
    """Builds model messages from the system instruction and recent conversation."""

    def build_messages(self, user_message, history, system_instruction):
        messages = [{"role": "system", "content": system_instruction}]
        # Keep the most recent 10 exchanges (up to 20 messages).
        for item in history[-20:]:
            role = item.get("role")
            content = item.get("content")
            if role in ("user", "assistant") and isinstance(content, str):
                messages.append({"role": role, "content": content})
        messages.append({"role": "user", "content": user_message})
        return messages
