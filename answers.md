Question 1: design decisions (2 marks)
(i) What is your admission number, and how did it determine your dataset (number of gigs, categories, and currency)?
       -My admission number is C027-01-2658/2024. The last digit 8 means I created 13 gigs. 2658 is even so my categories are Development, Design, Writing. First two digits 26 is over 10 so I used USD

(ii) Why did you choose to include the status field in your gig data model? What are the possible statuses and what do they represent?
       -I added status to track gig progress. Open means available, In Progress means work started, Closed means finished

Question 2: Validation (2 marks)
(i) What validation rules did you apply to the budget field in your Pydantic model? Why is this validation important?
       -Budget must be greater than 0 and less than 100,000. This prevents invalid or unrealistic amounts

(ii) How did you ensure that the category field only accepts values from your assigned category list?      
       -I created a list of allowed categories and checked against it in both the model and endpoint

Question 3: Error handling (2 marks)
(i) What status code does your API return when a user tries to retrieve a gig that does not exist? Explain why this is the appropriate status code.
       -404 Not Found. It correctly tells the user the resource doesn't exist.
(ii) What status code does your API return when a user tries to create a gig with invalid data? Explain why.
       -400 Bad Request. It means the client sent invalid data.

Question 4: search and filtering (2 marks)
(i) Describe how your /gigs/search endpoint works. How does it handle searches where the query string does not match any gig?
       -It takes a q parameter and searches titles case-insensitively. Empty list if nothing matches.   
(ii) Describe how your /gigs endpoint with filtering works. What are the optional query parameters, and how do they work?
       -It accepts category, min_budget, and max_budget parameters. They filter results individually or together.

Question 5: Code walkthrough
(i) Write a brief explanation of the PUT /gigs/{gig_id} endpoint. What does it do, and how does it handle a request to update a gig that does not exist?
       -It updates budget and/or status. First checks if gig exists, returns 404 if not, then updates only provided fields.

(ii) Write a brief explanation of the POST /gigs endpoint. What does it do, and how does it ensure that the new gig is created correctly?
       -It creates a new gig with validation. Checks category, auto-generates ID, sets status to Open and currency to USD.

