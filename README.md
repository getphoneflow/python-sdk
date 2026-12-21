# Phoneflow Python SDK

Python client for the [Phoneflow](https://github.com/getphoneflow/phoneflow) public API. Create agents, manage phone numbers, and trigger and monitor calls from your code.

## Installation

```bash
pip install phoneflow
```

## Usage

```python
from phoneflow import Phoneflow

phoneflow = Phoneflow(api_key="pf_...")

agents = phoneflow.list_agents()

call = phoneflow.create_call(
    agent_id="...",
    phone_number_id="...",
    to_number="+14155550123",
)
```
