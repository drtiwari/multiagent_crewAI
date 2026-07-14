# SrMultiagent Project Rules & Guidelines

## 🗺️ Codebase Architecture Map
Before running file searches, grep patterns, or opening multiple files to understand how backend modules fit together, read the central [Codebase Reference Map](../docs/codebase_reference.md). It lists all file and module docstrings, structures, layouts, and schemas across `src/` and the project root.
- **CRITICAL TRIPLE-UPDATE RULE**: If you modify the purpose, imports, endpoints, or execution layouts of any module in `src/` or the project root, or make major architectural changes, you MUST execute THREE documentation updates:
  1. The central `codebase_reference.md` map.
  2. The actual module docstring (e.g. `""" ... """`) at the top of the modified `.py` file itself.
  3. The relevant documentation files present in the `docs/` folder.
  NEVER update one without updating the others. Always read the top of the `.py` file to verify its current docstring.

## 🛡️ Static Type Checking
- **Mypy Validation Rule**: After modifying Python code in the `src/` directory or root scripts, you MUST run `.venv\Scripts\mypy.exe main.py src/` to ensure no static typing errors have been introduced. Resolve any new type errors before considering the task complete.

## 📝 Code Documentation
- **Docstring Rule**: Ensure that all new or modified code includes comprehensive function-level, class-level, and module-level docstrings describing intent, arguments, and return types.

## 🔍 CodeGraph
In repositories indexed by CodeGraph (a `.codegraph/` directory exists at the repo root), reach for it BEFORE grep/find or reading files when you need to understand or locate code:
- **MCP tool** (when available): `codegraph_explore` answers most code questions in one call — the relevant symbols' verbatim source plus the call paths between them, including dynamic-dispatch hops grep can't follow. Name a file or symbol in the query to read its current line-numbered source. If it's listed but deferred, load it by name via tool search.
- **Shell** (always works): `codegraph explore "<symbol names or question>"` prints the same output.
