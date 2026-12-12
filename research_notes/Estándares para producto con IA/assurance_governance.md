# AI governance, assurance, and operational outcomes

## What do authoritative AI governance sources cover, and what do they say about human and AI responsibilities?

### Takeaway
NIST AI RMF covers risk across AI design, development, use, and evaluation through Govern, Map, Measure, and Manage. These are flexible functions rather than a prescribed, ordered product-development workflow; the framework calls for context-specific human roles and ongoing measurement.

### Cited Findings
- NIST describes AI RMF 1.0 as voluntary and intended to support trustworthiness in the design, development, use, and evaluation of AI systems. The site says a revised version is in progress as of this research date. [NIST AI RMF](https://airc.nist.gov/airmf-resources/airmf/)
- The four functions are Govern, Map, Measure, and Manage. NIST explicitly says their actions are not a checklist or necessarily ordered steps, and risk management should continue across the AI lifecycle. [NIST AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)
- NIST Measure covers qualitative, quantitative, or mixed assessment; pre-deployment and regular in-operation testing; documented metrics and uncertainty; monitoring; and user feedback/appeal processes. It calls for evaluating the system in conditions similar to deployment and documenting generalizability limits. [NIST AI RMF Core](https://airc.nist.gov/airmf-resources/airmf/5-sec-core/)
- NIST's human-AI interaction appendix says organizations should distinguish human roles and responsibilities. AI configurations can range from fully autonomous to fully manual; some systems need human oversight and some may not. It also describes risks from context loss, opacity, and cognitive bias across the lifecycle. [NIST AI RMF Appendix C](https://airc.nist.gov/airmf-resources/airmf/appendices/app-c-ai-risk-management-and-human-ai-interaction/)
- NIST's Generative AI Profile (AI 600-1) is a 2024 companion profile for applying AI RMF 1.0 to generative AI; its official publication page was updated in April 2026. [NIST Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

### Inferences
- For the case of a person asking an AI to help develop software, AI RMF is a reference for risks in the AI-enabled work system itself: context, human authority, reliability, security, feedback, and monitoring. It does not define the user's entire product-development process.
- Umbral's bounded context, opt-in file work, visible human decision to save suggestions, and non-binding system map align with some human-AI interaction concerns. Its README also states that it does not independently verify agent behavior, acceptance, or user outcomes; therefore those UI safeguards do not amount to a demonstrated AI risk-management system.
- The user's preference for AI to interpret context without a fixed linear workflow is compatible with AI RMF's functions not being a mandatory ordered sequence. That does not establish that the product can reliably infer the right discipline or help without measurement.

### Gaps
- The sources do not guarantee that a human approval button prevents all harmful or erroneous model actions; implementation and observed behavior still need evaluation.
- The retrieved NIST pages do not establish a specific standard for coding-agent delegation, repository write boundaries, or independent verification of a coding agent in Umbral's Codex CLI configuration.
- The framework's revision was in progress at the time of research; no future revised text is assessed here.

## What does secure software development guidance cover, and what does it leave outside its scope?

### Takeaway
NIST SSDF 1.1 supplies secure-development practices that can be integrated into different SDLC models. Its purpose is reducing software vulnerability risk, not defining product discovery, prioritization, or an end-to-end AI development methodology.

### Cited Findings
- NIST says most SDLC models do not detail software security sufficiently, so SSDF practices can be added to each model. The framework provides high-level practices and a common vocabulary. [NIST SP 800-218 publication page](https://csrc.nist.gov/pubs/sp/800/218/final)
- SSDF 1.1 groups practices into Prepare the Organization, Protect the Software, Produce Well-Secured Software, and Respond to Vulnerabilities. It gives tasks and notional examples; NIST says examples are not mandatory or exhaustive and the listed order does not imply sequence or priority. [NIST SP 800-218 PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-218.pdf)
- NIST frames SSDF's expected benefit as reducing vulnerabilities and impact, not eliminating all vulnerabilities. [NIST SP 800-218 publication page](https://csrc.nist.gov/pubs/sp/800/218/final)

### Inferences
- In the illustrative case, SSDF can inform the build, release, and vulnerability-response portions. It is complementary to product direction and work management because its own scope is secure software development.
- Governance-kit contains testing/security and executable policy references, but Umbral's case trace says the app does not independently run acceptance criteria or enforce security checks. A record that says “done” is not evidence of SSDF conformity.
- The system could map selected security practices to existing workflow decisions without adopting a new workflow. The practices would still need an applicable project context and evidence of execution.

### Gaps
- The public SSDF document does not evaluate governance-kit or Umbral, and no SSDF conformance assessment was conducted for either.
- SSDF practices do not by themselves prove that a feature solves the intended customer problem or produces a beneficial outcome.

## How should IT governance be distinguished from management and product direction?

### Takeaway
ISO/IEC 38500:2024 is an organizational IT-governance standard: its stated scope is guiding governing bodies on effective, efficient, and acceptable organizational use of IT. It offers a governance reference, not a product-management or software-delivery method.

### Cited Findings
- The official ISO abstract says ISO/IEC 38500:2024 applies to an organization's current and future IT use and to IT governance as a domain of organizational governance; it is intended for organizations of all sizes and types. [ISO/IEC 38500:2024](https://www.iso.org/standard/81684.html)
- The ISO/IEC JTC 1/SC 40 committee's comparison of the 2015 and 2024 editions says the 2024 model emphasizes governance throughout the organization, with management operating within the governing body's framework, and adds stakeholder engagement. [ISO/IEC SC 40 white paper](https://committee.iso.org/sites/jtc1sc40/home/projects/wg-1/published-wg1/content-left-area/isoiec-sc-40-wg-1-develops-the-s/white-paper-on-the-differences-b.html)

### Inferences
- This helps explain why governance-kit can define authority and controls without itself choosing an individual project's product goal. Its `core/AGENTS.md`, instruction registry, audit scripts, and installable adapters implement some portable governance mechanisms, while its process templates also provide a working method.
- A broader AI-assisted product-development system could include governance while also requiring product direction, work management, engineering, delivery, and learning. ISO/IEC 38500 does not imply those capabilities must share a product or be separate products.

### Gaps
- ISO's public abstract is not the complete paid standard. This comparison uses the published scope and the committee white paper, not a full clause-by-clause conformance review.
- No governance-body or enterprise operating model is defined for the user's one-person/small-team product vision.

## What do software delivery and product feedback sources measure, and what outcomes do they not prove?

### Takeaway
DORA distinguishes software delivery performance and operational stability from customer/product outcomes. Its customer-feedback research highlights the risk of measuring feature delivery without checking whether the user's problem was solved; delivery metrics alone cannot establish that value.

### Cited Findings
- DORA's current software delivery model uses five measures: change lead time, deployment frequency, failed deployment recovery time, change fail rate, and deployment rework rate. DORA describes them as throughput and instability measures, contextualized to one application or service. [DORA software delivery metrics](https://dora.dev/guides/dora-metrics/)
- DORA's customer-feedback capability recommends starting significant features from the problem to solve, doing user research before coding, using prototypes to continue validation, and incorporating feedback. It warns that teams can measure delivery against a specified feature without measuring whether it solved the customer problem. [DORA customer feedback](https://dora.dev/capabilities/customer-feedback/)
- DORA's user-centric focus capability says AI can amplify organizational strengths and dysfunctions; when teams optimize output rather than outcomes, AI may accelerate production of low-value software. It describes user research, feedback loops, and user metrics as inputs to reprioritization. [DORA user-centric focus](https://dora.dev/capabilities/user-centric-focus/)
- DORA describes continuous delivery as supporting low-risk releases and warns that increasing deployment frequency without improving process and architecture can raise failure rates. [DORA continuous delivery](https://dora.dev/capabilities/continuous-delivery/)

### Inferences
- In the case trace, the delivery/checkpoint gap is not closed by “tests passed” alone: tests can provide engineering evidence, while customer research/feedback and outcome measures answer different questions.
- Umbral currently stores evidence and lets the person order tasks, but its own README says it has no deployment, telemetry, or outcome-measurement integration. Governance-kit contains audit, testing, and learning mechanisms but no integrated product-analytics system in the current checkout. The product system therefore needs explicit links from intended user outcome to research/feedback, release, and later observation if it is to claim outcome learning.
- A new product idea appearing midstream is a product-portfolio/prioritization concern. The cited delivery and governance sources illuminate some responsibilities but do not dictate whether both ideas belong in one workspace, separate products, or one implementation.

### Gaps
- DORA's research describes organizational patterns and capabilities; it does not certify any particular app or guarantee that an individual feature creates value.
- No real user study, deployment, telemetry, or customer outcome was available for Umbral or the illustrative case. Its product usefulness remains unverified.

## How do these references intersect the current kit and Umbral prototype?

### Takeaway
The sources separate concerns that the user's envisioned system needs to connect: organizational authority, AI risk, secure engineering, software delivery, and user outcomes. They do not form one universal lifecycle or require one product/module per concern.

### Cited Findings
- The current `product-studio/README.md` records that governance-kit provides portable work governance and some execution/assurance mechanisms, while Umbral provides local human–AI continuity, records, and optional file work; they are not integrated and neither demonstrates the complete idea-to-observed-outcome system.
- The current capability map identifies governance-kit evidence such as `core/AGENTS.md`, `core/docs/process/DEVELOPMENT_WORKFLOW.md`, `scripts/governance-audit.py`, `core/docs/TESTING_STRATEGY.md`, and `skills/governance-reviewer/SKILL.md`. It also records that no MCP server was found and no integrated product/portfolio manager is present in the kit checkout. (Local repository evidence: `product-studio/system-model.json`, based on `HEAD 4579a49`.)
- Umbral's README states that AI context is bounded, retrieval is keyword-based, work mode delegates to Codex with workspace-write, UI behavior has not been visually verified, and the app does not independently verify model actions or real-world outcomes.

### Inferences
- The standards suggest a reference map for the larger product system: IT governance and AI risk provide oversight lenses; product discovery and feedback connect work to need and outcome; SSDF/security and software lifecycle disciplines cover implementation and release; DORA covers delivery flow and recovery. The system should relate these responsibilities to actual evidence, rather than treat the 16 historical capabilities as 16 modules.
- Stronger next evidence would come from tracing one feature from an observed user need through a decision, code change, test/review, deployment, feedback, and subsequent reprioritization. The trace should distinguish which event is handled by the kit, Umbral, another tool, a person, or is currently unsupported.
- Whether the system is one product or several remains open. The sources define responsibilities and practices, not the user's product boundary.

### Gaps
- This research does not assess Scrum Guide, ISO/IEC/IEEE 12207, ISO/IEC/IEEE 29148, or ISO 9241-210; adjacent researchers may cover those disciplines.
- There is no direct test evidence here for the governance-kit test suite or for each mapped control's activation in an installed consumer repository.
- No source defines a single standard called an “AI-assisted product development system” that combines every cited responsibility into one prescribed workflow.
