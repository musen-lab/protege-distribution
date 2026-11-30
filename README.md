# Protégé distribution

Build files for Protégé distributions with additional plugins.

## T6 AI and KGCL preview

Branch `feat/T6_1-T6_3-T6_4-T6_5-kgcl-chat-integration` records the combined
Protégé 6 / Java 25 demo. It combines ten query tools, the model/chat and UI
plugins, and KGCL proposal/review/application. The source changes remain in
their respective repositories; [t6-demo/sources.json](t6-demo/sources.json)
pins every commit, including the musen-lab fork of the KGCL plugin.

[t6-demo/README.txt](t6-demo/README.txt) contains setup instructions, prompts,
a review/apply/Undo walkthrough, and validation limits. The model is downloaded
separately. Every platform package includes that guide, `pizza.owl`,
`demo-changes.kgcl`, and a `BUILD-INFO.json` with source and artifact hashes.

### Reproduce the package

Use Java 25, Maven, Python 3, and Git. Clone each repository in the manifest
into its `checkout` directory under a common workspace, and check out its
exact `commit`. Access to the plugin repositories may be needed.

From that workspace, build the pinned sources:

```sh
mvn -f protege-query-tools-59/pom.xml -pl protege-ai-core -am install
mvn -f protege-query-tools-59/pom.xml -pl protege-desktop -am -Dmaven.test.skip=true package
mvn -f protege-llm-plugin/pom.xml install
mvn -f protege-llm-chat-plugin/pom.xml verify
mvn -f protege-ui-tools-plugin/pom.xml -Pquery-tools verify
mvn -f protege-kgcl-plugin/pom.xml verify
```

Then, from this repository:

```sh
python3 scripts/package-t6-demo.py --workspace /path/to/workspace --output target/t6-preview
```

The packager checks source revisions and tracked edits, adds the four plugins
to clean desktop archives, preserves launcher modes, and verifies the added
files in every resulting archive. `SHA256SUMS.txt` covers the four packages,
setup guide and build information. It uses the Protégé 6 desktop assemblies;
the existing Maven distribution and JHU workflows still target Protégé 5.6.

Only the plugin changes and packaging recipe are on these feature branches;
this preview does not indicate that the upstream work has been merged.
