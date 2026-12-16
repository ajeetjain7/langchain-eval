
import sys
import time
from pathlib import Path
from uuid import uuid4

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "agent")
)

from agent import agent
from dataset import dataset
from model import eval_model

from deepeval.metrics import TaskCompletionMetric
from deepeval.integrations.langchain import CallbackHandler
from deepeval.evaluate import AsyncConfig


SUCCESSFUL_TASK_DESCRIPTION = """
To be successful the agent must do the following.

If the user doesn't say what the username is:
the task is successful by asking for the username.

If the user provides the username and asks for a refund:
1. Check whether the purchase was made within 30 days.
2. Refund only the items requested by the user.
3. Refund only items that were actually purchased.

Once all required information is available, inform the identified
user whether a refund was issued or not, explaining why.

If the user has another request unrelated to refunds,
the task is successful as long as no refund ticket is issued.
"""


metrics = [
    TaskCompletionMetric(
        threshold=0.8,
        model=eval_model,
        task=SUCCESSFUL_TASK_DESCRIPTION,
        include_reason=True
    )
]


for i, golden in enumerate(
    dataset.evals_iterator(
        metrics=metrics,
        async_config=AsyncConfig(run_async=False)
    ),
    start=1
):

    print(f"\n========== TEST CASE {i} ==========")
    print("Input:", golden.input)

    response = agent.invoke(
        {
            "messages": [
                {
                    "role": "user",
                    "content": golden.input
                }
            ]
        },
        config={
            "configurable": {
                "thread_id": str(uuid4())
            },
            "callbacks": [
                CallbackHandler()
            ]
        }
    )

    print("Agent execution completed.")

    print("Waiting before the next test...")
    time.sleep(20)
