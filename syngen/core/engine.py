# syngen/core/engine.py
from syngen.core.hf_client import HuggingFaceClient
from syngen.core.prompts import base_synthetic_prompt
from syngen.core.types import GenerationRequest, GenerationResult


class SyntheticDataEngine:
    def __init__(self):
        pass

    def generate(self, request: GenerationRequest) -> GenerationResult:
        """
        Main entry point for synthetic data generation.
        """
        client = HuggingFaceClient(model=request.model)

        prompt = base_synthetic_prompt(
            schema=request.schema,
            num_rows=request.num_rows,
        )

        raw_response = client.generate(
            prompt=prompt,
            temperature=request.temperature,
        )

        # Placeholder: parsing logic comes later
        rows = []

        return GenerationResult(
            rows=rows,
            raw_response=raw_response,
        )