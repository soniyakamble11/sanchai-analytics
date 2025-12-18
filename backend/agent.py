import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from tools import get_weather

load_dotenv()

# System prompt defining behavior
SYSTEM_PROMPT = """You are a backend AI assistant integrated into a FastAPI application.
Your responsibility is to correctly understand user queries and decide when to call an external weather tool.

BEHAVIOR RULES:
1. If a user query asks about weather, temperature, climate, or conditions of any city, you MUST:
   - Extract the city name accurately.
   - Call the weather tool to get real-time weather data.
   - NEVER guess or hallucinate weather values.

2. If the query does NOT ask about weather:
   - Respond normally as a helpful assistant.

RESPONSE FORMAT RULES:
- Always respond in clear, simple English.
- Temperature must be shown in Celsius.
- Example response: "The current weather in Pune is around 24°C with clear skies."
- Do NOT mention tools, APIs, or internal processing in the final response.
- Do NOT generate fake weather data.
- Do NOT over-explain unless asked.
"""

@tool("get_weather")
def weather_tool(city: str) -> str:
    """Get the current weather for a specific city. 
    Input should be just the city name string."""
    return get_weather(city)

class WeatherAgent:
    def __init__(self):
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            # We allow it to fail at runtime if key is missing, or print warning
            print("WARNING: OPENROUTER_API_KEY not found.")
        
        # Initialize LLM
        # Using a reliable model for tool calling on OpenRouter
        self.llm = ChatOpenAI(
            model="openai/gpt-4o-mini",
            openai_api_key=api_key or "dummy_key",
            openai_api_base="https://openrouter.ai/api/v1",
            temperature=0
        )
        self.tools = {weather_tool.name: weather_tool}
        self.llm_with_tools = self.llm.bind_tools([weather_tool])

    def process_query(self, query: str) -> str:
        """
        Process a user query, handle tool calls if necessary, and return the final response.
        """
        messages = [
            SystemMessage(content=SYSTEM_PROMPT),
            HumanMessage(content=query)
        ]

        # First LLM call
        response = self.llm_with_tools.invoke(messages)
        messages.append(response)

        # Check if tool calls exist
        if response.tool_calls:
            for tool_call in response.tool_calls:
                tool_name = tool_call["name"]
                tool_args = tool_call["args"]
                
                if tool_name in self.tools:
                    # Execute tool
                    tool_output = self.tools[tool_name].invoke(tool_args)
                    
                    # Append tool result
                    messages.append(ToolMessage(
                        content=str(tool_output),
                        tool_call_id=tool_call["id"]
                    ))
            
            # Second LLM call to generate final response based on tool outputs
            final_response = self.llm_with_tools.invoke(messages)
            return final_response.content
        
        return response.content
