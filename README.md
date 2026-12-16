# Testing practice: library-loan helpers

## How to run the tests

From this folder, run:

```bash
python -m unittest -v
```

`unittest` is included with Python, so no third-party packages are needed.

## Tests I added

- `test_member_below_limit_can_borrow`: confirms a member with two current loans can borrow one more.
- `test_member_at_limit_cannot_borrow`: checks the exact maximum boundary; a member with three loans cannot take a fourth.
- `test_member_above_limit_cannot_borrow`: confirms a member already above the maximum is also not eligible.
- `test_negative_loan_count_raises_value_error`: verifies that a negative loan count raises `ValueError`.
- `test_late_return_reports_whole_days_late`: checks that a return three days after the due date reports three days late.
- `test_on_time_return_reports_zero_days_late`: checks that a return on the due date reports zero days late.
- `test_early_return_reports_zero_days_late`: checks that an early return also reports zero days late.

The two supplied example tests for `due_date` and `shelf_code` are retained.

## The bug I found

- **Which test failed first, and what it expected:** `test_member_at_limit_cannot_borrow` failed. It expected `can_borrow(3)` to return `False`.
- **The line that was wrong:** In `loans.py`, `can_borrow` returned `current_loans <= MAX_LOANS`.
- **Why it was wrong:** `can_borrow` answers whether the member may borrow *one more* book. If the member already has three books, allowing another would result in four books, exceeding `MAX_LOANS`. The inclusive `<=` comparison treated the maximum existing count as eligible.
- **How I fixed it:** Changed the comparison to `current_loans < MAX_LOANS`. A member with two loans can borrow one more; a member with three cannot. The negative-count `ValueError` check remains unchanged.

## Final result

The complete suite passes: **9 tests**, including the two supplied examples and seven added tests.

See `test-output.txt` for the final verbose test run. The failing run that exposed the bug was performed before the fix; its failure is documented above.
