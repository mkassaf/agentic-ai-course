# Instructor guide

Teach the agentic mechanism with the core example, then use an optional architecture exercise where one is provided. Start with the problem in each lab, ask students to predict what could go wrong, then run the example, explain how the technique helps, and change one fact. A proposed benefit is a reason to test the technique, not proof that it always works.

## Before class

Run the README checks and open the Colab notebooks with student-equivalent access. Allow time for the RAG lab to download its small CPU embedding model. For model calls, use Colab Secrets and a configurable provider; do not embed keys in notebooks. Lab 06 uses DeepSeek by default and supports an optional run with Qwen, DeepSeek and Gemini. MCP and the deterministic A2A adapter need no model. Lab 17 uses TypeSafe with a separate key for scoring.

The source PowerPoints remain class materials. Slide numbers include title slides and appendices. The notebooks contain paraphrased source notes and small adaptations, so their code runs without accessing your local PowerPoint paths. Targets and scores introduced for a classroom exercise must be identified as assumptions, not values measured by the lectures.

## Three 90-minute lectures

| Minutes | Activity |
| --- | --- |
| 0–10 | Recall two lecture ideas; open the three notebooks and start setup. |
| 10–30 | First lab: predict, run, inspect one check, change one input. |
| 30–50 | Second lab, same rhythm. |
| 50–75 | Third lab. Leave longer installations running while discussing the source slides. |
| 75–90 | Explain one architecture trade-off and one agentic guard. Assign remaining exercises as homework. |

Lecture 1 uses Labs 00–02; Lecture 2 uses 03–05; Lecture 3 uses 06–08. For Lab 06, verify the keys for whichever configuration you plan to use and allow time for the proposal and revision calls. External tracing and optional MLflow are extensions, not prerequisites for the three lectures.

## Questions worth asking

- **00:** Which worked examples change the routing label? Did the drink replies match the Python rule and the requested format?
- **01:** What changes when you edit the system rule? What changes when you edit the user question? What context does a follow-up need?
- **02:** Did the library note support the claim? Why does the weather question still return search results?
- **03:** Which reply goes into the next prompt? What happens when the ingredients list contains `null`?
- **04:** Which tool supplies the workshop record? What does validation check, and who runs the tools?
- **05:** Which observation changed the trail route? What happens when the agent tries to finish early?
- **06:** What changed in the proposal after the challenge? How many votes were valid before and after revision?
- **07:** Which links connect the decision to the saved measurements? What happens to the first trace when you shrink the box?
- **08:** Which two conditions let the studio recall the cleanup rule? Why should a solo session keep the default advice?
- **09–10:** What is synthetic? What did a live judge really measure? Which skipped review is dangerous?
- **11:** Does an MCP tool expose an owner API or bypass another service's database?
- **12:** Which completed write is undone first? Why is there no compensation for a read-only check or a failed authorization?
- **13:** Where is the provider model translated, and why should its schema not leak into the domain?
- **14:** Why is adding an optional field different from renaming total to amount?
- **15:** Which latency target is stakeholder-approved, and which is an exercise assumption?
- **16:** Were any held-out labels used to update trust?
- **17:** Which ID groups records, which identifies a duplicate fact, and what limits parallel consumers in one Kafka group?

## Keep the experiments honest

Illustrative datasets and timings are labelled. A model call may produce an unexpected or unsupported answer; inspect and report it. Citation-ID validity and output shape are not semantic grounding. Memory need not improve the score. A synthetic learning curve tests aggregation code, not actual model learning. Calibrate a judge against people, and compare real systems on common scenarios before making claims about model performance.

Lab 09 preserves MLflow as an optional extra cell logging explicitly synthetic metrics to a local SQLite database (`mlflow.db`). It omits an untrusted judge metric rather than replacing missing data with zero. Colab's runtime filesystem and localhost belong to the hosted runtime, not the student's laptop; download tracking data before ending a session, or run the local MLflow UI on a local machine.

## Scope of the implementations

The service catalog, compensation plans, broker-selection arithmetic and consumer-count calculations are small teaching models. They do not provide production durability, transactions across remote services, or a running Kafka cluster. MCP and A2A exchanges do use their official SDKs locally. Skills are selected from an inline catalog; the LangGraph workflow has a real conditional retry. Every model action remains subject to code checks, budgets and human authority.
