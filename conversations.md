\# LangGraph Agent – Test Conversations



\## Test 1: PM-KISAN Search

\*\*Input:\*\* What is PM-KISAN?  

\*\*Expected:\*\* Agent searches using rag\_search and explains the scheme.  

\*\*Result:\*\* PASS



\## Test 2: Eligibility Search

\*\*Input:\*\* Explain scheme eligibility.  

\*\*Expected:\*\* Agent searches the sample documents.  

\*\*Result:\*\* PASS



\## Test 3: Scholarship Search

\*\*Input:\*\* Tell me about scholarship schemes.  

\*\*Expected:\*\* Agent returns scholarship information.  

\*\*Result:\*\* PASS



\## Test 4: Unknown Information

\*\*Input:\*\* Tell me about space research.  

\*\*Expected:\*\* Agent reports no matching information in the sample documents.  

\*\*Result:\*\* PASS



\## Test 5: Calculator Addition

\*\*Input:\*\* Calculate 100 + 50.  

\*\*Expected:\*\* Result is 150.  

\*\*Result:\*\* PASS



\## Test 6: Calculator Subtraction

\*\*Input:\*\* Calculate 500 - 200.  

\*\*Expected:\*\* Result is 300.  

\*\*Result:\*\* PASS



\## Test 7: Calculator Multiplication

\*\*Input:\*\* Calculate 500 multiplied by 12.  

\*\*Expected:\*\* Result is 6000.  

\*\*Result:\*\* PASS



\## Test 8: Calculator Division

\*\*Input:\*\* Calculate 100 divided by 5.  

\*\*Expected:\*\* Result is 20.  

\*\*Result:\*\* PASS



\## Test 9: Ticket Lookup Approved

\*\*Input:\*\* Look up ticket 101.  

\*\*Human Approval:\*\* yes  

\*\*Expected:\*\* Agent returns ticket 101 details.  

\*\*Result:\*\* PASS



\## Test 10: Ticket Lookup Rejected

\*\*Input:\*\* Look up ticket 102.  

\*\*Human Approval:\*\* no  

\*\*Expected:\*\* Agent rejects the ticket lookup.  

\*\*Result:\*\* PASS

