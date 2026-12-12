# Assistant Knowledge Base: Chunk 7 (research for the Parent Communication rebuild)

Read 2026-12-12. Each page was downloaded and read as text. I read the relevant sections of each, quoted below. Short quotes are exact.

**Labels:**
- **D:** Documented (official primary source).
- **R:** Reported (news coverage; the primary source wasn't opened).
- **I:** Inferred (how I'm applying it to the assistants).

**Sources (S31–S41 continue the numbering from the 30-source list):**
- S31: U.S. Attorney General, memorandum "Implementation of Executive Order No. 14,224: Designating English as the Official Language of the United States of America," July 14, 2025: https://www.justice.gov/ag/media/1407776/dl (full text read).
- S32: Department of Justice, "Attorney General Memorandum on Implementing English as the Official Language; Request for Information," Docket OLP188, Federal Register public inspection copy, scheduled for publication 2026-11-12: https://public-inspection.federalregister.gov/2026-22966.pdf (read sections I–IV).
- S33: LEP.gov, "Digital Services and Websites" (suspension notice, "Updated July 17, 2025"): https://lep.gov/digital-services-and-websites.
- S34: K-12 Dive, "Education Department rescinds EL equal access guidance," Aug. 20, 2025: https://www.k12dive.com/news/education-department-rescinds-ela-english-learner-guidance-2015-dear-colleague/758163/ (news; the ed.gov page wasn't opened).
- S35: Google Workspace for Education Terms of Service ("Last modified: October 12, 2026"): https://workspace.google.com/terms/education_terms.html (Sections 3.5 and 7.3 and the U.S. regional terms read).
- S36: Google Workspace Admin Help, "Quickstart Guide to Gemini and Gemini Notebook for Education" ("Last updated 2026-12-10 UTC"): https://knowledge.workspace.google.com/admin/getting-started/editions/quickstart-guide-to-gemini-and-notebooklm-for-education.
- S37: Google blog, "Gemini … enterprise-grade data protection" (education), Mar. 28, 2025: https://blog.google/products-and-platforms/products/education/gemini-enterprise-grade-data-protection/.
- S38: Gmail Help, "Send personalized emails with mail merge" (no date shown; re-read): https://support.google.com/mail/answer/12921167.
- S39: Google Workspace Updates blog, "Introducing skills in the Gemini app and Workspace, plus what's next for Gems" (September 2026, updated Oct. 13 and Nov. 9, 2026), and "An update on the launch of skills in the Gemini app and Workspace" (Oct. 13, 2026; updated Nov. 9, 2026): https://workspaceupdates.googleblog.com/2026/09/skills-gemini-app-workspace.html and https://workspaceupdates.googleblog.com/2026/10/an-update-on-launch-of-skills-in-gemini-app-and-workspace.html.
- S40: Gemini Apps Help, "About the transition from Gems to skills" (re-read; this was S5) and "Create & manage skills" (https://support.google.com/gemini/answer/17094296).
- S41: Google, "Gemini Gems and Skills Transition Guide for Education" (21-page PDF, © 2026, no date shown): https://services.google.com/fh/files/misc/gemini_gems_skills_transition_guide.pdf.

---

## 1. Translation for parents with limited English (the SYNTHESIS open question)

**Finding: the federal guidance behind our "competent translator" rule has been withdrawn. There's no current federal guidance on machine translation for schools, so the decision falls to the district.**

1. **The 2015 parent fact sheet (S24) was rescinded.** In August 2025, the Education Department rescinded the January 2015 English learner Dear Colleague letter and its fact sheets, saying it was "not aligned with [Trump] Administration priorities." Dear Colleague letters "are not legally binding." [S34] R
   - I didn't open ed.gov to confirm the exact rescission notice. Search results describe the letter as now posted "for historical purposes only."
2. **DOJ rescinded its guidance for funding recipients.** The Attorney General's July 14, 2025 memo rescinds "all prior guidance to recipients of funding regarding Title VI's prohibition against national origin discrimination affecting limited English proficient persons," including the 2002 recipient guidance. It also suspended LEP.gov "pending an internal review." [S31, S33] D
3. **DOJ encourages machine translation.** The 2025 memo encourages "responsible use of artificial intelligence and machine translation to communicate with individuals who are limited English proficient." The memo is addressed to federal agencies. [S31] D
4. **Newer DOJ guidance (Sept. 1, 2026, revised Oct. 22, 2026; Federal Register notice 2026-11-12, open for public comment).** [S32] D
   - Agencies should give multilingual help only when "required by law or necessary to accomplish an agency's mission."
   - Multilingual help based on the rescinded Executive Order 13166 "is no longer legally required."
   - When it's provided, it "should be translated accurately," with a disclaimer that English is the authoritative version.
   - Agencies are encouraged to consider "machine translation." Examples of legal authorities that can still require multilingual help: the Constitution, federal statutes, binding court orders and binding regulations.
5. **What this means for the PC.** I
   - The SYNTHESIS question ("does reviewed machine translation meet the 'competent translator' standard?") no longer has a federal guidance answer. The standard it relied on was withdrawn, and nothing about schools has replaced it.
   - **Make it a district setting.** Statutes, state law and district policy may still require translation, and I didn't research those. The PC should:
     - keep a PreferredLanguage column;
     - label any translation it drafts "Draft translation: check with your district's translation process before sending";
     - tell the teacher to follow district policy for official notices (report cards, discipline, special education).
   - **Keep "never ask a student to translate" as a house rule.** It's no longer backed by federal guidance. Keep it for privacy and accuracy, and label it (I) in SYNTHESIS.
   - Don't write "federal law requires …" in any assistant. The legal picture is changing (a public comment period is open).

## 2. District-approved Gemini accounts and student data (PC data mode)

**Finding: Google's education terms make Google a FERPA "School Official." The Gemini app is a covered core service when used through a Workspace for Education account. So data mode is plausible, but only inside the district's own education account, and the district still decides.**

1. **FERPA clause.** The U.S. regional terms add Section 7.3: to the extent customer data includes FERPA records, "Google will be considered a 'School Official' … and will comply with FERPA." Terms last modified Oct. 12, 2026. [S35] D
2. **Gemini is covered by those terms.** "When using your Workspace for Education account, the Gemini app and Gemini Notebook are Core services covered under your existing Google Workspace for Education Terms of Service, data is not human reviewed or used to train AI models." It's included in all Education editions free of charge and is available to users of all ages, with stricter content rules for under-18 users. [S36, page updated 2026-12-10] D
   - The 2025 blog says the same and adds that it "Supports compliance with … COPPA, FERPA and HIPAA." That's Google's own description, not a legal finding. [S37] D
3. **Admin controls.** Admins control access by group or organizational unit. They can search Gemini app conversations with Vault and set how long chats are saved. [S36] D
4. **Add-ons are different.** "Additional Products" and third-party offerings fall under separate terms, and the district must get parental consent before under-18 users use them. [S35 §3.5] D
5. **What this means for the PC.** I
   - Data mode (Decision 1, option B) fits the PTAC "school official" conditions [C6-S26] only when:
     - the teacher is signed in to the district's Workspace for Education account (not a personal account);
     - the district has turned Gemini on as a core service;
     - district policy allows student records in it.
   - The PC must ask about all three before turning on data mode. Template-only stays the default.
   - A personal account isn't covered by these terms, so no student data ever goes into a personal account.
   - This is Google's contract language. It doesn't replace the district's own review (IDOE: "confirm with your technology department").

## 3. Gmail mail merge (rechecked; two changes)
Re-read S25/S38 on 2026-12-12. [S38] D
- **Eligible plans (unchanged):** Workspace Individual; Business Standard and Plus; Enterprise Standard and Plus; **Education Standard and Education Plus**. Education Fundamentals is still not listed.
- **Changed: the daily limit is shared.**
  - "Add up to 1,500 recipients in the 'To' line per message"; "Send to a maximum of 1,500 recipients per day."
  - "Once you send a combined total of 1,500 emails in a day that includes both your regular and mail merge emails, you can't send any more mail merge messages until your daily quota resets."
  - The school account's total daily limit is 2,000. The last 500 are reserved for regular email.
- **Changed: Cc and Bcc.** With manually added recipients, you can have "one recipient in the 'Cc' or 'Bcc' field," copied on every email. With a spreadsheet, you "can't include 'Cc' or 'Bcc' recipients."
- **Unchanged:**
  - Contacts go "in the first tab" and "can only contain text."
  - Column headers become tags. Headers with special characters become position tags ("@A").
  - A missing value causes an error unless you enter a default.
  - Each email gets an automatic unsubscribe link, but "Recipients can't unsubscribe from senders within their organization."
  - "You can't use mail merge to send emails from a different domain," including secondary domains and aliases.
- **For the PC:** I
  - Warn when a class list plus the teacher's other email that day could pass 1,500.
  - Never put a Cc or Bcc (for example, a counselor) on a spreadsheet merge.
  - Keep the "required notices need another channel" note, since families outside the domain can unsubscribe.

## 4. Gemini skills on school accounts, and scripts

1. **Two kinds of skills.** [S39] D
   - **Skills in the Gemini app:** rolling out from Oct. 13, 2026, "Available to all Google Workspace customers and users with personal Google accounts," and "available to users of all ages."
   - **Skills in Workspace apps** (Docs and others): business and enterprise plans plus the "Google AI Pro for Education" add-on only, users over 18 only, rollout "delayed until further notice." The Nov. 9 update says Workspace rollout "started."
   - The two "do not sync": a skill must be created separately in each.
2. **The sources conflict on education timing.** [S39, S40, S41] D
   - The Gems help page still says skills are available to people over 18 on personal accounts, with work and school accounts "soon."
   - The education transition guide says skills are "rolling out soon for educators, staff, and students of all ages." Its timeline says skills roll out in the Gemini app for education users on 10/13/2026.
   - **Check the actual school account before telling teachers it works.**
3. **When Gems end for education.** [S39, S41] D
   - "No sooner than June 1, 2027": Gems can no longer be created, edited or used, including in Google Classroom and LMSs that use Gemini LTI.
   - **Gems made in Google Classroom or an LMS "will not be automatically migrated."** Only Gemini-app Gems auto-migrate (to draft skills).
4. **Scripts.** [S40, "Create & manage skills"] D
   - Uploads accept `.py`, `.sh`, `.ipynb` and `.js`. "Scripts that require access to the internet are not supported," and "Scripts can't perform actions or requests on external websites."
   - The page doesn't say plainly that Gemini *runs* uploaded scripts. Our scripts are standard-library and offline, so they meet the stated limits, but running them still needs a live test. I
   - Other upload rules: SKILL.md in the root folder; lowercase hyphenated name; 100 MB total; remove hidden files like `.DS_Store` and `.pyc`; `.doc`, `.xls`, `.ppt`, archives and audio and video aren't supported. Uploading files works only on the Mac app and gemini.google.com.
   - Skills still don't work with Canvas, Deep Research or Guided Learning.
5. **What this means for the assistants.** I
   - The DRC skill folder fits Gemini's upload rules. Before uploading, delete `__pycache__` (the `.pyc` warning).
   - Teacher-facing skills can target the Gemini app on a school account. Don't plan on Workspace-app skills for teachers unless the district has the AI Pro for Education add-on.
   - **Student tools (SH, GA student mode):** Gemini-app skills are listed for all ages, but Guided Learning doesn't work with skills. The SH plan B question in SYNTHESIS is still open; this narrows it to "a Gemini-app skill without Guided Learning, or something else."
   - **Action item:** any Gems you built inside Google Classroom won't carry over. Copy their instructions out before June 2027.

## Claims table
| # | Claim | Source | Label |
|---|---|---|---|
| C63 | ED rescinded the 2015 EL/LEP-parent Dear Colleague letter and fact sheets in Aug. 2025; such letters aren't legally binding | S34 | R |
| C64 | DOJ (July 14, 2025) rescinded prior LEP guidance to funding recipients, suspended LEP.gov, and encouraged AI and machine translation | S31, S33 | D |
| C65 | DOJ guidance (Sept. 1, 2026, rev. Oct. 22, 2026; FR 2026-11-12): multilingual help only where legally required or mission-necessary; translate accurately; consider machine translation | S32 | D |
| C66 | Google Workspace for Education terms (U.S.): Google is a FERPA "School Official" for FERPA records in customer data | S35 | D |
| C67 | The Gemini app and Gemini Notebook are core services under education terms on education accounts; no human review or training on data; all editions, all ages | S36, S37 | D |
| C68 | Mail merge: Education Standard/Plus only; 1,500 combined sends a day (regular + merge); no Cc/Bcc with a spreadsheet; no unsubscribe within the organization | S38 | D |
| C69 | Gemini-app skills: all Workspace customers, all ages (from Oct. 13, 2026); Workspace-app skills: over 18 only and limited plans; no sync between them | S39 | D |
| C70 | Education Gems end no sooner than June 1, 2027; Classroom/LMS Gems aren't auto-migrated | S39, S41 | D |
| C71 | Skill uploads accept .py/.sh/.js; internet-using scripts aren't supported; 100 MB; no hidden binaries | S40 | D |

## Limits
- I didn't open the ed.gov rescission notice (S34 is news).
- I didn't research state law (Indiana) or federal statutes on translation for parents.
- Google's pages change often. Recheck before quoting dates to customers.
- No live test of scripts running in a Gemini skill.
