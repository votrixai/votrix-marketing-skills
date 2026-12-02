# `votrix tools integrations` — Connected Third-Party Apps

Connect external SaaS accounts (such as Gmail and other supported toolkits), discover available actions, inspect live schemas, validate payloads via dry-run, and execute actions. Requires a CLI key with `tools:integrations` scope.

## Commands

```bash
votrix tools integrations toolkits list
votrix tools integrations connections [list] [--toolkit APP]
votrix tools integrations link <APP> [--no-browser] [--no-wait]
votrix tools integrations search <QUERY> [--toolkit APP] [--limit N]
votrix tools integrations execute <ACTION> --get-schema
votrix tools integrations execute <ACTION> [-d|--data JSON|@FILE|-] [--account ID] [--dry-run]
```

## Mandatory Safe Execution Sequence

Never call `execute` blind. Always follow this 5-step sequence:

1. **Discover & check connection**:
   - `toolkits list` works offline and lists supported app slugs.
   - `connections --toolkit <APP>` returns linked accounts (`account_id` and status).
2. **Authorize if needed**:
   - Run `votrix tools integrations link <APP> --no-browser` and give the returned hosted OAuth `url` to the user.
   - Once the user completes authorization, re-run `connections` to confirm status and obtain `account_id`.
3. **Search action slug**:
   - Run `search "<intent>" --toolkit <APP>` to get exact executable action slugs and `needs_connection`.
4. **Inspect schema & dry-run**:
   - Run `execute <ACTION> --get-schema` to read exact `parameters`, cross-field `rules`, and `input_schema`.
   - Run `execute <ACTION> --dry-run -d '{...}' [--account ID]` to validate arguments and account selection before mutating anything. (Dry-run refuses if multiple accounts are connected and `--account` is omitted.)
5. **Execute**:
   - Run `execute <ACTION> -d '{...}' [--account ID]` only after dry-run returns `valid: true` and any external write/send action has user approval.

## Example

```bash
votrix tools integrations connections --toolkit gmail
votrix tools integrations search "fetch unread emails" --toolkit gmail
votrix tools integrations execute GMAIL_FETCH_EMAILS --get-schema
votrix tools integrations execute GMAIL_FETCH_EMAILS --dry-run -d '{"query":"is:unread"}'
votrix tools integrations execute GMAIL_FETCH_EMAILS -d '{"query":"is:unread"}'
```
