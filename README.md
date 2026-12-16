# API Practice

Small Python exercises on made-up data:

- Count failed requests per endpoint and sort them.
- Find where a run of successful statuses first reaches a target length.
- Combine role permissions and validate a short name.

## What you need

- Python 3.10 or newer (no other packages)

## Steps

1. Get the code:

   ```sh
   git clone https://github.com/tony-workbench/api-practice.git
   cd api-practice
   ```

2. Run the tests (19 tests; the two authorization tests run 16 permission and 32 name cases):

   ```sh
   PYTHONPATH=src python3 -m unittest discover -s tests -v
   ```

3. Optional: try the functions. Start Python with the source folder on the path:

   ```sh
   PYTHONPATH=src python3
   ```

   Then call them:

   ```python
   from api_practice.analysis import api_error_summary, recovery_index
   from api_practice.authorization import effective_permissions, name_error

   api_error_summary([("a", 200), ("b", 500), ("a", 401), ("b", 503)])  # [("b", 2), ("a", 1)]
   recovery_index([500, 200, 204, 500, 200], 2)                          # 2
   effective_permissions(["reader", "editor"],
                         {"reader": ["read"], "editor": ["read", "write"]},
                         ["write"])                                       # ["read"]
   name_error("ab-")                                                      # "character:2"
   ```

## Docs

- [docs/notes.md](docs/notes.md): what each exercise shows and the rules behind it

## Licence

[MIT](LICENSE)
