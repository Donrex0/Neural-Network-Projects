# Project 1B — The pipeline nobody has built yet

This is a design and feasibility project, not a model-building project. The 30 messages in `data/reconstructed_messages.csv` are explicitly labelled reconstructions, not interview evidence or actual University of Buea messages. Conduct a short interview with one staff member at a real local service and complete the interview notes. Revise the sample messages to reflect what the interviewee says without copying confidential records.

Four stages: collection → preprocessing → representation → modelling/routing. The hardest stage is likely safe data access, privacy and consistent routing labels, not the classifier. Proposed verdict: build a narrow, human-supervised FAQ triage for the most frequent low-risk enquiries; send unclear, urgent and sensitive messages to staff.
