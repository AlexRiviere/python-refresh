# # Warm-up first — 10 minutes, no looking anything up. Write a function that takes a list of log dictionaries and returns a summary dict with total count, count by level, and a list of error messages. You've done versions of this multiple times now. Do it clean from memory.

# logs = [
#     {"level": "INFO",  "timestamp": "09:11:00", "message": "health check passed"},
#     {"level": "ERROR", "timestamp": "09:15:22", "message": "connection timeout"},
#     {"level": "WARN",  "timestamp": "09:12:50", "message": "memory usage at 78%"},
#     {"level": "ERROR", "timestamp": "09:12:04", "message": "disk usage at 94%"},
#     {"level": "INFO",  "timestamp": "09:16:00", "message": "backup completed"},
#     {"level": "ERROR", "timestamp": "09:18:45", "message": "database unreachable"},
# ]

def summary_report(log_list):
    report = {
        "total": 0,
        "total_by_level": {},
        "error_messages": []
    }
    for log in log_list:
        report["total"] += 1
        report["total_by_level"][log["level"]] = report["total_by_level"].get(log["level"], 0) + 1
        if log["level"] == "ERROR": report["error_messages"].append(log["message"])
    return report

# print(summary_report(logs))

# -------------------------------------------------------
# Problem 1 — basic class
# Create a class called LogEntry with:
# - __init__ taking: level, timestamp, message
# - a method called is_error() that returns True if level == "ERROR"
# - a method called formatted() that returns:
#   "[ERROR] 09:12:04 — disk usage at 94%"
#
# Create 3 instances from the logs list and print
# formatted() for each one. Print is_error() for each too.

class LogEntry:
    def __init__(self, level, timestamp, message):
        self.level = level
        self.timestamp = timestamp
        self.message = message

    def is_error(self):
        return True if self.level == "ERROR" else False

    def formatted(self):
        return f"[{self.level}] {self.timestamp} - {self.message}"

# log1 = LogEntry("ERROR", "09:11:00", "disk usage at 94%")
# log2 = LogEntry("INFO", "09:11:00", "backup completed")
# log3 = LogEntry("WARN", "09:11:00", "memory usage at 78%")

# print(log1.formatted())
# print(log1.is_error())
# print(log2.formatted())
# print(log2.is_error())
# print(log3.formatted())
# print(log3.is_error())

# -------------------------------------------------------
# Problem 2 — class with state
# Create a class called LogParser that:
# - Takes no arguments on init
# - Has an empty list self.entries to store LogEntry objects
# - Has a method add(log_dict) that creates a LogEntry from a dict
#   and appends it to self.entries
# - Has a method summary() that returns the same report dict
#   from your warm-up — but built from self.entries
#
# Use it like this:


# class LogParser:
#     def __init__(self):
#         self.entries = []

#     def add(self, log_dict):
#         log_entry = LogEntry(log_dict["level"], log_dict["timestamp"], log_dict["message"])
#         self.entries.append(log_entry)
#         return

#     def summary(self):
#         report = {
#             "total": 0,
#             "total_by_level": {},
#             "error_messages": []
#         }
#         for log in self.entries:
#             report["total"] += 1
#             report["total_by_level"][log.level] = report["total_by_level"].get(log.level, 0) + 1
#             if log.level == "ERROR": report["error_messages"].append(log.message)
#         return report

#     def errors_by_time(self):
#         # - Returns only the ERROR entries
#         # - Sorted by timestamp ascending
#         # - As a list of formatted() strings
#         log_sorted = sorted([log for log in self.entries if log.level == "ERROR"], key= lambda log: log.timestamp)
#         return [log.formatted() for log in log_sorted]

# logs = [
#     {"level": "INFO",  "timestamp": "09:11:00", "message": "health check passed"},
#     {"level": "ERROR", "timestamp": "09:15:22", "message": "connection timeout"},
#     {"level": "WARN",  "timestamp": "09:12:50", "message": "memory usage at 78%"},
#     {"level": "ERROR", "timestamp": "09:12:04", "message": "disk usage at 94%"},
#     {"level": "INFO",  "timestamp": "09:16:00", "message": "backup completed"},
#     {"level": "ERROR", "timestamp": "09:18:45", "message": "database unreachable"},
# ]
# parser = LogParser()
# for log in logs:
#     parser.add(log)
# print(parser.summary())
# print(parser.entries[0].level)
# print(parser.errors_by_time())

# # -------------------------------------------------------
# # Problem 3 — class method + sorting
# # Add a method to LogParser called errors_by_time() that:
# # - Returns only the ERROR entries
# # - Sorted by timestamp ascending
# # - As a list of formatted() strings
# #
# # Expected:
# # ["[ERROR] 09:12:04 — disk usage at 94%",
# #  "[ERROR] 09:15:22 — connection timeout",
# #  "[ERROR] 09:18:45 — database unreachable"]






# CHALLENGE — Support Ticket System
#
# Build a ticket tracking system for a support team.
# Design the classes and structure yourself.
#
# Requirements:
#
# A Ticket has:
# - id (auto-incrementing integer, starts at 1)
# - customer (string)
# - issue (string)
# - status: "open", "in_progress", or "resolved"
# - priority: "low", "medium", "high"
# - created_at (use a timestamp string, fake it if needed)
#
# A TicketSystem has:
# - ability to create new tickets DONE
# - ability to update a ticket's status by id DONE
# - ability to get all tickets filtered by status or priority DONE
# - ability to generate a summary report (totals by status, totals
#   by priority, list of unresolved high priority issues) DONE

# - ability to save all tickets to a JSON file DONE
# so we can turn into dicts and write to json
# - ability to load tickets from a JSON file and restore state
#   (including continuing from the right auto-increment id) DONE
# id is the tricky part, we can read the json file, have them as dicts with their ids, create the new instances and then at the end of the function, check what the highest id was and make the "current_id" one higher than that
#
# Error handling:
# - updating a ticket that doesn't exist should raise ValueError DONE
# - loading a file that doesn't exist should start fresh with empty state
# - invalid status or priority values should raise ValueError DONE
#
# Test it end to end:
# - create 5 tickets with different customers/priorities
# - update a couple of statuses
# - print the summary report
# - save to file, create a new TicketSystem, load from file
# - verify the loaded system has the same state


from datetime import datetime
import json

class Ticket:
    def __init__(self, id, customer, issue, status, priority):
        self.id = id
        self.customer = customer
        self.issue = issue
        if status in ["open", "in_progress", "resolved"]:
            self.status = status
        else:
            raise ValueError("invalid status")
        if priority in ["low", "medium", "high"]:
            self.priority = priority
        else:
            raise ValueError("invalid priority")
        self.created_at = datetime.now()

    def format_ticket(self):
        return f"{self.id} {self.customer} {self.status} {self.issue} {self.priority}"

    def ticket_as_dict(self):
        return {
            "id": self.id,
            "customer": self.customer,
            "issue": self.issue,
            "status": self.status,
            "priority": self.priority
        }

class TicketSystem:

    def __init__(self):
        self.current_id = 0
        self.all_tickets = []

    def new_ticket(self, customer, issue, status, priority, id=None):
        if id:
            self.all_tickets.append(Ticket(id, customer, issue, status, priority))
        else:
            self.current_id += 1
            self.all_tickets.append(Ticket(self.current_id, customer, issue, status, priority))

    def filter_tickets(self, param, value):
        # can add check for valid value inputs
        if param == "status":
            return [ticket.format_ticket() for ticket in self.all_tickets if ticket.status == value]
        elif param == "priority":
            return [ticket.format_ticket() for ticket in self.all_tickets if ticket.priority == value]
        else:
            raise ValueError("Can only filter by priority or status")

    def summary(self):
        report = {
            "total_by_status": {},
            "total_by_priority": {},
            "unresolved_high_prio": []
        }
        for ticket in self.all_tickets:
            report["total_by_status"][ticket.status] = report["total_by_status"].get(ticket.status, 0) + 1
            report["total_by_priority"][ticket.priority] = report["total_by_priority"].get(ticket.priority, 0) + 1
            if ticket.status in ["open", "in_progress"] and ticket.priority == "high":
                report["unresolved_high_prio"].append(ticket.format_ticket())
        return report

    def update_ticket(self, id, updates):
        # should I have done a dict for all_tickets for quick look up?
        ticket = [ticket for ticket in self.all_tickets if ticket.id == id]
        if len(ticket) == 0: raise ValueError("that ticket doesn't exist")
        for (k, v) in updates.items():
            setattr(ticket[0], k, v)
        return f"ticket {id} updated"

    def save(self, file):
        with open(file, "w") as f:
            json.dump([ticket.ticket_as_dict() for ticket in self.all_tickets], f)

    def load_from_file(self, file):
        try:
            with open(file, "r") as f:
                tickets = json.load(f)
                self.all_tickets = []
                for ticket in tickets:
                    self.new_ticket(ticket["customer"], ticket["issue"], ticket["status"], ticket["priority"], id=ticket["id"])
                self.current_id = max([ticket.ticket_as_dict()["id"] for ticket in self.all_tickets]) + 1
        except FileNotFoundError:
            self.all_tickets = []  
            self.current_id = 0
  
ticket_system = TicketSystem()
ticket_system.new_ticket("canva", "ui", "open", "high")
ticket_system.new_ticket("netflix", "db", "in_progress", "low")
ticket_system.new_ticket("google", "network", "resolved", "medium")
ticket_system.new_ticket("uber", "image", "open", "high")
ticket_system.new_ticket("nytimes", "parsing", "in_progress", "medium")
print(ticket_system.all_tickets)
print(ticket_system.filter_tickets("priority", "high"))
print(ticket_system.summary())
print(ticket_system.update_ticket(2, {"priority": "high"}))
print(ticket_system.filter_tickets("priority", "high"))
ticket_system.save("tick_system.json")


ticket_system2 = TicketSystem()
ticket_system2.load_from_file("tick_system.json")
print(ticket_system2.current_id)
print(ticket_system2.filter_tickets("priority", "high"))

ticket_system3 = TicketSystem()
ticket_system3.load_from_file("tick_system2.json")
print(ticket_system3.all_tickets)
print(ticket_system3.current_id)