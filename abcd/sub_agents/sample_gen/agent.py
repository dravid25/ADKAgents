from google.adk.agents.llm_agent import Agent
from google.adk.tools.agent_tool import AgentTool
from abcd.sub_agents.sample_gen import prompt

persona_generation_agent = Agent(
    model="gemini-2.5-flash",
    name="persona_generation_agent",
    instruction=prompt.PERSONA_GENERATION_AGENT_INSTR,
    description="This agent suggests a few destination given some user preferences",
)

replacing_persona_value_agent = Agent(
    model="gemini-2.5-flash",
    name="replacing_persona_value_agent",
    description="This agent suggests a few activities and points of interests given a destination",
    instruction=prompt.REPLACE_PERSONA_AGENT_INSTR,
)

sample_gen_agent = Agent(
    model='gemini-2.5-flash',
    name='sample_gen_agent',
    description='A helpful assistant for user questions.',
    instruction=prompt.SAMPLE_GEN_AGENT_INSTR,
    tools=[AgentTool(agent=persona_generation_agent), AgentTool(agent=replacing_persona_value_agent)]
)