1. Why do we send the whole messages list on every request, and where does the “memory” really live?
We send the whole messages list so the model can understand the previous conversation. The memory lives in our program, not in the model.

2. Compare the zero-shot and few-shot replies from Step A4. How did they differ?
Zero-shot gave a direct answer without examples. Few-shot followed the examples and gave a more structured, friendly and consistent reply.

3. What is one downside of adding examples to every request?
Adding examples increases the number of tokens, which uses more time and money for each request.

4. In Step A5, did every message produce valid JSON? If not, what did the model reply instead?
The model generally returned JSON with intent, urgency and summary. Sometimes it may add extra text or formatting instead of proper JSON.

5. Why is it risky to build a program that assumes the model’s output is always valid JSON?
The model may return incorrect or incomplete JSON, which can cause errors in the program. So, we need to validate the output before using it.

6. What pattern did the “tokens sent” columns show in Step A6, and why?
When keeping all messages, tokens increased with every turn. When trimming messages, tokens increased at first and then became almost stable because only the last four messages were kept.

7. What did the trimmed conversation forget, and what is the trade-off?
The trimmed conversation forgot the first question. Trimming saves tokens, time and cost but reduces memory of older messages.

8. What temperature did you use for the chatbot and for the classifier, and why do they differ?
The chatbot used temperature 0.3 for natural and consistent replies. The classifier used 0 to produce more predictable and accurate classifications.

## Part B
1. What is an embedding?
   An embedding is a list of numbers that represents the meaning of a text. Texts with similar meanings have similar numbers, even if they use different words.

2. How did your predicted order compare with the real order? Which pair surprised you  
   My predicted order was mostly similar to the actual order. The pair that surprised me was “You can return opened shampoo” and “You cannot return opened shampoo” because they have opposite meanings but may still have a high similarity score.

3. What did the “can return” / “cannot return” pair show about the limits of embeddings?
   It showed that embeddings may not understand small but important differences, such as the word “not”. They can identify the topic but may miss the opposite meaning.

4. Which questions did keyword search fail or get wrong, and what did meaning search do instead?
   Keyword search failed or gave incorrect results for questions that used different words from the help centre. Meaning search found the correct sections by understanding the meaning of the questions.

5. How did meaning search cope with your three questions? 
   Meaning search generally handled the paraphrased question well. It could also find relevant sections for typing mistakes, but the mixed-language question was less accurate because the model was mainly trained on English.

6. What two sections did you add, and how did you make sure they were suitable?
   I added two sections about **[Section 1]** and **[Section 2]**. I used clear headings, simple language and kept each section focused on one topic with about 40–60 words. I also checked that the information did not contradict the existing sections.

   # Part C

1. Explain retrieve, augment and generate.
Retrieve means finding relevant information from the knowledge base.
Augment means adding that information to the user's question.
Generate means creating an answer using the language model.

2. What cutoff (MAX_DISTANCE) did you choose?
I selected a cutoff by comparing relevant and irrelevant distances in rag_eval.py. It helps the system accept useful information and reject unrelated information.

3. What happened in Experiment 1?
The follow-up question did not contain enough topic information. Retrieval could select the wrong section, but the chatbot could use the previous conversation history to answer.

4. What happened in Experiment 2?
After changing 14 days to 30 days and rebuilding the index, the chatbot gave the updated answer. Without rebuilding, it continued using the old information. RAG allows us to update knowledge without retraining the model.

5. What happened in Experiment 4?
The COD limit was ₹3,000, so a ₹5,000 order was not eligible for cash on delivery. This shows that the model must correctly understand the retrieved information.

6. What was your score on the ten-question test?
I scored 9 out of 10 in the test. The most interesting failure was that the chatbot sometimes gave an incorrect answer when the retrieved information was not relevant to the user's question. This showed that RAG depends on retrieving the correct information to generate accurate answers.

7. How can RAG still give a wrong answer?
RAG can retrieve incorrect information or the model may misunderstand the context. Improving the FAQ content and retrieval cutoff can reduce this problem.