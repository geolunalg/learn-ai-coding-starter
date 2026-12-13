# Parser conventions

`parser.py` is a recursive-descent parser; `ast.py` defines the nodes it builds. The grammar lives in `docs/spec.md` under "Grammar", and these conventions keep the two in step.

## One method per grammar rule

- Every rule in the spec's grammar gets exactly one `Parser` method named after the rule: `logic_or`, `logic_and`, `equality`, `comparison`, `term`, `factor`, `unary`, `call`, `primary`, and so on.
- A method consumes its whole rule and returns its node. Do not split one rule between a method and a tail helper; fold the loop into the rule's method. (`factor`/`factor_tail` is an existing exception — do not add more.)
- Do not inline a named rule into its caller; add a method instead. (`arguments` is currently inlined in `call`.)
- Dispatch methods (`top_level`, `declaration`, `statement`, `primary`) are the only places a method chooses between rules. They still parse exactly one rule, then return.
- Helpers such as `expect`, `match`, `advance`, and `terminator` are not grammar rules and may be reused freely.
- When the grammar changes, add, rename, or remove the matching method in the same change and update `docs/spec.md`.

## Syntax errors describe the token that was found

- Report failures through `self.error(token, message)` so the message names both the expectation and the offending token: `expected '}' to close block, found 'slop'`.
- At end of file, `error` produces `expected …, but reached end of file`. Do not claim a token was found when there is none.
- Pass the token the user must fix: `self.peek()` when a token is missing, the current token when it is unexpected.
- Never emit a bare "invalid syntax" or a message without the found token.
- Quote the lexeme verbatim and keep `✨`, curly quotes, and other non-ASCII characters intact.
- Keep `…, found '…'` as the suffix; tests assert on these messages, so update them when a message changes.
