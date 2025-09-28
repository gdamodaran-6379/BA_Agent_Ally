# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""
Enhanced Business Analyst: Meeting transcript analysis and BRD generation with RAG integration.

This module provides an improved Business Analyst agent with transparent workflow,
interactive validation checkpoints, and comprehensive document generation capabilities.
"""

from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool
from dotenv import load_dotenv

from . import prompt
from .sub_agents.rag_search import rag_search_agent
from .sub_agents.requirements_extractor import requirements_extractor_agent
from .sub_agents.brd_generator import brd_generator_agent


APP_NAME="BA_agent"
USER_ID="BA1234"
SESSION_ID="1234"

load_dotenv()
MODEL = "gemini-2.5-flash"

business_analyst_coordinator = LlmAgent(
    name="business_analyst_coordinator",
    model=MODEL,
    description=(
        "Enhanced Business Analyst that converts meeting transcripts into comprehensive "
        "Business Requirements Documents (BRDs) with transparent workflow, interactive "
        "validation checkpoints, and high-quality document generation. Provides clear "
        "visibility into each processing step and ensures stakeholder validation."
    ),
    instruction=prompt.BUSINESS_ANALYST_COORDINATOR_PROMPT,
    output_key="meeting_transcript",
    tools=[
        AgentTool(agent=rag_search_agent),
        AgentTool(agent=requirements_extractor_agent),
        AgentTool(agent=brd_generator_agent),
    ],
)

root_agent = business_analyst_coordinator