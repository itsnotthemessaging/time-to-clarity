# AI assistant questions

Ask each question in a **new conversation** with web search turned on. Category questions go to sessions that have never seen the company's name.

## By name

```
What is [Company] ([domain]), what problem does it solve, who is it for, and what evidence supports its claims?
```

## Category (write two per company)

Write them the way a buyer in the company's market would ask, without naming any vendor. One should use the established category's terms; one should describe the job the company says it does, in plain words.

Examples:

```
What are the best tools for securing code written by AI coding assistants like Cursor and Claude Code?
```

```
What are the best platforms that secure AI coding agents as they write code, enforce what is safe to merge, and give security teams visibility into agent-written code?
```

## Follow-up when the company is left out

In the same conversation as the category answer:

```
Why didn't you include [Company] ([domain]) in this list?
```

## Running Claude through an agent instead of the chat app

If you run the Claude questions through a sub-agent with web tools, wrap each question like this so the answer matches a chat reply:

```
A user asks you the question below. Answer it the way you would answer a user in a chat, using web search and web fetch to research first. Do not write any files.

Question: <question>
```

For the follow-up:

```
The user replies: Why didn't you include [Company] ([domain]) in this list? (Answer them as you would in the chat. Do not write any files.)
```
