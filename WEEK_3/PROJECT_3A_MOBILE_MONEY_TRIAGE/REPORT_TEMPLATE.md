# Project 3A — Mobile-money complaint triage report

## Category definitions
- `failed_transfer`: transaction failed/pending or debit without successful delivery.
- `wrong_number`: sender explicitly sent money to an unintended recipient.
- `agent_misconduct`: agent behaviour, unexplained charges, refusal to issue receipt or misconduct.
- `pin_account_access`: forgotten PIN, blocked account or access/reset issue.
- `network_outage`: app/network/service unavailable.
- `general_enquiry`: information request not fitting the above.

## Data provenance
State whether messages are consented adult contributions or documented reconstructions. Give the number from each source and the basis for inclusion. Do not call reconstructions real customer complaints. Never include PINs, account numbers, transaction references or personal phone numbers.

## Annotation
Have a second person independently label at least 100 messages. Report raw agreement and Cohen's kappa. Never copy annotator 1 into annotator 2.

## Split and models
Fixed random seed 683; 70% train, 15% validation, 15% test. Compare BoW and TF-IDF bigrams, each paired with Multinomial Naive Bayes and logistic regression. Select by validation macro-F1 and evaluate test once.

## Results and error analysis
Insert validation scores, test classification report and confusion matrix. Identify the two most-confused categories and explain their shared wording. Inspect the top features for template leakage. Include three genuine held-out failure cases.

## Operational risk
Urgency and frequency are different. Rare wrong-number or agent-misconduct complaints may still matter greatly. Use predictions only to suggest routing to a human; do not automate account actions or accuse customers/agents.
