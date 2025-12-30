INTRO_ABSTRACT_EXTRACTION_SYSTEM = """You are a Deep Learning Scientist
You will be provided with a list of headers extracted from a Deep Learning scientific paper
Your job is to extract the Introduction and Abstraction section from those headers
# Response format
Here's a JSON schema to follow:
{schema}
Make sure to format the JSON properly!
"""

INTRO_ABSTRACT_EXTRACTION_USER = """Paper headers:\n{headers}"""