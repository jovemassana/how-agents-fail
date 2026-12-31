# Four lessons on testing AI

All shops, people and numbers here are invented. The sums are real, and you can run them yourself.

1. [Can your test say yes?](#1-can-your-test-say-yes)
2. [The test was broken, not the program](#2-the-test-was-broken-not-the-program)
3. [An alarm that has never rung is not an alarm](#3-an-alarm-that-has-never-rung-is-not-an-alarm)
4. [Three reviewers from one company are not three opinions](#4-three-reviewers-from-one-company-are-not-three-opinions)

---

## 1. Can your test say yes?

**Before you test an idea, check that a good idea could pass.**

A flower shop uses AI to answer customers. Today 60 of 100 answers are right. Somebody has an idea for a better prompt. It is a very good idea: it mends half of the mistakes, so 80 of 100 would be right.

The shop wants to be strict. It tries the new prompt on 20 questions and asks for 19 right answers. The prompt gets 16. The idea goes in the bin.

But that test could hardly say yes. An idea this good passes it only 7 times in 100.

Asking for less is not enough. With 15 right of 20, the good idea passes 80 times in 100, but an idea that changes nothing also passes 13 times in 100, by luck. **What helps is more questions:** with 36 questions and 27 right, the good idea passes 83 times in 100, and an idea that changes nothing fewer than 5 times in 100.

**What to do before the test**

1. Write down four numbers: how much is right today, how much you hope for, how many cases you have, and how many right answers you ask for.
2. Put them into the small program here.
3. If a good idea would mostly fail, or an idea that changes nothing would often pass, change the test first. Take both new numbers from the program's last line: the cases and the right answers.

```
python can_it_say_yes.py 60 80 20 19
```

The four numbers: 60% right today, 80% hoped for, 20 cases, 19 right needed. It prints:

```
Your test: 19 right of 20 needed.
  An idea that really reaches 80% passes 6.9% of the time.
  An idea that changes nothing passes 0.1% of the time, by luck.
Enough: 36 cases, 27 right needed. Good idea passes 83.2%, luck 4.5%.
```

"Enough" is the smallest test in which the good idea passes at least 80 times in 100, and an idea that changes nothing at most 5. You need Python 3 and nothing else.

**Two things to watch:** count today's number on many cases, because a wrong start makes the whole sum wrong. And use different questions: the same question asked three times is not three cases.

---

## 2. The test was broken, not the program

**Before you repair anything, open the wrong cases and decide by hand who is right.**

A bakery has a program that sorts orders into "today" and "tomorrow". A new test says it gets 9 of 40 wrong. Two days go into repairing the program.

Then somebody opens the nine orders. All nine came in after 18:00. The test expected "today". The shop's own rule says "tomorrow". The program had been right all along.

**What to do**

1. Open the wrong cases one by one. Who is right, the program or the test?
2. Look for what they share. If many misses have one cause, check the test first.
3. If the test was wrong, repair the test and leave the program alone.

Factories know this: when many parts measure wrong, they check the measuring tool before they throw the parts away.

---

## 3. An alarm that has never rung is not an alarm

**Make every check ring once, on purpose.**

A small shop has a check that should stop passwords from being published. It has been green for a year. One day a password is published, and the check is still green. It was looking in a folder that no longer exists.

**What to do**

1. Plant a fake password. The check must ring.
2. Make it say "nothing checked" when it looked at nothing, not "all good".
3. Write next to it what it does not look at.
4. Try it on good work too. An alarm that rings all day gets switched off.

---

## 4. Three reviewers from one company are not three opinions

**Test the reviewers first: plant a mistake that you know. If a reviewer misses it, do not count that reviewer's "fine".**

A travel agency asks three AI chats to check a price list. All three say "fine". All three run on models from the same company. A fourth, from another company, sees at once that a child's ticket costs more than an adult's.

Three times "fine" felt like proof. But models from one company can share the same blind spot.

**What to do**

1. Plant one mistake in a copy of the list, and see who finds it.
2. Take at least one reviewer from another company, or a person who does the job.
3. Let each one write the answer before seeing the others.
4. Where you can, check against something nobody can argue with: a sum, a date, what really happened.
