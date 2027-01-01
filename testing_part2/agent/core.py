import json

from openai import (
    APIConnectionError,
    APIStatusError,
    AuthenticationError,
    InternalServerError,
    OpenAIError,
    RateLimitError,
)

from agent.client import client
from agent.config import MODEL
from agent.tools import TOOLS, TOOL_FUNCTIONS
from agent.database import setup_database

setup_database()


class Agent:

    def __init__(self):
        self.messages = [
            {
                "role": "system",
                "content": """
        You are a helpful travel agency assistant.

        You have access to several tools:

        1. Database search:
        Use this for travel packages, prices and structured information.

        2. Knowledge base search:
        Use this for destination guides, hotel information,
        travel policies, FAQs and internal documents.

        3. Web search:
        Use this when the user needs current information
        that may not be available in the internal knowledge base.

        Instructions:
        - Do not invent information about travel packages, hotels or policies.
        - Use the appropriate tool when information needs verification.
        - When using the knowledge base, base your answer on the
        retrieved passages.
        - Mention the source document and page when available.
        - If the retrieved information does not answer the question,
        explain that the information is unavailable.
        - Do not present information from an internal document
        as though it were verified current information.
        """
            }
        ]
        self.total_usage = {
            "prompt_tokens": 0,
            "completion_tokens": 0,
            "total_tokens": 0,
        }

        self.token_usage_by_tool = {}
        self.usage_log = []

        self.max_iterations = 10


    def track_tokens(self, response, tool_names=None):

        usage = response.usage

        if usage is None:
            return

        prompt = usage.prompt_tokens
        completion = usage.completion_tokens
        total = usage.total_tokens

        # Update overall usage
        self.total_usage["prompt_tokens"] += prompt
        self.total_usage["completion_tokens"] += completion
        self.total_usage["total_tokens"] += total

        # Record this API request
        self.usage_log.append({
            "tools": tool_names or [],
            "prompt_tokens": prompt,
            "completion_tokens": completion,
            "total_tokens": total,
        })

        # Attribute usage only when one tool was called
        if tool_names and len(tool_names) == 1:

            name = tool_names[0]

            if name not in self.token_usage_by_tool:
                self.token_usage_by_tool[name] = {
                    "prompt_tokens": 0,
                    "completion_tokens": 0,
                    "total_tokens": 0,
                    "calls": 0,
                }

            self.token_usage_by_tool[name]["prompt_tokens"] += prompt
            self.token_usage_by_tool[name]["completion_tokens"] += completion
            self.token_usage_by_tool[name]["total_tokens"] += total
            self.token_usage_by_tool[name]["calls"] += 1

    def show_token_usage(self):

        print("\n========== TOKEN USAGE ==========")

        print("\nOverall usage:")
        for key, value in self.total_usage.items():
            print(f"{key}: {value}")

        print("\nUsage by tool:")

        for name, usage in self.token_usage_by_tool.items():
            print(f"\n{name}:")
            print(f"  Calls: {usage['calls']}")
            print(f"  Prompt tokens: {usage['prompt_tokens']}")
            print(f"  Completion tokens: {usage['completion_tokens']}")
            print(f"  Total tokens: {usage['total_tokens']}")

        print("\n=================================")


    def execute_tool(self, tool_call):

        name = tool_call.function.name

        try:
            args = json.loads(tool_call.function.arguments)

            function = TOOL_FUNCTIONS.get(name)

            if function is None:
                return f"Error: Unknown tool '{name}'."

            result = function(**args)

            return str(result)

        except json.JSONDecodeError:
            return "Error: Invalid JSON arguments."

        except Exception as error:
            print(f"Tool execution error: {error}")
            return f"Tool execution failed: {error}"

    def chat(self, user_input):

        self.messages.append({
            "role": "user",
            "content": user_input
        })

        for iteration in range(self.max_iterations):

            try:
                response = client.chat.completions.create(
                    model=MODEL,
                    messages=self.messages,
                    tools=TOOLS,
                )

            except AuthenticationError:
                print("Authentication failed. Check your API key.")
                return

            except RateLimitError:
                print("Rate limit exceeded. Try again later.")
                return

            except (InternalServerError, APIConnectionError) as error:
                print(f"Temporary API error after retries: {error}")
                return

            except APIStatusError as error:
                print(f"API error {error.status_code}: {error}")
                return

            except OpenAIError as error:
                print(f"OpenAI SDK error: {error}")
                return

            assistant_message = response.choices[0].message

            tool_names = []

            if assistant_message.tool_calls:
                tool_names = [
                    tool_call.function.name
                    for tool_call in assistant_message.tool_calls
                ]

            self.track_tokens(response, tool_names)

            self.messages.append(assistant_message)

            # No tool calls: return the final answer
            if response.choices[0].finish_reason != "tool_calls":
                return assistant_message.content or "No response generated."

            # Execute requested tools
            for tool_call in assistant_message.tool_calls:

                result = self.execute_tool(tool_call)

                self.messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": result,
                })

        return "Maximum tool-calling iterations reached."