# Custom Tools & MCP Integrations

Place your custom tools or MCP server setups in this folder.

To create custom tools for Google ADK agents, define standard Python functions with descriptive docstrings. The ADK uses functions directly as tools:

```python
def get_user_schedule(user_id: str) -> str:
    """Retrieve the current calendar schedule for the user."""
    # Custom API / database lookup here
    return "Schedule: ..."
```

You can then pass these functions to the `tools` list of an `LlmAgent`:
```python
agent = LlmAgent(
    ...
    tools=[get_user_schedule]
)
```
