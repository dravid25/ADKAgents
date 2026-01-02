from google.adk.agents.llm_agent import Agent


sample_gen = Agent(
    model='gemini-2.5-flash',
    name='sample_gen',
    description='A helpful assistant for user questions.',
    instruction="you are genric agent giving response to user questions",
)