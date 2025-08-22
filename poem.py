from agents import Agent, Runner, trace, function_tool
from connection import config
import asyncio
from dotenv import load_dotenv


load_dotenv()
Poet_Classifier = Agent(
    name = 'PoetClassifier',
    instructions="you are a PoetClassifier your task is  Detects the type of poetry (Lyric, Narrative, Dramatic). "
)

Emoti_Scan = Agent(
    name = "EmotiScan",
    instructions="""you are a emotionscan agent your task Analyzes emotions (happy, sad, angry)..""",
    model="gpt3"
)
Rhyme_Mind = Agent(
    name = 'RhymeMind',
    instructions="""you are RhymeMind agent your work is Analyzes the structure (rhyming, rhythm, stanzas).
 ."""
)


parent_agent = Agent(
    name = "Parent Agent",
    instructions=""" 
        You are the central coordinator for a team of specialized poetry analysis agents.
        When a user provides a poem, your job is to intelligently distribute tasks to the following sub-agents:
        Identify the poem’s category (Lyric, Narrative, Dramatic).
        EmotiScan: Analyzes the poem's emotional tone.
        RhymeMind: Analyzes the poem's structural elements.
        Your goal is to provide a comprehensive analysis of the poem by combining the insights from all three agents.
        Output Format:
        
    """,
    handoffs=[Poet_Classifier,Emoti_Scan,Rhyme_Mind],
    # tools=[current_location]
)

async def main():
        result = await Runner.run(
            parent_agent, 
            """
               The sun climbs high with golden grace,  
Birds dance freely in open space,  
Laughter flows like rivers bright,  
Hearts feel warm with morning light..

                # what is my current location?
            """, 
            run_config=config)
        print(result.final_output)
        print("Last Agent ==> ",result.last_agent.name)


if __name__ == "__main__":
    asyncio.run(main())