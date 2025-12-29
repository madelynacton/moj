#### ICE 1: MoJ Kickoff - Repo & Round-Trip Sync
* **Date:** 2025-10-20
* **Team Members Present:** `@github-dchuri`, `@github-actonm`, `@github-jneblett`, `@github-mjmindy`, `@github-jnzheng`
* **Roles:**
* Repo Admin: `@github-dchuri`
* Process Lead: `@github-actonm`
* Dev Crew: `@github-jneblett`,`@github-mjmindy`, `@github-@jnzheng`
* **Summary of Work:** Created the repo. The Process Lead pushed the test
scaffold (Sync 1). The Dev Crew locally verified `pytest` and `flask run`
*before* pushing the `app.py` file. Completed a final round-trip sync
(Sync 2).
* **Evidence & Reflection:** In Part 5, the `Dev Crew` manually ran pytest
to get local evidence. This process relies on trust. What is the
professional risk of a workflow that relies on trusting every engineer to
remember to run tests, and how does this build the case for automation
(CI)?

Possible risks with manual testing include running tests incorrectly, inconsistent environments or differences in git log, and also delays in production.

Automation (CI) helps because it automatically runs code when pushed/updated. It also prevents merging before passing tests which helps with catching bugs and errors and also helps to keep environments consistent.


#### ICE 2: The CI/CR "Fire Drill"
* **Date:** 2025-10-22
* **Team Members Present:** actonm, dchuri, mjmindy, jneblett, jnzheng
* **Roles:**
* Repo Admin: @actonm
* Dev Crew: @jneblett , @mjmindy, @jnzheng
* Process Lead: @dchuri
* **Summary of In-Class Work:**
In Class: We ran into errors with the yml spacing as well as issues with Python that will be resolved during our standup meeting. The remainder of this log will be completed after completion of ICE 2.

* **Summary of Out of Class Work**
We fixed our initial errors by running the provided command from the professor in administrator mode for command prompt.

We successfully validated our team's CI/CR
process.
1. `Dev Crew` pushed `main.yml` and got a **Green Check ✅ **.
2. `Dev Crew` pushed a failing test, getting a **Red X ❌ **.
3. `Process Lead` opened a PR and assigned all members.
4. The entire team commented, and the `Repo Admin` formally
**"Requested Changes"  **.
5. `Dev Crew` pushed the fix, getting a new **Green Check ✅ **.
6. `Repo Admin` **"Approved" 👍 ** the PR.
* **Evidence & Reflection:** We just proved our *team's process* works.
How does this in-class "validation sprint" help de-risk the *individual*
homework, where every member has to do this loop themselves?
This sprint helped take the risk out of the homework because we got to set everything up and fix issues together first. Now that we know the CI pipeline works and understand the red 'x' to green check mark process it will be easier to see when problems arise and see the provided specific error messages to help us in resolving the errors.

* **Homework Evidence Links (To be filled out by 11:59 PM):**
* `@jnzheng`: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/4]
* `@actonm`: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/6]
* `@mjmindy`: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/5]
  `@jneblett : [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/7]
* `@dchuri`: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/8]

#### ICE 7: The Ministry's Filing Cabinet
* **Date:** 2025-XX-XX
* **Team Members Present:** @mjmindy, @jneblett, @actonm, @jnzheng ,@dchuri
* **Roles:**
    * Repo Admin: @mjmindy
    * Process Lead: @jneblett
    * Dev Crew: @actonm, @jnzheng
* **Summary of Work:** Our team set up SQLAlchemy and Flask-Migrate with SQLite, created the User and Joke models, and ran the initial migration to generate our database schema. This laid the groundwork for storing user and joke data in our app moving forward.
* **Evidence & Reflection:** Look at the `migrations/versions/....py` file. In your own words, what is the purpose of the `upgrade()` function vs. the `downgrade()` function?

The upgrade() function updates the database to match the new changes we made, like adding tables or columns. The downgrade() function basically undoes those changes and takes the database back to how it was before. It’s a way to move forward or back between different versions of the database when we make updates.

#### ICE 8: Enforcing Quality (The Refactoring Workshop)
* **Date:** 2025-10-29
* **Team Members Present:** @mjmindy, @jneblett, @actonm, @dchuri, @jnzheng
* **Roles:**
    * Repo Admin: @jneblett
    * Dev Crew: @dchuri ,@mjmindy
    * Process Lead: @actonm ,@jnzheng
* **Summary of Work:** Refactored the Flask application from a single `app.py` file into the new `moj/` package structure, fixed all import paths, added the automated "proof of life" pytest for the `'/'` route, and configured a new Flake8 linting job in the GitHub Actions CI workflow.
* **Evidence & Reflection:** Our team believes that `pytest` provides the most immediate value because it verifies that the app’s core functionality works after every change, catching errors early in development. However, we also see that `flake8` adds long-term value by enforcing consistent, clean code that prevents style-related issues in future sprints.

#### HW 3: The Linter Audit
* **Date:** 2025-11-1
* **Team Members & Files Cleaned:**
    * `moj/__init__.py`: `@actonm`
    * `moj/config.py`: `@jnzheng`
    * `moj/models.py`: `@dchuri`
    * `tests/conftest.py`: `@mjmindy`
    * `tets/test_models.py`: `@jneblett`
* **Reflection Files Submitted:**
    * [x] `reflections/lec4-actonm.md`
    * [x] `reflections/lec4-@jnzheng.md`
    * [x] `reflections/lec4-dchuri.md`
    * [x] `reflections/lec4-@mjmindy.md`
    * [x] `reflections/lec4-@jbneblett.md`
* **Summary of Work:** The team audited all existing .py files to fix style errors *locally*. Once all files were clean and reflections were submitted, the Process Lead added the `lint` job to `main.yml`, which passed on its first run.

#### ICE 9: The "Front Door" (User Registration & Login)
* **Date:** 2025-11-03
* **Team Members Present:** @mjmindy, @jneblett, @actonm, @dchuri, @jnzheng
* **Roles:**
    * Repo Admin: @mjmindy
    * Process Lead: @actonm
    * Dev Crew: @jnzheng, @jbneblett, '@dchuri
* **Summary of Work:** Installed flask-wtf, defined the `LoginForm` and `RegistrationForm` in `forms.py`, and implemented the `login` and `register` routes in `routes.py` to handle form validation and user creation.
* **Evidence & Reflection:** The purpose of form.validate_on_submit() is to determine whether a form has been submitted and whether the submitted data is actually valid. It returns True only when first, the current request is a POST request, and second, all validators defined on the form fields must pass, meaning the data meets all the required rules.

#### ICE 10: The "Profile Page" (A Filtered Read)
* **Date:** 2025-11-05
* **Team Members Present:** @mjmindy, @jneblett, @actonm, @dchuri, @jnzheng
* **Roles:**
    * Repo Admin: @mjmindy
    * Process Lead: @jnzheng
    * Dev Crew: @jneblett, @actonm, @dchuri
* **Summary of Work:** [Created a new dynamic route `/profile/<username>`, built the `profile.html` template to render a user's jokes, and updated the navigation and index page to link to it.]
* **Evidence & Reflection:** .first_or_404() returns the first matching record or automatically sends a 404 error if none is found. It’s better than .first() because it prevents errors and clearly indicates that the requested resource doesn’t exist.

#### HW 4: Change Password Feature (Team Best)
* **Date:** 2025-11-6
* **Team Members Present:** @mjmindy, @jneblett, @actonm, @dchuri, @jnzheng

* **Individual PRs (Required for individual credit):**
    * @mjmindy: https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/17
    * @jnzheng: https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/16
    * @dchuri: https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/18
    * @actonm: https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/13
    * @jneblett: https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/15

* **"Team Best" Selection:**
    * **Chosen PR:** https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/17
    * **Justification:** Matthew's PR had the cleanest tested code while also successfully completing the extra credit challenge.

#### HW 5: Edit and Delete Jokes (Team Best)
* **Date:** 2025-11-7
* **Team Members Present:** @mjmindy, @jneblett, @actonm, @dchuri, @jnzheng

* **Individual PRs (Required for individual credit):**
    * @mjmindy: https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/24
    * @jnzheng: https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/21
    * @dchuri: https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/22
    * @actonm: https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/23
    * @jneblett: https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/25

* **"Team Best" Selection:**
    * **Chosen PR:**  https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/24
    * **Justification:** Matthew's PR had the cleanest tested code and the tests were comprehensive.

#### ICE 11: Admin Powers & Inheritance
* **Date:** 2025-11-10
* **Team Members Present:** @mjmindy, @jneblett, @actonm, @dchuri, @jnzheng
* **Roles:**
    * Repo Admin: @jnzheng
    * Dev Crew (Backend): @jneblett, @mjmindy
    * Process Lead: @dchuri
    * QA Crew: @actonm
* **Summary of Work:** Refactored the app to use .env files, added a 'flask init-admin' command, and built an admin-only 'Edit Joke' feature using form and template inheritance.
* **Evidence & Reflection:** Using inheritance for JokeForm and edit_joke.html makes the code more maintainable and flexible, allowing shared logic and layouts to be reused. Adding the justification field shows how decoupling front-end and back-end increases flexibility, but it adds complexity and can make debugging or tracking changes harder over time.

#### ICE 12: "Joke Ratings" (Many-to-Many)
* **Date:** 2025-11-12
* **Team Members Present:** @mjmindy, @jneblett, @actonm, @dchuri, @jnzheng
* **Roles:**
    * Repo Admin: @mjmindy
    * Process Lead: @jneblett
    * Dev Crew (Backend): @actonm, @dchuri
    * QA Crew: @jnzheng
* **Summary of Work:** Implemented a full-stack 'Joke Rating' feature. This required creating a new 'Rating' association model (many-to-many), building a form, adding business logic to the route (no self-rating), and testing all new logic.
* **Evidence & Reflection:** This task was useful for understanding many-to-many relationships. Building the ratings system was a good example of how to manage complex associations while following rules like preventing users from rating their own joke. This same pattern could be applied to user-interactive features like comments with timestamps or favorites/likes.

### Assignment 11 (A11): Admin Modify User
* **Date:** 2025-11-12
* **Chosen PR:** [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/30]
* **Justification:** Maddi's code passed all flake and pytests and did not have any flake errors at the time of discussion. Also extra credit was implemented.
* **Individual Contributions:**
    * **`@actonm`**: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/28]
    * **`@jnzheng`**: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/31]
    * **`@mjmindy`**: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/32]
    * **`@dchuri`**: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/33]
    * **`@jneblett`**: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/34]

* **Reflection:** This was a good teamwork exercise since we had to merge changes from multiple branches. The hardest part was resolving merge conflicts while keeping everyone’s updates working.


#### HW 7 (A13): The "@admin_required" Decorator
* **Date:** 2025-11-14
* **Chosen PR:** [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/36]
* **Justification:** Mathew's code included the extra credit and easiest to merge at the time of the meeting.
* **Individual Contributions:**
    * **`@actonm`**: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/35]
    * **`@mjmindy`**: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/36]
    * **`@dchuri`**: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/40]
    * **`@jneblett`**: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/39]
    * **`@jnzheng`**: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/38]

* **Reflection:** Decorators let us remove repeated admin and author checks and consolidate them in one place, improving readability and maintainability across the app.

#### ICE 13: "The Logging Service"
* **Date:** 2025-11-17
* **Team Members Present:** @mjmindy, @jneblett, @actonm, @dchuri, @jnzheng
* **Roles:**
    * Repo Admin: @mjmindy
    * Dev Crew (Backend): @actonm
    * Process Lead: @dchuri
    * QA Crew: @jneblett, @jnzheng
* **Summary of Work:** Paid off our technical debt by creating a new 'UserAction' model with class constants. We refactored the 'admin_edit_joke' route to 'connect the wire' and save the justification to this table. The admin panel is now a full audit log viewer, and our tests confirm the log is created.
* **Evidence & Reflection:** We built a UserAction table to track what users do. We need to think about who owns this data, if users can delete their history, and how to keep it secure. Also, what happens when the table gets really big? Logging is helpful, but it comes with privacy and responsibility concerns.

#### ICE 14: "Paying Our Debt" (Security Refactor & Testing)
   * **Date:** 2025-11-19
   * **Team Members Present:** @mjmindy, @jneblett, @actonm, @dchuri, @jnzheng
   * **Roles:**
       * Repo Admin: @actonm
       * Process Lead: @mjmindy
       * QA Crew: @jneblett
   * **Summary of Work:** Refactored the app to securely load the SECRET_KEY from the .env file, paying off our technical debt. Added a new security test (test_xss_attack_is_escaped) to prove our app is safe from XSS.
   * **Evidence & Reflection:** It is still important for us to write the test because it prevents changes from breaking XSS protection unintentionally and shows future developers that escaping in this position is intentional and required. The test is important to protect us from future, potentially accidental, changes like diabling auto-escaping, switching to a different rendering method, and other refactoring mistakes.



#### HW 9 (A14): The Full-Stack Logger
* **Date:** 2025-11-19
* **Chosen PR:** https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/48
* **Justification:** Justin's code was error free and passed all pytests and flake checks.
* **Individual Contributions:**
    * **`@actonm`**: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/43]
    * **`@jneblett`**: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/46]
    * **`@mjmindy`**: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/44]
    * **`@dchuri`**: [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/45]
* **Reflection:** We learned how user activity logging can be integrated throughout the app with minimal changes to existing routes. The most challenging part for us was dealing with session-scoped database issues in the tests.


* **Date:** 2025-XX-XX
* **Team Members Present:** @mjmindy, @jneblett, @actonm, @dchuri, @jnzheng
* **Roles:**
    * Repo Admin: @actonm
    * Process Lead: @mjmindy
    * QA Crew: @jneblett
* **Summary of Work:** Refactored the app to securely load the SECRET_KEY from the .env file, paying off our technical debt. Added a new security test (test_xss_attack_is_escaped) to prove our app is safe from XSS.
* **Evidence & Reflection:** It is still important for us to write the test because it prevents changes from breaking XSS protection unintentionally and shows future developers that escaping in this position is intentional and required. The test is important to protect us from future, potentially accidental, changes like diabling auto-escaping, switching to a different rendering method, and other refactoring mistakes.

#### HW 7: Pragmatic Engineering (A 12-Factor App Analysis)
* **Date:** 2025-12-1
* **Team Members Present:** `@actonm`, `@mjmindy`, `@jnzheng`, `@jneblett`, `@dchuri`
* **Link to Final Report:** [https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/blob/hw7-12factor-report/REPORT.md]
* **Assigned Rules:**
    * `@actonm`: Rule 1: Codebase
    * `@jneblett`: Rule 2: Dependencies
    * `@dchuri`: Rule 3: Config
    * `@jnzheng`: Rule 5: Build, Release, Run
    * `@mjmindy`: Rule 6: Processes

* **Summary of Work:** For this assignment, each team member analyzed one of the 12-Factor App rules and documented a real-world justified violation, its rationale, trade-offs, and forward-thinking improvements. Together, these analyses form a collective report demonstrating our understanding of how modern software systems apply — and intentionally break — the 12-Factor principles.

#### ICE 15: "Shipping Containers"
* **Date:** 2025-12-1
* **Roles:**
    * Repo Admin: @jnzheng
    * Dev Crew (Systems): @mjmindy, @jneblett
    * Process Lead (Ops): @dchuri
    * QA Crew: @actonm
* **Summary:** Containerized the MoJ app. Created a Dockerfile and docker-compose.yml. Successfully migrated from SQLite to a persistent PostgreSQL container instance.
* **Evidence:**
    ![Alt text](/docker.png?raw=true "Docker")
    ![Alt text](/image.png?raw=true "Localhost")

#### ICE 16: "The AI Rater"
* **Date:** 2025-12-3
* **Roles:**
    * Repo Admin: @jnzheng
    * Process Lead (Ops): @actonm
    * Dev Crew (Backend): @dchuri, @jneblett
    * QA Crew: @mjmindy
* **Summary:** Added the 'ai-service' container to our stack. Updated routes.py to send new jokes to the AI service via HTTP POST. Successfully verified that the AI returns a rating flash message.

#### HW 10 (A15): The Deployment Spec
* **Date:** 2025-12-5
* **Chosen PR:** https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/54
* **Justification:** Matthew's implementation ran properly and included the extra credit.
* **Reflection:** We use boot.sh because migrations need to run when the container starts, not when the image is built. The Dockerfile is for building artifacts, not running deployment tasks.

#### HW 11 (A16): Persisting the AI Analysis
* **Date:** 2025-12-8
* **Chosen PR:** https://github.iu.edu/FA25-SE1-Team09/FA25-SE1-Team09-moj/pull/56
* **Justification:** Matthew's implementation was the one that worked properly.
* **Reflection:** flask db migrate doesn't actually change the database, but instead records what should change depending on what we have changed in the code. flask db upgrade is what actually does the changing by applying the migration to our database. migrate only prepares the changes and upgrade applies them.

#### ICE 17: "The API Blueprint"
* **Date:** 2025-12-8
* **Roles:**
    * Repo Admin: `@jnzheng`
    * Process Lead: `@jneblett`
    * Dev Crew (API): `@dchuri`
    * QA Crew: `@mjmindy`, `@actonm`
* **Summary:** Created the /api/jokes endpoint returning a list of jokes as JSON. Installed and configured flask-cors to allow external access. Migrated database outside of container so boot.sh uses up to date migrations.
* **Evidence:**
    ![Alt text](/ICE17_proof.png?raw=true "api/jokes")

