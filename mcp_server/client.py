import asyncio
from fastmcp import Client

client=Client("http://127.0.0.1:8000/mcp") # client listens to the mcp server ( local host port no 8000 (that where our current client is runnig))


async def get_tools_from_server():
    async with client:
        tools=await client.list_tools()

        for tool in tools:
            print(tool.name)
            
    return tools

async def create_task_using_mcp():
    print("=============================================================================")
    print(f"client picks the tool create_task_using_mcp()")
    async with client:
        response=await client.call_tool(
            name="Create_task",
            arguments={
                "title":"Learn Mcp",
                "description":"learn mcp using fastapi and fastmcp"
            }
        )
        
        
        print(response.data)
        print("client executed the tool create_task_using_mcp()")
    return response.data

async def update_task_using_mcp():
    print("=============================================================================")
    print(f"client picks the tool update_task_using_mcp()")
    async with client:
        response=await client.call_tool(
            name="Update_task_status",
            arguments={
                "task_id":3,
                "status":"pending"
            }
        )
        
        
        print(response.data)
        print("client executed the tool update_task_using_mcp()")
    return response.data

async def get_all_task_using_mcp():
    print("=============================================================================")
    print(f"client picks the tool get_all_task_using_mcp")
    async with client:
        response=await client.call_tool(
            name="Get_all_tasks",
            
        )
        
        
        print(response.data)
        print("client executed the tool get_all_task_using_mcp")
    return response.data

async def get_task_using_mcp():
    print("=============================================================================")
    print(f"client picks the tool get_task_using_mcp()")
    async with client:
        response=await client.call_tool(
            name="Get_task",
            arguments={
                "task_id":4,
            }
        )
        
        
        print(response.data)
        print("client executed the tool get_task_using_mcp()")
    return response.data


if __name__=="__main__":
    # asyncio.run(create_task_using_mcp())
    # asyncio.run(get_all_task_using_mcp())
    # asyncio.run(update_task_using_mcp())
    # asyncio.run(get_task_using_mcp())
    asyncio.run(get_tools_from_server())


