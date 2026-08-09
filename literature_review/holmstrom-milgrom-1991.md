---
title: "Multitask Principal-Agent Analyses: Incentive Contracts, Asset Ownership, and Job Design"
authors: [Bengt,Holmstrom; Paul,Milgrom]
year: 1991
venue: "Journal of Law, Economics, & Organization"
pass: 2
date_read: 2026-07-28
tags: [principal-agent]
relevance_score: 5
---

## One-Sentence Summary
They are solving the multitask incentive design problem when ana agent's job has several tasks, and the tasks differs in how easy they are to measure, a simple "pay for measured performance" fails to reward the unmeasured task and actively destroys effort on it. They posit that redesigning the job itself by separating tasks across different agents so each agent's role is homogenous that you can pay per piece or pay a flat rate.

## Relevance to Our System
This paper matters for Flow Ecosystem because task output splits along the lines that Holmstrom and Milgrom analyses and models. If volume/throughput/speed is easy to measure, and quality isn't, the reward focuses on volume without separating who's accountable for what, agents (especially AI agents with no cost of risk aversion) will optimise straight for measurable throughput at quality's expense.

##
**Section 2 (base model)**
- t = (t₁,...,tₙ): agent's effort vector, one-time choice
- C(t): agent's private cost of effort — strictly convex
- B(t): principal's gross benefit — strictly concave (not convex — your original note)
- x = μ(t) + ε: vector of signals; μ: ℝⁿ₊ → ℝᵏ, concave; ε ~ N(0,Σ)
- Σ: covariance matrix of noise
- w(x) = αᵀx + β: linear compensation contract
- u(w) = −e^(−rw): CARA utility; r = risk aversion coefficient
- CE: agent's certainty equivalent
- α: incentive/piece-rate vector; β: fixed wage intercept
- Cᵢ, Cᵢⱼ (Sec 2.3): first and cross-partial derivatives of cost

**Section 3**
- 3.1: t=(t₁,...,tₘ), cost C(t₁+...+tₘ) — effort perfectly substitutable across tasks
- t̄: threshold total effort where C′(t̄)=0 (agent works this much even unpaid)
- 3.3: B(t₁), V(t₂) — profit from primary activity, change in asset value from second activity
- εₓ, εᵥ: independent error terms on the two activities

**Section 4**
- K = {1,...,N}: finite pool of potential (personal business) activities
- A ⊂ K: allowable subset the principal permits
- t: attention to principal's task; tₖ: time on personal activity k
- vₖ(tₖ): private return function from activity k — strictly concave, vₖ(0)=0
- p: marginal product of principal's task (constant returns assumed)

**Section 5**
- tᵢ(k): attention agent i devotes to task k
- αᵢ(k): commission paid to agent i for task k
- Iᵢ(k): binary assignment indicator (task k → agent i or not)
- γᵢ: Lagrange multiplier on agent i's total-attention constraint
- n(k) = σ²(k)/μ′(t(k),k)²: noise-to-signal ratio
- ϱ(k) = n(k)/t(k): information coefficient

## Objective Functions
1. Sec 2.1 — Maximize B(t) − C(t) − ½rαᵀΣα, subject to t maximizes αᵀμ(t′) − C(t′)
2. Sec 3.2 — Choose t̄₁∈[0,t̄] to maximize B(t̄₁, t̄−t̄₁)
3. Sec 3.3 benchmarks:
   - π¹ = Max_{t₁} [B(t₁) − C(t₁)]
   - π² = Max_{t₂} [V(t₂) − C(t₂)]
   - π¹² = Max_{t₁} [B(t₁) + V(t̄−t₁) − C(t̄)]
   - Independent contractor: Let (t̂₁(α), t̂₂(α)) maximize αμ(t₁) + V(t₂) − C(t₁+t₂) − rσᵥ²/2
4. Sec 4 — Agent chooses t, tₖ to maximize αt + Σₐvₖ(tₖ) − C(t + Σₐtₖ)
5. Sec 5, eq(14) — Minimize C(t̄₁)+C(t̄₂)+(r/2)∫[α₁²(k)+α₂²(k)]σ²(k)dk
6. Sec 5, eq(16) — Minimize C(t̄₁)+C(t̄₂)+(r/2)∫[I₁(k)α₁²(k)+I₂(k)α₂²(k)]σ²(k)dk

## Propositions
1. Home contractor: efficient contract pays fixed wage, α=0, even if contractor is risk-neutral.
2. Employment ⇒ α=0 (fixed wage); independent contracting ⇒ α>0 (high-powered), when π¹²≥Max(π¹,π²). Employment optimal for higher r/σ²; contracting optimal for lower.
3. (i) Agent kept on tasks where average product vₖ(tₖ(α))/tₖ(α) > marginal product p. (ii) Higher α ⇒ more freedom for private business: α≤α′ ⇒ A(α)⊃A(α′). (iii) Excluding task k ⇒ also exclude all tasks m with higher vₘ′(t̂ₘ).
4. (i) α = p/[1+rσ²/(dt/dα)]. (ii) Easier measurement or lower risk aversion ⇒ higher α, less curtailed side business. (iii) First-best-excluded tasks stay excluded second-best; high rσ² excludes more.
5. Never optimal for two agents to be jointly responsible for one task.
6. If t̄₁<t̄₂: hardest-to-monitor tasks (high ϱ(k)) → agent 1; easiest → agent 2.
7. No symmetric solution exists when ϱ(k) not constant: agent 1 gets less total work, hard-to-measure tasks, lower normalized commission.
## Mechanisms
1. Paying for the measurable dimension pulls away from the unmeasurable-but-"very important one. When the unmeasurable dimension matters the most, it's not worth the tradeoff
2. Asset ownership determines who's already self-incentivised on the unmeasured activity. If the firm owns it, paying the employee on the measured task only steals attention from asset-building. However, if the contractor owns it, they are self-motivated already, so paying them more is safe.
3. Fine-grained monitoring of outside activities is hard to do, but outright exclusion is cheap and easy. Raising α on the main job already pulls attention off side work, so A, the allowed set move together. They are instruments for the same goal.
4. Splitting one task's incentive across two agents means paying two "starter" risk costs, instead of one, which is wasteful.
5. Every assigned task cost an agent a risk premium tied to how relative to time required. The agent with lowest opportunity cost of time should absorb the noisiest tasks, and giving that same agent a lighter total load further cuts total risk cost. Therefore uneven treatment beats an even split even between identical agents.

## Failure Conditions
### Model Scope Assumptions
**Whole Paper**
- Contract restricted to linear form $w = \alpha^T x + \beta$
- Agent makes one single, once-and-for-all effort choice
- CARA utility + normally distributed noise

**Section 4**
- K is a finite pool of side activities, controllable only by exclusion and not partial monitoring
- Constant returns to time in both B and x (eq 9)

**Section 5.1**
- Two agents, identical ex ante
- Tasks are "small" relative to agent capacity
- Labour is perfectly substitutable across agents on a shared task

### Proposition Conditions
1. B(0,t_2)=0, "first activity very important," measured quality is one-dimensional
2. π¹² ≥ Max(π¹, π²)
3. t(α) > 0 (interior solution)
4. t(α) > 0 (interior solution)
5. The set of jointly-responsible tasks K has positive measure
6. t̄₁ < t̄₂ (agents devote different total attention)
7. ϱ(k) not constant across tasks; t̄ᵢ added as a choice variable

 ### Caveats
 - Prop 2: With a general quadratic cost function (not separable), employee commission is smaller but not necessarily exactly zero.
 - Principal assumed to have unrestricted freedom to group tasks into jobs
 - Measurement errors across tasks are assumed independent (correlated errors would change the analysis via comparative performative evaluation)
 - Tasks assumed "small" and freely divisible
 - Some tasks (e.g., quality vs output) may not be practically separable. The worker could always trade one  against the other regardless of contract design. 
