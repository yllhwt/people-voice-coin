# The People's Voice Coin: Blockchain-Based Decision Quantification and Nebulized Power Architecture

## A Mechanism Design for Decentralized Social Governance

---

## Abstract

Contemporary societies face a fivefold crisis in public discourse: zero-cost voice produces a "lemons market" where misinformation outcompetes truth; individual decision-making ability lacks any quantitative evaluation framework; centralized power architectures lack effective self-correction mechanisms for peaceful power transition; material abundance paradoxically coexists with spiritual emptiness and the loss of faith, as youth are trapped in algorithmic hedonism and retirees find no channel for their accumulated judgment; and unconstrained debate inevitably degenerates into sophistry, with no objective arbiter to terminate disputes. This paper proposes the *People's Voice Coin* (PV Coin) — a blockchain-based prediction market system that transforms subjective judgments on public events into quantifiable economic gains and losses, thereby creating a continuous, traceable record of individual decision-making competence. The mechanism directly addresses each crisis: trading with real stakes eliminates zero-cost voice; P&L records quantify judgment; continuous market-driven power reallocation enables peaceful transitions; participation-as-spiritual-pursuit provides a channel for meaning; and the price mechanism itself — captured in the principle "Stop talking, watch the price" — serves as an objective, authority-independent arbiter of disputes. Building on this mechanism, we introduce the *Nebulized Power Architecture*, a novel governance paradigm modeled on stellar dynamics that enables power to flow along pathways of demonstrated ability rather than bloodline or private interest. The paper provides a complete mechanism design including PV Coin issuance, automated market making, derivative coin architecture, and community governance rules, and extends the analysis to a distant horizon in which the system may serve as a civilizational operating system — growing, as the epigram states, "the forest of communism from the very soil in which capitalism is rooted." We contextualize the proposal against recent empirical findings: prediction markets achieving 90–95% accuracy (Brier score ≈ 0.09) and $63.5B annual volume in 2025; DAO governance exhibiting Gini coefficients exceeding 0.93 and average participation rates of 6.3%; and social media misinformation costing approximately $6 billion annually in advertising revenue alone.

**Keywords:** blockchain governance; prediction markets; decision quantification; decentralized power; deliberative democracy; mechanism design; Nebulized Power Architecture

---

> **Author's Note:** The author is an independent researcher without formal academic affiliation. The core ideas, theoretical framework, and mechanism design presented in this paper are products of the author's personal reflection on financial market dynamics and public discourse. Generative AI tools were used for language polishing and structural organization; all substantive arguments remain the author's own. The author welcomes correspondence and scholarly discussion.

## 1. Introduction

### 1.1 The Fivefold Crisis of Public Discourse

The internet democratized the technical means of speech but failed to provide public discourse with a self-correcting immune system. Five structural failures — three procedural, two psycho-social — define the current landscape:

**First, the zero-cost voice problem.** Expressing an opinion on social media costs nothing — and fabricating one costs remarkably little. An estimated **$6 billion annually** flows to fake news websites through programmatic advertising alone (Rentschler et al., 2025). The algorithmic architecture of engagement-based recommendation creates feedback loops that systematically reward incendiary content over accurate information (Germano, Gómez & Sobbrio, 2025). A small minority of highly active users produces the vast majority of political content, creating a "tip of the iceberg" phenomenon where the most extreme voices distort perceived public opinion (Oswald et al., 2025). Most critically, when misinformation is possible, group decisions become *worse than no information sharing at all* (Political Behavior, 2024). The absence of a mechanism that rewards correct judgment and penalizes error is the root cause — and it maps precisely onto Akerlof's (1970) classic lemons problem: when quality cannot be signaled, bad quality drives out good.

**Second, the quantification vacuum.** Society's evaluation of individual judgment capability remains stuck at the level of crude proxies — résumés, titles, follower counts, and institutional affiliations. There exists no continuous, quantitative, tamper-resistant system for recording who consistently makes accurate predictions about what. A person who correctly anticipates twenty policy outcomes and a person who was lucky once look identical through the lens of existing credentialing systems. The cost of this vacuum is enormous: it prevents the emergence of genuine merit-based opinion leadership and leaves the field open to those whose prominence derives from entertainment value rather than predictive accuracy.

**Third, the rigidity of centralized power.** Whether in corporate governance, public administration, or community decision-making, existing mechanisms — voting, appointment, delegation, bidding — are all "turn-based" approaches. They are temporally coarse, expensive to correct, and structurally resistant to the peaceful transfer of power from those who once led well to those who now would lead better. When a leader whose authority was earned through past correct judgments becomes an obstacle to organizational progress, centralized architectures lack any graceful mechanism for power transition. This is the "big organization disease" — power that once coalesced around competence gradually coalesces around self-interest, transmitted along channels of bloodline, loyalty, and private dealing rather than demonstrated ability.

**Fourth, spiritual emptiness and the loss of faith amid material abundance.** When entertainment platforms and public discourse platforms are structurally fused, the daily lives of the young are filled with fragmented, short-form content. Under the repeated stimulation of short-term pleasures, stable value-belief systems find no ground to establish themselves — a structural "titillation trap" that breeds hedonism and slides toward nihilism. Simultaneously, vast numbers of retired adults, despite possessing rich knowledge, skills, and accumulated life experience, find no institutionalized channel for continued participation in public affairs. They fall into a state of spiritual idleness — "nowhere to be useful." The ancient cultural precept — *"Every person bears responsibility for the fate of the nation"* — becomes, in the contemporary context, an empty slogan precisely because it lacks an actionable pathway for implementation. This is not only a crisis of individual well-being but a structural waste of social human capital: a lifetime of accumulated judgment and experience is discarded by society the moment retirement begins.

**Fifth, the sophistry trap: arguments without endpoints.** Any debate unconstrained by consequence ultimately degenerates into sophistry. The "empty talk" of the Ming Dynasty's Donglin scholars, the sophistry traditions of European parliamentary systems, and the contemporary internet "troll" culture share an identical structure: when participants bear no cost for the correctness of their expressed views, argument degrades from "pursuit of truth" into a rhetorical performance contest. No reasoning any longer points toward any result. There exists no omniscient, infallible arbiter in this world, and no standard answer to terminate all disputes — yet society cannot wait for disputes to resolve themselves naturally. This dilemma reveals a deeper requirement: society needs an **objective, authority-independent** system for evaluating ideological claims — a venue where disputants confront *outcomes* rather than entangling themselves in rhetorical weaponry.

These five failures form an interlocking compound system: zero-cost voice is the surface-level cause of discourse degradation; the quantification vacuum is the structural obstacle preventing capable opinion leaders from emerging; power transition rigidity is the institutional bottleneck that prevents correct judgments from converting into effective decisions; spiritual emptiness and faith erosion are the demand-side roots of mass non-participation; and the sophistry trap is the procedural failure that arises from the absence of any objective adjudication mechanism. Critically, these five are not independent problems amenable to piecemeal reform. They constitute a self-reinforcing equilibrium: zero-cost voice floods the discourse space with noise, which makes the quantification vacuum more costly (signal cannot be distinguished from noise), which entrenches rigid power structures (no mechanism exists to identify and elevate correct voices), which deepens spiritual disengagement (why participate when the system cannot tell the difference between wisdom and folly?), which removes the only natural check on sophistry (no cost to being wrong means no end to argument). Breaking this equilibrium requires a mechanism that addresses all five failures simultaneously — not through five separate interventions, but through a single, unified incentive architecture. The PV Coin system is designed to be that architecture.

### 1.2 A Structural Parallel: What Prediction Markets and DAO Governance Reveal

Recent empirical research provides both validation and cautionary tales for the proposal advanced in this paper.

On the validation side, prediction markets have demonstrated remarkable information-aggregation capacity. Polymarket alone grew from sub-$100M monthly volume in early 2024 to a peak of $4.6B during the 2024 U.S. election, with total industry volume reaching **$63.5B in 2025** — a 4× year-over-year increase (CertiK, 2025). Critically, non-political markets (sports, crypto, culture) now account for **80% of volume** ($31.1B), demonstrating that the mechanism's appeal extends far beyond election speculation (Keyrock/Dune, 2025). Prediction markets achieve Brier scores of approximately **0.09**, corresponding to 90–95% accuracy near close (Keyrock/Dune, 2025). A 2024 study comparing decentralized markets (Polymarket), centralized markets (PredictIt), and poll aggregation (FiveThirtyEight) for the 2024 U.S. presidential election found Brier scores of **0.211, 0.229, and 0.289** respectively — a statistically significant hierarchy with decentralized markets on top (Urquhart, 2025).

On the cautionary side, blockchain-based Decentralized Autonomous Organizations (DAOs) have largely failed to deliver on their promise of democratized governance. The **top 10% of voters control approximately 76% of voting power** across DAOs (Cong, Rabetti, Wang & Yan, 2024). Uniswap's governance token exhibits a **Gini coefficient of 0.938** — more unequal than the wealth distribution of any nation on Earth. Average DAO participation rates hover around **6.3%**; 53% of DAOs surveyed were found to be effectively inactive (Esposito, Tse & Goh, 2025). Delegation mechanisms, designed to solve low participation, paradoxically *worsen* inequality: on Uniswap, delegation increased the Gini coefficient by 6.6% and reduced unique voters by 88%. These are not edge cases — they represent the equilibrium toward which naive token-weighted voting converges.

The lesson is clear: prediction markets work remarkably well for *information aggregation*, but existing blockchain governance fails at *power distribution*. The People's Voice Coin system is designed to combine the former's strengths while addressing the latter's failures.

### 1.3 Core Contribution

This paper asks: **Can we design a system in which participation in public discourse inherently requires participants to "put skin in the game" — where correct judgment systematically accumulates voice, and incorrect judgment systematically attenuates it — in a manner that is quantitative, tamper-resistant, and self-regulating?**

The contribution is a complete mechanism design proposal consisting of two interdependent components: (1) the People's Voice Coin trading system, which adapts prediction market infrastructure to the task of personal capability recording, and (2) the Nebulized Power Architecture, which provides the theoretical framework for how such a system reshapes power distribution over time. The proposal is neither a formal mathematical model nor an empirical study; it follows the mechanism design tradition (Hurwicz, 1973; Maskin, 2008) applied to the non-traditional domain of social governance.

### 1.4 Paper Structure

Section 2 reviews related theoretical work, including a redefinition of speculation and a competitive landscape analysis. Section 3 presents the PV Coin mechanism design, including mechanisms for resolving spiritual emptiness and the sophistry trap. Section 4 develops the Nebulized Power Architecture framework, its mechanisms for dismantling bloodline and patronage-based power transmission, and its structural defenses against oligarchic concentration. Section 5 details system rules and application scenarios. Section 6 conducts a comparative analysis against existing systems. Section 7 addresses boundary conditions, limitations, and ethical constraints. Section 8 explores the system's distant horizon as a potential civilizational operating system. Section 9 concludes with directions for future research.


## 2. Theoretical Foundations

### 2.1 Prediction Markets as Information Aggregators

The theoretical lineage of the PV Coin begins with Hayek's (1945) seminal insight that the price mechanism is society's most effective means of aggregating dispersed knowledge — knowledge that no single mind or central planner could possibly possess. Prediction markets operationalize this insight for the domain of *beliefs about future states*.

The empirical case has grown substantially. Wolfers & Zitzewitz (2004) established the baseline finding that prediction markets systematically outperform expert panels and polling averages. Arrow et al. (2008) provided the definitive academic endorsement in *Science*. The 2024 U.S. election cycle provided the strongest real-world validation to date: decentralized prediction markets achieved superior accuracy to both centralized markets and traditional polling, with Polymarket's Brier score of 0.211 decisively outperforming FiveThirtyEight's 0.289 (Urquhart, 2025). Atanasov, Witkowski, Mellers & Tetlock (2024) demonstrated that while markets and elite-forecaster polls are statistically tied in controlled settings, the decisive factor is *who* forecasts rather than the system used — suggesting that market mechanisms excel not merely at aggregation but at *identifying talent*.

Hanson's (2013) "Futarchy" proposal — "vote on values, bet on beliefs" — represents the most notable prior attempt to connect prediction markets with governance. Under Futarchy, citizens vote to define a social welfare metric, and prediction markets determine which policies maximize it. The PV Coin system departs from Futarchy in a critical respect: rather than maintaining a separation between "voting on values" and "betting on beliefs," PV Coin *collapses the distinction* — each trade *is* a vote, and the accumulation of correct trades *is* the acquisition of voting power. This eliminates the democratic deficit inherent in Futarchy's bifurcated design.

### 2.2 The Failures of Token-Weighted Governance

Existing blockchain governance provides a rich catalogue of what *not* to do. The empirical record compiled in Section 1.2 — plutocratic concentration, abysmal participation, delegation paradox, governance attacks — points to a fundamental design flaw: **the decoupling of governance power from demonstrated competence**. In token-weighted voting, power derives from wealth (token holdings), not from judgment quality. A wealthy but consistently wrong participant wields more influence than a penniless but consistently right one.

The PV Coin addresses this by making governance weight a *consequence* of trading performance rather than an *input* to it. One cannot purchase voting power with external capital — one must earn it through demonstrated predictive accuracy. This re-coupling of power and competence is the central innovation of the mechanism.

### 2.3 Reputation Systems and Soulbound Tokens

Buterin's (2022) concept of Soulbound Tokens (SBTs) — non-transferable, identity-bound tokens representing credentials, affiliations, and achievements — provides a partial technical precedent. SBTs correctly identify the problem (transferable tokens enable vote-buying and wealth-based power accumulation) but stop short of providing a *dynamic* mechanism for reputation evolution. An SBT is a static record; PV Coin holdings are a live, continuously updating P&L statement.

The cryptographic primitives for Sybil-resistant identity — threshold anonymous counting tokens (Abdolmaleki et al., 2024), hardware-attested execution environments (Moriyama & Otsuka, 2024), and proof-of-personhood protocols (Cao et al., 2024) — provide plausible technical foundations for the real-identity binding required by the PV Coin system, though implementation details remain outside this paper's scope.

### 2.4 Speculation Reclaimed: Trading as the Embodiment of Decision-Making Competence

The term "speculation" carries heavy pejorative weight in most cultural contexts. Yet this judgment obscures a fundamental fact: **every person, every day, speculates.** From what to eat for lunch, to whether to place one's faith in capitalism or communism — every human choice is a prediction about an uncertain future state, made under incomplete information, with consequences borne by the chooser. Speculation is not an optional, marginal activity; it is the essential form of human decision-making.

The greatest speculator in modern history may well have been Mao Zedong. He could write *On Protracted War* — a decade-scale strategic prediction — and then seize the historical moment to realize it. He could, while encircled by hundreds of thousands of enemy troops, execute the *Four Crossings of the Red River* — an ultra-short-term tactical speculation measured in days and hours. By contrast, his contemporaries Wang Jingwei and Chiang Kai-shek either misread the great currents of their time, judged wrongly, or lacked the capacity to execute. Their failure was, at bottom, a failure of decision-making competence.

This historical comparison reveals a key position of the present paper: **speculation is not shameful.** *Failed* speculation is shameful — not because others mock you, but because you must hold yourself accountable for your own errors of judgment. Speculation is a compulsory course in the lifelong curriculum of decision-making. What it reveals is not a "gambler's mentality" but a person's comprehensive capacity for leadership and judgment — the very foundation upon which one unites others, forges consensus, and advances collective undertakings.

To characterize trading as "speculation" rather than "investment" is, within this paper's framework, an act of intellectual honesty: in a world of irreducible uncertainty, no clear boundary exists between "rational, risk-free investment" and "reckless, irrational speculation." All decisions are speculations. The only relevant distinctions concern the decision-maker's information quality, analytical framework, predictive accuracy, and willingness to bear the consequences. The PV Coin system does nothing more — and nothing less — than to relocate this essential human activity, speculation-as-decision, from the private, invisible, unaccountable realm into a public, quantified, and traceable one.

### 2.5 Positioning This Work

This paper's contribution lies at the intersection of four literatures — prediction markets, mechanism design, blockchain governance, and deliberative democracy — but belongs wholly to none of them. It is a *mechanism design proposal*: a self-contained, logically coherent specification of a system that, if implemented, would instantiate a particular set of incentives and produce a particular class of emergent outcomes. The proposal is substantive enough to be falsifiable (one could implement it and observe whether it produces the claimed effects) and specific enough to be implementable (the technical primitives exist). Its primary value lies in providing a complete conceptual blueprint for a class of systems that currently does not exist.

### 2.6 Competitive Landscape: A Three-Stage Evolution from Tool to Infrastructure

The system proposed in this paper does not emerge from a vacuum but builds upon and radically upgrades a series of predecessors. Understanding its positioning requires mapping three competitive stages:

**Early-stage competitor: Polymarket and prediction market platforms.** Polymarket's explosive growth in 2024–2025 — from sub-$100M to $4.6B monthly volume, with 90–95% accuracy (Brier score ≈ 0.09) — demonstrates the technical viability of the core hypothesis: trading can aggregate dispersed judgment with unprecedented precision. However, Polymarket remains fundamentally a **gamified information tool**. It solves the problem of "how to get more people to predict" but not the problem of "what happens after accurate prediction." In the PV Coin framework, Polymarket's function is absorbed as one subordinate module — the underlying price discovery mechanism for Objective-Outcome Communities (Type I, Section 5.1).

**Mid-stage competitors: Twitter/X, TikTok, Quora, YouTube, Yelp — the opinion and evaluation dimensions of major platforms.** These platforms currently bear the weight of public expression and opinion aggregation, but their architectural defects have been systematically analyzed in Section 1.1. The PV Coin system aims to **surpass them in the accuracy of decision-support and opinion evaluation**, to incubate more reliable opinion leaders with greater staying power, to occupy the high ground of discourse — and ultimately to reduce these platforms to "entertainment content players," retaining their entertainment function while stripping away their opinion-evaluation function.

**Ultimate competitor: the architecture of societal institutions themselves.** At its furthest boundary, the PV Coin system challenges the existing mechanisms of power succession and benefit distribution, and goes so far as to partially deconstruct the operational logic of capitalism. Through reward and punishment, let those who are right build voice to guide society toward more reliable, more consensual decisions. Let those who are wrong bear the loss of voice to suppress irresponsible expression. Let the process and outcome of speaking carry weight and thought rather than blind impulse. The ultimate goal is **power flowing along channels of ability, not channels of bloodline and private interest.** This is not the competition of an app — it is the competition of an organizational paradigm for civilization.


## 3. The People's Voice Coin: System Mechanism

### 3.1 System Overview

The PV Coin system is a blockchain-based prediction market platform with the following operational logic:

1. **Event Registration:** Any public matter — policy choice, product evaluation, technology roadmap competition, regulatory revision — may be registered as a tradable event contract.

2. **Bilateral Trading:** Users trade PV Coins to take directional positions (YES/long or NO/short) on event outcomes. Each trade expresses a judgment and incurs a cost.

3. **Price Discovery:** Event contract prices are determined by an Automated Market Maker (AMM), aggregating the judgments of all participants into a single, continuously updating price signal.

4. **Profit/Loss Settlement:** When an event resolves to an objective outcome, the prize pool is distributed proportionally among correct-position holders. Incorrect positions lose their stake.

5. **Voice Accumulation:** An individual's total PV Coin holdings — the cumulative result of their trading history — serves as the quantitative measure of their social decision-making competence and, correspondingly, their discourse power.

### 3.2 AMM-Based Price Formation

Each event contract maintains two share pools: YES shares ($y$) and NO shares ($n$). A liquidity parameter $L$ governs price sensitivity. The market price of a YES share is:

$$P_{yes} = \frac{y + L/2}{y + n + L}$$

This formulation ensures: (a) initial fair pricing ($P_{yes} = P_{no} = 0.5$ when $y = n = 0$); (b) prices bounded in $(0, 1)$; (c) price impact proportional to trade size relative to liquidity; and (d) natural price discovery as the equilibrium of all participants' judgments.

The cost for purchasing $q$ YES shares is computed by discrete integration:

$$C(q) = \sum_{i=0}^{q-1} \frac{y + i + L/2}{y + i + n + L}$$

This integral captures the increasing marginal cost as more shares are purchased — early adopters of a correct position pay less and gain more, incentivizing timely judgment. Selling is the reverse operation: the revenue from selling $q$ shares equals the cost integral computed backward, ensuring accounting consistency.

### 3.3 Initial Distribution Mechanism

The fairness of the entire system depends critically on the initial distribution of PV Coins. The proposed rules are:

- **Universal adulthood allocation:** Every individual automatically receives 100 PV Coins upon reaching the age of majority (18). No further conditions apply — no education requirement, no means test, no positional restriction. Everyone enters the system on identical footing.

The logic is straightforward: judgment is a universal human faculty, not a credential. A farmer who has never attended university may read the weather, the soil, and the market with a precision no PhD can replicate. A high school dropout who has spent a decade trading may see patterns in a price chart that escape academic theorists. The system's task is not to prejudge who is capable of judgment but to provide the arena in which that capability can be demonstrated and recognized. To filter at the gate by education would be to reproduce, within the system, the very structural inequality the system is designed to dissolve.

- **Life-event redistribution:** Upon death, legal incapacitation, or criminal conviction, an individual's open positions are auctioned and their PV Coin holdings distributed to all users by weight.

- **Lending, not gifting:** PV Coins cannot be gifted or inherited. They can only be lent, and every loan must be recorded on-chain. Discourse power must be *earned* through demonstrated judgment — it cannot be inherited, purchased, or received as patronage. A person with poor social credit (no one willing to lend them PV Coins) may become a "dead account" — retaining subsistence rights but wielding no discourse power.

### 3.4 Derivative Coin Architecture

Specialized domains (medicine, law, engineering, education, etc.) may issue derivative coins pegged to PV Coin. The architecture is analogous to the relationship between a reserve currency and national currencies: each domain has independent monetary policy, and exchange rates between domain derivatives and PV Coin float based on market conditions.

Derivative coins serve a critical **domain-separation function**: they prevent capital from outside a professional community from distorting that community's internal judgments. An individual holding substantial PV Coins from accurate technology-sector predictions cannot directly deploy that voice to influence medical regulatory decisions — they must first exchange into the medical derivative, incurring exchange-rate risk and signaling their entry into a domain where their prior track record may not apply.

The entry and exit points — new professionals exchanging PV Coins for the derivative upon entering a field, and retirees converting back upon leaving — create natural liquidity cycles. The relative aggregate volume of a domain's derivative coin tracks the domain's weight in the overall social discourse landscape. A declining industry sees its derivative coin shrink; a rising one sees it expand. This provides, for the first time, a **market-based measure of a profession's social relevance**.

### 3.5 Basic Trading Rules

- **Trading hours:** 9:00–15:00 (adjustable per event type)
- **Trading system:** T+0 settlement; bidirectional (long/short) permitted
- **No leverage, no interest, no complex derivatives** — minimizing barriers to participation and preventing financial engineering from dominating substantive judgment
- **PV Coin is decoupled from fiat currency** — the system operates as a closed economy, severing the link between external capital and internal voice
- **Infinite divisibility** — PV Coins can be subdivided arbitrarily, matching the continuous nature of judgment quality
- **No forced liquidation to zero** — participants can lose effective voice (becoming "dead accounts") but are never completely eliminated, preserving the possibility of recovery through demonstrated improvement

### 3.6 Resolving Spiritual Emptiness: Making Public Participation a Spiritual Pursuit

The preceding sections (3.1–3.5) describe the core trading mechanism. This mechanism directly addresses the first three crises identified in Section 1.1: requiring participants to stake PV Coins on every judgment eliminates zero-cost voice (crisis 1); the continuous, tamper-resistant record of trading P&L fills the quantification vacuum (crisis 2); and the market-driven reallocation of voice — correct judgments accumulate coins and influence, incorrect ones lose both — provides the foundation for peaceful power transition (crisis 3), a dynamic formalized in Section 4. The remaining two crises — spiritual emptiness and the sophistry trap — are not resolved by the trading mechanism alone. They require additional design features that transform the *meaning* of participation, addressed in this section and the next.

The fourth failure identified in Section 1.1 — spiritual emptiness and the loss of faith amid material abundance — cannot be resolved by simply "calling for stronger spiritual civilization." Its structural root lies in the absence of a **low-barrier, meaningful, feedback-rich** channel for public participation available to ordinary people, especially youth and retirees.

The PV Coin system responds through three mechanisms:

**First, participation is contribution.** Every trade — regardless of amount — is an act of judgment about a real public matter. Even a high school student buying YES on "Should the school cafeteria supplier be replaced?" with 50 PV Coins is participating in an authentic social decision-making process, not passively consuming it. The ancient precept — *"Every person bears responsibility for the fate of the nation"* — gains an actionable pathway through trading. You do not need to be a representative to a congress or a member of a political committee. You only need to stake your judgment.

**Second, feedback is recognition.** The growth of one's PV Coin holdings after a correct judgment is not merely a numerical change — it is **society's recognition of your judgment.** This provides a spiritual incentive mechanism operating outside the logic of material reward. Your correct judgment is recorded by the market, observed by others, and converted into discourse power. This recognition from society satisfies the individual's basic need for meaning and belonging.

**Third, a second stage for retirees.** The structural idleness that retired adults face in existing social arrangements is, at root, an enormous waste of the judgment resources they have accumulated over a lifetime. In the PV Coin system, retirement is not the endpoint of judgment — on the contrary, retirees freed from workplace politics and armed with rich experience can become opinion leaders in their domains. The old and seasoned stand as evergreen trees that will not fall. The system does not care whether you are 25 or 75. It only cares whether your judgment is correct.

The core logic: **when an individual can, through the act of trading, simultaneously participate in public affairs and have their capability recognized by society, their spiritual yearning finds an institutionalized channel for release. The pursuit of truth and social recognition replaces the pursuit of hedonism and solipsistic self-validation. Let what belongs to the broad masses return to the broad masses; let what belongs to the niche go to the niche.**

### 3.7 "Stop Talking. Watch the Price.": Terminating Sophistry Through P&L

The fifth failure identified in Section 1.1 — the degeneration of arguments into sophistry — has its root in the **absence of an objective adjudication mechanism independent of authority.** Under any centralized arbitration system, the arbiter itself can be questioned, captured, and overturned. The PV Coin system's solution is not to design a smarter arbiter, but to **eliminate the position of arbiter entirely.**

Price is the arbiter. Asset gains and losses are the verdict.

When two people disagree about the likely effect of a policy, on traditional platforms they can only engage in endless verbal combat — whoever wields better rhetoric, commands more followers, and manipulates emotions more skillfully "wins" the argument. In the PV Coin system, the argument requires only one line:

**"Stop talking. Watch the price."**

If you believe the policy will succeed, buy YES. If you believe it will fail, buy NO. After some time, the price trajectory and your account P&L will tell you who was right — no need to persuade the other party, no need for third-party arbitration, no need to await an authoritative institutional assessment. Objective reality itself — through the cold numbers of profit and loss — becomes the sole adjudicator of the dispute.

The social value of this mechanism extends far beyond trading efficiency. It provides a **non-violent, objective, real-time method of conflict resolution**: the outlet for contradictory views between people should not be an arms race of sophistry, nor the coercive uniformity of administrative decree, but rather "make a choice at a cost, then jointly await the verdict of outcomes." This is a market-mediated deconstruction of the Habermasian ideal of communicative rationality — not arriving at consensus through better dialogue, but allowing correct judgments to prevail naturally through the mechanism of bearing consequences.

Going further: this mechanism provides society with a **relatively objective evaluation system for ideology.** When every policy, theory, and viewpoint must pass through the test of "market pricing," those ideologies that cannot withstand empirical verification will be naturally eliminated — not through censorship or deletion, but through short-selling and trading losses. This is a quantified recording venue for social moral norms, a "price discovery" mechanism for ideology.


## 4. The Nebulized Power Architecture: A Governance Theory

### 4.1 The Core Metaphor

The Nebulized Power Architecture is the theoretical framework governing how PV Coin holdings translate into social decision-making authority. Its organizing metaphor is drawn from stellar astrophysics:

- **Stars (Top-Tier Opinion Leaders):** Individuals who, through sustained correct judgment in a specific domain, have accumulated substantial PV Coin holdings and correspondingly significant price influence. Their trades move markets; their judgments command attention.

- **Planets (Secondary Opinion Leaders):** Individuals with meaningful but not dominant voice in a domain, typically clustered around particular stars whose judgment they respect.

- **Satellites (Ordinary Participants):** The broad base of users whose individual voice is modest but whose collective trading constitutes the gravitational field within which stars and planets operate.

### 4.2 The Power Cycle: Spatial and Temporal Dimensions

The architecture is defined by two interacting dimensions:

**Spatial dimension (attraction structure):** Discourse power is not allocated by fiat but emerges from the gravitational pull of demonstrated competence. A "star" is not appointed — they *coalesce* as other participants, observing the accuracy of their judgments, gravitate toward their positions. Capital (in the form of PV Coins) flows toward demonstrated predictive ability, not toward existing authority.

**Temporal dimension (the life-death-rebirth cycle):**
1. **Galaxy phase:** A star (top opinion leader) dominates a domain, with planets orbiting and satellites providing the gravitational field.
2. **Supernova phase:** The star's judgment deteriorates — due to age, outdated knowledge, detachment from ground truth, or institutional capture. Their incorrect trades cause PV Coin losses. Their price influence wanes. Their "star" explodes.
3. **Nebula phase:** Power disperses. No single voice dominates. The domain enters a fluid, contested state where multiple perspectives compete on equal footing. This is the system's most creative and democratic phase — the "nebula" from which new structures can emerge.
4. **Stellar gestation:** New participants, demonstrating superior judgment through the trading mechanism, accumulate PV Coins. Followers gravitate toward them. A new galaxy begins to form — centered on a different individual, or a transformed version of the same one.

This cycle is not a bug but the central feature. It solves the problem described in Section 1.1: **how to let a leader who has become an obstacle peacefully surrender power.** Under the Nebulized Architecture, no formal removal is necessary. The market does the work — incorrect judgments shrink PV Coin holdings, diminishing voice automatically, continuously, and without confrontation.

### 4.3 Comparison with Existing Governance Models

| Dimension | Traditional Voting/Appointment | Existing DAO Governance | Nebulized Power Architecture |
|-----------|-------------------------------|------------------------|------------------------------|
| **Power source** | One-time election or appointment | One-time token purchase | Continuous trading P&L |
| **Temporal granularity** | Election cycles (years) | Proposal voting (discrete) | Real-time (continuous trading) |
| **Correction mechanism** | Impeachment, next election (costly) | Governance attacks, forks (high friction) | Market losses (automatic, gradual) |
| **Traceability** | Low | Medium (on-chain records) | High (judgment quality recorded) |
| **Power transmission path** | Bloodline, party, private interest | Capital, early-adopter advantage | Demonstrated predictive accuracy |
| **Barrier to voice** | Citizenship/position | Capital (buy tokens) | Competence (prove judgment) |
| **Empirical track record** | Mixed (varies by regime) | Poor (Gini > 0.93, 6.3% participation) | Untested (mechanism design proposal) |

### 4.4 Against Naive Egalitarianism

A necessary clarification: the architecture does not claim that all voices *are* equal. It claims that all voices *should be weighted by demonstrated competence* — and that this weighting should be dynamic, domain-specific, and earned rather than purchased or inherited. Extreme egalitarianism — one person, one equal-weight vote on all matters — is precisely the mechanism that produces the "resonance of fools": it drowns out expert signal with amateur noise, incentivizes emotional appeal over analytical rigor, and provides no mechanism for distinguishing informed judgment from uninformed opinion.

The Nebulized Architecture's answer is not hierarchy as traditionally understood, but *dynamic, performance-based stratification* — hierarchy that continuously re-earns its legitimacy or loses it. A star is only a star as long as their judgment warrants it. The moment it does not, the architecture ensures their decline.

### 4.5 Dismantling Bloodline and Patronage-Based Power Transmission

The preceding analysis established that centralized power architectures suffer from a structural tendency: once power is acquired, it tends to decouple from its original legitimizing basis — demonstrated competence — and recouple to bloodline, private interest, and factional loyalty. This section analyzes how the Nebulized Architecture disrupts this transmission logic through three interlocking mechanisms.

#### 4.5.1 Non-Inheritability: Severing Bloodline Transmission

In traditional power architectures, wealth, corporate control, and policy influence transfer across generations through inheritance. Family background, rather than individual capability, becomes a key variable in power allocation — violating not only intuitive fairness but producing systematic competence mismatches: heirs do not necessarily possess the judgment capacity of their predecessors, yet inherit the full weight of their voice.

The PV Coin system severs this pathway through two rules:

**First, PV Coins cannot be gifted or inherited.** Upon death or legal incapacitation, a holder's open positions are auctioned and their coin holdings distributed to all users by weight. Discourse power is not private property — it cannot be written into a will. The judgment capability accumulated by one generation in their domain of expertise does not — and should not — automatically translate into the next generation's judgment capability.

**Second, PV Coins can only be acquired through two channels: universal adulthood allocation, and sustained trading profits.** There is no third path. Illustrious parentage, family wealth, social connections — the "capital" overvalued in traditional power markets — possesses zero convertibility into PV Coins. That one's father is a billionaire or a provincial governor has no relationship whatsoever to one's own ability to accurately forecast economic trends, policy effects, or product quality. The system institutionalizes this irrelevance.

#### 4.5.2 Loss Contagion: Dissolving Patronage Networks

In centralized architectures, the patronage networks that form around power centers — nepotism, quid-pro-quo exchange, revolving doors — are the primary social mechanism through which power entrenches itself. Even when an individual leader might be willing to cede authority, the surrounding network of dependents, bound by material interest, mobilizes to prevent it.

The Nebulized Architecture does not rely on individual "voluntary abdication." It replaces political struggle with market mechanism:

**The core mechanism: lending, not conspiracy.** In traditional architectures, followers exchange loyalty for patronage — you protect my position, I protect your power. In the PV Coin system, the method of following an opinion leader is to **lend them one's PV Coins** — analogous to entrusting capital to a fund manager. The essential difference between a lending relationship and a loyalty relationship is this: **lending entails loss contagion.** If the delegate trades persistently poorly, **the lender's PV Coins shrink in tandem.** This transforms the incentive structure of followership:

- In a traditional architecture, continuing to follow a declining leader may remain rational — because loyalty itself is the rewarded quality, and power can continue distributing benefits irrespective of performance.
- In the Nebulized Architecture, following an opinion leader whose judgment is deteriorating is **irrational** — each incorrect judgment directly reduces your PV Coin holdings and discourse power. Your interests are coupled to their judgment quality, not to their personal relationship with you.

This mechanism produces two critical effects: (1) **Opinion leaders must continuously demonstrate judgment quality**, or followers, motivated by their own P&L, will "vote with their feet" by withdrawing lent PV Coins. (2) **Follower withdrawal is gradual and non-confrontational** — not public betrayal or coup, but sustained, silent liquidity outflow. This avoids the open conflict and organizational cost inherent in traditional power transitions.

#### 4.5.3 Generational Renewal: The Structural Advantage of New Entrants

Another concealed defect of centralized architectures is "incumbent advantage": those already occupying power positions possess agenda-setting authority, information asymmetries, and network barriers. New entrants, even if more capable, lack a stage on which to demonstrate it — because the gatekeepers are themselves the incumbents.

The PV Coin system eliminates this barrier through the **continuity and liquidity of price**. At any moment, any participant can express judgment (through trading) on any event contract — no one's permission is required. Just as no stock rising 10% in the market requires expert approval, no trade in the PV Coin system requires gatekeeper endorsement. A newly arrived high school graduate whose judgments prove consistently accurate will see their PV Coins compound, and their discourse power rise organically. No gatekeeper can stop them — because there is no gatekeeper. Price is their only adjudicator.

More importantly, within the "supernova → nebula → stellar gestation" temporal cycle, **new entrants hold a structural advantage specifically during the nebula phase**: when old discourse power centers have dispersed, all participants — regardless of seniority — return to approximately equal footing. The incumbent opinion leader's advantage (historically accumulated PV Coins) has already been eroded by the market in response to their recent judgment errors. At this moment, whoever judges more accurately coalesces a new galaxy faster. **The gravity of ability, at this juncture, exceeds the inertia of seniority.**

The historical prototype for this mechanism is clearly visible. Mao Zedong was repeatedly sidelined and marginalized during the revolutionary period, yet after the disastrous battle at the Xiang River, the Red Army had no choice but to recall him — not by anyone's appointment, but because the objective outcome of battlefield losses had vindicated his judgment. Deng Xiaoping rose and fell three times, and Reform and Opening-Up could not proceed without him — again, not the result of any vote, but because the judgment embodied in "It doesn't matter whether a cat is black or white, as long as it catches mice" prevailed in empirical verification. The essential structure of these historical cases is identical: when the old discourse-power center (the Wang Ming line, the "Two Whatevers" doctrine) was proven wrong by facts, the new situation compelled the organization to seek out the previously marginalized correct judge. The difference: historically, this "return of competence" depended on contingent crisis and the survival of genius. In the Nebulized Architecture, **this return is institutionalized as an everyday mechanism** — no bloody battle of the Xiang River is required; every incorrect trade instantly diminishes the incorrect judge's voice.

#### 4.5.4 Ability Gravity > Bloodline Gravity

In summary, the Nebulized Architecture dismantles bloodline and patronage-based power transmission not through moral exhortation or institutional prohibition, but through a more fundamental mechanism: **making the cost of acquiring and maintaining power directly and inescapably coupled to judgment quality.** In traditional architectures, once power is acquired, it can sustain itself through means unrelated to competence — inheritance, nepotism, quid-pro-quo exchange. In the Nebulized Architecture, power must be continuously re-earned — every day, every judgment, every trade. There is no "retirement-plan power," no "lifetime-achievement-award discourse authority."

To restate the core thesis in the architecture's own terms: **the gravitational pull of ability on power must exceed the gravitational pull of bloodline on power, if power is to flow along channels of competence rather than channels of private interest.** The PV Coin system is the attempt to translate this philosophical proposition into an operational mechanism design.

### 4.6 Addressing the Centralization Concern: Why the System Resists Oligarchy

The argument up to this point — that discourse power should be weighted by demonstrated competence rather than distributed equally — invites an obvious objection: does this not merely replace the old elite with a new one? If a small number of consistently accurate predictors accumulate the vast majority of PV Coins, does the system not simply converge toward a different kind of oligarchy — one based on predictive talent rather than wealth or birth, but an oligarchy nonetheless?

The question can be sharpened: oligarchy is dangerous not because some people have more influence than others — every functioning society exhibits influence gradients — but because influence, once acquired, tends to become **self-reinforcing and immune to correction**. The wealthy use wealth to generate more wealth; the powerful use power to entrench power. The test of the PV Coin system, then, is not whether it permits inequality of voice (it does, by design), but whether it prevents that inequality from locking itself in.

Two structural features ensure that it does.

**First, the closed economic loop prevents self-reinforcing accumulation.** For an influence gradient to harden into oligarchy, the powerful must be able to convert their accumulated advantage into *further* advantage through mechanisms that do not depend on continued competence — interest, rent, dividends, patronage, inheritance. PV Coin systematically disables every one of these pathways. PV Coins cannot be used to purchase real goods or services; they cannot be exchanged for fiat currency through any official channel; and the total supply is governed by deterministic issuance rules — no central authority can inflate the supply to reward allies or dilute opponents. These constraints collectively eliminate the "money-begets-money" dynamic that drives concentration in market economies. In the PV Coin system, there is no capital in the Marxian sense — only a running record of judgment quality. One hundred PV Coins held by a veteran forecaster are numerically identical to one hundred PV Coins held by a newcomer; the veteran possesses no structural mechanism for generating additional coins beyond the quality of their future judgments. Accumulated voice confers no capacity to extract rents, interest, or seigniorage. The only way to grow voice is to keep being right. This is the first firewall: concentration cannot feed itself.

**Second, the tide of the market is larger than any individual actor, and loss contagion ensures that wrong large holders are corrected.** Even if the first firewall holds — even if voice cannot compound through financial mechanisms — a determined large holder might still attempt to use their voice to distort outcomes in their favor, betting against reality and using sheer size to move prices. This is where the second firewall engages. The author's experience in financial markets furnishes a relevant structural observation: when a genuine macro-level consensus takes shape — a true "tide of the people" — even the largest institutional actors are powerless to resist it. Central banks with effectively unlimited balance sheets, sovereign wealth funds managing trillions, coordinated cartels of market-making firms — none can permanently hold back a price movement that reflects the distributed conviction of millions of independent participants. If this is true of financial capital, where money itself is the weapon and concentration is the historical norm, it is doubly true of PV Coin, where money is not a weapon and concentration is structurally constrained by the first firewall. The critical mechanism is the one described in Section 4.5.2: **loss contagion**. When a large PV Coin holder takes a position contrary to a broad, distributed consensus, the sustained trading pressure of the crowd in the opposite direction will — through the AMM pricing function — overwhelm any single actor's price impact. The large holder's PV Coin holdings shrink with every trade that moves against their position. And those who lent them coins, exposed to the same losses, withdraw their delegation. The "silent majority" that traditional political architectures suppress finds, in this mechanism, a channel through which to speak for the first time: not with rhetoric, not with votes counted once every few years, but with continuous, cost-bearing transactions that collectively outweigh any individual's voice. When the large holder's judgment diverges from the will of all humanity, the silent masses will, for the first time, open their mouths — and the market will listen.

The two firewalls operate in sequence. The first prevents voice from compounding without continued competence; the second ensures that when voice is misused, it is taken away. Together they produce the deeper logic of the Nebulized Architecture: it does not prevent the emergence of large voice-holders. It prevents them from becoming **unaccountable** large voice-holders. The star is always subject to the gravitational field of the satellites. The moment the star's judgment diverges from the distributed truth of the market — and truth, in this system, is nothing other than what the collective trading of all participants prices it to be — the star begins to burn its own fuel, and its light dims. Hierarchy exists, but it is hierarchy that must perpetually re-earn its right to exist. That is not oligarchy. That is meritocracy with a self-cleaning mechanism.


## 5. System Rules and Application Scenarios

### 5.1 Community Classification

The system supports three community types, escalating in complexity from entry-level to advanced:

**Type I: Objective-Outcome Communities (Entry-Level)**
For events with unambiguous, objectively verifiable outcomes — sports results, whether a policy is enacted, whether a regulatory deadline is met. Trading mechanism: loser's stakes distributed to winners. This is the customer acquisition channel, analogous to Polymarket's current function.

**Type II: Subjective-Choice Outcome Communities (Intermediate)**
For events with discrete choice nodes — which bidder wins a contract, which technical standard is adopted. Example workflow (school lunch supplier bidding):
1. Invited enterprises and users form a temporary community with defined settlement rules.
2. Enterprises demonstrate capabilities; users trade based on evaluations.
3. At settlement, the contract is awarded and P&L is realized.
4. If ongoing oversight is needed, the community converts to Type III.

**Type III: Subjective-Choice Continuous Communities (Advanced)**
For events requiring sustained evaluation — public opinion monitoring, regulatory support tracking, product/film/restaurant rating. No fixed settlement date. Prices evolve continuously as new information emerges. The price history itself becomes the "social evaluation K-line chart" — a permanent, quantitative record of how public judgment evolved.

### 5.2 The Heterocratic Model (Advanced Communities)

Type III communities operate under the *heterocratic model* — the Nebulized Architecture in practice. Larger PV Coin holders have proportionally greater price impact, but also bear proportionally greater losses when wrong. Power and accountability are structurally coupled.

This stands in contrast to the *egalitarian model* used in Type I communities, where each participant's trade carries equal weight regardless of PV Coin holdings. The egalitarian model is retained for entertainment-adjacent scenarios (sports, pop culture) where the stakes are low and broad participation is the goal. The heterocratic model engages for governance-adjacent scenarios (regulation, policy, professional standards) where decision quality matters more than participation quantity.

### 5.3 Consumer Evaluation: A Worked Example

Consider restaurant evaluation under the PV Coin system:

- After dining, a consumer buys YES (if they predict the restaurant will maintain quality) or NO (if they predict decline).
- A restaurant consistently delivering quality sees its contract price rise and maintain elevation — a real-time, tamper-resistant quality signal.
- A declining restaurant sees its price fall — and crucially, the *trajectory* of that decline is permanently recorded. A sharp drop after a food safety incident is visible to all; a slow erosion over months tells a different story.
- A food blogger who recommends a restaurant that subsequently fails a health inspection and is shorted by consumers suffers PV Coin losses from their incorrect endorsement. Their diminished holdings reduce their future influence — a hard constraint on the currently incentive-free practice of paid endorsements.
- Restaurant operators observe price fluctuations as real-time market feedback — faster, cheaper, and harder to manipulate than star ratings or written reviews.

### 5.4 Public Policy and Legislative Support

For policy questions — "Should a particular regulation be enacted?" — the system provides what no existing mechanism offers: a continuous, quantified measure of *informed* public sentiment.

Critically, the system does not make the decision. It provides the *information* on which decision-makers can base judgments, and the *accountability mechanism* by which those judgments are subsequently evaluated. A legislator who votes against the market's collective judgment and is proven wrong sees their personal PV Coin holdings decline. A legislator whose contrarian vote proves prescient sees theirs rise. Over time, the legislature's collective PV Coin distribution converges toward those whose judgment has been empirically validated.


## 6. Comparative Analysis

### 6.1 Vs. Existing Prediction Markets (Polymarket, Kalshi)

Existing prediction markets are **information tools**. PV Coin is an **information + governance tool**. The difference is not incremental but categorical:

| Feature | Polymarket/Kalshi | PV Coin System |
|---------|-------------------|----------------|
| **Primary function** | Event probability estimation | Decision competence recording + power distribution |
| **Capital source** | USDC/fiat deposits (external) | Closed economy (earned, not purchased) |
| **Voice mechanism** | None (prices only) | PV Coin holdings → discourse weight |
| **Domain specificity** | All markets fungible | Derivative coins per domain |
| **Identity** | Pseudonymous | Real-identity bound |
| **Power transmission** | N/A | Earned through trading P&L |
| **Regulatory posture** | Gambling-adjacent | Governance-adjacent |

### 6.2 Vs. Existing DAO Governance

The contrast with existing DAO governance is stark and intentional. Where DAOs decouple governance power from demonstrated competence, PV Coin recouples them. Where DAOs exhibit extreme plutocracy (Gini > 0.93), PV Coin's initial distribution mechanism and inability to purchase coins with external capital prevent wealth-based concentration. Where DAOs suffer from participation rates of 6.3%, PV Coin's design — where *every trade is a governance act* — eliminates the distinction between "participating" and "using the platform."

The delegation paradox identified in Uniswap governance (delegation increased Gini coefficient by 6.6% and reduced unique voters by 88%) is instructive. In the PV Coin system, delegation takes the form of *lending* PV Coins to trusted opinion leaders — but the lender retains the P&L exposure. If the delegate trades poorly, the lender loses coins. This aligns incentives: you only lend your voice to someone whose judgment you genuinely trust, and you monitor their performance continuously.

### 6.3 Vs. Social Media Platforms

Existing social media decouples engagement from accuracy. The engagement-based algorithmic ranking documented by Germano, Gómez & Sobbrio (2025) systematically rewards content that provokes reaction — regardless of truth value. The $6 billion annual flow of advertising revenue to fake news sites (Rentschler et al., 2025) is not a glitch in the system; it is the system's equilibrium.

The PV Coin system's core difference is summarized in five characters: **看涨跌** ("watch the price"). When every expression of opinion carries a financial stake in its own correctness, the incentive to express opinions for their emotional impact rather than their predictive value is structurally eliminated. The "production-consumption gap" identified by Oswald et al. (2025) — where a tiny minority produces all political content while the majority passively consumes — is addressed by making consumption itself a form of participation (holding a position, even without trading actively, registers a stake).


## 7. Boundary Conditions, Limitations, and Ethical Constraints

### 7.1 Explicit Exclusions

The Nebulized Architecture is **not applicable to institutions of organized violence** (military, law enforcement with lethal authority). These institutions' operational requirement for unified command, rapid obedience, and centralized authority is incompatible with distributed power architectures. Any attempt to apply nebulized governance to such institutions would be operationally dangerous and conceptually incoherent. This is not a limitation of the theory but a recognition of domain specificity — different institutional types require different governance architectures.

### 7.2 Preconditions Not Yet Satisfied

**Material productivity threshold.** Before society achieves the productive capacity of full automation (robotics + nuclear fusion-level energy abundance), the external world offers sufficient material incentives to tempt high-voice participants toward betrayal. Within the PV Coin system, high-voice individuals enjoy only distributed returns proportional to their contribution to collective decision quality. Outside the system, capital owners enjoy the outsized returns of exploitation. Until the external premium on exploitation falls below the internal premium on contribution, the system operates under permanent threat of talent flight.

**Coverage threshold.** The information efficiency of market prices depends on participation breadth. A market with few participants produces prices that are easily manipulated and poorly informative. The system requires a minimum viable user base before its governance functions can be activated — trading can begin at small scale, but the Nebulized Architecture as a governance mechanism requires sufficient coverage density.

**Identity-binding tension.** The system requires real-identity binding to prevent Sybil attacks (creating multiple fake accounts to multiply voice). This creates a tension with privacy rights. Emerging cryptographic primitives — attribute-based threshold anonymous counting tokens (Abdolmaleki et al., 2024), hardware-attested execution environments (Moriyama & Otsuka, 2024), zero-knowledge proof-of-personhood (Cao et al., 2024) — offer potential resolution pathways, but the tension between verifiable uniqueness and informational privacy remains a live technical and ethical challenge.

### 7.3 Identified Risks

- **Matthew effect in voice accumulation:** Early correct participants may accumulate disproportionate voice, reducing social mobility. Countermeasures (progressive decay rates, voice ceilings per domain, periodic redistribution events) require further design work.
- **Short-termism:** Continuous trading may incentivize focus on near-term price movements over long-term judgment quality. Appropriate event time horizons and settlement structures are design variables that need calibration.
- **PV Coin black markets:** Even with formal decoupling from fiat currency, black-market exchange between PV Coins and fiat money is difficult to prevent and would reintroduce capital-based power acquisition. Ongoing monitoring and anti-circumvention design is necessary.
- **Gaming and manipulation:** Sophisticated actors may attempt to manipulate prices for influence rather than accuracy. The real-identity binding and position transparency features are designed to make manipulation traceable, but the cat-and-mouse dynamic between manipulators and mechanism designers is perpetual.

### 7.4 Research Limitations

As a mechanism design proposal, this paper does not provide: (a) formal game-theoretic proofs of equilibrium properties; (b) agent-based simulation results testing robustness across parameter ranges; (c) empirical validation from even small-scale experimental deployment; (d) treatment of multi-event strategic coupling where positions in one event influence behavior in another. Each of these represents a necessary next step toward validating or falsifying the proposal.


## 8. Distant Horizon: From Trading Tool to Civilizational Operating System

The discussion in this section carries an explicit precondition: **before the productive forces of communism (robotics + nuclear-fusion-level energy abundance) are achieved, and before this platform's coverage reaches sufficient density, the following objectives must not enter the domain of practical implementation.** The reason: as long as the external world offers sufficient material temptation, high-voice participants face a structural incentive for defection. Within the system, they enjoy only distributed returns proportional to their contribution to collective decision quality. Outside the system, capital owners enjoy the outsized returns of exploitation. Until the external premium on exploitation falls below the internal premium on contribution, the system operates under permanent threat of talent flight.

With this precondition satisfied, the system points toward the following distant possibilities:

### 8.1 Universal and Nebulized Social Discourse Power

**"Every citizen a civil servant of opinion"** is not rhetoric but a possible form of the division of labor. In a future of highly developed productive forces, hands-on material production is handled by robots and automated systems, rewarded additionally according to the principle of "distribution according to labor." But the judging of society's direction — policy choices, legal revisions, resource allocation priorities — is undertaken by the entire people through PV Coin trading.

Bidding institutions, expert review panels, opinion polling firms — these are all centralized power-proxy bodies that arose *because the people relinquished their own voice.* If every person could and would directly exercise their own voice, these institutions would not be needed. Just as no stock rising 10% in the market requires the securities regulator's vote of approval — price discovery is a distributed process requiring no central authority's endorsement.

**Material reward is by no means the sole driver of human action.** At a primary school sports day, there are no real prizes, yet every child gives everything they have. At a school gala, there is no bonus, yet children will skip their studies to rehearse. Much innovation is born of laziness and idealism, not material incentive. **Capital, that cancer — in its drive to proliferate — is in fact the greatest stumbling block to subsequent innovation.** Why did life not evolve toward immortality? Because immortal life forms, once they blanket an environment, block the emergence of new life forms — and when a great environmental shift arrives, they perish together. The same principle applies to power architectures: immortal power centers eventually suffocate a system's capacity for evolution.

### 8.2 As a Measuring Stick for Distribution According to Need

Distribution according to labor is not humanity's final destination; distribution according to need is. But "need" requires limits — a ruler, a measuring stick. This paper proposes: **PV Coin holdings may serve as one weighting dimension for distribution according to need.** A preliminary age-based framework:

- **Before adulthood:** Guaranteed basic provision, independent of PV Coin holdings.
- **Middle age:** Guaranteed provision + additional rewards distributed according to total PV Coin holdings.
- **After retirement:** Guaranteed provision + additional medical care and social support distributed according to total PV Coin holdings.

The logic: the contribution an individual has made to the forging of social consensus through a lifetime of judgment deserves corresponding social reciprocation in later years. This is not "buying healthcare with money" but a **"judgment savings" account** — you helped society make better decisions when you were young; society cares for you better when you are old.

### 8.3 Growing the Forest of Communism from the Soil of Capitalism

The paper's central historical proposition can now be stated in its complete form: **Trading — the very soil in which capitalism is rooted — may yet grow the forest of communism.**

The essence of the market mechanism is price discovery — the aggregation of private information into public signals through distributed trading behavior. Capitalism has primarily directed this mechanism toward **capital accumulation** — money generating money. But the market mechanism is not intrinsically bound to capitalism. When it is directed toward **judgment verification** — correct judgment generating discourse power, incorrect judgment losing it — it may become, paradoxically, a tool that transcends the logic of capital.

Money can only measure the exchange ratio between labor and matter. **Ability and understanding — not wealth accumulation — are the true rulers of a life's depth.** The PV Coin system's ultimate ambition is not to create a more efficient market, but to make these two rulers operate within a single system: to make judgment as quantifiable, as liquid, and as accumulable as money — and to make it, in the end, more powerful than money.


## 9. Conclusion and Research Directions

This paper has proposed the People's Voice Coin — a blockchain-based mechanism that transforms participation in public discourse from a costless act of expression into a consequential act of judgment — and the Nebulized Power Architecture that describes how such a system reshapes the distribution of social decision-making authority over time.

The proposal sits at a specific historical conjuncture. Prediction markets have demonstrated, at scale ($63.5B annual volume, Brier scores of 0.09), that market mechanisms can aggregate dispersed information with unprecedented accuracy. Blockchain technology provides the technical infrastructure for tamper-resistant, transparent, continuously operating economic systems. And the governance failures of existing institutions — both traditional (the inability to peacefully transfer power from obsolete leaders) and novel (DAO plutocracy with Gini coefficients exceeding 0.93) — create a demand for governance innovation that is not being met by incremental reform.

The paper's central wager — captured in the epigram **"Trading, the very soil in which capitalism is rooted, may yet grow the forest of communism"** — is that the market mechanism, when directed not toward the accumulation of capital but toward the verification of judgment, may produce outcomes antithetical to the capitalist logic from which it emerged. Money measures the exchange ratio between labor and matter. Ability and understanding measure the depth of a life. The PV Coin system is an attempt to build a bridge between the two — to make the latter as legible, as quantifiable, and as dynamically allocative as the former.

**Future research directions:**

1. **Formal mechanism design:** Develop game-theoretic models of trader behavior under the AMM pricing rule, characterizing equilibrium strategies and identifying conditions under which price converges to the Bayesian posterior probability of event outcomes.

2. **Agent-based simulation:** Implement multi-agent simulations varying population size, initial distribution, liquidity parameters, event generation processes, and agent strategies to test robustness and identify failure modes.

3. **Small-scale experimental deployment:** Build a minimum viable prototype and deploy it within a bounded community (a university department, a professional association, a local government jurisdiction) to gather behavioral data and validate core assumptions.

4. **Identity-privacy architecture:** Design a concrete technical specification for the real-identity binding layer that satisfies the Verifiable Uniqueness property while minimizing informational leakage, drawing on the 2024 advances in threshold anonymous credentials and hardware-attested execution environments.

5. **Comparative institutional analysis:** Develop formal criteria for evaluating the boundary between domains suitable for nebulized governance and those requiring centralized authority, extending the explicit exclusion of violent institutions articulated in Section 7.1.


## Further Reading

*(The following works informed the theoretical background of this paper. The author does not claim to have directly cited all of them; they are provided as entry points for readers interested in the intellectual lineage of the ideas presented.)*

- Abdolmaleki, B., Michalas, A., Rabaninejad, R., Ramacher, S., & Slamanig, D. (2024). Attribute-Based Threshold Issuance Anonymous Counting Tokens and Its Application to Sybil-Resistant Self-Sovereign Identity. *IACR ePrint*.
- Akerlof, G. A. (1970). The Market for "Lemons": Quality Uncertainty and the Market Mechanism. *Quarterly Journal of Economics*, 84(3), 488–500.
- Arrow, K. J., et al. (2008). The Promise of Prediction Markets. *Science*, 320(5878), 877–878.
- Atanasov, P., Witkowski, J., Mellers, B., & Tetlock, P. (2024). Crowd Prediction Systems: Markets, Polls, and Elite Forecasters. *International Journal of Forecasting*.
- Buterin, V. (2014). Ethereum: A Next-Generation Smart Contract and Decentralized Application Platform.
- Buterin, V., Weyl, E. G., & Ohlhaver, P. (2022). Decentralized Society: Finding Web3's Soul. *SSRN*.
- Cao, Y., Cao, J., Liu, H., Cui, Z., & Wen, L. (2024). Eden: An Edge Computing Empowered Proof-of-Personhood Protocol for Anti-Sybil in Blockchain-based Metaverse. *iMETA Conference*.
- CertiK. (2025). Prediction Markets Grew 4X to $63.5B in 2025, But Risk Structural Strain.
- Cong, L. W., Rabetti, D., Wang, W., & Yan, Y. (2024). Centralized Governance in Decentralized Organizations. *Working Paper*.
- Esposito, Tse & Goh. (2025). Decentralizing Governance: Exploring the Dynamics and Challenges of Digital Commons and DAOs. *Frontiers in Blockchain*.
- Germano, F., Gómez, V., & Sobbrio, F. (2025). Ranking for Engagement: How Social Media Algorithms Fuel Misinformation and Polarization. *BSE Working Paper*.
- Hanson, R. (2013). Shall We Vote on Values, But Bet on Beliefs? *Journal of Political Philosophy*, 21(2), 151–178.
- Hayek, F. A. (1945). The Use of Knowledge in Society. *American Economic Review*, 35(4), 519–530.
- Hurwicz, L. (1973). The Design of Mechanisms for Resource Allocation. *American Economic Review*, 63(2), 1–30.
- Keyrock/Dune. (2025). Prediction Markets: A Guide. *Keyrock Knowledge Hub*.
- Maskin, E. S. (2008). Mechanism Design: How to Implement Social Goals. *American Economic Review*, 98(3), 567–576.
- Moriyama, K., & Otsuka, A. (2024). AESP-Based Sybil-Resistant SSI Utilizing Attested Execution Secure Processors. *IEICE Transactions on Information*.
- Nakamoto, S. (2008). Bitcoin: A Peer-to-Peer Electronic Cash System.
- Oswald, Schulz, Hertwig, Lazer & Stier. (2025). The Production-Consumption Gap and Perceived Polarization. *Tech Policy Press*.
- Rentschler, L., et al. (2025). The Disinformation Economy: Digital Markets of Influence, Conflict, and Polarization. *Journal of Marketing Management*.
- Urquhart, A. (2025). Do Decentralized Markets Beat Centralized Forecasters? Evidence from the 2024 Presidential Elections. *University of Birmingham Working Paper*.
- Wolfers, J., & Zitzewitz, E. (2004). Prediction Markets. *Journal of Economic Perspectives*, 18(2), 107–126.


---

*This paper represents independent original research. The author is unaffiliated with any academic institution. Correspondence and discussion are welcome.*

*The Voice of the People. Long Live the People.*
