"""
RootAgent - receives user requests, invokes the Request Parser tool, and orchestrates the workflow.

Documentation:
- RootAgent only orchestrates. It does not contain business logic.
- ReviewerAgent acts as the quality gate before exporting.
- Revision loops are intentionally deferred until ADK integration (e.g., using a LoopAgent).
- Gemini and business logic are not implemented yet. Keep all implementations as placeholders.
"""

from typing import Union, Tuple
from tools.request_parser import parse_request
from tools.exporter import export_skill
from agents.planner_agent import PlannerAgent
from agents.generator_agent import GeneratorAgent
from agents.reviewer_agent import ReviewerAgent
from shared.models import ReviewResult
from utils.prompt_loader import load_prompt

class RootAgent:
    def __init__(self):
        self.system_prompt = load_prompt("root_prompt.md")
        self.planner = PlannerAgent()
        self.generator = GeneratorAgent()
        self.reviewer = ReviewerAgent()

    def process_request(self, request: str) -> Union[str, ReviewResult, Tuple[str, ReviewResult]]:
        """
        Orchestrates the pipeline:
        User Request -> ParsedRequest -> SkillBlueprint -> Skill Package -> ReviewerAgent -> Exported Files
        """
        # 1. Parse Request
        parsed_request = parse_request(request)
        
        # 2. Plan (PlannerAgent designs)
        plan_result = self.planner.plan(parsed_request)
        
        # If the PlannerAgent returns clarification questions, stop the workflow
        if isinstance(plan_result, list):
            return "Clarification needed:\n" + "\n".join(plan_result)
            
        # 3. Generate (GeneratorAgent generates)
        skill_package = self.generator.generate(plan_result)
        
        # 4. Review
        review_result = self.reviewer.review(plan_result, skill_package)
        
        # 5. Check if revision is required
        if review_result.revision_required:
            # Stop the workflow. Return the ReviewResult. Do NOT export.
            return review_result
        
        # 6. Export (Exporter saves artifacts if review passes)
        export_path = export_skill(plan_result.title, skill_package)
        
        return export_path, review_result
