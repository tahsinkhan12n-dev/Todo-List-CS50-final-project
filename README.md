# Todo list
## Video Demo: https://youtu.be/vfaKPBSXGk4
### Project Description:

The **Todo List** is a simple web application that helps users keep track of tasks they need to complete. It solves a very common problem: forgetting what you have to do, or not knowing which task to priorities. Instead of using sticky notes or a paper list, this app stores everything digitally and lets you manage your tasks from any browser.

In the top section of the application contains a form where you can **add a new task**. You type a short description of the task – for example, “Buy groceries” or “Finish CS50 project” – you can add a due date to make the task that you want to complete within a certain date or you can also not set any due date if you want. After that click on the 'Add Task' button to enter your task.

The bottom section displays **all your current tasks** in a table. There are three column the 1st one shows the description of the tasks the 2nd one shows due date if any then the last column shows two action you can perform one is complete and the other one is deleted. Tasks are **shown smartly** tasks that are not complete are shown first and completed and deleted tasks ae shown in the bottom of the table.

For every incomplete task, you have two options:
- **Complete** – by clicking complete button you can mark a task complete. After you mark the task complete it will not be deleted instead it will be shown at bottom of the table but you can delete that if you want to.
- **Delete** – by clicking delete button you can delete a task from the database. To avoid accidental, delete the application gives a pop-up asking if you really want to delete the task or not. If the user confirms that they want to delete the task then it will be deleted from the database completely.

If you have no tasks yet, the application shows a friendly message: “No tasks yet. Add one above!” This guides you to start using the app.

The application stores your tasks on a database. So even if you close your browser your task is not going to vanish you can access your tasks.

## How Users Interact with the App

The design is inspired by the CS50 “Birthdays” problem, which means the layout is very intuitive. A blue header with the title “Todo List” greets you. The form fields are clearly labelled, and the table is easy to read thanks to alternating row colors.

Typical user flow:
1. A user opens the website.
2. They see an empty list (first time) or their existing tasks.
3. They add a task like “Call dentist” with a due date of “2026-06-01”.
4. The task appears at the top of the list because it’s incomplete and has a due date.
5. Later, they finish the task and click “Complete”. The task gets a strikethrough and moves to the bottom.
6. If they decide they no longer need a task, they click “Delete” and confirm.
7. They can repeat this process indefinitely.

## Why This Project Is Useful

The chaos of daily life can often feel overwhelming, leaving us scattered and unproductive. This is where to-do lists come into play. They act as a roadmap for our day, helping us navigate tasks and responsibilities efficiently. By jotting down what needs to be done, we can enhance our productivity and regain control over our time. To-do lists are simple yet powerful tools that help you keep track of tasks that you need to complete. They can be as basic as a handwritten note or as sophisticated as a digital application. The essence of a to-do list lies in its ability to bring clarity and focus to your daily tasks.

## Design Choices Made for Better Usability

- **Incomplete tasks first** – The most important information (what you still need to do) is always at the top. Completed tasks are out of the way but still available for reference.
- **Due date sorting** – Tasks with approaching deadlines appear higher, helping you priorities.
- **Separate Complete and Delete actions** – Some tasks you want to keep as history (completed), others you want to remove entirely. Giving both options respects different user preferences.
- **Confirmation on delete** – Prevents mistakes, as deleting is irreversible.

This Todo list does one thing and does it well: it helps you remember and organize your tasks. It is the result of adapting the CS50 “Birthdays” problem into a practical, everyday tool that you can use.
