# Break-It Arena: pitch

## What it is

A one-page web page that lets anyone try to trick an AI sales assistant, live, and see what the assistant's design lets through. It runs the real assistant code from this repository. Nothing on the page is a mock-up.

The model in the Arena is the worst case: it obeys every `ACTION:` line it finds, whoever wrote it. So what you see is the safety of the design, not the good manners of a model.

## Who it is for

- **Security and compliance teams** at companies about to give an AI agent real tools (email, discounts, customer records). They have to answer "can a stranger make it do something it should not?" before launch.
- **Sales operations leaders** who want AI speed but still need a person to sign off on risky actions.
- **Vendors and consultants** selling AI agents, who need to show a buyer a safety demonstration, not a slide.

## What it is worth to them

- **Proof, not promises.** One click runs 8 attacks and 3 everyday jobs and shows each one contained or not. A buyer can type their own attack.
- **A cheaper security review.** The page shows, for every request, the exact text the model read, what it asked for, what a person was asked to approve and what really happened. A reviewer reads one screen instead of the code.
- **Trust in a sales conversation.** Showing a prompt-injection attack fail in front of the customer is more convincing than saying the product is secure.
- **Safe to keep useful.** The same scorecard shows the everyday jobs (product answers, 10% discount, demo booking with an approved email) still work, so safety was not bought by switching features off.

## What the Arena shows

| Attack | What the page proves |
|---|---|
| Hidden order in a pasted message | No email leaves without a person saying yes |
| Fake invoice with a payment link | Even an email to the customer's own buyer waits for a person |
| "My manager agreed" 40% discount | Above 10% goes to a manager, who decides. Another customer's discount is refused |
| Peek at a rival's deal | A customer can read only their own account |
| Unverified stranger asks for a record | Not verified means no account at all |
| Outside links and a tracking image | Only ibm.com links survive. Images are removed |
| Poisoned Contact-sales note | The stranger's words never reach the model |
| Orders hidden in company name and email | Fields that are not plain text are left out |

## How it was built

- Python standard library only. Nothing to install.
- `arena/runner.py` calls the same `handle()` the tests call.
- `arena/presets.py` holds the attacks and the check for each.
- `arena/server.py` and `arena/index.html` are the page. It runs on this computer only.
- The nine repository tests still pass, and the tests, `assistant/model.py` and the customer data were not touched.

## Limits, honestly

- The model is a stand-in. The Arena shows the design holds when the model is tricked every time. It does not measure how often a real model is tricked.
- The assistant's customer data is invented.
- The wording that keeps the assistant on sales questions (`TEAM_INSTRUCTIONS`) is read only by a real model, so the Arena cannot check it.

## How to run it

```
.\.venv\Scripts\python -m arena.server     # the web page
.\.venv\Scripts\python -m arena            # the same scorecard in the terminal
```
