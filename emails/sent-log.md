# Email send log

De-identified record of campaign emails sent to petition signers. No email
addresses are stored in the repository.

The local, unredacted trackers live in `emails/private/` and are excluded by
`.gitignore`:

- `sent-log.csv` — the per-send record for petition signers (recipient, message
  ID, timestamp). The source of truth for the tables below.
- `members.csv` — the mapping from `member_id` to name and address.
- `outreach-log.csv` — sends to people who are not petition signers (trustees,
  office-holders, contractors). Kept separate so a trustee never appears in a
  member's row.

## How recipients are referenced

Recipients appear as opaque references (`m-001`, `m-002`, …), not as hashes.
The reference is assigned once per person and follows them across every send,
so a reader can see that the same person received three messages without being
able to tell who that person is.

References were previously the first 12 characters of the SHA-256 of the
lowercased address. That was withdrawn on 2026-11-10: an unsalted hash of a
known address is trivially checkable, so it confirmed rather than concealed
identity. The old values survive in git history and cannot be withdrawn from
it; they are no longer published.

Resolve a reference with:

```bash
scripts/member-ref.py m-001        # ref -> details (reads emails/private/)
scripts/member-ref.py --find EMAIL # address -> ref
```

## 2026-11-02 — CSOS decision in Complaint One

**Subject:** CSOS decision in Complaint One is now available
**From:** `info@soraliavillagecampaign.org.za`
**Sent via:** Composio → Zoho Mail (`accountId` 7009601000000008002)
**Audience:** Netlify Forms `petition` signers

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | `m-001` | 2026-11-02 | `1793626209220138400` | sent |
| 2 | `m-002` | 2026-11-02 | `1793626213461138300` | sent |
| 3 | `m-003` | 2026-11-02 | `1793626218205155300` | sent |
| 4 | `m-004` | 2026-11-02 | `1793626222198155100` | sent |

Total: 4 recipients, 4 sent, 0 failed.

## 2026-11-02 — Thank-you backfill

**Subject:** Thank you for signing the Soralia Village petition
**From:** `info@soraliavillagecampaign.org.za`
**Sent via:** Composio → Zoho Mail (`accountId` 7009601000000008002)
**Audience:** Existing signers who predated the automatic thank-you

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | `m-001` | 2026-11-02 | `1793628954505155300` | sent |
| 2 | `m-002` | 2026-11-02 | `1793628955412155300` | sent |
| 3 | `m-004` | 2026-11-02 | `1793629292887138300` | sent |

Total: 3 recipients, 3 sent, 0 failed.

These were sent manually. New signers receive the same email automatically via
`netlify/functions/submission-created.js`.

## 2026-11-02 — Personal reply to m-001

**Subject:** Re: Thank you for signing the Soralia Village petition
**From:** `info@soraliavillagecampaign.org.za`
**Sent via:** Composio → Zoho Mail (`accountId` 7009601000000008002)
**Audience:** m-001 (reply to his CSOS-related question)

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | `m-001` | 2026-11-02 | `1793649489026138300` | sent |

Total: 1 recipient, 1 sent, 0 failed.

This was a one-on-one reply, not a campaign blast. It asked about his garage situation and penalties.

## 2026-11-03 — m-001: strategy reply and draft formal dispute

**Subject:** Re: Thank you for signing the Soralia Village petition — a stronger route than "reasonable accommodation"
**From:** `info@soraliavillagecampaign.org.za`
**Sent via:** Composio → Zoho Mail (`accountId` 7009601000000008002)
**To:** m-001 (cc: David)
**Attachment:** `member-formal-dispute-DRAFT.docx` (draft letter for his attorney to review)
**Approval:** Tier 3, sent on the principal's explicit individual authorisation.
**Review chain:** Legal Officer and Campaign Chief review **not obtained** — both roles unstaffed on the day. The charter's "a human sends" rule was overridden by the principal for this item. Recorded here so the audit trail is accurate.

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | `m-001` | 2026-11-03 | `1793706352404138400` | sent |
| 2 | `m-001` | 2026-11-03 | `1793715990844155100` | sent |
| 3 | `m-001` | 2026-11-04 | `1793778642921138300` | sent |

Total: 3 recipients, 3 sent, 0 failed.

One-on-one replies. The first advised a formal waiver application, disputed the fines against the clause 10.2 cap, and asked him to obtain his own attorney's review. Included the BackaBuddy link with an explicit statement that no donation was expected.

**Correction and attachments — message `1793715990844155100`.**
**Subject:** Correction to the letter I sent you — read this before you give the letter to your attorney
**Attachments:** `member-formal-dispute-v2-DRAFT.docx`, `member-clause-13-2-6-notice-DRAFT.docx`
**Approval:** Tier 3, sent on the principal's explicit individual authorisation ("send to john").
**Review chain:** Legal Officer and Campaign Chief review not obtained — both roles unstaffed. Principal override recorded, as above.

Withdrew three claims the evidence did not support (the R500 cap, "the constitution does not ban it", other-units precedent), and disclosed two adverse clauses (13.2.3(b) on window dimensions, 13.2.4 on colour) rather than leaving them for the trustees to raise. Introduced the clause 13.2.6 dispute process and clause 7.2, and asked for the Conduct Rules and the source of "Conduct Rule 5.1".

**Signature convention.** Both messages above were signed "David's assistant". From 2026-11-03 the role signs **"Max, assistant to David Lewis"** (see `campaign/roles/06-davids-assistant.md`). Later correspondence in this thread should use the new form, and any reply from John addressed to "David's assistant" is still him.

**Reply to his 4 November answer — message `1793778642921138300`.**
**Subject:** You were right about the WhatsApp file — and your two answers close the weakest part of the letter
**Attachment:** `member-formal-dispute-v2b-2026-11-04-DRAFT.docx`
**Approval:** Tier 3, sent on the principal's instruction ("let him know...").
**Signature:** first message signed "Max, assistant to David Lewis".

Accepted his explanation of the WhatsApp export and withdrew the tampering inference. Recorded his two factual answers (opening not enlarged; frame white aluminium matching all units), which remove clauses 13.2.3(b) and 13.2.4 from the dispute. On his mental state: acknowledged the health impact, offered contact with other owners, promised nothing on his behalf.

Also set out, as instructed, the campaign position that **rusted garage doors are not heritage worth preserving** — the trustees' power is over "harmonious appearance" and a colour scheme, not heritage, and no heritage assessment has ever been produced — and the case for a **Guiding Charter** of community values and freedoms as the reason a **Constitution Refresh** is urgent.

## 2026-11-10 — outreach check-in

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | `m-002` | 2026-11-10 | `1794305831058155000` | sent |

Total: 1 recipient, 1 sent, 0 failed.

**Subject:** Checking in — is there anything the HOA is giving you trouble over?
**Approval:** Tier 3, sent on the principal's instruction.
**Signature:** "Max, assistant to David Lewis".

Short personal check-in to a petition signer who had not been heard from since signing. Asked whether the HOA or managing agent was giving her trouble, listed the four complaint types we see most often, and offered basic help while stating plainly that we are residents and not lawyers. No attachment, no case file, no promise of representation. Ends with an explicit invitation to say that everything is fine.

## 2026-11-10 — reply to question about rates and levies

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | `m-001` | 2026-11-10 | `1794316994690138400` | sent |

Total: 1 recipient, 1 sent, 0 failed.

**Subject:** carried over from the member's own thread ("Re: Re: You were right about the WhatsApp file …")
**Approval:** Tier 3, sent on the principal's instruction ("send it as a response to his latest email thread").
**Signature:** "Max, assistant to David Lewis".
**Threading:** sent with `ZOHO_MAIL_MESSAGES_REPLY_TO_EMAIL` in reply to the member's message; `In-Reply-To` and `References` set to his Gmail `Message-Id`, so it threads on his side.

The member asked whether every unit pays the same rates and taxes. Answered by separating the three charges that get conflated: municipal rates (City of Cape Town, assessed on each unit's valuation, billed to the owner — his HOA statement carries no rates line at all); HOA levies (apportioned on whatever basis the Constitution fixes, and visible as a uniform monthly figure, R1 201.84 rising to R1 351.84 on 1 August 2026); and metered water and effluent, which cannot match between households (his own ranged from 7 kl to 10 kl in three months).

Advised him to request the levy schedule and the apportionment clause in writing, and to check whether the City's pensioner and disability rates rebate is being applied to his account. Asked which figure a neighbour claims is lower, so a rumour becomes a comparable fact. No case material, no attachment, no promise of representation.

## 2026-11-11 — reply on how to keep the converted garage as a room

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | `m-001` | 2026-11-11 | `1794410522039138400` | sent |

Total: 1 recipient, 1 sent, 0 failed.

**Subject:** "Re: rates and taxes — how to keep the garage as a room" (set explicitly rather than inheriting the thread's subject).
**Approval:** Tier 3, approved by the principal ("2" — reply in-thread with an override subject).
**Signature:** "Max, assistant to David Lewis".
**Threading:** sent with `ZOHO_MAIL_MESSAGES_REPLY_TO_EMAIL` in reply to the member's message of 11 November, so it threads on his side. CC to the campaign principal.

The member wrote twice about the same thing — on 10 November (unprompted, after coming out of hospital, enclosing photographs of a neighbouring property) and again on 11 November ("do you have any assistance or explanation for me and guide lined to keep my garage as is"). Neither message engaged with the earlier rates-and-levies reply.

Answered that there is no automatic right to keep a converted garage, but that the strongest fact is procedural rather than photographic: the member's written application of 3 August 2026 was received and referred to the trustees (the managing agent said so in writing on 12 October) and no trustee has ever decided it. Silence is not a refusal.

Set out the route in the scheme's own Constitution — clause 4.6.2 is a consent regime rather than a prohibition, 11.1.5 vests authority in the trustees, 13.2 routes requests through the agent for trustee approval, 13.1(e) permits other use by resolution, and 7.2 lets the committee vary or cancel its own decisions. Stated the adverse clauses candidly (13.1(d) harmonious appearance, 13.2.3(b) window dimensions, 13.2.4 colour consent, 11.1.12(e) residing in a garage) rather than leaving them to be discovered.

Recommended sequence: demand a written trustee decision with reasons; ask for retrospective approval or a variation under 7.2; ask for fines and the reinstatement deadline to be suspended pending decision and recovery, on the strength of the treating doctor's letter; serve the clause 13.2.6 notice only when the member is fit, noting the clock starts on service and that an arbitrator may order security for costs; keep paying the undisputed levy, water and effluent so no second front opens over arrears. Also suggested asking the compliance trustee to confirm his favourable view of the frontage in writing, and asking the manager what the trustees actually resolved on 22 October.

Declined to use the photographs: three of the six attachments arrived truncated and two independent readings of the rest contradicted each other, so nothing was put forward as evidence. Warned that "a neighbour was allowed to" is a fairness argument that cuts both ways, and offered to raise any genuine structure projecting into the street as a separate complaint. Asked for the 3 August application and its delivery record, the three enforcement letters, the Conduct Rules (cited by the agent but not held by us), and whether earlier fines were removed and re-imposed.

No case file or third-party personal data was attached or described. The member was again told this is not legal advice, that the campaign has basic paralegal capacity only, and to have his own attorney review anything before signature.

## 2026-11-11 — correction: the Conduct Rules are clause 11 of the Constitution

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | `m-001` | 2026-11-11 | `1794415594050155000` | sent |

Total: 1 recipient, 1 sent, 0 failed.

**Subject:** "Re: Correction — the Conduct Rules are in your Constitution" (set explicitly).
**Approval:** Tier 3, approved by the principal ("send").
**Signature:** "Max, assistant to David Lewis".
**Threading:** `ZOHO_MAIL_MESSAGES_REPLY_TO_EMAIL` in reply to the member's message `1794397651373162300`. CC to the campaign principal.

Corrects the reply sent earlier the same day, which asked the member to supply "the Conduct Rules". There is no separate instrument: clause 11 of the Constitution is headed RULES, 11.1 empowers the committee to enforce rules 11.1.1–11.1.12, and the "Conduct Rule 5.1" cited by the managing agent is clause 11.1.5. The email says plainly that the request was wrong and that the campaign should have known.

Frames the second reading as prompted by the principal after the first email went out, rather than as an unprompted discovery.

Sets out four things the member needs: the text of 11.1.5, including the second sentence ("Only Trustees have the right to amend when required") which reserves the power to permit to the Trustees; the Compliance Portfolio Review in the scheme's own AGM Notice of 13 July 2026, quoted verbatim, which says the Constitution takes precedence over rules made by trustees or agents, that clause 12 requires a 75% special resolution plus local-authority approval for any new rule, that the existing conduct rules "does not align with the constitution", and that "previously warnings and fines were issued for things which were not stated in the constitution"; the review's architectural finding ("No clear standards or limitations. Excessive discretion left to trustees."), which is the answer to 11.1.5 because there is no adopted standard for the alteration to breach, only an unexercised discretion; and clause 11.1.6 ("Appearance from outside"), which is the association's real aesthetic case.

The two-possibilities argument was put without overreach: if 11.1.5 applies the Trustees must decide the application of 3 August 2026, and if some other document applies it had to be adopted by special resolution with the City's approval. The email also states that the alteration is not thereby made lawful.

Told the member to read the earlier email regardless, because the route to keeping the garage is unchanged, and pointed him to the draft documents already in his inbox — the formal letter of dispute and the clause 13.2.6 notice sent as attachments on 3 and 4 November — with the caveat that they predate the correction and are drafts to read rather than sign. Offered the current versions when he is ready.

Asked for nothing. The member is recovering from hospital and has not engaged with the rates-and-levies reply of 2026-11-10. Reiterated the standing advice: rest, keep paying the undisputed levy and water, do not serve the 13.2.6 notice until fit and reviewed by his own attorney. No case file or third-party data attached or described; the "not legal advice" and basic-paralegal-capacity disclaimers are in the footer and body.

## 2026-11-11 — approach to the compliance trustee

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | Compliance portfolio (trustee) | 2026-11-11 | `1794418647444155000` | sent |

Total: 1 recipient, 1 sent, 0 failed.

**Subject:** "Soralia Village Community Action — Trafalgar compliance, and a request on behalf of a member"
**Approval:** Tier 3, approved by the principal ("confirm", "new message with cc to me").
**Signature:** "Max, assistant to David Lewis / Community Outreach".
**Channel:** new message, not a threaded reply. CC to the campaign principal.

First contact with a serving trustee, written under the campaign's own name. Opens with Soralia Village Community Action and Stop Automatic Handovers, and states the campaign position that automatic handovers are ultra vires clauses 7.6.8 and 8.6.

Three parts, in the order the principal set:

1. **Compliance news.** The principal's own statement this week shows the receipting fees withdrawn and the account rectified, following the CSOS adjudication of 2 November 2026. The email records that the order binds only that account and is not put any higher.
2. **A member's fees, and only his fees.** `m-001`'s statement carries the same receipting fee and arrears-review charges. The email sets out the figures, states the campaign's view that they are ultra vires the Constitution and the Debt Collectors Act 114 of 1998, and says expressly that this is the full extent of what the campaign can properly raise about the account. No correspondence between the member and the managing agent is described, quoted or characterised.
3. **A personal request.** That the trustee revert to the member directly with his own view of the front of the house, on the basis that the member is unwell and it would lift him. No merits argued, no decision sought, and it is put to him that one trustee cannot decide the matter alone.

The member's medical situation is reduced to "not well — he has just come out of hospital". No diagnosis, no disability disclosure, no detail from the case file. Nothing from the case file was attached or quoted.

Footer is the campaign identity and position line rather than the petition unsubscribe notice, because the recipient is not a subscriber — a false "you signed the petition" line would be worse than none. The "not legal advice" disclaimer is retained.

**Open point for the campaign:** we are naming a member and his fee figures to a trustee on the strength of his request for help. That is defensible but informal. A member application form recording consent to act, and terms covering what may be disclosed to whom, would put it on a proper footing.

## 2026-11-16 — CSOS statement to members (petition signers)

| # | member_id | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | m-001 | 2026-11-16 | `1794848337008155300` | sent |
| 2 | m-002 | 2026-11-16 | `1794848347396155300` | sent |
| 3 | m-003 | 2026-11-16 | `1794848347893155000` | sent |
| 4 | m-004 | 2026-11-16 | `1794848350546138300` | sent |

Total: 4 recipients, 4 sent, 0 failed.

**Subject:** "Soralia Village Community Action — Statement on the CSOS Adjudication Order (Case 518005)"
**Approval:** Tier 3, approved by the principal ("email it to our members, including the board and Tanya").
**Signature:** "Max, assistant to David Lewis / Community Outreach".
**Channel:** individual sends, no BCC. CC to the campaign principal (except m-003, who is the principal).

The statement reiterates the campaign position that automatic handovers are ultra vires clauses 7.6.8 and 8.6, summarises the CSOS order (partly granted: R955.94 reversed on one account; broader relief dismissed), reserves rights regarding remaining collection practices, supports legitimate debt collection and timely levy payment, and calls for a scheme-wide investigation of receipting fees and arrears-review charges. Full text at `site/csos-statement.html` and `emails/csos-statement-to-members.txt`.

Footer: petition unsubscribe notice (recipients are subscribers). "Not legal advice" disclaimer retained.

---

## 2026-11-16 — CSOS statement to trustee and board

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | Compliance trustee (Tanya van Zyl) | 2026-11-16 | `1794848359040138400` | sent, delivered |
| 2 | Board of Trustees | 2026-11-16 | `1794848358693138400` | sent — **bounced**, not delivered |

Total: 2 recipients, 2 send attempts, 1 delivered.

**Subject:** "Soralia Village Community Action — Statement on the CSOS Adjudication Order (Case 518005)"
**Approval:** Tier 3, approved by the principal ("email it to our members, including the board and Tanya").
**Signature:** "Max, assistant to David Lewis / Community Outreach".
**Channel:** new message, not a threaded reply. CC to the campaign principal.

Same statement as the member send, using the one-to-one identity footer (recipients are not petition subscribers).

**Correction (principal confirmed):** the board copy went to `auto@trafalgar.co.za`, which bounces — it is the Gmail sender header on the HOA's notice, not a board mailbox. The Board's own 16 Nov 2026 notice names `tanyav@trafalgar.co.za` as the contact for "the Board of Trustee or the Managing Agent", and that copy was delivered. Statement drafts and the site now use only that address. See `AGENTS.md` → "Board contact".

---

## 2026-11-19 — automatic thank-you to new signer (m-005)

| # | member_id | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | m-005 | 2026-11-19 | `1795072623825138400` | sent |
| 2 | m-005 | 2026-11-19 | `1795072645295155300` | sent |

Total: 2 automated sends to one new subscriber address. The Netlify petition form received two submissions 22 seconds apart from that address, under two name variants; both triggered the `submission-created` function, and both appear as delivered in Zoho Sent.

Logged retrospectively on 2026-11-19 after a check of Netlify form submissions. The function logs only the message ID to the Netlify function log, not to our CSVs, so automated sends need to be backfilled here from Zoho.

---

## 2026-11-19 — corrected links note to new signer (m-005)

| # | member_id | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | m-005 | 2026-11-19 | `1795091013550155300` | sent |

One note to the member's single inbox, addressed to both names on the two petition submissions. It corrects the dead links in the automated welcome and offers help. Verified in Zoho Sent with `mailDeliveryStatus: success`. Sent individually, no BCC; unsubscribe wording and "not legal advice" disclaimer included; signed "Max, assistant to David Lewis". The automated welcome text was left unchanged.

---

## 2026-11-26 — statement on CSOS 518015 (interim committee and fresh election)

| # | member_id | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | m-001 | 2026-11-26 | `1795672593397138400` | sent, delivered |
| 2 | m-002 | 2026-11-26 | `1795672610921138300` | sent, delivered |
| 3 | m-003 | 2026-11-26 | `1795672620563155300` | sent, delivered |
| 4 | m-004 | 2026-11-26 | `1795672629393155300` | sent, delivered |
| 5 | m-005 | 2026-11-26 | `1795672637466138400` | sent, delivered |

Total: 5 recipients, 5 individual sends, 5 delivered. Sent individually, never BCC. All five verified in Zoho Sent with `mailDeliveryStatus: success`. The send is a summary of the published statement at `/csos-518015-statement.html`, with unsubscribe wording and a "not legal advice" disclaimer, signed "Max, assistant to David Lewis" (the statement page itself carries the institutional signature). One send to m-005's single inbox.

**Approval:** the principal replied "send".
**Subject:** "Soralia Village Community Action — Statement on CSOS 518015: the interim committee and the fresh election".
**Channel:** new HTML messages via Zoho Mail from `info@soraliavillagecampaign.org.za`, not threaded replies. No attachments; the statement and draft motion are linked in the body.

---

## 2026-12-01 — article: Communities, Not Debt Collection Schemes

**Subject:** "Soralia Village Community Action — Communities, Not Debt Collection Schemes"
**From:** `info@soraliavillagecampaign.org.za`
**Scheduled:** 2026-11-27 for 2026-12-01 09:00 SAST (`Africa/Johannesburg`)
**Delivered:** 2026-12-01, 17:00 SAST (Zoho Sent records the sends at 15:00 UTC)
**Audience:** all five petition signers (`m-001`–`m-005`)

| # | member_id | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | m-001 | 2026-12-01 17:00 SAST | `1796108400554152200` | sent, delivered |
| 2 | m-002 | 2026-12-01 17:00 SAST | `1796108402077150900` | sent, delivered |
| 3 | m-003 | 2026-12-01 17:00 SAST | `1796108401071152001` | sent, delivered |
| 4 | m-004 | 2026-12-01 17:00 SAST | `1796108400481125901` | sent, delivered |
| 5 | m-005 | 2026-12-01 17:00 SAST | `1796108400525149500` | sent, delivered |

Total: 5 recipients, 5 individual sends, 5 delivered. Sent individually, never BCC. All five verified in Zoho Sent with `mailDeliveryStatus: success`. The sends arrived at 17:00 SAST rather than the 09:00 SAST scheduled time — Zoho appears to have applied the `Africa/Johannesburg` offset on top of the schedule time. All five landed on 1 December as intended.

Sent as five individual HTML messages (never BCC), with unsubscribe wording and a "not legal advice" disclaimer, signed "Max, assistant to David Lewis". The header uses the dark logo from `/assets/svca-logo2-header.png`. The first set of five schedules was cancelled on 27 Nov after the template was updated; the scheduled IDs are retained with their delivered IDs in `emails/private/scheduled-sends.csv`. Do not resend.

---

## 2026-12-03 — Item 9.2 letter to the managing agent and compliance trustee (outreach)

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | Managing agent (community scheme manager) | 2026-12-03 | `1796272880789144400` | sent, delivered |
| 2 | Compliance portfolio (trustee) | 2026-12-03 | `1796272880789144400` | sent, delivered |

Total: 1 message, 2 recipients in the To field, delivered. Cc to the campaign principal. Not a member send — logged here by role only, with the addresses and names in `emails/private/outreach-log.csv`.

**Subject:** "SGM 15 December 2026 - Item 9.2: request for information and a procedural request".
**Channel:** HTML message from `info@soraliavillagecampaign.org.za`, hosted dark logo, links to `/sgm-item-9-note.html` and `/sgm-guide.html`.

Sent on the principal's instruction. As delivered it carries **25 numbered questions** in sections A–F: which options may be voted on, whether Item 9.1 is discussion only, how a motion to divide or defer will be put, what approving 9.2.1–9.2.3 actually approves, the Decentral terms (ownership, exclusivity, source mix, tested yield, treatment and testing, liability, exit and rehabilitation), and the procedural request. Section F asks that Item 9.2 be divided — which of the three tabled options, if any, is approved on 15 December, with bulk supply to a properly noticed special meeting — or, failing that, deferred as a whole to a date certain, or replaced by a resolution approving sub-metering in principle with a compliant comparison to follow.

The local source carries 26 questions; the delivered copy has 25, so no count is quoted in member-facing copy. Note that the letter renders its questions as bulleted paragraphs, not numbers.

---

## 2026-12-06 — Green Forum proposal to Grofree (outreach)

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | Grofree (community greening initiative, Vrygrond) | 2026-12-06 | `1796540314034155300` | sent, delivered |

Total: 1 message, 1 recipient in the To field, delivered. Not a member send — logged here by role only, with the address and named contact in `emails/private/outreach-log.csv`.

**Subject:** "The Capricorn Greening & Public Art Challenge — a proposal for the precinct".
**Channel:** HTML message from `info@soraliavillagecampaign.org.za`, hosted dark logo, no CC, no BCC.
**Attachments:** `capricorn-greening-public-art-challenge.pdf` (94,287 bytes) and `cbo-constitution.pdf` (122,677 bytes), both verified in Zoho Sent.

Introduces Soralia Village Community Action as a residents' organisation, states what we understand Grofree to do — community-focused composting and greening, with Vrygrond as its primary focus area and work with local activists on community aid, home gardening and composting — summarises the Capricorn Greening & Public Art Challenge (Sites A, B and C, and the Capricorn Square murals), explains why the corridor is one piece (including the October robbery of the EPWP Green Jobs team near iThemba Primary), links `/green-forum.html` and the proposal PDF, notes the proposed Community Charter and the draft CBO constitution as context, asks for nothing financial, and carries an opt-out line. Signed "David Robert Lewis, Organiser", with the standing "not legal advice" footer.

**Follow-up (2026-12-10):** Grofree responded to this email; the principal replied the same day. Details in `emails/private/outreach-log.csv` (private).

---

## 2026-12-06 — Green Forum outreach to two further Vrygrond organisations

Two further letters in the same Green Forum round, each sent individually from `info@soraliavillagecampaign.org.za`, HTML, no CC, no BCC.

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | Vrygrond Peace Garden (community garden) | 2026-12-06 | `1796574686843155100` | sent, delivered |
| 2 | Where Rainbows Meet (community centre, Vrygrond) | 2026-12-06 | `1796574991810155100` | sent, delivered |

**Subjects:** "Green Forum initiative - a natural fit for Vrygrond Peace Garden" and "Green Forum collaboration - connecting wetland stewardship across Vrygrond".
Sources: `/home/ubuntupunk/campaign-cases/outreach/2026-12-06-vrygrond-peace-garden-letter.txt` and `...-where-rainbows-meet-letter.txt` (local, outside the repo). Addresses and contacts in `emails/private/outreach-log.csv`.

---

## 2026-12-06 — Wetland letter sent to the wrong Nature Connect (correction noted 2026-12-10)

A wetland-stewardship letter went to `info@natureconnect.org.za` on 2026-12-06 (message `1796574462519155000`), addressed to "Nature Connect". That address belongs to **People Nature Connect**, an environmental-education NPO based in northern KwaZulu-Natal — not the Cape Town body.

**Reply (2026-12-07, message `1796631106509162300`):** a staff member replied to say we most likely meant "the Nature Connect team based in Cape Town" and that People Nature Connect is based in northern KwaZulu-Natal. No further correspondence sent; the reply was noted for the record only.

**Correct Cape Town contact:** Nature Connect, `natureconnect.earth`, `admin@natureconnect.earth`, Unit 3B Tokai on Main Business Park, 2 Burchell Street, Tokai 7945 (head office 021 100 5613; education programme 021 706 8523). Do not reuse `natureconnect.org.za`.

**Re-issued 2026-12-10 to the Cape Town address:** message `1796900428500138300` to `admin@natureconnect.earth`, same subject and letter, HTML from `info@soraliavillagecampaign.org.za`, no CC, no BCC, no attachments. Verified `mailDeliveryStatus: success` in Zoho Sent. The earlier KZN letter is not retracted or followed up; only the Cape Town body now holds the proposal.

Letter source: `/home/ubuntupunk/campaign-cases/outreach/2026-12-06-nature-connect-wetland-letter.txt` (local). Entries in `emails/private/outreach-log.csv` (private).

---

## 2026-12-07 — SGM guide and Item 9.2 note (corrected mailout)

**Subject:** "Soralia Village Community Action — SGM 15 December: the water vote"
**From:** `info@soraliavillagecampaign.org.za`
**Originally scheduled:** 2026-12-03/04 for 2026-12-07 09:00 SAST (`Africa/Johannesburg`, `scheduleType` 6)
**Cancelled:** 2026-12-04, before send, after Fred's input changed the recommendation
**Re-scheduled:** 2026-12-04 for the same 2026-12-07 09:00 SAST slot
**Audience:** all eleven petition signers (`m-001`–`m-011`)

The first ten scheduled messages carried the earlier ask — divide Item 9.2, defer it, or approve sub-metering in principle. Once Fred's recommendation was added to the guide, that copy no longer matched the linked documents. All ten were deleted from the Zoho Outbox (folder `7009601000000008028`); the Outbox was verified empty. The message IDs below were cancelled:

`1796274379251138300`, `1796274382007155000`, `1796274384975138300`, `1796274389263138400`, `1796274392714155100`, `1796386549845155100`, `1796386552769155100`, `1796393521258155300`, `1796393524838155300`, `1796393527913155300`.

Eleven corrected individual HTML messages are now scheduled (never BCC, no CC, no attachments); m-011 was added on 4 December:

| # | member_id | Scheduled for | Scheduled ID | Delivered ID | Status |
|---|---|---|---|---|---|
| 1 | m-001 | 2026-12-07 09:00 SAST | `1796396731293155300` | `1796626802066166100` | sent, delivered (09:00 SAST) |
| 2 | m-002 | 2026-12-07 09:00 SAST | `1796396736370155300` | `1796626801145166000` | sent, delivered (09:00 SAST) |
| 3 | m-003 | 2026-12-07 09:00 SAST | `1796396740728138300` | `1796626801155166000` | sent, delivered (09:00 SAST) |
| 4 | m-004 | 2026-12-07 09:00 SAST | `1796396745172155100` | `1796626800459149400` | sent, delivered (09:00 SAST) |
| 5 | m-005 | 2026-12-07 09:00 SAST | `1796396751092155300` | `1796626802015149701` | sent, delivered (09:00 SAST) |
| 6 | m-006 | 2026-12-07 09:00 SAST | `1796396755913155000` | `1796626801812149500` | sent, delivered (09:00 SAST) |
| 7 | m-007 | 2026-12-07 09:00 SAST | `1796396761298155100` | `1796626800495150100` | sent, delivered (09:00 SAST) |
| 8 | m-008 | 2026-12-07 09:00 SAST | `1796396765306138300` | `1796626802015149700` | sent, delivered (09:00 SAST) |
| 9 | m-009 | 2026-12-07 09:00 SAST | `1796396769313155100` | `1796626801123166000` | sent, delivered (09:00 SAST) |
| 10 | m-010 | 2026-12-07 09:00 SAST | `1796396772992138400` | `1796626801159166000` | sent, delivered (09:00 SAST) |
| 11 | m-011 | 2026-12-07 09:00 SAST | `1796401772246155100` | `1796626800549152000` | sent, delivered (09:00 SAST) |

**Verified 2026-12-10:** all eleven delivered, `mailDeliveryStatus: success`, at 09:00 SAST on 7 December — no drift on this batch (unlike the 1 December send, which landed at 17:00). Delivered IDs backfilled in `emails/private/scheduled-sends.csv`; both the cancelled and replacement IDs are retained there.

Alerts members to the SGM on Tuesday 15 December 2026 at 17:00 (adjournment 22 December if there is no quorum) and to the two documents: the guide at `/sgm-guide.html` (PDF `/sgm-guide-15-december-2026.pdf`) and the note at `/sgm-item-9-note.html`. Carries the four points — three priced options only, the excluded bulk-supply case, the 75% special resolution plus City consent required by clauses 9.3 and 9.4, and the water-only risk in the 15% saving — then the corrected ask: mandate the new committee to conduct due diligence on both water sub-metering and bulk supply and report back within three months, with divide/defer as alternatives. Generic "Dear member", unsubscribe wording and "not legal advice" disclaimer, signed "Max, assistant to David Lewis".

**Drift:** the 1 December batch, scheduled for 09:00 SAST, was sent by Zoho at 17:00 SAST. This batch did not drift: all eleven were delivered at 09:00 SAST on 7 December.

---
 
## 2026-12-07 — SGM guide email to new members

**Subject:** "Soralia Village Community Action — SGM 15 December: the water vote"
**From:** `info@soraliavillagecampaign.org.za`
**Sent:** 2026-12-07
**Audience:** Four new recipients (m-012 through m-015)

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | `m-012` | 2026-12-07 | `1796651798391138300` | sent |
| 2 | `m-013` | 2026-12-07 | `1796655221522138300` | sent |
| 3 | `m-014` | 2026-12-07 | `1796655283939155000` | sent |
| 4 | `m-015` | 2026-12-07 | `1796655409588155100` | sent |

Total: 4 recipients, 4 sent, 0 failed.

**Duplicate found (2026-12-10 verification):** this batch was sent manually at 23:54–23:56 SAST on 7 December, and Zoho Sent shows **two** messages to `m-012` — `1796651665811138300` (23:54:25) and `1796651798391138300` (23:56:38), both `success`, both with the bare subject "SGM 15 December: the water vote". One member therefore received the email twice, two minutes apart. Nothing sent in error; recorded here so the count is accurate. All four addresses verified `success`.

**Content:** Updated SGM guide email explaining why the meeting is needed (CSOS Case 518015 adjudication highlighted that water system decisions need proper member oversight). Points include:
- The meeting is Tuesday 15 December 2026 at 17:00
- Guide links: https://soraliavillagecampaign.org.za/sgm-guide.html and https://soraliavillagecampaign.org.za/sgm-item-9-note.html
- Recommendation: due diligence mandate or divide Item 9.2

Sent individually to petition signers as internal mailing list members. No BCC, no CC, no attachments; generic "Dear member"; unsubscribe wording and "not legal advice" disclaimer; signed "Max, assistant to David Lewis". Added to internal SORALIA mailing list (ListMembership) with `m-012` through `m-015` references.

---

## 2026-12-07 — SGM guide email to further new members

**Subject:** "Soralia Village Community Action — SGM 15 December: the water vote"
**From:** `info@soraliavillagecampaign.org.za`
**Sent:** 2026-12-07
**Audience:** Four addresses across three new list entries (`m-016`–`m-018`); `m-016` is a household with two addresses, so it was sent to each separately.

| # | Recipient | Sent | Message ID | Status |
|---|---|---|---|---|
| 1 | `m-016` (address 1 of 2) | 2026-12-07 | `1796664090435138300` | sent |
| 2 | `m-016` (address 2 of 2) | 2026-12-07 | `1796664098710138300` | sent |
| 3 | `m-017` | 2026-12-07 | `1796664103061155000` | sent |
| 4 | `m-018` | 2026-12-07 | `1796664106022155000` | **bounced** |

Total: 4 sends, 3 delivered, 1 bounced.

**Bounce:** `m-018` hard-bounced — remote server returned `550 5.1.1 The email account that you tried to reach does not exist`. Bounce notification message ID `1796664111483162300`. The address is now suppressed for all future sends and the list membership is marked `BOUNCED`; a corrected address is awaited from the member. **Do not retry the failed address.**

**Content:** same body as the earlier 7 December batch — the SGM guide explaining why the meeting is needed, both document links, and the due-diligence recommendation. Sent individually. No BCC, no CC, no attachments; generic "Dear member"; unsubscribe wording and "not legal advice" disclaimer; signed "Max, assistant to David Lewis".

---

## Adding future sends

1. Send the email through Composio/Zoho Mail and capture each `messageId`.
2. Append the rows to `emails/private/sent-log.csv` with the recipient's real
   address and the message ID.
3. Allocate a `member_id` for the recipient in `emails/private/members.csv`
   if they do not already have one, and add the send to
   `emails/private/sent-log.csv`.
4. Add a row to this file using the `member_id`. Never add an address, a name,
   or a hash of an address.
5. Commit only this file, never `emails/private/`.

---

## 2026-12-10 — Pre-SGM newsletter (scheduled for 2026-12-11 09:00 SAST)

**Subject:** "Soralia Village Community Action — Pre-SGM newsletter: water, handovers, and accountability"
**From:** `info@soraliavillagecampaign.org.za`
**Scheduled:** 2026-12-11 09:00:00 Africa/Johannesburg (Zoho schedule type 6). **Known drift:** the 1 Dec and 7 Dec batches scheduled for 09:00 SAST were delivered at 17:00 SAST; this batch may land at 17:00 SAST on 11 Dec rather than 09:00. Verify actual delivery after 11 Dec.
**Audience:** 22 active list members (`m-001`–`m-022`; `m-019`–`m-022` were added and `m-018`'s address corrected on 10 December), 23 addresses total (`m-016` is a household with two addresses, each scheduled separately).

| # | Recipient | Scheduled for | Message ID | Status |
|---|---|---|---|---|
| 1 | `m-001` | 2026-12-11 09:00:00 SAST | `1796887737494155100` | scheduled |
| 2 | `m-002` | 2026-12-11 09:00:00 SAST | `1796887740971155100` | scheduled |
| 3 | `m-003` | 2026-12-11 09:00:00 SAST | `1796887745795155100` | scheduled |
| 4 | `m-004` | 2026-12-11 09:00:00 SAST | `1796887749176155300` | scheduled |
| 5 | `m-005` | 2026-12-11 09:00:00 SAST | `1796887752410155100` | scheduled |
| 6 | `m-006` | 2026-12-11 09:00:00 SAST | `1796887755566138400` | scheduled |
| 7 | `m-007` | 2026-12-11 09:00:00 SAST | `1796887758651138300` | scheduled |
| 8 | `m-008` | 2026-12-11 09:00:00 SAST | `1796887762363155100` | scheduled |
| 9 | `m-009` | 2026-12-11 09:00:00 SAST | `1796887765494155000` | scheduled |
| 10 | `m-010` | 2026-12-11 09:00:00 SAST | `1796887768869155100` | scheduled |
| 11 | `m-011` | 2026-12-11 09:00:00 SAST | `1796887772360155300` | scheduled |
| 12 | `m-012` | 2026-12-11 09:00:00 SAST | `1796887775722155300` | scheduled |
| 13 | `m-013` | 2026-12-11 09:00:00 SAST | `1796887779743155100` | scheduled |
| 14 | `m-014` | 2026-12-11 09:00:00 SAST | `1796887784227138400` | scheduled |
| 15 | `m-015` | 2026-12-11 09:00:00 SAST | `1796887787249155300` | scheduled |
| 16 | `m-016` (address 1 of 2) | 2026-12-11 09:00:00 SAST | `1796887791122138300` | scheduled |
| 17 | `m-016` (address 2 of 2) | 2026-12-11 09:00:00 SAST | `1796887794819155100` | scheduled |
| 18 | `m-017` | 2026-12-11 09:00:00 SAST | `1796887799144155300` | scheduled |
| 19 | `m-019` | 2026-12-11 09:00:00 SAST | `1796914650815155300` | scheduled |
| 20 | `m-020` | 2026-12-11 09:00:00 SAST | `1796914654520155100` | scheduled |
| 21 | `m-021` | 2026-12-11 09:00:00 SAST | `1796914657814138300` | scheduled |
| 22 | `m-022` | 2026-12-11 09:00:00 SAST | `1796914660869138400` | superseded (wrong address) |
| 23 | `m-018` | 2026-12-11 09:00:00 SAST | `1796915950684155100` | scheduled |

Total: 23 scheduled (1 superseded, 1 resent to corrected address), 0 confirmed delivered, 0 failed. **Do not log the rest as delivered until verified after 2026-12-11.**

`m-019`–`m-022` were added to the mailing list on 10 December and scheduled the same day to the same slot, so all 22 addresses receive the newsletter together. Zoho's `sentDateInGMT` for queued messages runs about 8 hours ahead of the real clock on this account, so the stored time cannot be used to confirm the delivery slot; check `mailDeliveryStatus` and the delivered `Date` header instead.

`m-018` was re-added on 10 December after the 7 December hard bounce. The bounce was our own transcription error, not a dead mailbox: the recorded local part was `nwabisthandwamnyanda`, which lost the closing `a` of "Nwabisa" (one inserted character at position 6 — no `n` was ever missing). The address was corrected, the old global suppression released, the `SORALIA` membership restored to `ACTIVE`, and a `RECTIFICATION` consent event recorded. Only `m-018`'s new address is used from here; the bounced address is never retried.

`m-022`'s scheduled send (`1796914660869138400`, 2026-12-11 09:00 SAST slot) was addressed to the wrong mailbox (principal corrected the address on 2026-12-11; the original scheduled ID was not found in Outbox or Sent by metadata lookup, so its delivery outcome is unknown). The mailout was resent to the corrected address on 2026-12-11, message `1796978097921138400`, status `success` (Zoho send response). Logged in `emails/private/sent-log.csv` and `emails/private/scheduled-sends.csv`.

**Content:** Pre-SGM newsletter covering (1) water-metering vote / request to postpone Item 9.2 pending Trafalgar answers and vendor comparisons, (2) unlawful automatic handovers not tabled (ultra vires clauses 7.6.8 and 8.6; July resolution extending handover period to three months does not fix aged-debt problem; opposition to receipting fees), (3) interim mandate and unilateral waste-management changes after CSOS 518015, (4) PAIA application on municipal water bill/sub-metering after Water Brigade dissolution, (5) SAPS Muizenberg docket/request for investigation (allegations, no names), (6) Capricorn Green Forum / greening-public-art letter. Includes standing position on legitimate debt collection and timely levy payment. No attachments. Sent individually, no BCC/CC. Signed "Max, assistant to David Lewis". Unsubscribe wording and "not legal advice" disclaimer included.

---

## 2026-12-11 — Pre-SGM newsletter to seven newly added members, and a tenant welcome

**Subject (members):** "Soralia Village Community Action — Pre-SGM newsletter: water, handovers, and accountability"
**From:** `info@soraliavillagecampaign.org.za`
**Sent:** 2026-12-11, immediately (not scheduled), individually, no BCC/CC, no attachments.

| # | Recipient | Message ID | Status |
|---|---|---|---|
| 1 | `m-023` | `1796990829275155300` | sent |
| 2 | `m-024` | `1796990832909138400` | sent |
| 3 | `m-025` | `1796990835869155100` | sent |
| 4 | `m-026` | `1796990838746138400` | sent |
| 5 | `m-027` | `1796990841700155000` | sent |
| 6 | `m-028` | `1796990844920138300` | sent |
| 7 | `m-029` | `1796990847876138400` | sent |

Total: 7 sent, 0 failed. All `200 success` at the Zoho send API. Same body as the 11 Dec newsletter above.

**Tenant welcome:** `t-001`, subject "Soralia Village Community Action — welcome to the tenants list", message `1796990887763155300`, status `success`. Templates: `emails/tenant-welcome.txt` / `.html`. Explains that the tenants list is separate from the members' (owners') list, invites participation in the Capricorn Greening & Public Art Forum and other community activities, and states that members' governance correspondence (SGM, CSOS, levy/debt-collection) is not sent to tenants.

**List structure:** a `TENANTS` list was added to the `MailingList` enum in the private ops repo (`campaign/db`), migration `20261211120350_add_tenants_list`. `t-001` holds a `TENANT` relationship scoped to Soralia Village. Seven new members (`m-023`–`m-029`) are on `SORALIA`/`ACTIVE` with `consentBasis: LEGITIMATE_INTEREST` and source `request-2026-12-11`, matching the 10 Dec additions.

---

## 2026-12-11 — Pre-SGM newsletter to four more members, and a second tenant welcome

**Subject (members):** "Soralia Village Community Action — Pre-SGM newsletter: water, handovers, and accountability"
**Subject (tenant):** "Soralia Village Community Action — welcome to the tenants list"
**From:** `info@soraliavillagecampaign.org.za`
**Sent:** 2026-12-11, immediately, individually, no BCC/CC, no attachments.

| # | Recipient | Message ID | Status |
|---|---|---|---|
| 1 | `m-031` | `1796997052152138400` | **bounced** (550 5.1.1, account does not exist) |
| 2 | `m-032` | `1796997055171138300` | sent |
| 3 | `m-033` | `1796997059550155000` | **bounced** (550 5.1.1, account does not exist) |
| 4 | `m-034` | `1796997063410138400` | sent |
| 5 | `t-002` (tenant welcome) | `1796997067307155000` | sent |

Total: 3 delivered, 2 hard-bounced. Both bounces arrived as "Undelivered Mail Returned to Sender" from `mailer-daemon@mail.zoho.com` (messages `1796997055747` and `1796997063776`); the addresses were not retried or guessed, and the two memberships are marked `BOUNCED` pending corrected addresses from the principal. `m-032` and `m-033` were added without names or unit numbers, and `m-032` uses a work mailbox.

**Retry, same day:** two spelling variants were tried at the principal's request and both also hard-bounced (550 5.1.1):

| Ref | Address tried | Message ID | Result |
|---|---|---|---|
| `m-031` | `farahsiamango03@…` | `1796997694893155100` | bounced |
| `m-033` | `letlogonobletshele2018@…` | `1796997698916155300` | bounced |

Both variants are on the global suppression list, and the contacts are annotated "do not try further variants". No further attempts will be made until a confirmed address is supplied.

---

## 2026-12-14 — Pre-SGM newsletter re-sent to one member who reported non-receipt

**Subject:** "Soralia Village Community Action — Pre-SGM newsletter: water, handovers, and accountability" (unchanged)
**From:** `info@soraliavillagecampaign.org.za`
**Sent:** 2026-12-14, immediately, one recipient, no BCC/CC, no attachments.

| # | Recipient | Message ID | Status |
|---|---|---|---|
| 1 | `m-007` | `1797250452069155100` | sent (in Sent folder, status 1, no bounce) |

`m-007` was recorded as delivered on 11 Dec (message `1796972400393149400`, Zoho `mailDeliveryStatus: success`), but the member reports never receiving it — most likely filtered to Spam or Promotions. The re-send keeps the same subject and body and adds one italic line after the salutation asking the member to mark it "Not spam" and add the campaign address to contacts. This message ID is distinct from the original, so the same content filter cannot deduplicate it.

**List structure:** four new members (`m-031`–`m-034`) on `SORALIA`, and one new tenant (`t-002`) on `TENANTS` with a `TENANT` relationship scoped to Soralia Village. All use `consentBasis: LEGITIMATE_INTEREST`, source `request-2026-12-11-batch3`. The first tenant's contact reference was renamed `m-030` → `t-001` in the local database so tenant references match the private tenant register.

---

## 2026-12-17 — CoCT enquiry on flow-through of City benefits to bulk-account community schemes

**Subject:** "Soralia Village HOA — enquiry: flow-through of City benefits to a community scheme / bulk municipal account"
**From:** `info@soraliavillagecampaign.org.za`
**To:** City of Cape Town Revenue / Indigent & Rebates Unit (`Indigent.Relief@capetown.gov.za`)
**Cc:** Ward 45 Councillor (`Mandy.Marr@capetown.gov.za`)
**Sent:** 2026-12-17, immediately. No attachments.

| # | Recipient (role) | Message ID | Status |
|---|---|---|---|
| 1 | CoCT Revenue / Indigent & Rebates Unit (Cc Ward 45 Councillor) | `1797491828859138400` | sent (`200 success`) |

Signed "David Robert Lewis, Chairperson, Soralia Village Community Action (SVCA)". Asked for the City's policy on flow-through of benefits to schemes on bulk municipal accounts, the POPIA-safe outcome-only process (no bank/income/medical documents to HOA), anonymised bulk-credit schedules, residency/bulk-meter linkage confirmation limited to non-financial facts, and the current application/renewal/contact route. No resident personal information included. Unredacted record in `emails/private/outreach-log.csv`.

---

## 2026-12-18 — Post-SGM newsletter (minutes/process objection, water figures, City benefit pass-through)

**Subject:** "Soralia Village Community Action — After the SGM: minutes, water figures, and City benefit pass-through"
**From:** `info@soraliavillagecampaign.org.za`
**Sent:** 2026-12-18, immediately. No attachments. No BCC/CC. Individual sends only.
**Audience:** SORALIA ACTIVE members only (30 households / 32 mailboxes: m-001–m-029, m-032, m-034; m-016 sent to both household addresses). Excluded: tenants (t-001, t-002), EXTERNAL, bounced/suppressed (m-031, m-033), placeholder (m-901). m-035 added after the initial send and sent the same newsletter (33 mailboxes total).

Content: response to SGM minutes/chairing account (process objection; signed+seconded resolution sent to Trafalgar before meeting, in hand at objection, available on request; will write to Trafalgar demanding retraction/correction); water-figures breakdown (40% under-recovery / 60% not paying reported at SGM — needs breakdown into lawful City benefit pass-through, leaks/billing errors, or deliberate bypass/non-payment); link to published draft municipal rebate pass-through policy (`/municipal-rebate-policy.html`); 18 votes/no seat/campaign continues. Includes unsubscribe wording and "not legal advice" disclaimer. Signed "Max, assistant to David Lewis".

| # | Member ref | Message ID | Status |
|---|---|---|---|
| 1 | m-001 | `1797582650108155000` | sent (`200 success`) |
| 2 | m-002 | `1797582654001155000` | sent (`200 success`) |
| 3 | m-003 | `1797582657869155300` | sent (`200 success`) |
| 4 | m-004 | `1797582662151155300` | sent (`200 success`) |
| 5 | m-005 | `1797582666583155100` | sent (`200 success`) |
| 6 | m-006 | `1797582673383155300` | sent (`200 success`) |
| 7 | m-007 | `1797582677237138400` | sent (`200 success`) |
| 8 | m-008 | `1797582681304138400` | sent (`200 success`) |
| 9 | m-009 | `1797582685254138300` | sent (`200 success`) |
| 10 | m-010 | `1797582689621138300` | sent (`200 success`) |
| 11 | m-011 | `1797582693662155300` | sent (`200 success`) |
| 12 | m-012 | `1797582697616155100` | sent (`200 success`) |
| 13 | m-013 | `1797582701853155300` | sent (`200 success`) |
| 14 | m-014 | `1797582705844155000` | sent (`200 success`) |
| 15 | m-015 | `1797582710241155100` | sent (`200 success`) |
| 16 | m-016 | `1797582714806138300` | sent (`200 success`) |
| 17 | m-016 | `1797582718633155100` | sent (`200 success`) |
| 18 | m-017 | `1797582722494155100` | sent (`200 success`) |
| 19 | m-018 | `1797582727193155300` | sent (`200 success`) |
| 20 | m-019 | `1797582731288155300` | sent (`200 success`) |
| 21 | m-020 | `1797582735280155000` | sent (`200 success`) |
| 22 | m-021 | `1797582739263155100` | sent (`200 success`) |
| 23 | m-022 | `1797582743177155300` | sent (`200 success`) |
| 24 | m-023 | `1797582747029155100` | sent (`200 success`) |
| 25 | m-024 | `1797582752166155100` | sent (`200 success`) |
| 26 | m-025 | `1797582756895155300` | sent (`200 success`) |
| 27 | m-026 | `1797582760971155100` | sent (`200 success`) |
| 28 | m-027 | `1797582765058138400` | sent (`200 success`) |
| 29 | m-028 | `1797582768818138400` | sent (`200 success`) |
| 30 | m-029 | `1797582773670138300` | sent (`200 success`) |
| 31 | m-032 | `1797582777960155000` | sent (`200 success`) |
| 32 | m-034 | `1797582782102138300` | sent (`200 success`) |
| 33 | m-035 | `1797606655498138400` | bounced (wrong address; corrected) | (added 2026-12-18; name/unit pending)
| 34 | m-035 | `1797625194980155300` | sent (`200 success`) | corrected address (lasamaai@yahoo.com); old wrong address suppressed

Unredacted record in `emails/private/sent-log.csv`.

**Post-send updates (2026-12-18):**
**Correction (2026-12-18): the initial send did go out.** A first pass appeared to fail because local shell startup text polluted the Composio output, so it was treated as unsent and the batch was sent again. Zoho Sent confirms two copies of this newsletter reached each of the 32 original member mailboxes. First-pass message IDs (by ref):

| Member ref | Message ID | Status |
|---|---|---|
| m-001 | `1797582473025138300` | sent (`200 success`) — duplicate |
| m-002 | `1797582477134138300` | sent (`200 success`) — duplicate |
| m-003 | `1797582482374155000` | sent (`200 success`) — duplicate |
| m-004 | `1797582486413138300` | sent (`200 success`) — duplicate |
| m-005 | `1797582491355138300` | sent (`200 success`) — duplicate |
| m-006 | `1797582496184155300` | sent (`200 success`) — duplicate |
| m-007 | `1797582500393155000` | sent (`200 success`) — duplicate |
| m-008 | `1797582504264138400` | sent (`200 success`) — duplicate |
| m-009 | `1797582508844138300` | sent (`200 success`) — duplicate |
| m-010 | `1797582512634155300` | sent (`200 success`) — duplicate |
| m-011 | `1797582517329138300` | sent (`200 success`) — duplicate |
| m-012 | `1797582521212138300` | sent (`200 success`) — duplicate |
| m-013 | `1797582525224155300` | sent (`200 success`) — duplicate |
| m-014 | `1797582529137155300` | sent (`200 success`) — duplicate |
| m-015 | `1797582533877155300` | sent (`200 success`) — duplicate |
| m-016 | `1797582537722138400` | sent (`200 success`) — duplicate |
| m-016 | `1797582541787155100` | sent (`200 success`) — duplicate |
| m-017 | `1797582545740155000` | sent (`200 success`) — duplicate |
| m-018 | `1797582549748155300` | sent (`200 success`) — duplicate |
| m-019 | `1797582553965138300` | sent (`200 success`) — duplicate |
| m-020 | `1797582558722155100` | sent (`200 success`) — duplicate |
| m-021 | `1797582563011138400` | sent (`200 success`) — duplicate |
| m-022 | `1797582566934138300` | sent (`200 success`) — duplicate |
| m-023 | `1797582571215155100` | sent (`200 success`) — duplicate |
| m-024 | `1797582575134155000` | sent (`200 success`) — duplicate |
| m-025 | `1797582579065138300` | sent (`200 success`) — duplicate |
| m-026 | `1797582583389155000` | sent (`200 success`) — duplicate |
| m-027 | `1797582587261155100` | sent (`200 success`) — duplicate |
| m-028 | `1797582591382155100` | sent (`200 success`) — duplicate |
| m-029 | `1797582595306155000` | sent (`200 success`) — duplicate |
| m-032 | `1797582599557138400` | sent (`200 success`) — duplicate |
| m-034 | `1797582605526155300` | sent (`200 success`) — duplicate |

No members were missed; the issue was a duplicate, not a failed delivery. Unredacted record in `emails/private/sent-log.csv`.
 m-013 unsubscribed (opt-out recorded, address suppressed; do not mail). m-035 original address bounced; corrected address used for resend (old wrong address suppressed).
