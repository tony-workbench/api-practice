# Exercise notes

What each exercise shows and the points behind it.

## Failure summary

Code: `count_failures` and `api_error_summary` in [src/api_practice/analysis.py](../src/api_practice/analysis.py)

- A dictionary counts repeated failures per endpoint; a set of names could not.
- A failure is any status of 400 or higher.
- The sort key `(-count, endpoint)` puts the most failures first and breaks ties by name.

## Recovery run

Code: `recovery_index` in [src/api_practice/analysis.py](../src/api_practice/analysis.py)

- Only 200–299 counts as a success, so 199 and 300 both break a run.
- Any non-success resets the run to zero.
- The result is the index where the first qualifying run ends, or -1 if no run is long enough.
- `needed` below 1 raises `ValueError`, because an empty run has no end index.

## Role permissions

Code: `effective_permissions` in [src/api_practice/authorization.py](../src/api_practice/authorization.py)

- Grants from all roles go into a set, which removes duplicates.
- Unknown roles grant nothing and do not remove earlier grants.
- Denials are applied after every grant, so no later role can add a denied permission back.
- The result is sorted, so role order never changes the answer.
- Logging in identifies a user; it does not grant delete permission.

## Name validation

Code: `name_error` in [src/api_practice/authorization.py](../src/api_practice/authorization.py)

- Rules: 3–8 characters, starts with `a`–`z`, then only ASCII lowercase letters, digits or `_`.
- Errors come in a fixed order: `length`, then `start`, then `character:<index>` for the first forbidden character.
- Length is checked first so an empty string never reaches `text[0]`.
- The original text is checked as given: no trimming, no lowercasing.

## Scope

Pure functions on made-up data. No HTTP requests and no checks for malformed input beyond `needed`.
