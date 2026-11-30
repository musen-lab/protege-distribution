Protégé 6 AI + KGCL preview — T6.1, T6.3, T6.4 and T6.5
November 30, 2026

This test build combines ten read-only ontology query tools, chat and model
settings, UI tools, and KGCL proposal/review/application. It integrates the
existing KGCL implementation with the current typed registry and chat.

Getting started
Choose mac-arm64 for Apple Silicon, win-x64 for Windows x64, or linux-x64
for Linux x64. On Intel Macs or other supported Java platforms, use the
platform-independent package with a matching Java 25 installation.

1. Extract the whole archive into a new folder.
2. macOS: open Protégé.app. Windows: run Protege.exe.
   Linux: run ./run.sh. The platform-independent package also uses run.sh
   or run.bat and requires an installed Java 25 runtime.
3. Open the included pizza.owl with File > Open.
4. For direct queries, choose Tools > Query Tools... . No model is needed.
5. For chat, enable Window > Tabs > LLM Chat. Open Settings from the chat.

Model setup
A model is not included. For local inference, install and open Ollama from
https://ollama.com/download and run this in Terminal:

    ollama pull qwen3:14b

Wait for the download to finish (about 9 GB). In Protégé's LLM settings use:
    Server: http://localhost:11434/v1
    Model:  qwen3:14b
    Key:    leave blank for local Ollama
Use Test connection. If it fails, check Ollama is running and the model name
matches ollama list. An existing OpenAI-compatible server/model with tool
calling can be configured instead. External providers receive your prompts
and tool results; local Ollama keeps inference on your computer.

Try these prompts
- What ontology is open, and how many classes does it contain?
- Find Margherita and show its asserted parents and restrictions.
- Find Margherita and propose adding the definition 'A demo definition for
  review.' Open it for review without applying it.

The third prompt should open KGCL Review. Inspect Before / after and Axioms.
Nothing should change until you click Apply all. After applying, ask the
chat to show Margherita's definition. Edit > Undo should restore the original
ontology. Chat tool calls are visible in the transcript.

Try a change file
In KGCL Review, use Open... to load demo-changes.kgcl beside pizza.owl.
Try grouping, sorting, filtering, Previous / Next and Follow in hierarchy.
Apply all should create DemoPizza under NamedPizza; Edit > Undo should undo
both lines together. Tools > Apply KGCL... also supports Check, Save, and
Open for reading and writing KGCL. Work with the included example ontology.

What is included
- T6.1: ten query tools using the per-window registry and JSON service.
- T6.3: KGCL parsing/writing, validation and rejected-change messages.
- T6.4: grouped/sortable review, before/after details and hierarchy following.
- T6.5: application through Protégé's change manager, with Undo.
- Chat connects queries and KGCL proposals. Applying proposals stays in the
  KGCL review interface. There are 22 registered tools in this bundle:
  10 queries, 7 UI tools, 2 ontology-opening tools, and 3 KGCL tools.

Validation and limits
- Query core: 101 tests passed. Chat: 17 tests passed. UI tools: 17 tests passed.
- KGCL: 350 unit and 16 integration tests passed, including Undo and a
  10,000-change review on a generated ontology with 50,000 classes.
- Actual OSGi loading and schemas checked with all 22 tools together.
- Local qwen3:14b completed search -> KGCL proposal -> real review session;
  the in-memory test ontology stayed unchanged. That check used a review
  callback rather than clicking a desktop window.
- The macOS demo was used during development. Full desktop review/apply
  clicking and Windows/Linux startup have not been verified for this build.
- Queries return asserted statements, not reasoner-derived answers.
- KGCL has known limitations: AUTOID is not connected to Protégé's ID settings;
  some edge operations reject imported classes or owl:Thing. Review the
  preview before applying a proposal.

Source commits and artifact hashes are recorded in BUILD-INFO.json.
Please report the platform, prompt/KGCL, expected result and relevant log at:
https://github.com/musen-lab/protege/issues
