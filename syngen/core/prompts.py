# syngen/core/prompts.py

def base_synthetic_prompt(schema: dict, num_rows: int) -> str:
    """
    Returns a prompt for synthetic data generation.
    Actual logic will come later.
    """
    return (
        "You are a data generator. "
        "Generate synthetic data based on the given information."
        "The data should be in the following format: {schema}"
        "The data should be in the following rows: {num_rows}"
    )