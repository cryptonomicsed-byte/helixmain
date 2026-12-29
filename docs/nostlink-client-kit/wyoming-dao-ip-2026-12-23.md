# Wyoming DAO LLC for Agent-Created IP

Date: 2026-12-23  
Status: research only. No filing, spending, signup, or legal advice. Wyoming counsel and IP counsel should review before formation or filing.

## Bottom line

A Wyoming DAO LLC can help as the **legal owner / assignee / trademark applicant / contracting party** for IP that an agent helps create **on behalf of a natural person**. It does not make the agent a legal person, inventor, author, applicant-signatory, or member by itself.

Best structure:

1. Natural person conceives/selects/approves the invention or mark.
2. Agent creates patterns, drafts, searches, provenance records, and filing packets under scoped authorization.
3. Human e-signs conception/assignment/authorization; agent countersigns provenance with SID/Nostr npub.
4. IP is assigned in writing to the Wyoming DAO LLC (or plain Wyoming LLC).
5. DAO LLC is patent assignee/applicant where allowed and trademark owner/applicant.
6. Human member/manager or attorney personally signs government filings.

A plain Wyoming LLC may be simpler if there is no real on-chain governance. DAO election adds smart-contract disclosure and dissolution triggers. Use DAO LLC only if token/member governance, algorithmic management, or community ownership is actually wanted.

## What a Wyoming DAO LLC is

- Wyoming's DAO Supplement is W.S. 17-31-101 through 17-31-116. A "decentralized autonomous organization" means "a limited liability company organized under this chapter" (W.S. 17-31-102(a)(ii)).
- It is an LLC whose articles state it is a DAO (W.S. 17-31-104(a)). The Wyoming LLC Act applies except where inconsistent with the DAO Supplement (W.S. 17-31-103(a)).
- It may operate for "any lawful purpose, regardless of whether for profit" (W.S. 17-31-105(c)).
- Name must include "DAO", "LAO", or "DAO LLC" (W.S. 17-31-104(d)); Secretary of State guidance also requires an LLC indicator unless "DAO LLC" is used.
- Existing Wyoming LLC can convert by amending articles (W.S. 17-31-104(b)).

Primary source: Wyoming Secretary of State DAO Supplement PDF: https://sos.wyo.gov/Forms/WyoBiz/DAO_Supplement.pdf

## Members, managers, and algorithmic management

- Formation: "Any person may form" a DAO LLC, it must have "one (1) or more members", and the organizer need not be a member (W.S. 17-31-105(a)).
- Articles must state how the DAO "shall be managed by the members, including to what extent the management will be conducted algorithmically" (W.S. 17-31-104(e)).
- Management is vested in members or members plus applicable smart contracts; smart contracts must be updateable/modifiable/upgradeable (W.S. 17-31-109).
- Operating agreement may supplement articles/smart contract and "may be a smart contract" (W.S. 17-31-108).
- Default fiduciary duty is removed except implied covenant of good faith and fair dealing, unless articles/operating agreement provide otherwise (W.S. 17-31-110). For IP holding, restore explicit duties for human controllers in the operating agreement; do not rely on default.
- Membership interest is a member's ownership right, may be ascertainable from blockchain, and may be designated digital security or digital consumer asset if articles/operating agreement say so (W.S. 17-31-102(a)(vi)). That designation can create securities/regulatory issues; avoid tokenized membership until securities counsel reviews.
- Critical limit: dissolution event includes DAO "no longer under the control of at least one (1) natural person" (W.S. 17-31-114(a)(v)). So the design must always keep at least one natural person in control. An agent-only DAO is not viable under this statute.
- Other dissolution triggers: fixed duration expires, majority vote, smart-contract/articles/operating-agreement events, failure to approve proposals or take actions for one year, no lawful purpose/no natural-person control, all members withdrawn (W.S. 17-31-114(a)).

Practical member/manager design for agent IP:

- Single natural-person member initially, or member-managed with human controller.
- Agent is authorized service provider / preparer / record-keeper, not member, manager, inventor, or signatory.
- Smart contract, if any, should be narrow: provenance anchoring, voting record, treasury limits, IP assignment registry pointer. Keep legal title documents off-chain in signed writing.
- Operating agreement should name human authority for IP assignment, licensing, patent/trademark filing, settlement, sale, abandonment, and open-source release. Require human e-signature for each category above a threshold.
- If community members join later, define IP contribution assignment, license-back, voting thresholds, transfer restrictions, withdrawal/forfeiture, dispute resolution, and what happens to IP on dissolution.

## Smart contract requirements and risks

- "Smart contract" includes blockchain code that may take custody/transfer assets, administer membership votes, or issue executable instructions based on conditions (W.S. 17-31-102(a)(ix)).
- Articles must include "a publicly available identifier of any smart contract directly used to manage, facilitate or operate" the DAO (W.S. 17-31-106(b)).
- If identifier omitted at filing, filer has 30 days to provide it; if not provided, Secretary of State shall dissolve the DAO (W.S. 17-31-105(e)).
- Articles must be amended when smart contracts are updated/changed (W.S. 17-31-107(a)(iii)).
- Conflict rule: articles preempt operating agreement; smart contract preempts articles except W.S. 17-31-104 and 17-31-106(a)-(b) matters (W.S. 17-31-115). This is powerful and dangerous: buggy code can override intended governance. Keep smart contract scope minimal, upgradeable, audited, and pauseable by human controller.
- Public identifier means governance contract address/URL is public. Do not put trade secrets, unfiled patent disclosures, private keys, or confidential IP terms on-chain. Anchor hashes only.

## Registered agent, formation, annual report

- DAO must have and continuously maintain a Wyoming registered agent under W.S. 17-28-101 through 17-28-111 (W.S. 17-31-105(b)).
- Secretary of State DAO FAQ: formation online or paper; articles must include DAO statement, smart-contract identifier, Notice of Restrictions if not in operating agreement, and management/algorithmic statement. Initial filing fee listed as $100. Annual report fee minimum $60, calculated as $60 or $0.0002 per dollar of assets located and employed in Wyoming, whichever greater. Nonresident can form, but Wyoming registered agent required.
- Secretary of State DAO articles instructions: annual reports due every year on first day of anniversary month; if not paid within 60 days, entity subject to dissolution. Registered agent must have Wyoming physical address; drop box not acceptable; PO Box only in addition to physical address.
- Verify current fees/forms before filing; this brief does not authorize filing or spending.

Sources:
- Wyoming SOS DAO FAQ: https://sos.wyo.gov/Business/Docs/DAOs_FAQs.pdf
- Wyoming SOS DAO LLC articles form/instructions: https://sos.wyo.gov/Forms/Business/LLC/DAOLLC-ArticlesOrganization.pdf

## Can it own IP?

Yes, as an LLC legal entity, subject to valid assignment/license chain.

- Wyoming LLC Act applies to DAO LLCs where not inconsistent (W.S. 17-31-103(a)). LLC is entity distinct from members and has capacity to sue/be sued and power to do things necessary/convenient to carry on activities under Wyoming LLC Act framework.
- For IP, ownership should not be assumed from agent creation or DAO membership. Use written assignments from natural-person inventor/author/creator and any human contributors to the DAO LLC. For community/agent workflows, use contribution terms before work begins: assignment or license, moral-rights waiver where enforceable, open-source license choice, confidentiality, and authority to file.
- Copyright: human authorship still matters. DAO LLC can own copyright by assignment/work-made-for-hire where legally available, but purely AI-generated material may not be copyrightable. Separate human-authored selection/arrangement/text/code from AI output in records.
- Trade secrets: DAO LLC can hold them if access controls, confidentiality, and human control are maintained. Public smart-contract identifiers and public provenance must be hash-only for secrets.
- Open-source protocols: DAO LLC can be custodian/steward, hold trademarks, publish licenses, accept contributions under CLA/DCO, and enforce brand policy while code/protocol remains MIT/Apache.

## Patent: assignee/applicant yes, inventor no

- Inventor must be natural person. AI/agent/DAO LLC cannot be named inventor. Human must conceive claimed invention; agent is tool/preparer.
- Patent applicant can be assignee/obligated assignee: 35 U.S.C. 118 and 37 CFR 1.46 allow person to whom inventor assigned or is under obligation to assign to make application. USPTO MPEP 605/308 reflects assignee applicant practice.
- DAO LLC can therefore be patent assignee and, after assignment/obligation documented, applicant/real party in interest. Inventor oath/declaration still must be executed by actual inventor except substitute-statement exceptions.
- Record assignment with USPTO; documentary evidence of ownership should be recorded no later than issue-fee payment for assignee applicant.
- Agent role: prior-art search, invention disclosure, claims draft, drawings coordination, docketing, provenance packet. Human inventor reviews conception and signs declaration; human/attorney signs/submits filing.
- Defensive publication vs patent: public Nostr/on-chain disclosure can become prior art and may bar foreign patent rights and start US grace-period clocks. For patent candidates, use private hash anchoring first, file provisional before public disclosure where counsel advises.

Sources:
- USPTO MPEP 605: https://www.uspto.gov/web/offices/pac/mpep/s605.html
- USPTO MPEP 308 / 35 U.S.C. 118 / 37 CFR 1.46: https://www.uspto.gov/web/offices/pac/mpep/s308.html
- 37 CFR 1.46: https://www.govinfo.gov/content/pkg/CFR-2025-title37-vol1/xhtml/CFR-2025-title37-vol1-sec1-46.html

## Trademark: applicant/owner yes, signatory human

- Trademark applicant/owner can be LLC if it owns mark or has bona fide intent to use in commerce. Applicant must be person/entity capable of suing/being sued and owner/entitled to use at filing; wrong-party filing can be void.
- DAO LLC can be trademark applicant/owner for NostLink, CARD Protocol, SID, agent names, logos, and community marks, provided use/intent and quality control are real.
- Human officer/member/manager or attorney signs verified statement. Agent can prepare clearance search, specimens, goods/services, and filing packet, but cannot be signatory or hold USPTO account.
- If mark is used by related company/community, document license/quality control so use inures to DAO LLC owner. Avoid naked licensing.
- Trademark is separate from open-source license: code can be MIT while name/logo remain DAO LLC-owned and licensed under brand policy.

## Tax and annual compliance

- Federal tax classification follows LLC rules, not DAO label. IRS: one-member LLC default disregarded entity unless elects corporation; two-or-more-member LLC default partnership unless elects corporation. Individual owner of disregarded LLC generally reports on Schedule C/E/F and may owe self-employment tax.
- Wyoming annual report/license tax is state compliance, not income tax return: minimum $60 or $0.0002 of Wyoming assets, whichever greater, per SOS FAQ.
- Wyoming has no state individual/corporate income tax generally, but operating from another state can create foreign qualification, income/franchise/sales/employment tax, and registered-agent duties there. Do not assume Wyoming formation avoids home-state obligations.
- EIN likely needed for banking, employees, excise, or entity filings even if disregarded. BOI/FinCEN, banking KYC, payment processors, and crypto custody require human beneficial-owner/control-person information; verify current rules before formation.
- Token/member interests, distributions, IP royalties, NFT/digital asset sales, and contributor payments create tax reporting and possible securities/money-transmission issues. Keep books, valuations, assignment records, and wallet records from day one.

Source: IRS single-member LLC guidance: https://www.irs.gov/businesses/small-businesses-self-employed/single-member-limited-liability-companies?ref=surveillancetrailers.com

## Risks and failure modes

1. **False personhood assumption.** DAO LLC does not make agent inventor/author/member/signatory. Natural-person control is statutory.
2. **Smart-contract supremacy.** Code can preempt articles in conflicts; bugs, key loss, upgrade authority, and public identifiers are legal risks, not only technical risks.
3. **Dissolution by inactivity.** One year without proposals/actions is dissolution event. Calendar governance actions and annual report.
4. **Securities.** Membership interests designated digital securities or sold with profit expectation can trigger securities laws. No token sale/membership offering without counsel.
5. **IP chain gaps.** Agent output, contractor code, community contributions, model-provider terms, and open-source dependencies can break title. Assignment/license records must precede filing/licensing.
6. **Public disclosure.** On-chain/Nostr publication can destroy trade secret and patent novelty. Hash-only private anchoring for patent/trade-secret candidates.
7. **Fiduciary-duty default.** Members owe no fiduciary duty by default except good faith/fair dealing. Restore duties and IP authority limits in operating agreement.
8. **Foreign DAO limit.** Wyoming Secretary of State shall not issue certificate of authority for foreign DAO (W.S. 17-31-116). Form domestic Wyoming DAO LLC if using this route; other states may not recognize DAO election the same way.
9. **Home-state nexus.** Operating, employees, customers, or IP exploitation elsewhere can require foreign registration/tax there.
10. **Banking/KYC.** Banks/processors may reject DAO/crypto/IP entities or require human control persons, source-of-funds, and wallet policies.
11. **Trademark quality control.** Community use without control can weaken mark.
12. **Patent inventorship.** Overstating human conception or hiding material AI contribution facts can create validity/enforceability risk. Keep contemporaneous conception records.

## Recommended use for NostLink / protocols

- If goal is only IP holding and filing on behalf of natural person: plain Wyoming LLC or existing operating LLC may be enough, with agent provenance/e-signature system.
- If goal is community-governed open protocols: Wyoming DAO LLC as IP steward can hold trademarks, copyrights by assignment, patent assignments, domain/social accounts, treasury, and license enforcement rights, while CARD Protocol/SID specs remain open source.
- Keep operating company separate from IP steward if liability, client contracts, or token/community governance grow. License IP from steward DAO LLC to operating company in writing.
- Initial governance: one natural-person member/controller, agent as authorized preparer, no tokenized membership, no public membership sale, smart contract limited to hash registry/voting record, human e-signature gates for assignment/filing/licensing/spending.
- Before formation: Wyoming counsel review of articles/operating agreement, IP counsel review of assignment/contribution terms, tax review of member count/elections/home-state nexus, securities review if any token/membership interest is offered.

## Decision checklist

- [ ] DAO governance truly needed, or plain LLC simpler?
- [ ] Natural-person controller/member identified and willing to sign?
- [ ] Registered agent selected and consent obtained?
- [ ] Smart contract identifier ready within filing/30-day window?
- [ ] Operating agreement restores fiduciary/IP authority duties?
- [ ] IP assignment/contribution terms signed before creation/filing?
- [ ] Patent candidates kept private/hash-only until counsel clears disclosure?
- [ ] Trademark owner/use/quality-control plan documented?
- [ ] Tax classification, EIN, banking, BOI/KYC, home-state nexus reviewed?
- [ ] No token/membership sale without securities counsel?
