from typing import Literal
from fastmcp import FastMCP
from database import(
    get_all_task,
    save_task,
    update_task_status,
    get_task
)


mcp=FastMCP("MCP Server")


# mcp tools
@mcp.tool(
    name="Create_task",
    description="This tool helps to create a new task",
    )
def create_task(
        title:str,
        description:str,
        status: Literal["pending", "in progress", "completed"]="pending",
        priority: Literal["low", "medium", "high"]="medium"
    )->dict:
    """Create a new task with the provided details."""
    task={"title":title,"description":description,"status":status,"priority":priority}
    try:
        save_task(task)
        return {"message":"Task created successfully"}
    except Exception as e:
        return {"message":f"Failed to create task: {str(e)}"}


@mcp.tool(
    name="Update_task_status",
    description="This tool helps to update the status of an existing task",
    )
def update_task(
        task_id:int,
        status: Literal["pending", "in progress", "completed"]
    )->dict:
    """Update the status of an existing task."""
    try:
        return update_task_status(task_id,status)
    except Exception as e:
        return {"error":f"Failed to update task: {str(e)}"}


@mcp.tool(
    name="Get_all_tasks",
    description="This tool helps to retrieve all tasks",
    )
def get_all_tasks()->list[dict]:
    """Retrieve all tasks."""
    try:
        return get_all_task()
    except Exception as e:
        return {"error":f"Failed to retrieve tasks: {str(e)}"}


@mcp.tool(
    name="Get_task",
    description="This tool helps to retrieve a specific task by its ID",
    )
def get_task_by_id(task_id:int)->dict:
    """Retrieve a specific task by its ID."""
    try:
        return get_task(task_id)
    except Exception as e:
        return {"error":f"Failed to retrieve task: {str(e)}"}


if __name__=="__main__":
    mcp.run(transport="http",port=8000)
    
    