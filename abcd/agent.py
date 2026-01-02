from google.adk.agents.llm_agent import Agent
from abcd import prompt
from abcd.sub_agents.template_analysis.agent import template_analysis_agent
from abcd.sub_agents.sample_gen.agent import sample_gen_agent

root_agent = Agent(

    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
        instruction=prompt.ROOT_AGENT_INSTR,
        sub_agents=[template_analysis_agent,sample_gen_agent]

)
