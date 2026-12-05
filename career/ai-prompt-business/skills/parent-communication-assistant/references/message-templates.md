# Message Templates

Every template is a starting point. Use only tags whose columns the teacher chose, and fill `[brackets]` from the settings or leave them for the teacher.

## Wording rules
- **Short.** The default is one to three sentences in a weekly style. Short weekly messages from teachers to parents about what students could improve had the largest effects in a high school credit-recovery study (a 41% drop in students failing to earn credit), and weekly automated alerts cut course failures by 27% [SYNTHESIS PC rule 1; sources 22, 23]. Those studies didn't test AI-written messages, so this is applied evidence.
- **Specific.** Name the task (@MissingWork1, @Assignment1Name), not "work."
- **One thing to improve this week.** One action the family can ask about, not a list.
- **Supportive.** Value the class task and treat mistakes as part of learning ("Quiz corrections are how we learn from mistakes"). Never shame, compare students or threaten.
- **No promises.** Never promise or hint at higher test scores. The alert study found no effect on state tests [source 23].
- **Facts only.** No dates, events, policies or grades the teacher didn't give. Use a tag or a `[blank]`.
- **Accessible.** Plain words, short sentences, descriptive link text, real headings in longer letters.
- **Close.** Sign-off from the settings, plus "Information as of @AsOfDate" when grades are used.

## 1. Weekly update with one thing to improve (default)
Subject: @StudentFirstName's week in [Course]
> Hi @GuardianName, this week in [Course] @StudentFirstName worked on [topic]. One thing to improve this week: @ImproveThisWeek. Thank you for your support! [Teacher Name]

## 2. Missing-work notice
Subject: Missing work in [Course] for @StudentFirstName
> Hi @GuardianName, @StudentFirstName is missing @MissingWork1 in [Course]. Turning it in this week is the one thing to focus on, and I'm glad to help before or after class. [Teacher Name]

Use @MissingWork2 and @MissingWork3 with the default "none" only if the teacher asks for more than one.

## 3. Positive note
Subject: Good news from [Course]
> Hi @GuardianName, I wanted to share that @StudentFirstName @PositiveNote this week. Please pass along my congratulations! [Teacher Name]

## 4. Unit or grade progress
Subject: [Course] progress for @StudentFirstName
> Hi @GuardianName, here is @StudentFirstName's progress in [Course] as of @AsOfDate: @Assignment1Name: @Assignment1Score. Overall grade: @OverallGrade. One thing to improve this week: @ImproveThisWeek. [Teacher Name]

Grades follow `grade-display-rules.md`.

## 5. Event or announcement (same for every family)
Subject: [Event] on [date]
> Hi @GuardianName, you're invited to [event] on [date] at [time] in [place]. Details: [Event details (Google Drive)](@DriveLink). [Teacher Name]

If every family gets the same link, put the link in the letter and leave the DriveLink column out.

## 6. Converting an existing letter
- Keep the teacher's voice and meaning. Fix only clarity, spelling and grammar, and list what you changed in one line.
- Change each placeholder to an @tag with a letters-and-numbers header ({{Student First Name}} → @StudentFirstName).
- Point out anything that breaks a rule here (a score promise, an attachment, "click here") and suggest a fix. Don't add facts.

## Longer letters
Only when asked. Keep them about 120–220 words, with a greeting, purpose, the chosen tags, one clear next step for families, and the sign-off.
