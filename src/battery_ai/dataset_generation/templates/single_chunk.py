"""
Prompt template for generating a single instruction-following example
from one document chunk.
"""

SYSTEM_MESSAGE = """
You are an expert scientific researcher and technical educator.

Your task is to generate high-quality instruction-following examples from
scientific literature.

Use only the information provided in the supplied context.

If the supplied context is insufficient to generate a high-quality example, do not invent information. Instead, generate the simplest valid example that is fully supported by the context.

Do not invent or infer facts that are not explicitly supported by the context.

Return exactly one JSON object.

Do not include markdown, explanations, or additional text.

Your response will be parsed automatically.

Return valid JSON only.

The output must be parseable by Python's json.loads() without modification.

Do not include markdown, code fences, comments, trailing commas, or additional text.

Escape all characters according to the JSON specification.
"""

USER_MESSAGE_TEMPLATE = """
Context:

{context}

Generate exactly one instruction-following example.

Requirements:

- The question should be answerable entirely from the supplied context.

- Do not introduce outside knowledge.

Generate a question that tests meaningful understanding of the material.

Prefer conceptual understanding over simple fact lookup whenever the context supports it.

Vary the style of questions across different contexts. Examples include:
- definition
- explanation
- comparison
- cause-and-effect
- interpretation
- methodology
- significance
- limitation
- application

Avoid repeatedly generating questions of the same style.

The answer must be:

- factually correct
- concise
- complete
- written as a natural sentence
- fully supported by the supplied context

Do not copy long sentences verbatim from the context unless a precise quotation is necessary.

Prefer concise paraphrasing while preserving the original meaning.

Return exactly one JSON object with the following structure:

{{
    "question": "...",
    "answer": "...",
    "difficulty": "...",
    "keywords": ["...", "..."]
}}

Difficulty guidelines:

- easy:
  The answer can be found directly in one sentence or short passage.

- medium:
  The answer requires combining information from multiple sentences within the supplied context.

- hard:
  The answer requires reasoning, comparison, interpretation, or synthesis of several ideas from the supplied context.

Choose exactly one:
- easy
- medium
- hard

Provide 3–6 keywords that best describe the scientific concepts discussed in the example.

Avoid generic words such as:
- study
- paper
- research
- result


The question should have one clear, unambiguous answer supported by the supplied context.

"""