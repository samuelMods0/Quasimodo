# Client and Server Responsibilities

Quasimodo has three machines involved: the client, the server, and the clock machine itself. The breakdown of storing, serving, creation, and editing is as follows. 

---

## Storage, Models, & Templates

The clock I am working with has limited storage, yet I would like to allow it to function on its own as much as possible. The **Allsync IQ Master Clock** can only store things in its own format, with its custom encoding. Quasiomodo's `clock` app exists to translate between the clock and the server. 

The clock will store the current week. It is optimized for storing a week at a time, and I would like the clock to function on its own even if my server goes down and the admins need to still work with the schedule. This week that it stores is called the *Active Week*

Similarly, if the server goes down and the admins edit things on the clock before the server is repaired, it would be best if the server can recover without needing to deal with conflicting sources of truth. Therefore, the server will not store the *Active Week* at all. Instead, only the clock will store that data, and the server will load it on-demand when the client needs to see or edit it. 

The server will store something called the *Upcoming Schedule*, consisting of three weeks past the active week. These will be automatically generated as copies of a *Default Week Template*, and will be able to be redefined as a different, custom *Week Template* if needed. No week or day schedule can be made that is not defined in a template, aside from the *Active Week*. 

---

## Upcoming Schedule Getting Pushed to Clock

The Server holds the *Upcoming Schedule*, and the clock holds the *Active Week*, so how does the clock get the next week? The server pushes the clock once a week with the next week in the *Upcoming Schedule*, deletes its copy of that week, shifts the other two down the line, and appends a copy of the current *Default Week Template*. 

Django itself does not provide a way that I know of to run code once a week, so my current plan for a solution is to make a daemon that runs a POST request to a localhost url once a week, triggering the code in the view.py function. 

---

## Server Endpoints & Views

The server will need the following endpoints:

- Client website

- Internal endpoint for a daemon to connect to and push data to the clock once a week

- Clock connect endpoint to connect to the clock and read and write data to the *Active Week*

Furthermore, the website will need these editors / views:

- Templates - a Google Drive inspired view that shows a file list of all stored templates organizable by *Defaults*, *Day Templates*, and *Week Templates* - should allow basic operations like *New*, *Open*, *Delete*, *Make a Copy*, and *Set As Default*. 

- *Active Week* editor - most feature-filled: will need everything from template drag-and-drop to individual *BellEvent* time edits

- *Upcoming Schedule* editor - only allows drag-and-drop *Weeks Templates*

- *Week Template* editor - allows you to open a *Week Template* and drag-and-drop *Day Templates*

- *Day Template* editor - allows you to open a *Day Template* and drag, create, and delete *BellEvents*

---
