# Can we meet the date, and what would it cost?

Open a copy of **`Examples/Two gauges P1.xlsx`** for a worked case or
**`Estimate and schedule.xlsx`** for your own small scope. The formulas
run in the spreadsheet. You can close Project. These are development
examples checked in LibreOffice Calc. Native Excel use remains unverified.

If the only question is what eight hours will cost, start in the
conversation or use `Labour.xlsx`. No schedule is needed.

## Try the worked plan

The [early bid](Start.md) covers design only. This separate fictional
case uses a later plan, **P1**, with both installations, purchased
tests and one data handover. Its assumptions belong to this example.
The budget and the client’s price are separate decisions.

1. **Overview** shows the plan with one crew and one access kit.
   Dependencies and access alone give day 6. The team works at one site
   at a time. On day 4 the Inlet test still needs the kit. **Dispatch**
   shows two requests and one kit that day. Outlet starts on day 5 and
   the last activity finishes on day 7. **Estimate** shows USD 3,000
   internal labour, one USD 1,500 purchase and USD 400 hire.
2. Change **Releases C13** to `6`, then `7`. Recalculate after each
   change. The first case finishes on day 8 for USD 5,000. The second
   misses the deadline by one working day and costs USD 5,100. Written
   permission remains outstanding in both cases.
3. Return to the original copy. On **Plan**, add a kit in C6. The extra
   sequence in E13 still holds Outlet until the Inlet test finishes.
   Restore one kit. Clear E13 and set I14 to `8`. The Inlet test moves
   to day 6. Follow the changed bookings even though the finish is unchanged.
4. In another copy, enter actual ends `1`, `2`, `3` and `4` in **Plan**
   L10, L11, L12 and L14. Set D6 to `4`. A notice now puts Outlet access
   on day `14`. Change **Releases C13** and record the notice in I13.
   Expect day 16, four active kit days and nine idle days. Continuous hire
   costs USD 1,300, bringing the cost to USD 5,800.
5. Save that case. On a copy change **Estimate F23** to `Return`. The
   same bookings cost USD 5,050 if the supplier agrees to charge four
   active days and one USD 150 remobilisation. Restore `Continuous`
   and change only access to day 15. Check day 17 and USD 5,900. Keep
   the previous notice and original case with their own revisions.
6. Clear **Scope H14 and H15**. One supported order still costs USD 1,500.
   The site split is unknown. Separately exchange **Assignments E12 and
   E13**. The two installation costs still add to USD 1,200 on Labour.
   The reversed work orders prevent a supported labour total on Estimate.

## Work with your own records

Start with one question, a copy of the blank file and the records you
can use. Edit blue cells. Paste **values only**, keeping the cell formats.
Use the provided rows. Keep a copy before revising a source, changing a
rule or making a different case. Recalculate in the owning application.
No formula can confirm that a source you read earlier is still current.

| Sheet | Where to work |
| --- | --- |
| Basis | Identify the job, selection, owner, source revision and practices. Compare required and observed revisions for each use. Set `current` only after checking the records and recalculation. Use an explicit source for a confirmed absence. |
| Scope | Enter the required work from the agreed scope, one activity and unique portion per row. Give the package, deliverable, owner and criterion. Use `Labour` with hours in `h`, or `Purchase` with the order's quantity and unit. Put the required order key in B24. Leave unsupported shares blank. |
| Assignments | Use the team's independently assigned portions. Match the same literal activity, area, type, portion, quantity and unit. Check both lists for gaps and overlaps. Two copies of the same error cannot validate each other. |
| Releases | Give each activity its earliest day, use and evidence. For `None`, leave the external supplier, condition and states empty. For `Forecast` or `Required`, identify the supplier and condition. Enter `Yes`, `No` or `Unknown` separately for promise, receipt, adequacy and permission. Only a forecast can use an expected day while evidence is outstanding. |
| Plan | Enter whole nonnegative crew and kit limits in B6 and C6. Leave an unused limit blank if unknown. A malformed limit shows as `Check limit` in Dispatch and leaves bookings open. Specify whole working days, units demanded per day and distinct positive priorities. Lower numbers go first. C and D are finish predecessors. E adds an order for booking only. Leave unused links empty. A supplied start in J and K is a separate observation. |
| Dispatch | Check each day's available units, bookings and waits. B and C normally follow Plan. A daily override replaces that day's link, so use a copy and keep the original. Enter whole nonnegative limits, including zero when none is available. A blank cannot serve a demand. Logic shows how missing links and circular chains affect dates. |
| Labour | Enter one line per internal activity using its exact key. Check the rate and effort sources, units, quantity, hours per unit and extra hours. Use zero explicitly. Leave an unknown rate blank. Set J10 to `VALUE`, `UNKNOWN` or `ABSENT` for the purchase. |
| Estimate | One supported order covers all purchased portions. Enter its key and price once in B23 and D23. Enter hire terms in F23 through J23. Check the area totals and each finding. Shared hire belongs to the job. |

**Does one duration come from a separate source?** By default the days
in Plan F use the Plan record on Basis. If an activity uses another
source, enter one record in **Plan B32:G41**. Give its exact activity
key, source, required revision, revision read, basis and refresh state.
The key follows the activity if the plan is reordered. Check column H
for incomplete or duplicate records. Resolve any unidentified activity
before relying on the shared plan. Only clear the six inputs together
when that plan again supports the duration.

Try this on a copy of P1. Keep **Plan F13** at one day. Enter
`IO`, `Outlet installation note`, `D2`, `D1`, `Supplied` and `current`
in **B32 through G32**. The revision mismatch withholds Outlet installation,
its test and handover. Inlet still finishes its test on day 4. The
USD 4,500 before hire stands. On a separate copy, after checking D2,
change E32 to `D2`. Expect day 7 and USD 4,900 again. If the whole
plan is stale, mark it on Basis. Local evidence cannot restore that plan.

For **no purchase**, leave the two order keys and amount empty, omit
purchased work from both lists and choose `ABSENT` on Labour. For **no
hire**, confirm the terms on Basis, use no kits in Plan, select `ABSENT`
on Estimate and leave both hire charges empty. An open plan cannot
confirm zero hire.

A purchase does not price any internal crews reserved for it. If you
need to book internal support, identify and price that work separately.
The total stays open while a purchased activity consumes internal crew
time. Check the stated shares on Scope even when a portion has no
assignment. Removing an assignment cannot resolve conflicting prices.

## Where this example stops

- One USD case, ten activity rows, two finish predecessors plus one
  optional sequence link, and one external condition per activity.
  Use distinct activities for distinct uses. Other arrangements need
  their own check.
- Up to 31 consecutive eight-hour working days. Each internal crew unit
  supplies eight hours per day. A booking uses all required units together.
  Work can pause between days. Past entries are whole, contiguous,
  completed blocks. The sheet cannot represent partially completed blocks.
- One shared hire from first use to last use inclusive. Return prices
  active days with one fee if any gap occurs. Simultaneous use of multiple
  kits needs separate terms and leaves pricing open.
- Native spreadsheet `ROUND` applies to USD subtotals. Half cents round up
  on the nonnegative amounts here. Three hours at 75.126 give 225.38
  when rounded once. A single hour at 75.125 gives 75.13. Confirm the
  required rounding convention before comparing with another instrument.

When asking an agent to examine a case, name the exact copy, decision,
input revision and changed assumption. Ask for the explanation in chat.
The team decides how to record, check and issue the work in its own
deliverable. A forecast gives no permission, entitlement or approval.
