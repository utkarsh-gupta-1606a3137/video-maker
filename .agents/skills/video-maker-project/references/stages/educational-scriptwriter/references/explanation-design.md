# Design a first-listen explanation

## Choose what the viewer needs to understand or do

Choose the structure for the outcome in the actual subject. A short lesson can combine structures. Give each part a clear purpose.

| Viewer outcome | What to show |
|---|---|
| Recall or locate a fact | Show the value or label at the point where the viewer needs it. Give the context that makes it meaningful. |
| Recognize a concept | Show a clear instance and a similar case that lacks the defining feature. Point to the difference that decides the answer. |
| Explain how something happens | Follow one case from its initial state through each transition that causes the result. Keep the relevant actor, action, and result visible. |
| Carry out a procedure | Start with the task and its initial state. Demonstrate the steps, the conditions at decision points, and the result that confirms success. |
| Apply a principle or choose an approach | Work one case through the choice. Show the goal, the deciding condition, and the consequence. Use a second case when it helps the viewer see where the same rule applies or where the choice changes. |
| Explain why a solution becomes useful | Show a simple approach working. Change a condition and show the specific limitation. Introduce the next approach and explain what the change buys or costs. Use the lesson source for claims about actual history. |

Use a simple diagram, time sequence, or small set of values when it makes a hard-to-see relationship observable. Give the narration and visual cues a common reference so the viewer knows what to look at.

## Give the viewer an easy start

- Start from a familiar action, a visible result, or a question the viewer can understand with the setup already given. A short definition can work when its words and purpose are already clear.
- Write the opening around a question that the lesson answers. For example, show three jobs waiting and one free worker before asking which job should go next.
- Bring in one consequential change at a time when the viewer needs to see its effect. Let the result raise the next question. Avoid extra settings, actors, or facts that ask the viewer to build another mental picture.
- Introduce an essential new term next to what it refers to. If the viewer needs the word to follow the opening, explain it immediately in plain language. Reuse the same name when it helps. Keep source terms, exact identifiers, and qualifications that serve the lesson.
- Use short spoken phrasing. Keep the detail that changes the answer. If a source claim is unclear, use the existing editor loop for the unresolved part.

## Choose and check the example

1. State the inference you want the example to support. Identify the condition that makes it true.
2. For a conceptual lesson, start with a short story the audience can picture. Give someone a goal, show the action and the condition that changes its result, and let that result raise the next question. Use the same person, object, or task while it helps. Keep only details that affect the inference. For a comparison, keep other relevant conditions the same where practical. Mark invented details as illustrative. Use the lesson source for factual claims.
3. Show how the story's cause and result apply to the real subject. For an analogy, identify the corresponding parts and state any limit that prevents a likely wrong inference. Use a direct example when it teaches the same idea with less explanation or preserves a necessary condition that the story would distort. Record the example and the specific reason in the brief or standalone orientation. For example, when the viewer must explain why SQL rejects a row with an unknown comparison, the actual rows and predicate can expose the three-valued logic directly.
4. Walk through the example as a first-time viewer. Check what they have to know, what they can see when the narrator needs it, and whether the outcome follows. If the goal is to apply the idea, try one small variation that changes the answer or a new case where the same reasoning should work. A spoken prediction needs enough evidence to answer and a reveal that explains why.

**Example.** If the goal is to explain why the scheduling choice can change, use one free worker and three waiting jobs. Show the oldest job going first under first in, first out (FIFO). Now make that job a ten-minute report and show two one-second jobs waiting behind it. Explain why a rule that picks the shortest waiting job first would reduce the short jobs' wait in this example. Then make the report due in exactly ten minutes. Ask which job to start if meeting the report's deadline is the goal. State or show any assumptions the answer depends on, such as the estimated run times and when the deadline starts. If the lesson instead asks how to apply FIFO, use the same queue to demonstrate the steps and show which job is next.

## Connect one solved problem to the next

When one solution makes the next problem visible, write a short spoken bridge. Start with what worked in the example. Change one condition and say where and when the design can now fail. Show the consequence and give the viewer a question the next scene will answer. Keep the same case when it still fits. A separate topic needs only a clear introduction.

For example: “Checkout can finish as soon as the queue stores the job. Now follow that same order. The provider accepts the email, but the worker stops before it tells the queue. How can the queue tell whether the send finished?” Use the language of the lesson and vary the wording with the case.

## Open a system design lesson with a problem to solve

Use this structure when the viewer must design a system or choose its behavior. The viewer is the engineer. A person in the example can make the problem visible. Bring the narration back to the decision the viewer's system must make.

1. Give the viewer a concrete design requirement and a small case that tests it. Ask how they would make the system meet the requirement. The question gives them a reason to follow the explanation.
2. Show the consequence of a tempting simple approach. Use the same case so the viewer can see exactly what the system cannot decide or what goes wrong. This makes the missing capability clear before you name a solution.
3. Introduce an approach that supplies that capability. Show what new evidence or behavior changes the result. If the source includes alternatives, compare them against the same requirement. Change one condition to show a limit or when the choice changes.

Keep the situation focused on designing the system. Use an incident trace or a log investigation when the viewer's task is to diagnose existing behavior. For a new lesson, build the puzzle from its own source. Use the example below to study the reasoning and sequence.

### Worked example. A classroom occupancy counter

**Design requirement.** Show the number of people in a classroom. Count a person only after they pass fully through the door. Assume that one person passes at a time.

**What the narration can sound like**

> आप classroom की occupancy दिखाने वाला counter बना रहे हैं। अभी अंदर 11 लोग हैं। Door पर लगा sensor बताता है कि कोई उसके सामने से गुज़रा। अब display पर 12 दिखाएँ या 10? आपका counter कैसे तय करेगा कि वह व्यक्ति अंदर आया या बाहर गया?
>
> हर signal पर एक जोड़ देंगे, तो बाहर जाने पर भी count बढ़ेगा। एक ही sensor दोनों directions में वही signal देता है। हमें ये पता करना है कि व्यक्ति door के किस तरफ़ से आया।
>
> Door के बाहर एक sensor रखते हैं और अंदर एक। पूरा crossing हो, तो order देखिए। बाहर वाला पहले trigger हुआ, फिर अंदर वाला। व्यक्ति अंदर आया है, इसलिए 11 से 12। अंदर वाला पहले trigger हुआ, फिर बाहर वाला, तो 11 से 10। अब कोई पहले sensor तक आकर वापस चला जाए, तो दूसरा sensor trigger नहीं होगा। Count वहीं रहेगा।

**Why the example works.** The viewer has a concrete decision before the solution appears. The starting count stays the same while the direction changes, so the order of the signals explains the different results. The incomplete crossing tests the rule with one small change. A paired visual cue can show the person, the order in which the sensors trigger, and the change on the display.

## Explain what the code does

When the code is the subject, plan the explanation around one concrete input and its result. For each line, keyword, or operator that changes the behavior the viewer needs to understand, identify the exact code, what it does, what it acts on, and the result or decision it causes. Name those parts in the narration before the next operation needs them. Use ordinary words and keep precise code terms. Group adjacent tokens when they form one operation. Explain punctuation or boilerplate when it affects the lesson.

In the paired visual intent, name the code fragment, the exact input or state to show, and the change to show on the spoken phrase. For example, for `WHERE p.status = 'completed'`, pair the comparison with the actual status cell. Show `NULL → UNKNOWN` for one row and `failed → FALSE` for another, then show each row leave the result when the narration reaches that outcome. A complete code listing can be a reference after the walkthrough.

## Sources

- The viewer outcomes and the methods for teaching them draw on Ruth Colvin Clark's content types. The short-video structures above are applications of those ideas. [Developing Technical Training, Part Two](https://www.oreilly.com/library/view/developing-technical-training/9780787988463/pt02.html)
- The analogy checks draw on Shawn Glynn's model for connecting familiar and new concepts. [Teaching Science With Analogies, Table 1](https://files.eric.ed.gov/fulltext/ED373306.pdf#page=21)
- The checks for purpose, essential detail, precise spoken wording, and distraction draw on Ros Atkins's published advice. [Atkins's checklist](https://www.linkedin.com/posts/rosatkins_these-are-the-10-attributes-that-i-am-looking-activity-7109415845059010560-urzI) · [Author interview](https://www.mckinsey.com/featured-insights/mckinsey-on-books/author-talks-am-i-making-myself-clear)
