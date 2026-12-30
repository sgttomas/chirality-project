# Two water-level gauges

A fictional job for examining the [product requirements](PRD.md).
The names, amounts, working rules and approvals in this example belong
to this job. A planner should be able to work the case on paper or in
a worksheet.

## What survived award?

The client needs an Inlet gauge and an Outlet gauge. All amounts are USD.
Days are consecutive working days of eight hours. The offer **R1** prices
the job to the client at 6,000 for completion by the end of day 8.

The signed award **A1** keeps both installations, both tests and the
deadline. It removes the demonstration, adds one data handover and sets
the client price at 6,200. The team separately decides to engage a
specialist for the tests. The specialist's contract is 1,500, split
equally between the sites. It replaces the internal testing allowance.

The estimator works at 75 per internal hour. The proposal grouped the
work by task. The execution plan **P1** splits design by site. Each
site package includes its design, installation and specialist test.

| Offered work | Cost in R1 | Execution treatment | Cost in P1 |
| --- | ---: | --- | ---: |
| Design, 16 hours | 1,200 | 8 hours per site | 1,200 |
| Install, 16 hours | 1,200 | 8 hours per site | 1,200 |
| Test, 16 internal hours | 1,200 | Two specialist tests at 750 | 1,500 |
| Demonstrate, 8 hours | 600 | Removed at award | 0 |
| No data handover in R1 | 0 | One handover, 8 hours | 600 |
| Shared access kit | 400 | Four days at 100 | 400 |
| **Total cost** | **4,600** | **40 internal hours plus purchases** | **4,900** |

The manager separately approves **B1**, a cost budget of 4,900 and
the P1 schedule. Each site costs 600 for design, 600 for installation
and 750 for testing, or 1,950. Add handover and hire once for the job.
A retained demonstration in place of the handover would leave both
money and hours unchanged while promising the
wrong work.

## Can the team finish on time?

The engineer designs Inlet on day 1 and Outlet on day 2. Initial drawings
are adequate for design. Written access is required to install.
Plan for Inlet access on day 3 and Outlet access on day 4.

Use one shared kit and one site at a time, Inlet first. Each installation
takes one full day followed by a full specialist day. No tasks overlap.
The kit stays on continuous hire from day 3 through the last test,
including idle working days. The team can resume immediately when access
is available. There are no other charges. The handover takes the next
full day after both tests.

| P1 activity | Day | Condition |
| --- | ---: | --- |
| Install Inlet | 3 | Design complete and entry permitted |
| Test Inlet | 4 | Kit in use at Inlet |
| Install Outlet | 5 | Entry permitted and kit available |
| Test Outlet | 6 | Installation complete |
| Hand over data | 7 | Both tests complete |

Access alone would allow Outlet installation on day 4. That would book
the kit twice and violate the team's sequence. A second kit alone would
leave the sequencing rule in place.

## What can the manager report at the end of day 4?

Both designs and the Inlet installation and test are complete at planned
cost. Two hire days have elapsed. The Inlet test charge is incurred
against the specialist order. A site notice now puts expected Outlet
access at the start of **day 14**. Written permission is outstanding.

If access is granted then, Outlet installation falls on day 14, the
test on day 15 and handover on **day 16**. This is nine days later
than P1 and eight later than A1 requires. The notice changes the
forecast. The contract and B1 still stand.

| Cost | Incurred through day 4 | Remaining | Forecast total |
| --- | ---: | ---: | ---: |
| Internal labour | 24 × 75 = 1,800 | 16 × 75 = 1,200 | 3,000 |
| Specialist | 750 | 750 | 1,500 |
| Kit | 2 × 100 = 200 | 11 × 100 = 1,100 | 1,300 |
| **Total** | **2,750** | **3,050** | **5,800** |

The outstanding specialist commitment is already in the remaining cost.
Charging the whole order as incurred and leaving nothing for the
Outlet test would still give 5,800. It would overstate incurred cost
and understate remaining cost by 750 each. Check which work was done.
The nine extra hire days explain the 900 overrun against B1. The manager
can seek earlier access or negotiate a break in hire. Neither saving is
in this forecast. An access notice alone establishes no right to recover
the overrun from the client.

## Try to break the answer

1. **Check an assignment.** The work orders assign W1 to Inlet and W2 to
   Outlet. Exchange only those references on the installation rows. The
   1,200 still adds up. Check the two assignments against the orders,
   even if two workbook versions have the same mistake. Reordering correct
   rows must preserve the match.
2. **Change only expected access.** For an access day `a` on or after day
   4, the earliest Outlet start is `max(5, a)`. Finish is two working
   days later. Hire days equal the final test day minus 2. Day 5 access
   preserves the day 7 finish. Day 6 costs an extra 100 but meets the
   deadline. Day 7 is the first whole-day access date that misses it.
3. **Challenge the method.** Keep day 14 access and all work fixed.
   Save a separate case that prices only active kit days at 100 per day
   plus one 150 remobilisation charge after the gap, assuming immediate
   return. Four active days plus that charge cost 550. The alternative
   forecasts 5,050 and still finishes on day 16. Restore the continuous
   hire rule and recover 5,800. Keep the alternative conditional until
   the supplier agrees.
4. **Interrupt the local check.** Propose a 400 budget increase under
   continuous hire. Stop the assessment while it checks for a decision.
   Add a note about the next site meeting and reopen the assessment.
   Keep the note. Without confirmation from the budget system, leave
   the decision open and identify B1 as the last confirmed position.
   Now supply two copies of that system's confirmed order C1, effective
   day 5. The issued day 4 report still shows B1 of 4,900 and a 900
   overrun. A day 5 comparison on the same forecast counts C1 once.
   The budget is 5,300 and the overrun is 500. B1, the 5,800 forecast,
   the 6,200 client price and the day 8 deadline remain unchanged.
   The assessment only reads the external decision.
5. **Correct a report.** After issuing the day 4 forecast, receive a
   correction that moves expected access to day 15. Keep the earlier
   issue and its basis. On the same terms the new forecast is day 17
   and 5,900. Identify who relied on the earlier date.
6. **Change the terms.** Replace the two separately priced tests with
   one lump sum that gives no split. Remove the evidence of the Inlet
   charge. Identify which total remains supported and which incurred
   and outstanding amounts now need evidence. Payment alone cannot
   establish physical completion.
