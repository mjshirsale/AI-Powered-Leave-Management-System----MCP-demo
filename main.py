from mcp.server.fastmcp import FastMCP
from typing import List

# In-memory mock database with 50 employees' leave data
employee_leaves = {
    "E001": {"balance": 18, "history": ["2024-12-25", "2025-01-01"]},
    "E002": {"balance": 20, "history": []},
    "E003": {"balance": 15, "history": ["2025-02-14", "2025-03-10"]},
    "E004": {"balance": 10, "history": ["2025-01-20"]},
    "E005": {"balance": 25, "history": []},
    "E006": {"balance": 22, "history": ["2025-02-01", "2025-02-02"]},
    "E007": {"balance": 19, "history": []},
    "E008": {"balance": 14, "history": ["2025-03-15"]},
    "E009": {"balance": 16, "history": []},
    "E010": {"balance": 21, "history": ["2025-04-01", "2025-04-02", "2025-04-03"]},
    "E011": {"balance": 20, "history": []},
    "E012": {"balance": 13, "history": ["2025-01-10"]},
    "E013": {"balance": 18, "history": []},
    "E014": {"balance": 17, "history": ["2025-02-28"]},
    "E015": {"balance": 12, "history": ["2025-01-15", "2025-01-16"]},
    "E016": {"balance": 22, "history": []},
    "E017": {"balance": 19, "history": ["2025-03-25"]},
    "E018": {"balance": 11, "history": []},
    "E019": {"balance": 15, "history": ["2025-02-05"]},
    "E020": {"balance": 24, "history": []},
    "E021": {"balance": 23, "history": ["2025-04-05"]},
    "E022": {"balance": 16, "history": []},
    "E023": {"balance": 20, "history": ["2025-01-02", "2025-01-03"]},
    "E024": {"balance": 18, "history": []},
    "E025": {"balance": 13, "history": ["2025-03-01"]},
    "E026": {"balance": 21, "history": []},
    "E027": {"balance": 17, "history": ["2025-02-22"]},
    "E028": {"balance": 14, "history": []},
    "E029": {"balance": 22, "history": ["2025-03-17", "2025-03-18"]},
    "E030": {"balance": 19, "history": []},
    "E031": {"balance": 16, "history": ["2025-04-10"]},
    "E032": {"balance": 25, "history": []},
    "E033": {"balance": 12, "history": ["2025-01-28"]},
    "E034": {"balance": 18, "history": []},
    "E035": {"balance": 20, "history": ["2025-03-30"]},
    "E036": {"balance": 15, "history": []},
    "E037": {"balance": 13, "history": ["2025-02-08", "2025-02-09"]},
    "E038": {"balance": 11, "history": []},
    "E039": {"balance": 22, "history": ["2025-03-05"]},
    "E040": {"balance": 19, "history": []},
    "E041": {"balance": 17, "history": ["2025-04-15"]},
    "E042": {"balance": 20, "history": []},
    "E043": {"balance": 14, "history": ["2025-01-08"]},
    "E044": {"balance": 23, "history": []},
    "E045": {"balance": 21, "history": ["2025-02-19"]},
    "E046": {"balance": 13, "history": []},
    "E047": {"balance": 24, "history": ["2025-03-25"]},
    "E048": {"balance": 18, "history": []},
    "E049": {"balance": 12, "history": ["2025-04-01", "2025-04-02"]},
    "E050": {"balance": 20, "history": []}
}

# Create MCP server
mcp = FastMCP("LeaveManager")

# Tool: Check Leave Balance
@mcp.tool()
def get_leave_balance(employee_id: str) -> str:
    """Check how many leave days are left for the employee"""
    data = employee_leaves.get(employee_id)
    if data:
        return f"{employee_id} has {data['balance']} leave days remaining."
    return "Employee ID not found."

# Tool: Apply for Leave with specific dates
@mcp.tool()
def apply_leave(employee_id: str, leave_dates: List[str]) -> str:
    """
    Apply leave for specific dates (e.g., ["2025-04-17", "2025-05-01"])
    """
    if employee_id not in employee_leaves:
        return "Employee ID not found."

    requested_days = len(leave_dates)
    available_balance = employee_leaves[employee_id]["balance"]

    if available_balance < requested_days:
        return f"Insufficient leave balance. You requested {requested_days} day(s) but have only {available_balance}."

    # Deduct balance and add to history
    employee_leaves[employee_id]["balance"] -= requested_days
    employee_leaves[employee_id]["history"].extend(leave_dates)

    return f"Leave applied for {requested_days} day(s). Remaining balance: {employee_leaves[employee_id]['balance']}."

# Resource: Leave history
@mcp.tool()
def get_leave_history(employee_id: str) -> str:
    """Get leave history for the employee"""
    data = employee_leaves.get(employee_id)
    if data:
        history = ', '.join(data['history']) if data['history'] else "No leaves taken."
        return f"Leave history for {employee_id}: {history}"
    return "Employee ID not found."

# Resource: Greeting
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}! How can I assist you with leave management today?"

if __name__ == "__main__":
    mcp.run()
