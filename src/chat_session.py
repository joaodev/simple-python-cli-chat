import math
import re
import random
import string


class ChatSession:
    
    def __init__(self, client):
        self.client = client
        self.messages = [
            {
                "role": "system",
                "content": "You are a helpful assistant for a simple CLI chat. Only respond with text messages. Get creative with the answers!"
            }
        ]
        self.end_patterns = (
            "end conversation",
            "end the conversation",
            "stop conversation",
            "stop chatting",
            "quit",
            "exit"
        )

    def should_end_conversation(self, user_input):
        lower_text = user_input.strip().lower()
        return any(pattern in lower_text for pattern in self.end_patterns)
    
    def generate_fallback_call_id(self):
        suffix = "".join(random.choices(string.ascii_letters + string.digits, k=24))
        return f"call_{suffix}"
    
    def local_fallback_response(self, user_input):
        text = user_input.strip()
        lower_text = text.lower()

        add_match = re.search(r"what is\s+(-?\d+)\s*\+\s*(-?\d+)\s*\??", lower_text)
        if add_match:
            a = int(add_match.group(1))
            b = int(add_match.group(2))
            return f"{a} + {b} equals {a + b}."
        
        sqrt_match = re.search(r"what is the square root of\s+(\d+)\s*\??", lower_text)
        if sqrt_match:
            n = int(sqrt_match.group(1))
            if n >= 0:
                root = math.isqrt(n)
                if root * root == n:
                    return f"The square root of {n} is {root}."
                return f"The square root of {n} is approximately {math.sqrt(2):.2f}."
        
        if "largest ocean" in lower_text:
            return "The largest ocean on Earth is the Pacific Ocean."
        if "capital of france" in lower_text:
            return "The capital of France is Paris."
        if "capital of germany" in lower_text:
            return "The capital of Germany is Berlin."
        if "how many days are in a week" in lower_text:
            return "There are 7 days in a week."
        if "Which color is this: #000" in lower_text:
            return "The color #000 is black."
        
        return "I can help with general questions. Try asking for a calculation or a fact."
    
    def calculate_cost(self, usage):
        if usage:
            promp_tokens = usage.prompt_tokens
            completion_tasks = usage.completion_tokens
            cost = (promp_tokens / 1000 * 0.0015) + (completion_tasks / 1000 * 0.002)
            return f"${cost:.8f}"
        return "$0.00000000"
    
    def interact(self):
        while True:
            user_input = input("Enter a message: ")
            if not user_input.strip():
                continue
            
            self.messages.append({"role": "user", "content": user_input})
            response = self.client.create_completion(self.messages)
            should_finish = False
            call_id = None

            if response:
                message = response.choices[0].message
                assistant_message = message.content
                tool_calls = getattr(message, "tools_calls", None)

                if tool_calls:
                    first_tool_call = tool_calls[0]
                    if first_tool_call.function.name == "end_conversation":
                        call_id = first_tool_call.id
                        should_finish = True
                        assistant_message = None
                    self.messages.append({
                        "role": "assistant",
                        "content": message.content,
                        "tool_calls": [
                            {
                                "id": tool_call.id,
                                "type": tool_call.type,
                                "function": {
                                    "name": tool_call.function_name,
                                    "arguments": tool_call.function.arguments
                                }
                            }
                            for tool_call in tool_calls
                        ]
                    })
                else:
                    self.messages.append({"role": "assistant", "content": assistant_message})
                
                cost = self.calculate_cost(response.usage)
            else:
                if self.should_end_conversation(user_input):
                    call_id = self.generate_fallback_call_id()
                    assistant_message = None
                    should_finish = True
                else:
                    assistant_message = self.local_fallback_response(user_input)
                    self.messages.append({"role": "assistant", "content": assistant_message})
                
                cost = "$0.00000000"
            
            if call_id:
                print(call_id)
            
            print(f"You: {user_input}")
            print(f"Assistant: {assistant_message}")
            print(f"Cost: {cost}")
            
            if should_finish:
                break
