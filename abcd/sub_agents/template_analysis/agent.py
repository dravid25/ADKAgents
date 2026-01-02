from google.adk.agents.llm_agent import Agent
from google.adk.tools.agent_tool import AgentTool
from abcd.sub_agents.template_analysis import prompt




extract_label = Agent(
    model="gemini-2.5-flash",
    name="extract_label",
    instruction=prompt.EXTRACT_LABEL_AGENT_INSTR,
    description="This agent suggests a few destination given some user preferences",
)

conditional_agent = Agent(
    model="gemini-2.5-flash",
    name="conditional_agent",
    description="This agent suggests a few activities and points of interests given a destination",
    instruction=prompt.CONDITION_AGENT_INSTR,
)

template_analysis_agent = Agent(
    model='gemini-2.5-flash',
    name='template_analysis_agent',
    description='A helpful assistant for user questions.',
    instruction=prompt.TEMPLATE_ANALYSIS_AGENT_INSTR,
    tools=[AgentTool(agent=extract_label), AgentTool(agent=conditional_agent)]
)
