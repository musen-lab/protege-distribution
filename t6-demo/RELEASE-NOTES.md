A test build combining **T6.1, T6.3, T6.4 and T6.5** in Protégé 6:

- Ten read-only ontology query tools, with a direct Query Tools view.
- Chat using a local or OpenAI-compatible model; tool calls appear in the transcript.
- KGCL proposals that open for review without applying changes.
- Grouping, sorting, before/after details, hierarchy following, and application with Undo.

This combines the existing KGCL implementation with the current registry, query tools and chat. The feature branches have not been merged upstream.

### Download and try

| Package | Use it on |
| --- | --- |
| `*-mac-arm64.zip` | Apple Silicon Mac; Java 25 included |
| `*-win-x64.zip` | Windows x64; Java 25 included |
| `*-linux-x64.tar.gz` | Linux x64; Java 25 included |
| `*-platform-independent.zip` | A supported platform with Java 25 installed, including Intel Macs |

1. Extract the whole package and launch Protégé. Open the included `pizza.owl`.
2. Choose **Tools → Query Tools…** to try queries without a model.
3. For chat, enable **Window → Tabs → LLM Chat** and configure the model through **Settings**.
4. For local Ollama, install it from [ollama.com](https://ollama.com/download), open it, and run `ollama pull qwen3:14b`. This downloads about 9 GB; the model is not included in this release. Set the server to `http://localhost:11434/v1`, model to `qwen3:14b`, leave the key blank, and use **Test connection**.
5. Ask: **Find Margherita and propose adding the definition 'A demo definition for review.' Open it for review without applying it.**
6. Inspect **KGCL Review**, then choose **Apply all** if wanted. Ask chat to read the definition again. **Edit → Undo** should restore the original ontology.

The included `demo-changes.kgcl` also provides a two-line create-class/parent review example. `README.txt` has the full walkthrough, including reading and writing KGCL files.

### Checks and limits

- Query core: **101 tests passed**. Chat: **17 tests passed**. UI tools: **17 tests passed**.
- KGCL: **350 unit tests and 16 integration tests passed**, including Undo and a 10,000-change review on a generated 50,000-class ontology.
- OSGi loading and schemas checked with **all 22 tools** together.
- A real local `qwen3:14b` conversation completed search → KGCL proposal → real review session, leaving the in-memory test ontology unchanged. This check used a review callback, not desktop clicking.
- Full desktop review/apply clicking and Windows/Linux startup remain to be checked for this build. Please treat these packages as a preview for testing.
- Queries are asserted, not reasoner-derived. KGCL AUTOID is not connected to Protégé's ID settings; some edge operations reject imported classes or `owl:Thing`.

### Source revisions

Integration branch: `feat/T6_1-T6_3-T6_4-T6_5-kgcl-chat-integration`. The source spans several repositories; the distribution branch pins them together.

| Component | Commit |
| --- | --- |
| protege | [14df65e3](https://github.com/musen-lab/protege/commit/14df65e3e607d0015e742df2a76f8af4d272309f) |
| model | [8c74b7d5](https://github.com/musen-lab/protege-llm-plugin/commit/8c74b7d511d37ae678861c54b897e87c2fc5c36f) |
| chat | [87f79cae](https://github.com/musen-lab/protege-llm-chat-plugin/commit/87f79cae094e23e267a6fb4f20849ed2ee3e3ec5) |
| ui | [aa09eab9](https://github.com/musen-lab/protege-ui-tools-plugin/commit/aa09eab9cb0e180c4176a512074659fc1df3fb4e) |
| kgcl | [44a5d180](https://github.com/musen-lab/protege-kgcl-plugin/commit/44a5d180098b345a5a8de157b3ffa2095c6af05e) |

`BUILD-INFO.json` records the exact source revisions and input artifact hashes. `SHA256SUMS.txt` covers the downloadable packages and standalone guides. Report test results or problems in [musen-lab/protege issues](https://github.com/musen-lab/protege/issues), including your platform, prompt/KGCL, expected result and relevant log.
