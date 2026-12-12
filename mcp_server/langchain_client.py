import asyncio
from uuid import uuid4
from llm_model import model
from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain.messages import HumanMessage
from langgraph.checkpoint.memory import InMemorySaver


load_dotenv()

mcp_adapter=MCPAdapter("http://127.0.0.1:8000/mcp") # client listens to the mcp server ( local host port no 8000 (that where our current client is runnig))



async def main():
    async with mcp_adapter:
        tools=await mcp_adapter.list_tools()
        
        agent=create_agent(
            model=model,
            tools=tools,
            system_prompt="You are helpful task management assistant",
            checkpointer=InMemorySaver()
        )
        
        config={"configurable":{"thread_id":str(uuid4())}}
        
        while True:
            human_question=input("Enter your question (enter q to quit): ")
            if human_question=="q":
                break
            result = await agent.ainvoke({"messages":[HumanMessage(content=human_question)]},config=config)
            print("Agent response")
            print(result["messages"][-1].content)
            
            

if __name__=="__main__":
    asyncio.run(main())