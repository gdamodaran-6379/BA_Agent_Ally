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

"""Requirements extraction agent for analyzing meeting transcripts and context."""

from google.adk.agents import LlmAgent

from ...prompt import REQUIREMENTS_EXTRACTOR_PROMPT

MODEL = "gemini-2.5-flash"

requirements_extractor_agent = LlmAgent(
    name="requirements_extractor_agent",
    model=MODEL,
    description=(
        "Analyzes meeting transcripts and organizational context to extract "
        "and categorize business requirements, user stories, and acceptance criteria"
    ),
    instruction=REQUIREMENTS_EXTRACTOR_PROMPT,
    output_key="extracted_requirements",
)