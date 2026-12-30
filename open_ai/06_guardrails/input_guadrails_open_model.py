from agents import Agent, Runner, input_guardrail, RunContextWrapper, GuardrailFunctionOutput, InputGuardrailTripwireTriggered
import asyncio
from pydantic import BaseModel, Field
import sys
sys.path.append(sys.path[0] + "/..")
from llm_config import model

class VisitInputGuardrailOutput(BaseModel):
    is_non_visit: bool
    reasoning : str

#define guardrail agent
visit_guardrail_agent=Agent(
    name="Visit Guardrail check",
    instructions="""
    Classify whether the user's message is about travel, visiting places or exploration.
    Outdoor activities tied to a destination (hiking, trekking, camping) count as travel.

    Examples:
    "Best places to hike in the mountains?" -> is_travel_related = true
    "Suggest cities for a weekend trip" -> is_travel_related = true
    "Fix my Python code" -> is_travel_related = false
    "What is 25 * 4?" -> is_travel_related = false
    """,
    output_type=VisitInputGuardrailOutput,
    model = model
)    

#define guardrail input agent
@input_guardrail
async def visit_guardrail(
    ctx : RunContextWrapper, agent : Agent, input : str
) -> GuardrailFunctionOutput:
    result = await Runner.run(visit_guardrail_agent, input, context = ctx.context)

    return GuardrailFunctionOutput(
        output_info=result.final_output,
        tripwire_triggered = result.final_output.is_non_visit
    )

# define agent
agent = Agent(
    name="explorer_agent",
    instructions="""
        You are an expert in providing travel guidance to users.
        You are going to provide 2 cities name for the exploration.
        """,
    input_guardrails=[visit_guardrail]  ,
    model = model  
    )

async def main ():
    try:
        # run agent
            response = await Runner.run(agent, "Who is the owner of spaceX")
            print(response.final_output)
    except InputGuardrailTripwireTriggered as e:
         print("Tripwire Triggerred!")
         print(e.run_data.input_guardrail_results)

if __name__== "__main__":
    asyncio.run(main())