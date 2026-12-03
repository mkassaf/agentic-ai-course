# Agentic AI, Step by Step

Prepared by **Mustafa Assaf**

[Course website](https://mkassaf.github.io/agentic-ai-course/) · [GitHub repository](https://github.com/mkassaf/agentic-ai-course)

Eighteen short Colab labs teach agentic AI while students review and apply software architecture concepts, including microservices and domain-driven design (DDD). Each lab provides context, a small executable example, and a change to try.

Labs 00–08 teach agentic AI through everyday examples. Labs 00, 01, and 03–08 end with an optional microservices exercise. The self-study labs apply these mechanisms to ShopEasy and other software architecture scenarios.

## Start in Colab

Start with Lab 00 if you have never worked with a large language model (LLM) or an AI agent. You should know basic Python functions, dictionaries, lists, and loops. Open a notebook in Colab, save a copy to your Drive, and follow its setup instructions with a CPU runtime. Run one cell at a time and read the output. Run the numbered steps after setup. If there is a warm-up, begin there. Optional examples come after the main exercise in Labs 00–08.

Plan roughly 15–20 minutes of core work per lab, with extra time for setup, model requests, discussion, and optional examples. Core examples use up to 30 Python lines per step and 100 per lab. See the [Model API setup guide](docs/api-setup.md) for help with keys and request errors.

**Lecture 1 (00–02):** rules, prompting/evaluation, RAG. **Lecture 2 (03–05):** chaining, tools, ReAct. **Lecture 3 (06–08):** debate, observability, human feedback/memory. Labs 09–17 are self-study extensions.

| Lab | Main example | Colab |
| --- | --- | --- |
| 00 · From rules to LLM calls | Café drink rules and few-shot support routing | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/00_rules_and_llms.ipynb) |
| 01 · Prompting and small evaluations | System and user messages, follow-up context, evaluation, and sampling | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/01_prompting_evaluation.ipynb) |
| 02 · RAG: ground answers in retrieved knowledge | Search a library’s notes and check the cited sources | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/02_rag_systems.ipynb) |
| 03 · Prompt chaining with quality gates | Turn a lunch idea into a recipe with quality gates | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/03_prompt_chaining.ipynb) |
| 04 · Tool calling: weather and time | Live tools, a combined answer, and LangGraph tool selection | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/04_why_tools.ipynb) |
| 05 · ReAct agents: reason, act, observe | Plan a Rome visit and adapt to observations | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/05_react_agent.ipynb) |
| 06 · Multi-agent debate: propose, challenge, agree | Park or museum: independent proposals, evidence and votes | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/06_multi_agent_debate.ipynb) |
| 07 · Observability, tracing, and swappable agents | Trace a locker recommendation back to saved measurements | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/07_observe_trace_swap.ipynb) |
| 08 · Human-in-the-loop and agent memory | Save and reuse a studio cleanup rule under matching conditions | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/08_human_feedback_memory.ipynb) |
| 09 · Evaluation: a multi-agent system against a single model | Choose data patterns from requirements; Measure label agreement, citation validity, and trade-offs | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/09_multi_agent_evaluation.ipynb) |
| 10 · Routing: rules, models, and a safe fallback | Retry safety and fallback choices; Different costs of routing errors | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/10_routing.ipynb) |
| 11 · MCP: serve tools through a standard protocol | Database per service; API composition versus CQRS; Tool schema and validation | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/11_tools_mcp.ipynb) |
| 12 · Agent skills: reusable instructions on demand | Saga compensation in reverse completion order; Read-only steps need no undo; No isolation and intermediate states; Skill discovery and bounded repair | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/12_agent_skills.ipynb) |
| 13 · A2A: delegate work to another agent | Anti-corruption layer; Published internal contract; Agent Card discovery | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/13_a2a_protocol.ipynb) |
| 14 · Agent frameworks: graphs with LangGraph | Additive event changes; Published contract; Bounded generator–critic repair | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/14_frameworks_langgraph.ipynb) |
| 15 · Problem framing and typed message contracts | Dependency-specific resilience; Non-idempotent payment safety; Requirements versus assumed targets | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/15_framing_contract.ipynb) |
| 16 · Learning from feedback: learning curves and trust weights | Retry eligibility and idempotency; Correlated reviewer errors; Feedback/test separation | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/16_learning_curve_trust.ipynb) |
| 17 · Decision models: a weighted decision matrix with a scoring model | task queues versus retained event logs; independent consumer groups and replay; partition key versus eventId; consumer parallelism is capped by partitions | [Run](https://colab.research.google.com/github/mkassaf/agentic-ai-course/blob/main/notebooks/17_weighted_decision_jev.ipynb) |

## Model access

Model-based examples send requests to the selected provider. Save the provider’s key in Colab Secrets and grant the notebook access. The single-provider model labs default to DeepSeek (`DEEPSEEK_API_KEY`); FreeInference (`FREEINFERENCE_API_KEY`) and Gemini (`GEMINI_API_KEY`) are also supported. The adapter also supports Gemini and compatible university gateways; see [API setup](docs/api-setup.md). Lab 06 uses DeepSeek by default. Its optional three-family configuration also uses FreeInference and Gemini. Lab 09 calls a model only for its judge; its comparison dataset is explicitly illustrative. Lab 17 uses a separate `TYPESAFE_API_KEY` for its scoring model.

The MCP and A2A labs use local SDK protocol exchanges without model keys or deployed business services. Check provider access, quotas, and costs before class. Model outputs vary; inspect them against the scenario rather than assuming a passing format or citation check proves correctness.

## Teaching and revision guides

- [Curriculum](docs/curriculum.md)
- [Instructor guide](docs/instructor-guide.md)
- [API setup](docs/api-setup.md)
- [Technical references](docs/sources.md)

## More learning resources

- [Agentic AI Learning Lab](https://github.com/mkassaf/agentic-ai-learning-lab)
- [LangGraph Complete Guide](https://github.com/mkassaf/langgraph-complete-guide)

## Run and verify locally

Use Python 3.11 as the reference environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
node scripts/export_diagrams.js
python scripts/build_sampling_diagram.py
python scripts/build_prompting_diagram.py
python scripts/build_lab_walkthroughs.py
python scripts/build_notebooks.py
python -m unittest discover -s tests -v
python scripts/check_course.py
python scripts/execute_notebooks.py
python -m http.server 8000
```

Automated checks compile all notebooks and execute the model-free protocol and trust-weight labs in fresh temporary directories without model keys. Model-based labs require provider credentials and should also be tested separately with student-equivalent access. Chroma downloads a small embedding model on first use. Optional MLflow tracking is an extra cell after Lab 09, with synthetic data labelled as such; it is not required for core execution.

## Maintain the course

Edit `lessons/*.json`, including each lesson's `review` metadata, and keep the site summaries in `assets/course.js` aligned. `scripts/build_notebooks.py` creates clean notebooks and the slide map; `scripts/build_sampling_diagram.py` and `scripts/build_prompting_diagram.py` regenerate the sampling and prompting illustrations. `scripts/build_lab_walkthroughs.py` builds the nine large-type visual examples for labs 00–08. Source helpers are installed from the published revision in `coursekit-ref.txt`. Never put credentials in lesson sources, outputs, or Git.

For a fork, use `python scripts/configure_repo.py OWNER/REPO --ref main`, then enable GitHub Actions as the Pages source. The workflow verifies and publishes the static site.
