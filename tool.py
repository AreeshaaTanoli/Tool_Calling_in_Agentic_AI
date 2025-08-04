from agents import Agent, Runner,function_tool
from main import config

@function_tool()
def  usd_to_pkr():
    return "Today USD TO PKR is 280"

agent = Agent(
    name = "General agent",
    instructions="You are a helpful assistant. Your task is to help the user with their queries.general agent.",
    tools=[usd_to_pkr]
)

result = Runner.run_sync(agent,
                         "What is the current exchange rate of USD to PKR?",
                             run_config=config)
print(result.final_output)