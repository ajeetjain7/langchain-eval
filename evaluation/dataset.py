from deepeval.dataset import EvaluationDataset , Golden
from deepeval.test_case import ToolCall


dataset = EvaluationDataset(
    goldens = [
        Golden(
            input = "I am user123 , I would like a refund for the book and pen" ,
            expected_output = "",
            expected_tools = []
        )
    ]
)