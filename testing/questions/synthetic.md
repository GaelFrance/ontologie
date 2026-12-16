# Synthetic question set: questions

Status: Draft. Synthetic: no real data, firm facts or internal names. 75 questions across the eleven domains and cross-domain cases, first written on 2026-12-01.

This file is what an answering agent may see. The expected skill, behaviour, concepts and criteria are in the [answer key](../answer-keys/synthetic.md), which an answering agent never sees. How to run: [process](../process.md).

| ID | Question |
|---|---|
| PAR-01 | Fund F is managed by Investment Manager M. Who is our client when M sends orders for F? |
| PAR-02 | Is the London branch of Bank B a separate client from Bank B itself? |
| PAR-03 | How many clients do we have in the Alpha group? |
| PAR-04 | Who is the beneficial owner of account 12345? |
| PAR-05 | Our affiliate Bank B Securities clears through us. Is it a client or a house account? |
| PAR-06 | Who is the 'order originator' on this order: the client or the person who sent it? |
| IVC-01 | Is the Euro Stoxx 50 future a product, an instrument or a contract? |
| IVC-02 | A trade was executed at 23:30 CET in an evening session on Venue V. What is its trade date? |
| IVC-03 | Can we clear the new weekly options series on CCP Z? |
| IVC-04 | What is a flexible series and why might it be missing from the start-of-day file? |
| IVC-05 | Is an exchange the same thing as a trading venue? |
| SOM-01 | Can we onboard Client A for execution only on Venue V, with clearing elsewhere? |
| SOM-02 | What is the difference between DMA and sponsored access? |
| SOM-03 | Do we cover the Korean market? |
| SOM-04 | Which service does a client buy when it signs for execute-and-clear? |
| SOM-05 | Client A wants to clear at CCP Z through us without being a member. Which access models exist? |
| EXE-01 | How many fills did Client A get on its order this morning? |
| EXE-02 | Show me all transactions of Client A yesterday. |
| EXE-03 | What is the difference between an order, an execution and a trade? |
| EXE-04 | A care order was split into 12 child orders on two venues. How do we count orders for revenue by channel? |
| EXE-05 | Who is the executing broker when we route a client order to a third-party member on a venue where we are not members? |
| EXE-06 | Is a block trade OTC? |
| EXE-07 | The client's average price on its allocation is 101.2345 but the venue fills average 101.23447. What do we call the difference and who keeps it? |
| GUA-01 | Our client's give-up to Clearing Broker Y lapsed last night. Is the trade still cleared, and who carries the margin? |
| GUA-02 | When is a give-up complete? |
| GUA-03 | The client designated Clearing Broker Y on the order before execution. Did the trade ever sit with us as executing broker's clearer? |
| GUA-04 | Clearing Broker Y took up 60 of the 100 lots. Is the give-up successful? |
| GUA-05 | The client asks us to give up its swap to Prime Broker P. How does that work? |
| GUA-06 | Is a trade cleared once Clearing Broker Y accepts it? |
| GUA-07 | What is the take-up deadline at Eurex for a give-up? |
| GUA-08 | Difference between a give-up and a position transfer? |
| CSA-01 | Is an omnibus account safer than a segregated one for Client A? |
| CSA-02 | What is the difference between a clearing member and a clearing broker? And an FCM? |
| CSA-03 | What is Client A's position in the June Bund future? |
| CSA-04 | If our clearing member defaults, what happens to Client A's positions? |
| CSA-05 | Under the principal model, how many trades exist after a client's OTC swap is cleared? |
| MAC-01 | Is a margin call the same as variation margin? |
| MAC-02 | How much margin does Client A have? |
| MAC-03 | Is variation margin on futures collateral or settlement? |
| MAC-04 | The CCP raised margin rates on the Bund future. What changes for our clients? |
| MAC-05 | Client A is short 2m EUR of margin. What happens next and by when? |
| MAC-06 | What is the difference between initial margin and maintenance margin in the US? |
| FRC-01 | What commission did we earn from Client A last month? |
| FRC-02 | Is the exchange fee part of our revenue? |
| FRC-03 | What is our execution fee on Bund futures? |
| FRC-04 | What is the revenue split by channel for the give-up business? |
| FRC-05 | What is the difference between revenue and contribution? |
| FRC-06 | What volume did Client A trade in Q3? |
| REG-01 | When does the new CCP rule on give-up deadlines apply? |
| REG-02 | Is Client A subject to the clearing obligation for EUR interest rate swaps? |
| REG-03 | What does the active account requirement under EMIR 3 mean for us? |
| REG-04 | A CCP published a consultation on new margin add-ons. Is that a rule change? |
| REG-05 | Is the UK version of EMIR the same regime as the EU one? |
| REG-06 | Do Japanese rules require client margin segregation like the US? |
| REG-07 | Client A breached its position limit on Venue V. Is that a limit breach? |
| PTO-01 | We have a break on Client A's give-up. What kind of problem is that? |
| PTO-02 | What is the cut-off for allocations at CCP Z? |
| PTO-03 | A client's option was exercised. Who gets assigned and when is it settled? |
| PTO-04 | The CCP statement shows 500 lots, our books 480. Which record is right? |
| PTO-05 | Is a trade amendment the same as an execution correction? |
| RSK-01 | What is our exposure on Client A? |
| RSK-02 | The give-up to Clearing Broker Y is still pending at end of day. What risk do we hold? |
| RSK-03 | Client A hit its limit. What happens now? |
| RSK-04 | What is the default waterfall at CCP Z, and where does our default fund contribution sit? |
| RSK-05 | Is a clearing limit a risk limit? |
| X-01 | Client A executes with us and gives up to Clearing Broker Y. Which fees does Client A pay to whom? |
| X-02 | A give-up has not been taken up by the end of the day. Who is margined for it at the CCP? |
| X-03 | CCP Z shortens its take-up deadline from next month. Which clients and processes are affected? |
| X-04 | Client A sent a standing allocation instruction to give up all Eurex trades to Clearing Broker Y. Is that a give-up designated in advance? |
| X-05 | How much collateral revenue do we make on Client A's cash margin? |
| X-06 | Can a client clear OTC swaps and listed futures with us in one agreement? |
| X-07 | Client A disputes yesterday's transaction fee on its statement. Where do we look? |
| X-08 | If Clearing Broker Y defaults while our give-ups to it are pending, who carries the trades? |
| X-09 | Is a US customer omnibus account the same as an EMIR omnibus account? |
| X-10 | On which date should an agent report a give-up that was executed on Friday evening and taken up on Monday? |
