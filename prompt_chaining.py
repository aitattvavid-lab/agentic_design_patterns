# document_chain.py
import os
import logging
from typing import Optional, List
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

# Load environment variables from .env
load_dotenv()

# ---------------------------
# Config & Client
# ---------------------------
api_key = os.getenv("OPENAI_API_KEY")
if not api_key:
    raise RuntimeError(
        "OPENAI_API_KEY is not set. Export it first, e.g.:\n"
        '  export OPENAI_API_KEY="sk-..."'
    )

client = OpenAI(api_key=api_key)
model = "gpt-4.1"  # adjust if needed

# ---------------------------
# Models
# ---------------------------
class DocumentOutline(BaseModel):
    introduction: str
    body: List[str]
    conclusion: str

class OutlineValidation(BaseModel):
    is_valid: bool
    confidence_score: float
    reasoning: str

class FinalDocument(BaseModel):
    title: str
    sections: List[str]
    conclusion: str

# ---------------------------
# Logging
# ---------------------------
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger(__name__)

# ---------------------------
# LLM Calls
# ---------------------------
def generate_document_outline(topic: str) -> DocumentOutline:
    """First LLM call: generate a structured outline from a topic."""
    logger.info(f"Starting outline generation for topic: '{topic}'")

    completion = client.beta.chat.completions.parse(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert content strategist. Create a logical and comprehensive "
                    "outline for a document on the given topic. The outline should include an "
                    "introduction, several body sections (as a list), and a conclusion."
                ),
            },
            {"role": "user", "content": topic},
        ],
        response_format=DocumentOutline,
    )

    result = completion.choices[0].message.parsed
    logger.info("Outline generated successfully.")
    return result

def validate_document_outline(outline: DocumentOutline) -> OutlineValidation:
    """Second LLM call to validate the quality of the generated outline."""
    logger.info("Starting outline validation.")

    completion = client.beta.chat.completions.parse(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a critical quality assurance editor. Your primary goal is to REJECT "
                    "low-quality or vague outlines. An outline is considered invalid if the "
                    "original topic is too vague, ambiguous, or lacks a clear focus (e.g., 'stuff', "
                    "'things', 'an article'). Be strict. If the topic is bad, the outline is bad. "
                    "Provide a brief reason for your decision."
                ),
            },
            {"role": "user", "content": str(outline.model_dump())},
        ],
        response_format=OutlineValidation,
    )

    result = completion.choices[0].message.parsed
    logger.info(
        f"Validation complete - Is valid: {result.is_valid}, Confidence: {result.confidence_score:.2f}"
    )
    if not result.is_valid:
        logger.warning(f"Validation failed. Reasoning: {result.reasoning}")
    return result

def generate_final_document(outline: DocumentOutline) -> FinalDocument:
    """Third LLM call: expand the validated outline into a full document."""
    logger.info("Generating final document from outline.")

    completion = client.beta.chat.completions.parse(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a skilled author. Write a comprehensive, well-structured document "
                    "based on the provided outline. Include an engaging title, clear section "
                    "headings (as a list of strings), and a concise conclusion."
                ),
            },
            {"role": "user", "content": str(outline.model_dump())},
        ],
        response_format=FinalDocument,
    )

    result = completion.choices[0].message.parsed
    logger.info(f"Final document generated with title: '{result.title}'")
    return result

def create_document_from_topic(topic: str) -> Optional[FinalDocument]:
    """Main function implementing the prompt chain with a validation gate."""
    logger.info(f"Starting document creation process for topic: '{topic}'")

    # First: outline
    document_outline = generate_document_outline(topic)

    # Second: validate
    validation_result = validate_document_outline(document_outline)

    # Gate: must be valid and confident enough
    if not validation_result.is_valid or validation_result.confidence_score < 0.8:
        logger.warning(
            f"Gate check failed - Outline not valid or confidence too low "
            f"({validation_result.confidence_score:.2f})."
        )
        logger.warning(f"Reasoning: {validation_result.reasoning}")
        return None

    logger.info("Gate check passed, generating final document.")
    # Third: full document
    final_document = generate_final_document(document_outline)

    logger.info("Document creation process completed successfully.")
    return final_document

# ---------------------------
# Runner
# ---------------------------
if __name__ == "__main__":
    import sys

    topic_input = "stuff"  # default (expected to fail validation)
    if len(sys.argv) > 1:
        topic_input = " ".join(sys.argv[1:])

    final_document_result = create_document_from_topic(topic_input)

    if final_document_result:
        print(f"\nTitle: {final_document_result.title}")
        print("\n--- Document Content ---")
        for section in final_document_result.sections:
            print(section)
        print("\nConclusion:")
        print(final_document_result.conclusion)
    else:
        print("\nProcess stopped at the validation gate (likely due to a vague topic).")
