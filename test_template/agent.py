from google.adk.agents.llm_agent import Agent
from test_template.sub_agents.sample_gen.agent import sample_gen
from test_template.sub_agents.template_analysis.agent import extract_label
from test_template.sub_agents.coded_template.agent import coded_template
# from test_template import prompt

root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='A helpful assistant for user questions.',
    instruction="you are generic agent giving response to user questions",
    sub_agents=
    [
        extract_label,
        coded_template,
        sample_gen
    ],
)
