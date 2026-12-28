# Third-party notices

## anthropics/skills

- Source: https://github.com/anthropics/skills/tree/719bc4d770751e89b8937629f83a2f87bcdef070/skills/skill-creator
- License: Apache License 2.0 ([LICENSE.txt](LICENSE.txt))
- Copyright 2026 Anthropic, PBC.
- Used as the base of this skill.
- Changes: removed the description optimization, packaging, and product-specific instructions, replaced product-specific wording, corrected the documented output paths, required evaluation outputs to come from isolated runs, added automatic timing for Codex, and fixed defects in the result viewer and the benchmark aggregation.

## openai/skills

- Source: https://github.com/openai/skills/tree/49f948faa9258a0c61caceaf225e179651397431/skills/.system/skill-creator
- License: Apache License 2.0 ([LICENSE.txt](LICENSE.txt))
- Used in `SKILL.md`: "Skill Naming", "Concise is Key", "Set Appropriate Degrees of Freedom", "Avoid duplication", and the paragraph on testing added scripts.
- Changes: adjusted the heading levels and replaced product names with "the agent".

## obra/superpowers

- Source: https://github.com/obra/superpowers/tree/d884ae04edebef577e82ff7c4e143debd0bbec99/skills/writing-skills
- License: MIT License
- Used in `SKILL.md`: "When to Create a Skill", the paragraph on descriptions that summarize a workflow, "Match the Form to the Failure", and the no-guidance control.
- Used as `references/anthropic-best-practices.md`: `anthropic-best-practices.md`. The text originates from Anthropic's Agent Skills documentation.
- Changes: adjusted the heading levels, omitted one paragraph and one cross-reference of "Match the Form to the Failure", and removed product-specific content, images, and links from `references/anthropic-best-practices.md`.

```text
MIT License

Copyright (c) 2025 Jesse Vincent

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```
