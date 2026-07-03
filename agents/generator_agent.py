"""
GeneratorAgent - converts the Skill Blueprint into the first draft of a SKILL.md file.

Documentation:
GeneratorAgent generates.
SkillBlueprint is the shared contract between agents.
"""

import os
from typing import Dict
from shared.models import SkillBlueprint
from utils.prompt_loader import load_prompt

class GeneratorAgent:
    def __init__(self):
        self.system_prompt = load_prompt("generator_prompt.md")
        # Determine paths relative to this file
        self.templates_dir = os.path.join(os.path.dirname(__file__), '..', 'templates')

    def generate(self, blueprint: SkillBlueprint) -> Dict[str, str]:
        """
        Accepts a SkillBlueprint and generates a complete Skill Package dictionary.
        """
        return {
            "SKILL.md": self._generate_skill_md(blueprint),
            "README.md": self._generate_readme(blueprint),
            "examples.md": self._generate_examples(blueprint),
            "metadata.json": self._generate_metadata(blueprint),
            "quality_config.json": self._generate_quality_config(blueprint),
            "skill_card.md": self._generate_skill_card(blueprint)
        }

    def _read_template(self, filename: str) -> str:
        path = os.path.join(self.templates_dir, filename)
        if os.path.exists(path):
            with open(path, 'r', encoding='utf-8') as f:
                return f.read()
        return f"Placeholder content for {filename}"

    def _generate_skill_md(self, blueprint: SkillBlueprint) -> str:
        return self._read_template("skill.template.md")

    def _generate_readme(self, blueprint: SkillBlueprint) -> str:
        return self._read_template("readme.template.md")

    def _generate_examples(self, blueprint: SkillBlueprint) -> str:
        return self._read_template("examples.template.md")

    def _generate_metadata(self, blueprint: SkillBlueprint) -> str:
        return self._read_template("metadata.template.json")

    def _generate_quality_config(self, blueprint: SkillBlueprint) -> str:
        return self._read_template("quality_config.template.json")

    def _generate_skill_card(self, blueprint: SkillBlueprint) -> str:
        return self._read_template("skill_card.template.md")
