from google.adk.agents.llm_agent import Agent


coded_template = Agent(
    model='gemini-2.5-flash',
    name='coded_template',
    description='A helpful assistant for user questions.',
    instruction="give the output of th extracyed labels only"
)