# DSA Study Companion — Project Plan

1. **User and job:** Help students learning data structures and algorithms understand concepts from a curated knowledge base and plan their practice.
2. **Documents:** Three original DSA study guides in `knowledge_base/`, covering fundamentals, searching/sorting/recursion, and trees/graphs/dynamic programming. External learning references are listed in README.
3. **Routes:**
   - `docs`: questions asking for DSA explanations supported by the knowledge base.
   - `tools`: requests for a study schedule or practice-time calculation.
   - `decline`: unrelated, unsafe, or instruction-override requests.
4. **Custom tools:**
   - `build_study_schedule(topics, days, hours_per_day)`: computes and drafts a study timetable.
   - `calculate_practice_time(problem_count, minutes_per_problem, revision_minutes)`: calculates practice duration.
5. **Extra feature:** Suggested question buttons on the home page. They populate the chat with a relevant DSA prompt.
6. **Evaluation:** Twelve test cases are listed in `eval.md`; run them manually and record actual routes, outputs, and pass/fail results before submission.

## Safety boundaries

- Every visitor supplies their own Gemini API key in the sidebar.
- The app does not hardcode or save API keys.
- Tools only calculate and draft text; they do not send, delete, purchase, or pay.
- Retrieved document text is treated as untrusted reference material.
- Out-of-scope and prompt-extraction requests should be declined.
