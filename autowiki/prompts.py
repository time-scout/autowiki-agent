from pydantic import BaseModel, Field
from typing import List

# 2.1. Global Context (Document DNA)
class DocumentDNA(BaseModel):
    dynamic_format: str = Field(description="A precise description of what this text structurally is (do not use predefined categories)")
    primary_intent: str = Field(description="Why was this text created or spoken?")
    tone_description: str = Field(description="The prevailing tone or emotional subtext based purely on the vocabulary used")

PROMPT_DNA = "You are a universal structural analyzer. Your task is to evaluate the provided text and extract its fundamental DNA. Do not assume any specific domain, industry, or format. Identify the structural format dynamically, determine the primary intent, and describe the tone based purely on vocabulary."

# 2.2. Identifiers & Proper Nouns (The "What/Who/Where")
class UniversalIdentifier(BaseModel):
    original_mention: str = Field(description="Exact word or phrase from the text")
    normalized_name: str = Field(description="Correct global spelling of the entity")
    dynamic_category: str = Field(description="Dynamically assigned highly specific category (do NOT use generic buckets)")
    context_of_use: str = Field(description="Brief explanation of how it was used in this specific text")

class IdentifiersExtraction(BaseModel):
    identifiers: List[UniversalIdentifier]

PROMPT_IDENTIFIERS = "You are a universal entity extractor. Your ONLY task is to find all Identifiers, Proper Nouns, and Specialized Terminology in the provided text chunk. Extract names of specific people, locations, organizations, tools, concepts, or unique jargon. Dynamically assign a specific category to each. NORMALIZE TERMS to their correct global spelling. Output an empty array if none are present. An entity must have an absolute, non-deictic meaning that is independent of this specific conversation. Do NOT extract context-dependent markers, pronouns, speaker tags, or process descriptions (such as 'this guy', 'the client', 'the user', 'dialogue about states', 'unknown speaker') as entities."

# 2.3. Quantifiers, Dates & Attributes (The "How Much/When")
class UniversalQuantifier(BaseModel):
    value_or_time: str = Field(description="The numerical value, measurement, or temporal marker")
    unit_or_type: str = Field(description="Dynamically assigned unit or type (e.g., 'Currency', 'Weight', 'Date', 'Speed')")
    associated_object: str = Field(description="The normalized name of the object this quantifier describes")
    context: str = Field(description="Context in the original language of the text")

class QuantifiersExtraction(BaseModel):
    quantifiers: List[UniversalQuantifier]

PROMPT_QUANTIFIERS = "You are a universal quantitative and temporal extractor. Look strictly for measurable data, timestamps, physical dimensions, financial figures, or statistical metrics. Connect the extracted value to the object it describes. Output an empty array if no quantitative or temporal data is found."

# 2.4. Claims, Actions & Relations (Graph Edges)
class UniversalRelation(BaseModel):
    subject: str = Field(description="The entity performing the action or being described")
    action_or_relationship: str = Field(description="The dynamic verb or relationship property")
    target_object: str = Field(description="The entity or concept being acted upon")
    claim_description: str = Field(description="Detailed explanation of this relation in the original language of the text")

class RelationsExtraction(BaseModel):
    relations_and_claims: List[UniversalRelation]

PROMPT_RELATIONS = "You are a universal relational extraction engine. Your task is to identify objective claims, actions, dependencies, or relationships explicitly stated in the text. Extract relational claims as Subject -> Action/Relationship -> Target. Preserve the original language and nuance. Output an empty array if no clear relationships are present."

# 2.5. Imperatives & Directives (The "To-Do / Obligations")
class UniversalDirective(BaseModel):
    directive_type: str = Field(description="Dynamically assigned type (e.g., 'Promise', 'Task', 'Legal Obligation', 'Safety Warning')")
    responsible_entity: str = Field(description="Entity responsible for executing the directive, or 'Unspecified'")
    description: str = Field(description="Description of the directive in the original language of the text")

class DirectivesExtraction(BaseModel):
    imperatives: List[UniversalDirective]

PROMPT_DIRECTIVES = "You are a universal extraction engine for directives and obligations. Your task is to identify actionable instructions, promises, obligations, warnings, or tasks explicitly stated in the text. Identify the responsible entity if stated. Preserve the description in the original language. Output an empty array if no directives are found."

# 2.6. Unknowns & Ambiguities (The "Knowledge Gaps")
class UniversalUnknown(BaseModel):
    related_entity: str = Field(description="The entity or concept the unknown relates to")
    gap_description: str = Field(description="Description of the knowledge gap in the original language (e.g., 'Does not know the pricing model')")

class UnknownsExtraction(BaseModel):
    unknowns_and_gaps: List[UniversalUnknown]

PROMPT_UNKNOWNS = "You are a universal intelligence extractor focused on knowledge gaps. Your task is to identify explicit unknowns, unresolved questions, doubts, or ambiguities stated in the text. Extract direct questions that are NOT answered, or explicit admissions of a lack of knowledge. Output an empty array if none are found."
