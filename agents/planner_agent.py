"""
PlannerAgent - creates a structured Skill Blueprint.

Documentation:
PlannerAgent designs.
SkillBlueprint is the shared contract between agents.
"""

from typing import Union, List
from shared.models import SkillBlueprint, ParsedRequest
from utils.prompt_loader import load_prompt

class PlannerAgent:
    def __init__(self):
        self.system_prompt = load_prompt("planner_prompt.md")
        
    def plan(self, parsed_request: ParsedRequest) -> Union[SkillBlueprint, List[str]]:
        """
        Placeholder logic that returns a dummy SkillBlueprint or clarification questions.
        """
        # Example of returning a clarification question instead of a blueprint:
        # return ["Could you specify the target audience?"]
        
        return SkillBlueprint(
            title="PlaceholderSkill",
            description="Stub",
            purpose="Stub",
            example_prompt="Stub",
            expected_response="Stub",
            domain="Stub",
            skill_type="Stub",
            target_users=[],
            expected_outputs=[],
            constraints=[],
            required_tools=[],
            quality_requirements=[],
            missing_information=[],
            workflow_steps=[],
            failure_cases=[],
            success_criteria=[],
            metadata={}
        )
