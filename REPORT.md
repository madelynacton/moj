# HW 7 – Pragmatic Engineering: 12-Factor App Analysis

## Table of Contents
Rule 1: Codebase (actonm)
Rule 2: Dependencies (jneblett)
Rule 3: Config (dchuri)
Rule 5: Build, Release, Run (jnzheng)
Rule 6: Processes (mjmindy)

---

# Team Analysis Sections

## [Name] — Rule [X: Rule Name]

<details>
  <summary><strong>Rule I: Codebase — Analysis by Maddi Acton</strong></summary>

<br>

# Rule I: Codebase — Analysis by Maddi Acton

## 1. Summary of the Rule

**Rule I of the Twelve-Factor App** states:

> *One codebase tracked in revision control, with many deploys.*

This means:

- One project = **one Git repository**
- All environments (development, staging, production) share the **same codebase**
- Deployments differ by configuration, *not* by separate repos

A single source of truth improves consistency, maintainability, and deployment reliability.

---

## 2. A “Good” Violation of the Rule (Acceptable Exception)

A small indie video game studio maintains **multiple repositories** for the same game:

- A **PC features** repository
- A **console-specific** repository
- A **legacy tools and builds** repository

This setup is required because console development relies on **proprietary SDKs and licensing files** that legally **cannot** be stored alongside the PC codebase.

Because these constraints are external and non-negotiable, this represents a **valid and acceptable exception** to Rule I.

---

## 3. Rationale — Why This Violation Makes Sense

The violation is justified due to:

- Strict console platform rules for how SDKs and dev kits must be handled
- Legal restrictions preventing console SDKs from being stored in shared repositories
- Console updates requiring formal certification processes
- Different deployment pipelines for PC versus console builds
- Increased risk and complexity if all platforms were forced into a single repo

A unified repo would be slower, riskier, and could violate platform requirements.

---

## 4. Trade-offs of the Violation

Although justified, this approach introduces several disadvantages:

- Harder to identify differences between PC and console versions
- Code may be duplicated across repos
- Requires more effort to keep features synchronized
- More complicated onboarding for new team members
- Complex build pipelines and repository management

The studio accepts these trade-offs because there is **no practical or legal way** to place everything into a single repository.

---

## 5. Forward-Thinking Path (Extra Credit)

Even while breaking Rule I, the studio can still plan for long-term maintainability by:

### Recommended Improvements
- Extracting shared logic (physics, gameplay, data models) into a **shared core module/library**
- Separating platform-specific code into dedicated repos (PC-only, console-only)
- Linking repos using **Git submodules** or dependency managers
- Clearly documenting what belongs in the shared core

### Benefits of This Approach
- Ensures common game logic stays consistent
- Reduces duplication
- Makes repositories easier to maintain
- Provides a path to unify repos in the future if licensing rules change

They break Rule I for a good reason today, while still minimizing technical debt tomorrow.

---


</details>

<details>
  <summary><strong>Rule II: Dependencies — Analysis by Justin Neblett</strong></summary>

<br>

# Rule II: Dependencies — Analysis

## 1. Summary

**Rule II of the Twelve-Factor App** states:

> *Explicitly declare and isolate dependencies.*
Also:

- **Declare all dependencies** completely and exactly via a dependency manifest (package.json, Gemfile, requirements.txt, pom.xml)
- **Isolate dependencies** using tools that ensure no implicit dependencies "leak in" from the surrounding system
- **Never rely on system-wide packages** - if your app needs curl or ImageMagick, declare it explicitly
- **Apply uniformly** - use the same dependency specification in development and production

**Examples of proper tools**:
- Ruby: Bundler (Gemfile for declaration, `bundle exec` for isolation)
- Python: Pip (requirements.txt) + Virtualenv
- Node.js: npm/yarn (package.json)

A strict separation between declared dependencies and the system environment improves consistency, simplifies onboarding, and ensures reproducible builds.

---

## 2. A "Good" Violation

A game development studio building a **3D multiplayer game** relies on system-installed tools rather than declaring all dependencies:

- **Graphics drivers** (NVIDIA CUDA, Vulkan) installed at the OS level
- **Audio middleware** (FMOD, Wwise) with system-wide licenses
- **Platform SDKs** (Steam, Epic Games Store) that cannot be bundled

The build process expects these tools to exist on the system rather than isolating them within the application's dependency tree.

This setup is necessary because game engines and platform requirements make **true dependency isolation impractical**—these tools require kernel-level access, hardware drivers, and platform-specific installations that cannot be containerized or bundled.

Because these constraints are fundamental to game development workflows, this represents a **valid and acceptable exception** to Rule II.

---

## 3. Rationale

The violation is justified due to:

- **Graphics drivers** require direct hardware access and kernel modules that cannot be isolated
- **Platform SDKs** use DRM and licensing systems that prevent bundling
- **Anti-cheat systems** need kernel-level privileges and must be installed globally
- **Audio middleware** licensing forbids redistribution with applications


Attempting pure dependency isolation would be **technically impossible** and would break platform requirements, licensing agreements, and performance targets.

---


## 4. Trade-offs

Although justified, this approach introduces several disadvantages:

- **"Works on my machine" problems** - different team members may have different driver versions
- **Difficult onboarding** - new developers need extensive setup documentation
- **Build reproducibility issues** - cannot guarantee identical builds across machines
- **Platform fragmentation** - Windows vs. Linux vs. macOS setups differ significantly

The studio accepts these trade-offs because game development **fundamentally cannot follow web app isolation patterns**—the performance and platform requirements are incompatible with containerization.

---

## 5. Forward-Thinking Path (Extra Credit)

Even while breaking Rule II, the studio can still minimize technical debt by:

### Recommended Improvements
- Clearly **document all system requirements** with exact version numbers in a `DEPENDENCIES.md` file
- Use **package managers where possible** (vcpkg for C++ libraries, Conan for build tools)
- **Containerize the build environment** (Docker) for everything except drivers/platform SDKs
- Implement **version checking at startup** - fail fast if wrong driver/SDK versions detected
- Create **automated setup scripts** that verify/install system dependencies
- Maintain **separate dependency manifests** for different platforms (Windows/Linux/macOS)
- Use **virtual environments** for scripting tools (Python, Node.js)
  
### Benefits of This Approach
- Reduces "works on my machine" problems through clear documentation
- Makes onboarding faster with automated scripts
- Improves build consistency where isolation is possible

They break Rule II for platform constraints, but adopt **best practices from modern game dev** (version locking, scripted setup, partial containerization) that preserve the *spirit* of the rule: making dependencies explicit and reproducible.

---

</details>

<details>
  <summary><strong>Rule III: Config — Analysis by Disha Churi</strong></summary>

<br>
## Rule III: Config

### The Rule

12-Factor Rule III states that configuration should be kept **separate from the codebase**. Apps should store environment-specific values (API keys, database URLs, feature flags, etc.) in **environment variables**, ensuring the same code can run anywhere without modification.

---

### The “Good” Violation (Real Use Case)

A small, offline, single‑machine **desktop scientific analysis tool** built for a university research lab stores all configuration directly in a bundled `settings.py` file. The users download a single folder, double‑click the app, and everything works instantly. The configuration is embedded directly inside the code because the tool is never deployed to multiple environments and does not require cloud scaling.

---

### The Rationale (Why This Makes Sense)

For this scenario, externalizing configuration makes the user experience harder, not better. The researchers using the tool are not engineers—they shouldn’t have to set environment variables or deal with `.env` files. The app is fully offline, used by one person per machine, and has very stable configuration needs. Embedding config in the code provides:

* A zero‑setup, “just run it” installation experience
* No need for users to understand system‑level environment settings
* A self‑contained application ideal for isolated lab environments

In this context, violating the rule is a pragmatic choice that optimizes usability and simplicity.

---

### The Trade-off

By storing configuration in code, the team accepts several drawbacks:

* Secrets and paths live inside the code, reducing security
* No support for multiple runtime environments (dev/staging/prod)
* Harder to scale or move to the cloud later
* Any configuration changes require editing source code

These trade-offs are acceptable because the app has no scaling requirements and minimal security exposure.

---

###  Bonus: The Forward-Thinking Path

The team can still prepare for future scalability without committing to full 12-Factor compliance today. They can:

* Centralize all configuration inside one module (`config.py`)
* Use hardcoded defaults **but allow overrides** from environment variables:

```python\import os
API_KEY = os.getenv("API_KEY", "abc123")
DATA_PATH = os.getenv("DATA_PATH", "/Users/researcher/data")
```

* Avoid duplicating configuration values throughout the codebase
* Document all configuration values clearly

This hybrid approach keeps the tool simple for today’s offline use while making it possible to adopt the full 12-Factor approach later if the project grows.
</details>

<details>
  <summary><strong>Rule V: Build, Release, Run — Analysis by Johnny Zheng</strong></summary>

<br>

# Rule V: Build, Release, Run — Analysis by Johnny Zheng

## 1. Summary of the Rule
This rule states that an application should strictly separate the **build**, **release**, and **run** stages. A release should be an immutable package created from a build plus its configuration.

---

## 2. A “Good” Violation of the Rule (Acceptable Exception)
A small indie game team works in an engine where developers and artists **edit scripts, shaders, and assets directly in the running build**, and the game hot-reloads these changes without going through a full build → release → run cycle.

---

## 3. Rationale — Why This Violation Makes Sense
The team needs **fast creative iteration**, not reproducible deployments. Rebuilding the game every time someone edits a texture or script would slow development and disrupt the creative workflow.
Since the game is a **local desktop application** and not a cloud-hosted service, the strict separation of stages does not provide meaningful operational advantages.

---

## 4. Trade-offs of the Violation
By choosing this approach, the team accepts:

- Less predictable, harder-to-reproduce builds
- A higher chance of accidentally shipping temporary or experimental files
- A more difficult transition to a formal build/release pipeline later

These limitations are acceptable because **rapid iteration matters more than release immutability** for this use case.

---

## 5. Forward-Thinking Path
The team can still remain flexible for future needs by:

- Creating a simple automated script for final build packaging
- Keeping configuration separate from game assets
- Using version control so releases remain trackable and reproducible

This keeps iteration fast today while avoiding major obstacles if they eventually need a structured release process.

---

</details>

<details>
  <summary><strong>Rule VI: Processes — Analysis by Matthew Mindy</strong></summary>

<br>

## **1. The Rule**

**A 12-factor app should run as one or more stateless processes, with no in-process data stored between requests.** Any needed state must be externalized—e.g., to a database, cache, or queue—not kept in memory.

---

## **2. The “Good” Violation**

A machine-learning inference service keeps a **warm in-memory model cache** that is expensive to load (e.g., a 2GB transformer model). Each process loads the model once at startup and reuses it for all future requests instead of treating the process as fully stateless.

---

## **3. The Rationale**

Loading the model for every request—or even for every new process—would cause:

* **Startup times of 30–60 seconds**, making autoscaling impractical.
* **Excessive compute cost**, because model loading is expensive.
* **Poor request latency**, since loading on demand would make responses unacceptably slow.

In this domain, **keeping state in memory is essential for performance**. The team is making a pragmatic choice: violating statelessness to achieve **sub-100ms inference**, which is realistically impossible if the rule were followed strictly.

---

## **4. The Trade-off**

By keeping in-memory state, the team accepts:

### **a. Reduced Horizontal Scalability**

Processes with large in-memory state:

* require large, expensive machines
* scale more slowly (slow startup = slow autoscaling)
* cannot be trivially replaced or restarted

### **b. Increased Operational Fragility**

If a process crashes, its warm state is lost—reloading the model may cause service degradation.

### **c. Tighter Coupling Between Code and Runtime**

The app becomes dependent on the memory of the specific host, violating fungibility of processes.

### **d. Harder Portability**

Running this service on serverless or ephemeral containers becomes harder.

The team chooses immediate performance over strict adherence to the 12-factor ideal.

---

## **5. The Forward-Thinking Path**

Even while violating the rule today, the system can be designed to adopt stateless processes later. A forward-thinking design would:

### **a. Encapsulate Stateful Behavior Behind an Interface**

Keep the “warm model” logic inside a clean module or service boundary so the main app remains process-agnostic.

### **b. Allow a Future Optional External “Model Store”**

Design code so the model loading mechanism could someday be swapped for:

* a **shared memory service**
* a **GPU model server** (e.g., TensorRT, TorchServe)
* or a **remote vector database / inference endpoint**

### **c. Support Multi-Process Sharing in the Future**

Prepare hooks for:

* memory-mapped model files
* shared GPU infrastructure
* Redis or other external caches for session/state

### **d. Keep Process Bootstrapping Configurable**

Make the model-loading layer configurable via environment variables (the 12-factor way), so later:

* enabling “stateless mode” is just a config change
* switching to external inference is easy

### **e. Ensure the Code Does Not Depend on *Mutable* In-Memory State**

Cache only **read-only** models; avoid keeping user/session data in-memory. This preserves the spirit of the rule and avoids deeper coupling.

---
  
</details>
