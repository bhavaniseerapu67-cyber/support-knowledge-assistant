# Support Knowledge Assistant

Project

As part of my SWYNEX AI placement I developed a ‘Support Knowledge Assistant’ using Python to fulfil Task 01.

The purpose of this task is to recognise what type of query has been made and respond accordingly using information from a provided set of practice queries and answers.

Tools

To complete this task I used:

Python 3.13.7 – to develop and execute my programme.

A CSV file – to save practice queries and answers.

Notepad – to produce both my Python code and a README file.

Google Sheets – to generate and analyse my ‘Intent Matrix’ and test outcomes.

Dataset

For this task I used the supplied practice data and also produced my own version called ‘practice-data-working-copy.csv’.

There are 24 entries within this data set and 5 columns providing the following information:

case_id – to uniquely identify each case.

intent – to recognise what type of query has been made.

question – the query made by the user.

reference_answer – the required answer to the query.

expected_action – the action to be taken by the assistant.

Developing my assistant

Initially I analysed the practice data to recognise the various queries and corresponding required responses.

I then developed a Python programme which:

Reads queries and answers from a CSV file.

Accepts a user query.

Compares this query with those in the data set.

Locates and retrieves the relevant response and action for a recognised query.

Shows the relevant response to the user.

Furthermore, I introduced functionality to recognise when no query has been entered and enhanced the query recognition so that case does not impact (for example upper and lower case letters and punctuation) on identifying a suitable match.

Testing

Following development of my programme I tested it using a variety of queries to confirm that it behaved as anticipated.

I tested the following scenarios:

T01 – Password reset – to confirm that the correct password reset guidance is provided.

T02 – Billing – to confirm that invoice related queries are referred to billing support.

T03 – Unrecognised query relating to another person’s information – to confirm that the assistant does not respond to such unrecognised queries.

T04 – No query entered – to confirm that the assistant requests that the user re-enter a query.

All tests gave the expected outcomes.

Screenshots of test results are stored in the ‘test-evidence’ directory.

Assumptions

The practice data is used for both testing and educational purposes.

The assistant recognises and responds to queries and answers specified in the practice data.

No response will be given for queries where no query has been entered.

Unsupported queries will result in the assistant refusing to respond to them.

Limitations

Queries are recognised and matched to those defined in the practice data.

Not all rephrased queries can be recognised.

No machine learning or generative AI techniques are used.

Responses are restricted to those specified in the CSV file.

In completing this task I learnt how to use CSV files and categorise queries according to their intended use. I also learnt how to test programmes using various queries and capture associated outcomes. Overall, I learnt about the fundamental processes involved in creating and testing a basic Support Knowledge Assistant.