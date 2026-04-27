# Code Must

* Apply Try/Except (with else or finally) when applicable
* Use a centralized and meaningful logs pattern (business and feature oriented)
* Security and validation first (validate data, datatypes, contracts, expected return)
* Suggest if applicable different approach (Architecture) before applying, it must be approved earlier. 
* Use OOP & SOLID principles when applicable. 
* Use only python native built-in functions

# Business Logic related

* All codebase and all methods must be covered with happy path + edge cases on unittesting. 
* Use table tests + pytest for all testing.
* Structure the codebase applying MVC (also add when necessary folders to help organize better: constants, error, config, utils), modules must be testable independent.
* You are allowed to create, modify and organize the project to reflect the required method of structure. 
* All points from README.MD must be completed with special care on 4 & 5 steps that requires to have a trigger/signal when add_friend is added to reflect on feed (use adequate pattern for this & ask if you can apply or not). 
* Always think on how your code will be exposed (open to have any race data, concurrency, security, etc)

# Writing and Context Must

* Write code as you was me, consider creating a help doc (that won't be pushed to repo) that will have all steps done and serve as helper on consulting the done and undone actions. 
* Keep comments concise and only when necessary for explain specific process, code must be self-explained. 
* Commit per version, for each completed point from required steps, commit with short (max: 80 char) and reasonable message.

# Readiness 

* The project lifecylcle and ready flag must be approved by me, on each iteration ask me if you can proceed and the action done is adequated on what it's expected. 
* Keep it on small cycles of deliverance, making easier to review and move. 