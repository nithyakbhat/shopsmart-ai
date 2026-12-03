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