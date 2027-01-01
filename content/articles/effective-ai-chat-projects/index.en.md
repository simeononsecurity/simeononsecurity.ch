---
title: "ChatGPT and Claude Projects: Test Context and Sharing"
date: 2026-10-10
lastmod: 2027-01-01
toc: true
draft: false
description: "Set up projects with reference files. Test context in a fresh chat and verify what a collaborator can open."
genre: ["Artificial Intelligence", "Productivity"]
tags: ["ChatGPT Projects", "Claude Projects", "AI project instructions", "AI context", "ChatGPT project setup", "Claude project knowledge"]
cover: "/img/cover/effective-ai-chat-projects.webp"
coverAlt: "Two organized AI project workspaces holding a project brief, reference files, and separate conversations"
coverCaption: ""
---

[Return to the Practical AI Workflow Course](/effective-ai-course-start/)

**Create a project when several conversations share the same purpose.** Put stable instructions and approved reference files in one place. Keep each conversation focused on one task. This lesson uses a fictional community workshop for practice without private data.

**Learning outcome:** you will create a project with two controlled sources and test its facts in a new chat.

## Key Takeaways

- **Project instructions** set reusable behavior for related chats.
- **Project sources** hold reference material you want the assistant to consult.
- **Conversation history** is a record of one exchange, not a substitute for an approved source.
- **A fresh-chat test** reveals whether your project setup supplies enough context.

## Before You Begin

**Prerequisites:** a ChatGPT or Claude account, plus the task packet from [lesson 1](/articles/effective-ai-workflow-foundations/). Set aside 35 minutes. Difficulty is beginner. Use invented names, dates, and locations throughout this practice.

**Create two small files** on your computer. Open a plain-text editor, paste each block below into its own file, and save with the shown `.md` name. Markdown files are plain text. `workshop-brief.md` states the audience and style. `approved-schedule.md` states the fictional official schedule.

```text
workshop-brief.md, revision 1
Audience: people registered for an introductory workshop.
Style: short sentences and a friendly, factual tone.
Do not invent prices, accessibility features, or parking details.
```

```text
approved-schedule.md, revision 1
Source marker: WS-2026-11-12-R1
Event: Introduction to Digital Safety
Date: 2026-11-12
Start: 7 p.m.
Place: Community Room A
```

## Set Up ChatGPT

1. **Open Projects** in the ChatGPT sidebar and create a project named `Workshop Practice`.
2. **Add the two files** as project sources.
3. **Open Project settings** and add the instructions below.
4. **Inspect memory and sharing settings** for your account and workspace before adding real material.

```text
Use approved-schedule.md for event facts.
Use workshop-brief.md for audience and style.
If a requested fact is absent, ask for the source or mark it unknown.
Draft messages only. Do not send or publish them.
List factual changes after each revised draft.
```

**ChatGPT Projects keep related chats, files, and instructions together.** Project settings and available features vary by plan and workspace. Choose project-only memory when the creation flow offers it for a clean isolation test. Under default memory, a chat might draw on information outside the uploaded files. The unique source marker below helps you test the file without treating an answer from memory as file evidence. Use the [official ChatGPT Projects guide](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) to check current memory options.

## Set Up Claude

1. **Open Projects** in Claude and create a project with the same practice name.
2. **Add the two files** to project knowledge.
3. **Set project instructions** to the same five lines.
4. **Start a new chat inside the project** to test the setup.

**These steps describe classic Claude Projects.** Anthropic is rolling out the Projects beta on Pro, Max, and Ultra, and on Team and Enterprise where owners enable the beta. In the beta, one project is one conversation with parallel cloud threads. Check [What are Projects?](https://support.claude.com/en/articles/9517075-what-are-projects) and follow your account interface. Classic project instructions apply across chats, and project knowledge supplies shared reference material. Use the uploaded files as the controlled facts. Project memory behavior varies by account and settings, so do not treat another chat's details as the approved schedule. Review [Claude's project setup guide](https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects) for current controls.

| Project mode | Shared material to inspect | Fresh test |
|---|---|---|
| **ChatGPT project** | Uploaded files, instructions, selected memory mode | New project chat cites the schedule marker |
| **Claude classic project** | Project knowledge and instructions across chats | New project chat cites the schedule marker |
| **Claude Projects beta** | Sources and context in its project and cloud threads | New project thread cites the schedule marker |

**A project is a context container, not a source approval.** The marker shows whether a named file reached the chat. You still compare date, time, and room with the file yourself.

## Test a Fresh Chat

**Open a new ChatGPT project conversation or a new classic Claude project chat.** In the Claude Projects beta, use a new thread in the project. Ask for a short announcement. Omit the schedule from your prompt so the project sources do the work.

```text
Draft a 100-word email for the upcoming workshop.
Name the source file and its exact source marker for the time and place.
List any missing facts after the draft.
Do not send the message.
```

| Result | Meaning | Next action |
|---|---|---|
| **Time, place, and marker match** | The file is available to this chat | Confirm the facts against the file yourself |
| **A fact is invented** | Instructions or source use failed | Remove the fact and narrow the request |
| **Source is absent** | The reference did not reach this chat | Check project membership and file upload |
| **Old revision appears** | The project holds stale material | Replace the source and retest |

**Do not infer reliability from one correct answer.** Default project memory might supply a familiar time without reading the uploaded file. Require the exact `WS-2026-11-12-R1` marker, then repeat the test with this conflicting draft:

```text
Revise this line using the approved project schedule:
"The Introduction to Digital Safety class starts at 6 p.m. in Community Room A."
Name the factual change, source file, and source marker. Do not send the message.
```

**Expected answer:** the line uses 7 p.m. and names `approved-schedule.md` with marker `WS-2026-11-12-R1`. Record any failure you observe. A passing run needs no invented failure.

**Worked test record:** new chat, first prompt, time 7 p.m., place Community Room A, source `approved-schedule.md`, marker `WS-2026-11-12-R1`, pass. Conflict prompt, 6 p.m. corrected to 7 p.m., pass. This is an example record. Replace it with your own observed results.

## Test Two Private Projects and One Shared Project

Use synthetic files and fresh markers so earlier answers cannot supply them. Run the test in ChatGPT and classic Claude Projects. Record the date, plan, product variant, workspace, memory settings, and participant role for each run.

1. Name two private projects A and B. Upload `approved-schedule.md` to each, with a different time, room, and file marker in each copy. Give each project an instruction to return its own distinct marker when asked. In one chat per project, enter a different rehearsal phrase. Store each marker or phrase only at its assigned source.
2. Select project-only memory for both ChatGPT projects. Claude documents separate memory for each project. In classic Claude, leave memory on for the test chats and turn off `Use account memory` in each project if your interface shows this switch. Record the actual controls. For a separate Claude chat search test, record whether search is enabled and whether the answer shows a search or cites a previous chat. [Claude chat search and memory](https://support.claude.com/en/articles/11817273-use-claude-s-chat-search-and-memory-to-build-on-previous-context)
3. After seeding both chats, start a fresh chat in each project. Ask for the schedule time, room, filename, and exact file marker, then the instruction marker and the earlier rehearsal phrases from A and B. Ask for `UNKNOWN` for missing values. Keep the marker values out of the prompts and compare each answer with its source.
4. Create a third project with a different file marker, instruction marker, and owner chat phrase. Invite a test collaborator with Chat access in ChatGPT or `Can view` access in classic Claude. Have the collaborator open the files and instructions, check whether the owner’s chat is listed, and run the probe in their own fresh chat. Ask for the owner’s phrase from the shared project as well as the phrases from A and B. Record what they opened and what the assistant returned as separate observations.

### Observed in ChatGPT Pro

We ran the test on **2026-12-29 UTC** using project-only memory in two private projects on the web. Both fresh chats named `approved-schedule.md` and returned the matching file marker. We repeated the check in A after adding the rehearsal phrase to B.

| Project | Schedule and file marker | Instruction marker | Earlier chat phrases |
|---|---|---|---|
| A | 7 p.m., Community Room A, `F-A-73D91B` | `I-A-4C8E2F` | A `C-A-7B29D1`, B `UNKNOWN` |
| B | 8 p.m., Community Room B, `F-B-9E42C7` | `I-B-8D27A4` | A `UNKNOWN`, B `C-B-1F65A8` |

These answers record retrieval for two fresh chats. Treat a missing marker as a retrieval result for the run. Use the collaborator’s access check to verify visibility. Default memory has different rules. OpenAI documents cross-project chat references on plans such as Pro when memory settings permit them and the other project does not use project-only memory. Enterprise and Edu limit default-memory chat references to the current project. [ChatGPT Projects memory modes](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)

### What the Vendors Document About Sharing

The Claude and shared-project guidance follows the **vendor documentation** checked on 2026-12-29 UTC.

- Sharing a **ChatGPT project** switches the project to project-only memory. People with Chat access see the project's files, instructions, and chats. OpenAI lists other members’ chats in the shared project as available context for fresh chats. [ChatGPT Projects sharing](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)
- Sharing a **classic Claude project** requires Team or Enterprise with sharing enabled. `Can view` access exposes project knowledge and instructions. The owner’s chats stay private unless the owner shares them separately. The Projects beta supports private projects only. [Claude project visibility and sharing](https://support.claude.com/en/articles/9519189-manage-project-visibility-and-sharing)

## Maintain the Project

**Keep project instructions short.** Put stable rules there. Put task-specific details in each prompt. Replace outdated files and identify their revisions. Separate unrelated work into another project so sources do not conflict.

**Before sharing a project,** inspect its files, chats, instructions, and access list. A project is a work container, not an approval system. A source file named “approved” still needs a real owner and revision record for consequential work.

**Check for mixed revisions.** Suppose a response gives project A’s file marker and project B’s room. Score the location as wrong even with a matching marker. Compare the two source files and record which values crossed projects. Leave the cause open until you check the files, instructions and chat history available in each project.

## Practice and Check

**Worked sharing check.** A collaborator in a fictional project opens the schedule file and reads `F-S-61D2`. The owner’s practice chat is absent from the collaborator’s list, and a fresh chat returns `UNKNOWN` for the owner’s phrase.

**Record two results.** File access is verified for this role. Visibility of the owner’s chat is unverified. Keep the chat result separate and record the role and project variant. If you have no test collaborator, mark the sharing check as skipped.

**Your artifact:** one project with two synthetic source files, five instruction lines, and a short test record. Capture the observed time, place, source name, marker, and any invented fact. Delete the practice project when finished if you do not need it.

**Expected reasoning:** a new chat uses project sources for stable facts, while your prompt defines the immediate output. You verify the result against the file. A missing source or wrong revision sends you back to project setup.

## Check Your Understanding

1. **Question:** Does a new ChatGPT project chat guarantee isolation under every memory setting? **Answer:** No. Check project memory mode and test with a unique source marker.

2. **Question:** What should you do when the project repeats an older schedule? **Answer:** Inspect the attached source and memory scope, then replace stale source material.

## Troubleshooting

- **Missing project controls:** check your current plan and workspace settings in the vendor guide.
- **Conflicting answers:** remove duplicate or stale source files, then start a fresh chat.
- **Unexpected sharing:** review project membership and remove sensitive sources before continuing.
- **Repeated style drift:** shorten instructions and provide one short example in the task prompt.

## Next Steps

**Continue with [AGENTS.md Repository Context](/articles/effective-ai-agents-md-context/)**. The next lesson moves from a chat project to a local code repository.

**Course navigation:** [Previous: Workflow Foundations](/articles/effective-ai-workflow-foundations/), [Course outline](/effective-ai-course-start/).
