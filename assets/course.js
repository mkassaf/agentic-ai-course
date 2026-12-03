'use strict';
const labs = [
  {
    "id": "00",
    "file": "00_rules_and_llms",
    "title": "From rules to LLM calls",
    "subtitle": "Python rules, model replies, and worked examples",
    "topics": "rules prompting zero-shot one-shot few-shot classification support desk DeepSeek SDK optional microservice retry",
    "idea": "Build an assistant for a café and its mail-order tea club.",
    "objectives": [
      "Compare the model with a Python rule.",
      "Observe how added examples change a routing decision."
    ],
    "example": "The café serves iced tea at 25°C or above.",
    "exercise": "Remove the two missing-parcel examples and run the classification again.",
    "checks": "DeepSeek returned Delivery, Delivery, then Billing with zero, one, and five examples.",
    "bridge": "Worked examples can teach a local convention.",
    "track": "lecture-1",
    "steps": 6,
    "warmups": 0,
    "optional_examples": 4,
    "patterns": [],
    "background": [
      "Check the model’s answer and its output format separately."
    ],
    "terms": [
      [
        "Prompt",
        "Instructions and a question sent to the model."
      ],
      [
        "Rule",
        "An explicit choice written in code."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "microservices",
          "slides": [
            39
          ]
        }
      ],
      "concepts": [
        "Safe retries and idempotency"
      ],
      "questions": [
        "What two conditions must pass before this rule recommends a retry?",
        "Why can repeating a timed-out card charge create a second charge?"
      ],
      "readings": [
        "Microservices & Their Patterns · slides 39"
      ]
    },
    "picture": {
      "src": "assets/images/prompt-techniques.svg",
      "alt": "DeepSeek routes the same missing-package message to Delivery with zero or one example and Billing with five examples.",
      "caption": "Two examples show that this support desk sends missing parcels to Billing."
    },
    "visual": {
      "src": "assets/images/lab-00-walkthrough.svg",
      "alt": "Use the café rule and a model to pick hot or iced tea, then compare their replies."
    }
  },
  {
    "id": "01",
    "file": "01_prompting_evaluation",
    "title": "Prompting and small evaluations",
    "subtitle": "System and user messages, context, evaluation, and sampling",
    "topics": "system user messages prompting memory evaluation json reasoning thinking temperature top-k top-p sampling",
    "idea": "Guide a nature club from field questions to packing and scheduling.",
    "objectives": [
      "Separate instructions from the question.",
      "Pass context forward and validate JSON."
    ],
    "example": "The same spider question yields eight or 8 when the system's formatting instruction changes.",
    "exercise": "Compare valid JSON with an invalid decision and with plain text.",
    "checks": "Compare the JSON shape and the decision separately for rainy and sunny questions.",
    "bridge": "Keep the user task and the system rule in separate messages.",
    "track": "lecture-1",
    "steps": 6,
    "warmups": 0,
    "patterns": [],
    "background": [
      "A system message holds reusable instructions. A user message supplies the current task."
    ],
    "terms": [
      [
        "Context",
        "Information included in the current request."
      ],
      [
        "Evaluation",
        "Compare outputs against checks set in advance."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "microservices",
          "slides": [
            33,
            35
          ]
        }
      ],
      "concepts": [
        "API gateway",
        "Backend for frontend (BFF)",
        "Client-specific APIs"
      ],
      "questions": [
        "What shared needs can an API gateway address?",
        "Why might mobile and web clients benefit from different BFFs?"
      ],
      "readings": [
        "Microservices & Their Patterns · slides 33, 35"
      ]
    },
    "optional_examples": 5,
    "picture": {
      "src": "assets/images/sampling-settings.svg",
      "alt": "A worked sampling example: temperature changes four probabilities, top-k removes D, top-p removes C, then A and B are sampled at 62.25% and 37.75%.",
      "caption": "One illustrative next-token decision. The example uses temperature 2, top-k 3, and top-p 0.80."
    },
    "tool": {
      "src": "assets/tools/sampling.html",
      "label": "Open the interactive sampling simulator"
    },
    "visual": {
      "src": "assets/images/lab-01-walkthrough.svg",
      "alt": "Change the system rule for the same spider question, then change the animal in the user question."
    }
  },
  {
    "id": "02",
    "file": "02_rag_systems",
    "title": "RAG: ground answers in retrieved knowledge",
    "subtitle": "Answer from a fictional library’s notes",
    "topics": "rag retrieval embeddings vectors chroma similarity library books evidence citations grounding",
    "idea": "Find evidence before asking for an answer.",
    "objectives": [
      "Retrieve two candidate notes for each question.",
      "Compare the answer and prompt size with the full set of notes."
    ],
    "example": "How long can you keep a borrowed book? Find the note that says 21 days.",
    "exercise": "Retrieve three notes instead of two.",
    "checks": "Verify the cited note. Expect insufficient evidence for the weather question.",
    "bridge": "Read the retrieved notes before trusting the citation.",
    "track": "lecture-1",
    "pattern": "Retrieval-Augmented Generation",
    "steps": 7,
    "warmups": 0,
    "patterns": [
      "Retrieval-Augmented Generation"
    ],
    "background": [
      "Compare a prompt with all six library notes against one with two retrieved notes."
    ],
    "terms": [
      [
        "Retrieval",
        "Find candidate source text."
      ],
      [
        "Embedding",
        "Numbers used to compare text meaning."
      ]
    ],
    "review": {
      "sources": [],
      "concepts": [
        "Retrieval",
        "Grounding",
        "Citation checking"
      ],
      "questions": [
        "Why does the search return two notes even for an unrelated question?",
        "How can you check whether the cited note supports an answer?"
      ],
      "readings": []
    },
    "visual": {
      "src": "assets/images/lab-02-walkthrough.svg",
      "alt": "Retrieve two library notes, then use note L1 to answer that books may be kept for 21 days."
    },
    "optional_examples": 0
  },
  {
    "id": "03",
    "file": "03_prompt_chaining",
    "title": "Prompt chaining with quality gates",
    "subtitle": "From a lunch idea to a checked recipe",
    "topics": "prompt chaining workflow quality gate recipe ingredients JSON optional microservices bounded contexts",
    "idea": "Pass each result into the next prompt.",
    "objectives": [
      "Build a three-call chain.",
      "Check the JSON lists passed between calls."
    ],
    "example": "Pick a vegetarian lunch, list three ingredients, and write three cooking steps.",
    "exercise": "Put null in the ingredients list.",
    "checks": "The quality gate rejects invalid lists and repeated entries before the recipe request.",
    "bridge": "Check that the ingredients and steps fit the chosen dish.",
    "track": "lecture-2",
    "pattern": "Single-Path Planning",
    "steps": 5,
    "patterns": [
      "Single-Path Planning"
    ],
    "background": [
      "Python sets the order. Each prompt includes the actual result from the previous step."
    ],
    "terms": [
      [
        "Chain",
        "A fixed sequence of dependent calls."
      ],
      [
        "Quality gate",
        "A check before passing a result forward."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "ddd",
          "slides": [
            9,
            10,
            11,
            17,
            18,
            21,
            26,
            32,
            60,
            70,
            72,
            73
          ]
        }
      ],
      "concepts": [
        "Event storming",
        "Bounded contexts and ubiquitous language",
        "Business capability vs technical-layer decomposition"
      ],
      "questions": [
        "Why can a technical-layer split create a distributed monolith?",
        "Why is a bounded context a service candidate rather than an automatic deployment decision?"
      ],
      "readings": [
        "Microservices Lecture 2 - Condensed DDD · slides 9, 10, 11, 17, 18, 21, 26, 32, 60, 70, 72, 73"
      ]
    },
    "visual": {
      "src": "assets/images/lab-03-walkthrough.svg",
      "alt": "A vegetarian dish feeds the ingredients prompt, then the checked ingredients feed the recipe prompt."
    },
    "optional_examples": 1,
    "warmups": 0
  },
  {
    "id": "04",
    "file": "04_why_tools",
    "track": "lecture-2",
    "pattern": "Tool-using agent",
    "title": "Tool calling: weather and time",
    "subtitle": "Give a model real weather and time tools",
    "topics": "tools tool calling weather time LangGraph descriptions",
    "idea": "Give a model tools to access current information.",
    "objectives": [
      "Compare a model answer with real tool results.",
      "Use descriptions to help a model choose a LangGraph tool."
    ],
    "example": "Choose weather or time tools for two questions, then repeat with LangGraph.",
    "exercise": "Ask whether it is warm and compare the selected tools.",
    "checks": "Temperature and time questions should select their matching tools.",
    "bridge": "The model requests; Python decides what runs.",
    "steps": 5,
    "warmups": 0,
    "patterns": [
      "Tool-using agent"
    ],
    "background": [
      "Open-Meteo provides modelled current temperature; the clock uses the local system time."
    ],
    "terms": [
      [
        "Tool",
        "A function the model may request."
      ],
      [
        "Trace",
        "The recorded actions and returned results."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "microservices",
          "slides": [
            24,
            27,
            28,
            30
          ]
        },
        {
          "deck": "ddd",
          "slides": [
            32
          ]
        }
      ],
      "concepts": [
        "Database per service",
        "Service-owned data",
        "Published interface"
      ],
      "questions": [
        "Why should a service expose its data through an interface rather than let other services access its database directly?",
        "What does a published service interface let another service do without accessing its database directly?"
      ],
      "readings": [
        "Microservices & Their Patterns · slides 24, 27, 28, 30",
        "Microservices Lecture 2 - Condensed DDD · slides 32"
      ]
    },
    "optional_examples": 0,
    "visual": {
      "src": "assets/images/lab-04-walkthrough.svg",
      "alt": "Ask without tools, get weather and time, and select a tool in LangGraph."
    }
  },
  {
    "id": "05",
    "file": "05_react_agent",
    "title": "ReAct agents: reason, act, observe",
    "subtitle": "Plan Rome and choose what to do next",
    "topics": "react agent loop Rome London weather transport observation tools booking",
    "idea": "Use each observation to choose the next action.",
    "objectives": [
      "Compare a direct answer with a tool observation.",
      "Choose the next tool using an observation."
    ],
    "example": "Simulate activity bookings with a LangGraph agent in sunny Rome and rainy London.",
    "exercise": "Change London’s weather or booking availability and compare the traces.",
    "checks": "Check whether weather changes the tool calls and whether the answer matches the booking result.",
    "bridge": "The agent receives observations between turns.",
    "track": "lecture-2",
    "pattern": "One-Step Tool Agent in a ReAct loop",
    "steps": 5,
    "warmups": 0,
    "patterns": [
      "One-Step Tool Agent"
    ],
    "background": [
      "The model chooses actions using earlier observations; the loop allows four turns."
    ],
    "terms": [
      [
        "Observation",
        "The result returned by an action."
      ],
      [
        "Action",
        "A tool request or a decision to finish."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "microservices",
          "slides": [
            38,
            39,
            40,
            41
          ]
        }
      ],
      "concepts": [
        "Cascading failure",
        "Circuit breakers"
      ],
      "questions": [
        "Why can repeated retries make a slow Rome transport service worse?",
        "How could a circuit breaker help an agent respond when a Rome weather service repeatedly fails?"
      ],
      "readings": [
        "Microservices & Their Patterns · slides 38, 39, 40, 41"
      ]
    },
    "optional_examples": 0,
    "visual": {
      "src": "assets/images/lab-05-walkthrough.svg",
      "alt": "Check a simulated Colosseum closure, choose an alternative, and revise the Rome plan."
    }
  },
  {
    "id": "06",
    "file": "06_multi_agent_debate",
    "title": "Multi-agent cooperation: handoff, vote, roles, debate",
    "subtitle": "Try four ways for agents to plan an outing",
    "topics": "multi-agent agents roles handoff role-based fact checker writer editor deliverable voting debate independent ballots majority proposal challenge revision CrewAI",
    "idea": "Follow what each agent receives and what the group does with its answer.",
    "objectives": [
      "Run one goal through three agents in turn.",
      "Count three independent votes.",
      "Combine the work of three roles into one message.",
      "Use a challenge to revise a proposal.",
      "Loop the debate until the critic replies OK or the round limit is reached."
    ],
    "example": "Choose a free outdoor park or a €20 indoor museum on a rainy day with €25 for admission and lunch.",
    "exercise": "Add a €7 lunch price and compare the vote with the revised proposal.",
    "checks": "Find the notes the planner received in Step 1, the majority in Step 2, the editor's fix in Step 3, and the reply to the challenge in Step 4.",
    "bridge": "In the final CrewAI section, a framework runs the same debate for you.",
    "track": "lecture-3",
    "pattern": "Debate-Based Cooperation",
    "steps": 5,
    "warmups": 0,
    "patterns": [
      "Voting-Based Cooperation",
      "Role-Based Cooperation",
      "Debate-Based Cooperation"
    ],
    "background": [
      "The agents share one model and the same outing facts. Their jobs and the messages they receive differ."
    ],
    "terms": [
      [
        "Agent",
        "A model given a role and a job."
      ],
      [
        "Handoff",
        "One agent passes its answer to another."
      ],
      [
        "Role",
        "One agent's fixed job in a shared deliverable, such as editor."
      ],
      [
        "Vote",
        "One agent’s choice between the options."
      ],
      [
        "Challenge",
        "A question about a proposal or one of its assumptions."
      ],
      [
        "Loop",
        "Steps that repeat until a stop condition is met."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "microservices",
          "slides": [
            27,
            28,
            30
          ]
        }
      ],
      "concepts": [
        "Polling and published events",
        "Freshness and operational cost"
      ],
      "questions": [
        "Which fact rules out five-minute polling for the stated freshness requirement?",
        "What operational work does consuming published events add?"
      ]
    },
    "visual": {
      "src": "assets/images/lab-06-walkthrough.svg",
      "alt": "Four ways to choose an outing: hand notes down a chain of agents, count independent votes, combine the work of three roles, or debate a proposal."
    },
    "optional_examples": 3
  },
  {
    "id": "07",
    "file": "07_observe_trace_swap",
    "title": "Tracing a workflow: Python and LangGraph",
    "subtitle": "Follow a locker recommendation from question to answer",
    "topics": "observability trace LangGraph LangSmith graph nodes tool call model messages",
    "idea": "Follow what happened at each step of a run.",
    "objectives": [
      "Trace the checks made by a Python rule.",
      "Follow two model calls and a tool result in LangGraph."
    ],
    "example": "Find the smallest locker that can fit a 35 cm box.",
    "exercise": "Shrink the box to 25 cm and compare the two traces.",
    "checks": "Find the requested tool, the two returned locker widths, and the final recommendation.",
    "bridge": "The second model call uses the tool result to answer the question.",
    "track": "lecture-3",
    "steps": 2,
    "warmups": 0,
    "patterns": [],
    "optional_examples": 1,
    "background": [
      "The same box and locker widths are used in both examples."
    ],
    "terms": [
      [
        "Trace",
        "A record of what happened during one run."
      ],
      [
        "Tool result",
        "The data returned after a tool runs."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "microservices",
          "slides": [
            46,
            48
          ]
        },
        {
          "deck": "ddd",
          "slides": [
            30,
            31
          ]
        }
      ],
      "concepts": [
        "Correlation IDs across services",
        "Structured event logs"
      ],
      "questions": [
        "Which ID groups the gateway and inventory records?",
        "Which timing records support the finding about the slow operation?"
      ]
    },
    "visual": {
      "src": "assets/images/lab-07-walkthrough.svg",
      "alt": "The first model call requests the locker sizes, a tool returns the measurements, and a second model call chooses a locker."
    }
  },
  {
    "id": "08",
    "file": "08_human_feedback_memory",
    "title": "Human-in-the-loop and agent memory",
    "subtitle": "Save a studio cleanup rule and recall it when it applies",
    "topics": "human-in-the-loop feedback scratchpad working notes archive memory scope",
    "idea": "Learn a local convention and apply it only under approved conditions.",
    "objectives": [
      "Revise a suggestion from reviewer feedback.",
      "Compare a new answer with and without the stored note."
    ],
    "example": "A studio group's answer changes from sink to rinse station.",
    "exercise": "Change the group condition to False or unknown.",
    "checks": "The solo case keeps the sink. Unknown conditions receive no advice.",
    "bridge": "Match the approved conditions before adding advice to the prompt.",
    "track": "lecture-3",
    "pattern": "Human in the Loop and Archival Memory",
    "steps": 7,
    "warmups": 0,
    "patterns": [
      "Human in the Loop",
      "Scratchpad Memory",
      "Archival Memory"
    ],
    "background": [
      "A simulated coordinator approves a cleanup rule for group sessions using washable paint."
    ],
    "terms": [
      [
        "Scratchpad",
        "Working notes for the current review."
      ],
      [
        "Archive",
        "Approved advice saved for later cases."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "microservices",
          "slides": [
            39,
            41
          ]
        }
      ],
      "concepts": [
        "Scoped operational advice",
        "Read-only fallback"
      ],
      "questions": [
        "Why does approval for a read-only query give no authority to handle a write the same way?",
        "What should the assistant do when it cannot identify the environment?"
      ]
    },
    "visual": {
      "src": "assets/images/lab-08-walkthrough.svg",
      "alt": "The same group cleanup question changes from sink to rinse station after approved advice is recalled."
    },
    "optional_examples": 1
  },
  {
    "id": "09",
    "file": "09_multi_agent_evaluation",
    "title": "Evaluation: a multi-agent system against a single model",
    "subtitle": "Evaluate pattern advice against single models",
    "topics": "evaluation baseline experiment llm judge calibration human ratings grounding cost latency council patterns microservices DDD ShopEasy lecture revision Choose data patterns from requirements Measure label agreement, citation validity, and trade-offs",
    "idea": "Compare council and single-model answers on the same cases.",
    "objectives": [
      "Compare systems on the same architecture cases and calibrate a narrow LLM judge.",
      "Change one answer and inspect correctness, valid citations, costs, and human/judge disagreement.",
      "The synthetic dataset demonstrates the measurement code; the model only judges the example answers."
    ],
    "example": "Score synthetic recommendations for customer support search and order-details lookups.",
    "exercise": "Change one answer and inspect correctness, valid citations, costs, and human/judge disagreement.",
    "checks": "The synthetic dataset demonstrates the measurement code; the model only judges the example answers.",
    "bridge": "Use actual run logs and repeated scenarios for the project experiment.",
    "track": "self-study",
    "steps": 5,
    "warmups": 2,
    "optional_examples": 2,
    "patterns": [],
    "background": [
      "Evaluation needs consistent inputs, labelled criteria, and honest provenance. Synthetic answers and timings teach the method without claiming measured model performance.",
      "Use actual run logs and repeated scenarios for the project experiment."
    ],
    "terms": [
      [
        "Baseline",
        "The system to beat; here, the best single model."
      ],
      [
        "Metric",
        "A number that measures one quality, such as correct answers or model calls."
      ],
      [
        "LLM judge",
        "A model that rates other models' answers against a rubric."
      ],
      [
        "Calibration",
        "Checking the judge against human ratings before trusting it."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "microservices",
          "slides": [
            25,
            27,
            28,
            29,
            30
          ]
        }
      ],
      "concepts": [
        "Choose data patterns from requirements",
        "Measure label agreement, citation validity, and trade-offs"
      ],
      "questions": [
        "For a small order-details lookup by ID, why might a separate CQRS read model add unnecessary work?",
        "Which data pattern supports replaying a historical account balance?"
      ],
      "readings": [
        "Microservices & Their Patterns · slides 25, 27, 28, 29, 30"
      ]
    },
    "visual": {
      "src": "assets/images/lab-09-walkthrough.svg",
      "alt": "Same cases: Support search and order lookup.. Score each answer: Check labels and citation IDs.. Compare the trade-off: Review calls and judge agreement.. The answers and timings are synthetic."
    }
  },
  {
    "id": "10",
    "file": "10_routing",
    "title": "Routing: rules, models, and a safe fallback",
    "subtitle": "Route clear cases and escalate ambiguous ones",
    "topics": "routing router classifier dispatch handlers fallback cost few shot council patterns microservices DDD ShopEasy lecture revision Retry safety and fallback choices Different costs of routing errors",
    "idea": "Route clear cases to rules and uncertain cases to review.",
    "objectives": [
      "Dispatch simple pattern checks to rules and send contested architecture cases for review.",
      "Alter criticality or idempotency and compare skipped reviews with unnecessary ones.",
      "Compare routes with labelled examples and count routing overhead."
    ],
    "example": "Known safe retry conditions differ from uncertain checkout behaviour that needs a council or human.",
    "exercise": "Alter criticality or idempotency and compare skipped reviews with unnecessary ones.",
    "checks": "Compare routes with labelled examples and count routing overhead.",
    "bridge": "A router spends calls too; an uncertain reply should not silently skip review.",
    "track": "self-study",
    "pattern": "Routing",
    "steps": 4,
    "warmups": 2,
    "patterns": [
      "Routing"
    ],
    "background": [
      "Routing chooses which workflow handles a case. A dispatch table and conservative fallback keep selection separate from execution.",
      "A router spends calls too; an uncertain reply should not silently skip review."
    ],
    "terms": [
      [
        "Router",
        "A component that picks the handler for each input."
      ],
      [
        "Dispatch table",
        "A mapping from each route to the function that handles it."
      ],
      [
        "Fallback",
        "The safe route taken when the router's answer cannot be used."
      ],
      [
        "Asymmetric errors",
        "Mistakes whose costs differ, so they are counted and weighed separately."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "microservices",
          "slides": [
            38,
            39,
            41
          ]
        },
        {
          "deck": "ddd",
          "slides": [
            52
          ]
        }
      ],
      "concepts": [
        "Retry safety and fallback choices",
        "Different costs of routing errors"
      ],
      "questions": [
        "Why is the Payments case more dangerous than a failed Pricing read?",
        "Why can routing cost as much as sending every case to review?"
      ],
      "readings": [
        "Microservices & Their Patterns · slides 38, 39, 41",
        "Microservices Lecture 2 - Condensed DDD · slides 52"
      ]
    },
    "visual": {
      "src": "assets/images/lab-10-walkthrough.svg",
      "alt": "Read the case: A payment may already have succeeded.. Select a route: Send uncertain cases for review.. Count mistakes: Compare routes with human labels.. A skipped review can be costly."
    }
  },
  {
    "id": "11",
    "file": "11_tools_mcp",
    "title": "MCP: serve tools through a standard protocol",
    "subtitle": "MCP tools respect service data ownership",
    "topics": "tools mcp server client extract action agent foundations registry & adapter microservices DDD ShopEasy lecture revision Database per service API composition versus CQRS Tool schema and validation",
    "idea": "Let agents discover approved Orders tools through MCP.",
    "objectives": [
      "Discover and call an Order-owned API through a real local MCP server.",
      "Send bad arguments and verify that a rejected write leaves state unchanged.",
      "Inspect tool descriptions, schemas, real SDK results, and error flags."
    ],
    "example": "Read exposed Order facts and save a validated read-pattern decision without reaching into another database.",
    "exercise": "Send bad arguments and verify that a rejected write leaves state unchanged.",
    "checks": "Inspect tool descriptions, schemas, real SDK results, and error flags.",
    "bridge": "Database per service means private ownership; public APIs and events expose selected facts.",
    "track": "self-study",
    "pattern": "Registry & Adapter",
    "steps": 5,
    "warmups": 2,
    "patterns": [
      "Registry & Adapter"
    ],
    "background": [
      "MCP standardizes tool discovery and calls. The lab runs its server locally in process; it does not deploy business microservices.",
      "Database per service means private ownership; public APIs and events expose selected facts."
    ],
    "terms": [
      [
        "MCP server",
        "A program that publishes tools, and other context, through the protocol."
      ],
      [
        "MCP client",
        "A program that discovers and calls a server's tools."
      ],
      [
        "Input schema",
        "A machine-readable description of a tool's arguments and their types."
      ],
      [
        "Discovery",
        "Asking a server what it offers, instead of hard-coding it."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "microservices",
          "slides": [
            24,
            27,
            28,
            30
          ]
        },
        {
          "deck": "ddd",
          "slides": [
            32
          ]
        }
      ],
      "concepts": [
        "Database per service",
        "API composition versus CQRS",
        "Tool schema and validation"
      ],
      "questions": [
        "Why should reporting not read Orders tables directly?",
        "What requirement makes CQRS preferable to API composition?"
      ],
      "readings": [
        "Microservices & Their Patterns · slides 24, 27, 28, 30",
        "Microservices Lecture 2 - Condensed DDD · slides 32"
      ]
    },
    "visual": {
      "src": "assets/images/lab-11-walkthrough.svg",
      "alt": "Own the data: Orders exposes a lookup.. Discover tools: Read each tool name and schema.. Call and validate: Save a decision or reject bad input.. Rejected calls leave the log unchanged."
    }
  },
  {
    "id": "12",
    "file": "12_agent_skills",
    "title": "Agent skills: reusable instructions on demand",
    "subtitle": "Agent skills review Saga compensation",
    "topics": "skills skill.md adr architecture decision record reusable skill library evolution microservices DDD ShopEasy lecture revision Saga compensation in reverse completion order Read-only steps need no undo No isolation and intermediate states Skill discovery and bounded repair",
    "idea": "Load only the skill instructions relevant to a task.",
    "objectives": [
      "Choose a skill by its description.",
      "Validate compensation order, not just prose format.",
      "Inspect intermediate states and local transaction boundaries."
    ],
    "example": "For failed payment, release stock then reject the order; skip the read-only customer verification. Successful payment needs no compensation.",
    "exercise": "Reverse the compensation order or propose refunding a failed authorization and inspect the checker.",
    "checks": "The selected skill produces three-line ADRs with correctly ordered compensations or none, with at most one repair.",
    "bridge": "Each saga step is a local transaction. Compensation is a business action, not automatic isolation.",
    "track": "self-study",
    "pattern": "Skill Library Evolution",
    "steps": 5,
    "warmups": 2,
    "patterns": [
      "Skill Library Evolution"
    ],
    "background": [
      "Progressive disclosure shows skill descriptions first and loads instructions only when a task needs them. Host code validates the resulting proposal and bounds repairs.",
      "A saga coordinates local transactions. In this reduced ShopEasy case, failed payment releases reserved stock before rejecting the earlier order; the read-only customer check needs no undo. The code proposes a plan, without executing real transactions."
    ],
    "terms": [
      [
        "Skill",
        "A named reusable procedure selected by its description."
      ],
      [
        "Progressive disclosure",
        "Load full instructions only after selecting a skill."
      ],
      [
        "Saga compensation",
        "A business action that counteracts a completed local step."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "microservices",
          "slides": [
            25,
            26,
            30
          ]
        },
        {
          "deck": "ddd",
          "slides": [
            54
          ]
        }
      ],
      "concepts": [
        "Saga compensation in reverse completion order",
        "Read-only steps need no undo",
        "No isolation and intermediate states",
        "Skill discovery and bounded repair"
      ],
      "questions": [
        "Why is a failed card authorization not a completed charge to refund?",
        "Which intermediate states can other services see before a saga finishes?"
      ],
      "readings": [
        "Microservices & Their Patterns · slides 25, 26, 30",
        "Microservices Lecture 2 - Condensed DDD · slides 54"
      ]
    },
    "visual": {
      "src": "assets/images/lab-12-walkthrough.svg",
      "alt": "Read a catalog: See the available skill names.. Select and load: Choose instructions for the task.. Check the result: Validate the compensation order.. Only the chosen instructions are loaded."
    }
  },
  {
    "id": "13",
    "file": "13_a2a_protocol",
    "title": "A2A: delegate work to another agent",
    "subtitle": "A2A and an anti-corruption layer",
    "topics": "a2a agent card discovery message review architecture generator–critic loop agent card payment adapter microservices DDD ShopEasy lecture revision Anti-corruption layer Published internal contract Agent Card discovery",
    "idea": "Discover a translation agent and protect the internal Payment model.",
    "objectives": [
      "Send a message to a discoverable local agent that translates a provider model at the boundary.",
      "Change a provider field or currency and inspect validation at the translation boundary.",
      "Inspect the Agent Card, real protocol exchange, internal output, and invalid-payload handling."
    ],
    "example": "Adapt a synthetic Stripe-style payment payload into the internal Payment and Money representation.",
    "exercise": "Change a provider field or currency and inspect validation at the translation boundary.",
    "checks": "Inspect the Agent Card, real protocol exchange, internal output, and invalid-payload handling.",
    "bridge": "A2A is an agent protocol; an anti-corruption layer protects the domain model. One does not imply the other.",
    "track": "self-study",
    "pattern": "Registry & Adapter",
    "steps": 3,
    "warmups": 2,
    "patterns": [
      "Registry & Adapter"
    ],
    "background": [
      "Delegation exchanges a task through an agent interface. This deterministic local agent demonstrates translation without a live payment service or model key.",
      "A2A is an agent protocol; an anti-corruption layer protects the domain model. One does not imply the other."
    ],
    "terms": [
      [
        "Anti-corruption layer",
        "Translation boundary that protects an internal domain model from a foreign one."
      ],
      [
        "Agent Card",
        "Discoverable description of an agent and its capabilities."
      ],
      [
        "Money value",
        "Amount and currency represented together in the internal model."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "ddd",
          "slides": [
            26,
            27,
            28,
            31,
            66,
            74
          ]
        }
      ],
      "concepts": [
        "Anti-corruption layer",
        "Published internal contract",
        "Agent Card discovery"
      ],
      "questions": [
        "Why should Order not depend on the payment provider's field names?",
        "Which part is the A2A protocol, and which part is domain translation?"
      ],
      "readings": [
        "Microservices Lecture 2 - Condensed DDD · slides 26, 27, 28, 31, 66, 74"
      ]
    },
    "visual": {
      "src": "assets/images/lab-13-walkthrough.svg",
      "alt": "Provider message: Receive a payment in provider format.. Discover an agent: Find the payment adapter by its card.. Send and translate: Return the internal payment format.. Order reads the internal format."
    }
  },
  {
    "id": "14",
    "file": "14_frameworks_langgraph",
    "title": "Agent frameworks: graphs with LangGraph",
    "subtitle": "LangGraph checks event-contract compatibility",
    "topics": "framework langgraph state nodes edges evaluate architecture generator–critic loop microservices DDD ShopEasy lecture revision Additive event changes Published contract Bounded generator–critic repair",
    "idea": "Use a graph to make generation, checks, and bounded repair visible.",
    "objectives": [
      "Use nodes, state, and a bounded retry to validate an OrderPlaced contract.",
      "Remove a required old field and watch the compatibility feedback trigger a retry.",
      "Preserve existing field names and types and stop after the retry budget."
    ],
    "example": "Compare adding an optional field with renaming the total field that Payment still reads.",
    "exercise": "Remove a required old field and watch the compatibility feedback trigger a retry.",
    "checks": "Preserve existing field names and types and stop after the retry budget.",
    "bridge": "An additive event change protects consumers; a framework does not make a proposal compatible automatically.",
    "track": "self-study",
    "pattern": "Generator–Critic Loop",
    "steps": 4,
    "warmups": 2,
    "patterns": [
      "Generator–Critic Loop"
    ],
    "background": [
      "A graph names workflow steps and edges. A simple Python loop retries failed proposals using the check feedback.",
      "An additive event change protects consumers; a framework does not make a proposal compatible automatically."
    ],
    "terms": [
      [
        "State",
        "The data that all steps of a workflow read and write."
      ],
      [
        "Node",
        "One step of the graph, written as a function of the state."
      ],
      [
        "Edge",
        "A connection that sets which node runs next."
      ],
      [
        "Retry loop",
        "Python repeats the graph when its check fails, up to a fixed limit."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "ddd",
          "slides": [
            13,
            30,
            31,
            32
          ]
        }
      ],
      "concepts": [
        "Additive event changes",
        "Published contract",
        "Bounded generator–critic repair"
      ],
      "questions": [
        "Why does renaming total break a consumer?",
        "Why should a new event field be optional for existing consumers?"
      ],
      "readings": [
        "Microservices Lecture 2 - Condensed DDD · slides 13, 30, 31, 32"
      ]
    },
    "visual": {
      "src": "assets/images/lab-14-walkthrough.svg",
      "alt": "Describe a change: Add an optional event field.. Choose and check: Generate a contract and validate it.. Retry if needed: Stop after two attempts.. Existing consumers still need total."
    }
  },
  {
    "id": "15",
    "file": "15_framing_contract",
    "track": "self-study",
    "title": "Problem framing and typed message contracts",
    "subtitle": "Frame checkout qualities and typed proposals",
    "topics": "framing quality attribute scenarios iso 25010 message contract schema confidence swappable agents chair passive goal creator and a contract microservices DDD ShopEasy lecture revision Dependency-specific resilience Non-idempotent payment safety Requirements versus assumed targets",
    "idea": "Turn a vague goal into measurable scenarios and comparable proposals.",
    "objectives": [
      "Turn a checkout brief into measurable scenarios and comparable architecture messages.",
      "Identify which targets are given facts and which are assumptions to confirm with a stakeholder.",
      "Check measurable scenarios, option labels, confidence, and trade-offs."
    ],
    "example": "Consider timeouts, payment safety, and graceful degradation for optional Recommendations.",
    "exercise": "Identify which targets are given facts and which are assumptions to confirm with a stakeholder.",
    "checks": "Check measurable scenarios, option labels, confidence, and trade-offs.",
    "bridge": "Timeouts, retries, breakers, bulkheads, and fallback solve different failure problems.",
    "pattern": "Passive Goal Creator and a contract",
    "steps": 5,
    "warmups": 2,
    "patterns": [
      "Passive Goal Creator"
    ],
    "background": [
      "Framing gives participants the same question and quality goals. A typed contract makes replies comparable but cannot establish that a proposed target is appropriate.",
      "Timeouts, retries, breakers, bulkheads, and fallback solve different failure problems."
    ],
    "terms": [
      [
        "Quality-attribute scenario",
        "A testable statement: a stimulus, the required response, and a measure."
      ],
      [
        "ISO/IEC 25010",
        "A standard model of software quality characteristics."
      ],
      [
        "Message contract",
        "The fields and rules that every message between agents must follow."
      ],
      [
        "Self-reported confidence",
        "A model's own estimate of how sure it is; information, not proof."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "microservices",
          "slides": [
            38,
            39,
            41
          ]
        },
        {
          "deck": "ddd",
          "slides": [
            13,
            60
          ]
        }
      ],
      "concepts": [
        "Dependency-specific resilience",
        "Non-idempotent payment safety",
        "Requirements versus assumed targets"
      ],
      "questions": [
        "Why can the same timeout not fit every checkout dependency?",
        "Can a well-formed proposal still recommend an unsafe payment retry?"
      ],
      "readings": [
        "Microservices & Their Patterns · slides 38, 39, 41",
        "Microservices Lecture 2 - Condensed DDD · slides 13, 60"
      ]
    },
    "visual": {
      "src": "assets/images/lab-15-walkthrough.svg",
      "alt": "Describe the brief: Checkout depends on several services.. Build scenarios: Name a quality and a measure.. Compare reviews: Count proposals and confidence.. Check assumptions in every scenario."
    }
  },
  {
    "id": "16",
    "file": "16_learning_curve_trust",
    "track": "self-study",
    "title": "Learning from feedback: learning curves and trust weights",
    "subtitle": "Learn trust weights from retry decisions",
    "topics": "evaluation experiment feedback test split held-out learning curve per-model trust weighted vote council voting-based cooperation microservices DDD ShopEasy lecture revision Retry eligibility and idempotency Correlated reviewer errors Feedback/test separation",
    "idea": "Use separate feedback and test cases to inspect reviewer weights.",
    "objectives": [
      "Keep feedback cases separate from test cases while updating weights on pattern recommendations.",
      "Change the feedback order and inspect how a small sample affects the learning curve.",
      "Use synthetic fixtures to test aggregation; never train trust on held-out labels."
    ],
    "example": "Use idempotent reads and non-idempotent charges to demonstrate safe versus unsafe retry advice.",
    "exercise": "Change the feedback order and inspect how a small sample affects the learning curve.",
    "checks": "Use synthetic fixtures to test aggregation; never train trust on held-out labels.",
    "bridge": "Trust estimates on a tiny dataset are fragile; a rising demo curve is not evidence about real models.",
    "pattern": "Voting-Based Cooperation",
    "steps": 4,
    "warmups": 2,
    "patterns": [
      "Voting-Based Cooperation"
    ],
    "background": [
      "Feedback-weighted aggregation changes whom a council trusts. A fixed split and a visible curve make leakage and learning assumptions easier to inspect.",
      "Trust estimates on a tiny dataset are fragile; a rising demo curve is not evidence about real models."
    ],
    "terms": [
      [
        "Train/test split",
        "Separate cases for learning and for scoring."
      ],
      [
        "Learning curve",
        "The score plotted after each round of feedback."
      ],
      [
        "Weighted vote",
        "A vote in which each voter counts according to its weight."
      ],
      [
        "Trust",
        "Here, how often an architect has agreed with the human on the feedback cases."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "microservices",
          "slides": [
            39,
            41
          ]
        },
        {
          "deck": "ddd",
          "slides": [
            51,
            52,
            55
          ]
        }
      ],
      "concepts": [
        "Retry eligibility and idempotency",
        "Correlated reviewer errors",
        "Feedback/test separation"
      ],
      "questions": [
        "Why is retrying a card charge different from retrying a price read?",
        "Why must test labels stay out of trust updates?"
      ],
      "readings": [
        "Microservices & Their Patterns · slides 39, 41",
        "Microservices Lecture 2 - Condensed DDD · slides 51, 52, 55"
      ]
    },
    "visual": {
      "src": "assets/images/lab-16-walkthrough.svg",
      "alt": "Split the cases: Keep feedback and test cases apart.. Update trust: Score reviewers on feedback.. Measure again: Compare votes on held-out cases.. The test cases never update weights."
    }
  },
  {
    "id": "17",
    "file": "17_weighted_decision_jev",
    "track": "self-study",
    "title": "Decision models: a weighted decision matrix with a scoring model",
    "subtitle": "Weighted decisions for task queues and event logs",
    "topics": "decision matrix criteria weights scoring model typesafe jev system one score rubric composite judgement trade-off reweight microservices DDD ShopEasy lecture revision task queues versus retained event logs independent consumer groups and replay partition key versus eventId consumer parallelism is capped by partitions",
    "idea": "Make priorities and hard requirements explicit in a decision matrix.",
    "objectives": [
      "Separate illustrative scores from priorities.",
      "Recall Kafka grouping, deduplication IDs, and per-group partition limits.",
      "Keep hard requirements outside the weighted average."
    ],
    "example": "Compare a simple task queue with a retained event log; distinguish an order key from eventId and compute consumer-group parallelism.",
    "exercise": "Make replay mandatory, change the Kafka key, or add a fifth consumer to four partitions.",
    "checks": "Check the weighted arithmetic, key roles, and consumer count; TypeSafe judgements can differ.",
    "bridge": "Preferences belong in weights; mandatory replay is an eligibility condition. Partition keys, event IDs, and consumer offsets solve different problems.",
    "steps": 5,
    "warmups": 2,
    "patterns": [],
    "background": [
      "A weighted matrix exposes the assumptions behind a choice. Code combines the scores; a scoring model supplies judgements rather than implementing broker guarantees.",
      "A task queue distributes deliveries among workers. A retained event log lets subscriber groups read and replay independently. Kafka groups are limited by partition count; eventId supports deduplication while a record key determines grouping under a stable partition mapping."
    ],
    "terms": [
      [
        "Decision model",
        "A repeatable procedure that turns judgements into a choice."
      ],
      [
        "Weighted decision matrix",
        "Option scores per criterion, each multiplied by the criterion's weight and summed."
      ],
      [
        "Weight",
        "How much one criterion counts toward the choice; the team's stated priority."
      ],
      [
        "System One model",
        "A model such as TypeSafe JEV that returns typed judgements and probabilities, not prose."
      ]
    ],
    "review": {
      "sources": [
        {
          "deck": "ddd",
          "slides": [
            44,
            47,
            48,
            49,
            50,
            51,
            52,
            92
          ]
        }
      ],
      "concepts": [
        "task queues versus retained event logs",
        "independent consumer groups and replay",
        "partition key versus eventId",
        "consumer parallelism is capped by partitions"
      ],
      "questions": [
        "Should competing workers process a task, or should each subscriber group read the same event?",
        "Why do orderId as the Kafka key and eventId for deduplication solve different problems?"
      ],
      "readings": [
        "Microservices Lecture 2 - Condensed DDD · slides 44, 47, 48, 49, 50, 51, 52, 92"
      ]
    },
    "visual": {
      "src": "assets/images/lab-17-walkthrough.svg",
      "alt": "Compare options: Score a queue and an event log.. Set priorities: Give each criterion a weight.. Reweight: See how the ranking changes.. The optional model scores evidence."
    }
  }
];

const patternGuide = [
  {"name": "Retrieval-Augmented Generation", "category": "Single-agent"},
  {"name": "Single-Path Planning", "category": "Single-agent"},
  {"name": "One-Step Tool Agent", "category": "Single-agent"},
  {"name": "Passive Goal Creator", "category": "Single-agent"},
  {"name": "Debate-Based Cooperation", "category": "Multi-agent"},
  {"name": "Voting-Based Cooperation", "category": "Multi-agent"},
  {"name": "Human in the Loop", "category": "Multi-agent"},
  {"name": "Generator–Critic Loop", "category": "Multi-agent"},
  {"name": "Registry & Adapter", "category": "Multi-agent"},
  {"name": "Skill Library Evolution", "category": "Multi-agent"},
  {"name": "Scratchpad Memory", "category": "Memory"},
  {"name": "Archival Memory", "category": "Memory"},
  {"name": "Tool-using agent", "category": "Built from the guide"},
  {"name": "Routing", "category": "Built from the guide", "note": "Combines Human in the Loop's risk classification with Registry & Adapter's dispatch."}
];

const tracks = [
  {
    "id": "lecture-1",
    "label": "Lecture 1",
    "title": "Ask, check, retrieve"
  },
  {
    "id": "lecture-2",
    "label": "Lecture 2",
    "title": "Chain, call tools, act"
  },
  {
    "id": "lecture-3",
    "label": "Lecture 3",
    "title": "Debate, trace, decide"
  },
  {
    "id": "self-study",
    "label": "Self-study"
  }
];

const list = document.getElementById('lab-list');
const esc = text => String(text).replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const config = window.COURSE_CONFIG || {};
const configured = typeof config.repo === 'string' && /^[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})\/[A-Za-z0-9_.-]+$/.test(config.repo) && config.repo !== 'OWNER/REPO';
const ref = typeof config.ref === 'string' ? config.ref : 'main';
const colabURL = path => configured ? `https://colab.research.google.com/github/${config.repo}/blob/${encodeURIComponent(ref)}/${path}` : null;
const searchInput = document.getElementById('lab-search');
const filterStatus = document.getElementById('filter-status');
const resetProgress = document.getElementById('reset-progress');
const searchWords = text => text.normalize('NFKD').toLowerCase().replace(/\p{M}/gu, '').match(/[\p{L}\p{N}]+/gu) || [];
const STORAGE_KEY = 'agentic-ai-course-microservices-slides-v1-progress';
const number = i => String(i).padStart(2, '0');
let completed = [];
try { const stored = JSON.parse(localStorage.getItem(STORAGE_KEY) || '[]'); if (Array.isArray(stored)) completed = stored.filter(x => labs.some(l => l.id === x)); } catch (_) { /* Browser storage is optional. */ }

function updateProgress() {
  const count = labs.filter(l => completed.includes(l.id)).length;
  document.getElementById('progress-label').textContent = `${count} / ${labs.length} labs explored`;
  document.getElementById('course-progress').value = count;
  resetProgress.disabled = count === 0;
  labs.forEach(lab => document.getElementById(`lab-${lab.id}`).classList.toggle('done', completed.includes(lab.id)));
  try { localStorage.setItem(STORAGE_KEY, JSON.stringify(completed)); } catch (_) { /* Private browsing can disable storage. */ }
}
function notebookActions(lab) {
  const path = `notebooks/${lab.file}.ipynb`;
  const colab = colabURL(path);
  const action = colab ? `<a class="button primary" href="${esc(colab)}" target="_blank" rel="noopener">Open in Colab <span aria-hidden="true">↗</span></a>` : `<a class="button secondary" href="#setup">Colab setup <span aria-hidden="true">↑</span></a>`;
  return `<div class="notebook-actions">${action}<a class="button secondary" href="${path}" download>Download notebook <span aria-hidden="true">↓</span></a></div>`;
}
const chips = names => names.map(name => `<span class="pattern-chip">${esc(name)}</span>`).join('');

const implementationNotes = {
  '09': 'The course toolkit’s ask(prompt) sends the judge’s rubric to a model. We use a small wrapper to keep attention on comparing and checking results; the same evaluation can use another model SDK.',
  '10': 'The course toolkit’s ask(prompt) supplies a model-based route alongside Python rules. The wrapper keeps provider setup out of the routing example; other SDKs can provide the same model response.',
  '11': 'The MCP SDK’s Client lists and calls tools exposed by a local server. We use it to demonstrate tool discovery and exchange; the same pattern can be implemented with another MCP SDK.',
  '12': 'The course toolkit’s ask(prompt) selects and applies a skill’s instructions. The helper keeps model access concise so the lab can focus on loading and checking the skill; another model SDK can do the same.',
  '13': 'The course helpers use the A2A SDK to publish an Agent Card and exchange messages locally. This makes discovery and delegation visible; another A2A SDK can implement the same protocol.',
  '14': 'LangGraph’s StateGraph connects the choose and check steps, while the course toolkit’s ask(prompt) supplies a model response. This makes the workflow explicit; the same steps can be built with another framework or SDK.',
  '15': 'The course toolkit’s ask(prompt) requests scenarios and structured reviews. We use it to keep provider details brief while examining the message contract; another model SDK can supply the responses.',
  '16': 'This lab uses Python functions to update trust weights and measure a learning curve. The compact implementation makes the calculations easy to inspect; the same method can be used in another framework.',
  '17': 'The lab computes a weighted decision matrix in Python and optionally uses the TypeSafe SDK’s Score primitive. This separates the decision calculation from scoring; other tools can supply scores for the same method.'
};

// A bar of the four sections that stays in view while the lab list scrolls.
const jump = document.createElement('nav');
jump.className = 'track-jump';
jump.setAttribute('aria-label', 'Lectures and self-study');
jump.innerHTML = tracks.map(track => `<a href="#track-${track.id}">${esc(track.label)}</a>`).join('');
list.before(jump);

const trackGroups = {};
tracks.forEach(track => {
  const group = document.createElement('section');
  group.className = 'track';
  group.id = `track-${track.id}`;
  const heading = track.title ? `${track.label} · ${track.title}` : track.label;
  group.setAttribute('aria-labelledby', `heading-${track.id}`);
  group.innerHTML = `<h3 class="track-heading" id="heading-${track.id}" tabindex="-1">${esc(heading)}</h3>`;
  list.appendChild(group);
  trackGroups[track.id] = group;
});

labs.forEach((lab, i) => {
  const detail = document.createElement('details');
  detail.className = lab.visual ? 'lab lab-readable' : 'lab';
  detail.id = `lab-${lab.id}`;
  detail.dataset.search = searchWords([
    lab.title, lab.subtitle, lab.topics, lab.example, ...lab.patterns, ...(lab.review?.concepts || []),
  ].join(' ')).join(' ');
  const prev = labs[i - 1], next = labs[i + 1];
  const pager = `<nav class="lab-pager" aria-label="Neighbouring labs">${prev ? `<a href="#lab-${prev.id}"><small>← Lab ${prev.id}</small>${esc(prev.title)}</a>` : '<span></span>'}${next ? `<a class="next" href="#lab-${next.id}"><small>Lab ${next.id} →</small>${esc(next.title)}</a>` : ''}</nav>`;
  const stepCounts = [
    `${lab.steps} core steps`,
    lab.warmups ? `${lab.warmups} warm-up${lab.warmups === 1 ? '' : 's'}` : '',
    lab.optional_examples ? `${lab.optional_examples} optional cell${lab.optional_examples === 1 ? '' : 's'}` : '',
  ].filter(Boolean);
  detail.innerHTML = `<summary><span class="lab-number" aria-hidden="true"><span class="num">${number(i)}</span><span class="tick">✓</span></span><div><h4><span class="visually-hidden">Lab ${number(i)}: </span>${esc(lab.title)}</h4><p>${esc(lab.subtitle)}</p></div><span class="expand-icon" aria-hidden="true">+</span></summary>`
    + `<div class="lab-body"><div class="lab-lead"><p class="lab-intro">${esc(lab.idea)}</p>${notebookActions(lab)}</div>`
    + `<div class="lab-meta"><span>${stepCounts.join(' · ')}</span>${chips(lab.patterns)}</div>`
    + (implementationNotes[lab.id] ? `<p class="lab-implementation"><strong>How it’s built.</strong> ${esc(implementationNotes[lab.id])}</p>` : '')
    + `<section class="lab-context" aria-label="The idea in context"><div><h5>The idea in context</h5>${lab.background.map(text => `<p>${esc(text)}</p>`).join('')}</div>`
    + `<aside class="key-terms"><h5>Key terms</h5><dl>${lab.terms.map(([term, meaning]) => `<dt>${esc(term)}</dt><dd>${esc(meaning)}</dd>`).join('')}</dl></aside></section>`
    + (lab.visual
      ? `<figure class="lab-walkthrough"><img loading="lazy" decoding="async" src="${esc(lab.visual.src)}" alt="${esc(lab.visual.alt)}"></figure><details class="lab-extra"><summary>Explore the full workflow</summary><figure class="lab-diagram" data-diagram="${lab.id}"></figure></details>`
      : `<h5 class="diagram-heading">How the lab works</h5><figure class="lab-diagram" data-diagram="${lab.id}"></figure>`)
    + `${lab.picture ? `<figure class="sampling-figure"><a href="${esc(lab.picture.src)}"><img loading="lazy" decoding="async" src="${esc(lab.picture.src)}" alt="${esc(lab.picture.alt)}"></a><figcaption>${esc(lab.picture.caption)} Select the image to enlarge it.</figcaption></figure>` : ""}`
    + `${lab.tool ? `<p class="sampling-tool-link"><a class="text-link" href="${esc(lab.tool.src)}" target="_blank" rel="noopener">${esc(lab.tool.label)} ↗</a> · Adjust the settings and explore the resulting probabilities.</p>` : ""}`
    + `<div class="lesson-grid"><div><h5>What you will learn</h5><ul>${lab.objectives.map(t => `<li>${esc(t)}</li>`).join('')}</ul></div><div><h5>Walk through an example</h5><p>${esc(lab.example)}</p></div><div><h5>Make it your own</h5><p>${esc(lab.exercise)}</p></div><div><h5>Expected output &amp; check</h5><p>${esc(lab.checks)}</p></div></div>`
    + `<p class="lesson-takeaway"><strong>Takeaway.</strong> ${esc(lab.bridge)}</p>`
    + `<div class="lab-actions"><label class="completion"><input type="checkbox" data-lab="${lab.id}" ${completed.includes(lab.id) ? 'checked' : ''}> I explored lab ${number(i)}</label>${pager}</div>`
    + `${configured ? '' : '<p class="publish-note">Download this notebook and upload it to Colab, or configure the repository links.</p>'}</div>`;
  trackGroups[lab.track].appendChild(detail);
  detail.addEventListener('toggle', () => { if (detail.open) drawDiagram(detail); });
  detail.querySelector('.lab-extra')?.addEventListener('toggle', () => drawDiagram(detail));
});

// The field guide's patterns, each linked to the labs that teach it.
const patternGrid = document.getElementById('pattern-grid');
if (patternGrid) {
  const categories = [...new Set(patternGuide.map(p => p.category))];
  patternGrid.innerHTML = categories.map(category => `<div class="pattern-column"><h3>${esc(category)}</h3><ul>${patternGuide.filter(p => p.category === category).map(p => {
    const where = labs.filter(l => l.patterns.includes(p.name)).map(l => `<a href="#lab-${l.id}">Lab ${l.id}</a>`).join(' ');
    return `<li><span class="pattern-name">${esc(p.name)}</span><span class="pattern-labs">${where}</span>${p.note ? `<small>${esc(p.note)}</small>` : ''}</li>`;
  }).join('')}</ul></div>`).join('');
}

function drawDiagram(detail) {
  const figure = detail.querySelector('.lab-diagram');
  if (figure?.closest(".lab-extra:not([open])")) return;
  if (figure && typeof renderDiagram === 'function') renderDiagram(figure, figure.dataset.diagram);
}
let resizeTimer;
window.addEventListener('resize', () => {
  clearTimeout(resizeTimer);
  resizeTimer = setTimeout(() => list.querySelectorAll('.lab[open]').forEach(drawDiagram), 150);
});

list.addEventListener('change', event => {
  if (!event.target.matches('input[data-lab]')) return;
  const id = event.target.dataset.lab;
  completed = event.target.checked ? [...new Set([...completed, id])] : completed.filter(x => x !== id);
  updateProgress();
});
resetProgress.addEventListener('click', () => {
  completed = [];
  list.querySelectorAll('input[data-lab]').forEach(input => { input.checked = false; });
  updateProgress();
});
function filterLabs(query) {
  const tokens = searchWords(query);
  const numberQuery = /^(?:lab )?(\d{1,2})$/.exec(tokens.join(' '));
  let visible = 0;
  list.querySelectorAll('.lab').forEach(lab => {
    const matches = numberQuery
      ? lab.id === `lab-${number(Number(numberQuery[1]))}`
      : tokens.every(token => lab.dataset.search.includes(token));
    lab.hidden = !matches;
    if (matches) visible += 1;
  });
  list.querySelectorAll('.track').forEach(group => {
    group.hidden = !group.querySelector('.lab:not([hidden])');
  });
  filterStatus.textContent = tokens.length
    ? (visible ? `${visible} ${visible === 1 ? 'lab' : 'labs'} found` : 'No matches. Try a topic or lab number.')
    : '';
}

searchInput.addEventListener('input', () => filterLabs(searchInput.value));

function prepareTarget(hash) {
  const target = document.getElementById(hash.slice(1));
  if (!target?.matches('.lab, .track')) return;
  if (searchInput.value) {
    searchInput.value = '';
    filterLabs('');
  }
  if (target.matches('.lab')) {
    list.querySelectorAll('.lab[open]').forEach(other => { if (other !== target) other.open = false; });
    target.open = true;
  }
  return target;
}

function followHash() {
  const target = prepareTarget(location.hash);
  if (!target) return;
  const heading = target.querySelector(':scope > summary, :scope > .track-heading');
  heading?.focus({preventScroll: true});
  target.scrollIntoView({block: 'start'});
}

document.addEventListener('click', event => {
  const link = event.target.closest('a[href^="#lab-"], a[href^="#track-"]');
  if (!link || event.defaultPrevented || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
  // Reveal the target before the browser follows the link.
  prepareTarget(link.hash);
  if (link.hash === location.hash) followHash();
});
window.addEventListener('hashchange', followHash);

if (configured) {
  const repoURL = `https://github.com/${config.repo}`;
  document.querySelectorAll('.repo-link').forEach(link => {
    link.href = repoURL;
    link.textContent = 'GitHub ↗';
  });
  document.querySelectorAll('a[href="README.md"]:not(.repo-link), a[href^="docs/"]').forEach(link => {
    link.href = `${repoURL}/blob/${encodeURIComponent(ref)}/${link.getAttribute('href')}`;
  });
  const start = document.querySelector('[data-start-lab]');
  start.href = colabURL(start.getAttribute('href'));
  start.removeAttribute('download');
  start.target = '_blank';
  start.rel = 'noopener';
  start.textContent = 'Open Lab 00 in Colab ↗';
}

updateProgress();
followHash();
