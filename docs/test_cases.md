# Manual test cases and traceability (Week 3)

Requirements: R1 register a new user; R2 reject a duplicate e-mail; R3 log in with valid credentials;
R4 reject invalid credentials; R5 log out; R6 search products; R7 view product details;
R8 add products to the cart; R9 change cart quantity; R10 remove cart items;
R11 review address and order summary; R12 place an order with dummy payment; R13 handle checkout with an empty cart.

A scenario **passes** only if every verification holds and no unexpected exception occurs.
Every failure is classified (application defect / site or network / advert overlay / locator change / test-code defect).

| ID | Req | Scenario and precondition | Expected result | Type | Tag | Automated in |
|---|---|---|---|---|---|---|
| TC-01 | R1 | Register a new user with unique synthetic details. Pre: e-mail not registered | Account created; user shown as logged in | Positive | Smoke | test_registration.py |
| TC-02 | R3 | Log in with valid credentials. Pre: account exists | Logged-in indicator with user name shown | Positive | Smoke | test_login_logout.py |
| TC-03 | R5 | Log out. Pre: user logged in | Login page shown; logged-in indicator gone | Positive | Smoke | test_login_logout.py |
| TC-04 | R4 | Log in with a wrong password. Pre: e-mail registered | Error message; user stays logged out | Negative | Regression | test_login_logout.py |
| TC-05 | R4 | Log in with an unregistered e-mail | Same error message; user stays logged out | Negative | Regression | test_login_logout.py |
| TC-06 | R2 | Register with an existing e-mail | "Email already exists" message; no second account | Negative | Regression | test_registration.py |
| TC-07 | R1 | Submit sign-up form with empty mandatory fields | Form not submitted; stays on page | Negative | Regression | test_registration.py |
| TC-08 | R6 | Search with a term that matches products | Every listed product matches the term by name or category | Positive | Smoke | test_product_search.py |
| TC-09 | R6 | Search with a term that matches nothing | No product listed | Negative | Regression | test_product_search.py |
| TC-10 | R7 | Open a product detail page | Name, price and availability shown | Positive | Regression | test_product_search.py |
| TC-11 | R8 | Add one product to the cart. Pre: cart empty | Cart holds the product, quantity 1 | Positive | Smoke | Week 9 |
| TC-12 | R8 | Add several products | Each listed; amounts equal price x quantity | Positive | Regression | Week 9 |
| TC-13 | R9 | Set a valid quantity (boundary 1, typical value) | Cart quantity equals value entered | Positive | Regression | Week 9 |
| TC-14 | R9 | Set an invalid quantity (0, negative) | No zero/negative item in cart; behaviour recorded | Negative | Regression | Week 9 |
| TC-15 | R10 | Remove an item. Pre: cart has items | Item removed; empty-cart message if none left | Positive | Regression | Week 9 |
| TC-16 | R13 | Open checkout with an empty cart | Checkout cannot start; user informed | Negative | Regression | Week 11 |
| TC-17 | R11 | Review address and order summary | Matches account and cart data | Positive | Regression | Week 11 |
| TC-18 | R12 | Place an order with dummy card details | Order-confirmation message shown | Positive | Smoke | Week 12 |
| TC-19 | R12 | Submit payment with a mandatory field missing | Order not placed; stays on payment page | Negative | Regression | Week 12 |
| TC-20 | R1-R12 | End-to-end: register, add product, check out, confirm | All steps succeed | Positive | Smoke | Week 12 |
