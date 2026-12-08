class Task:
    '''Represents a single task with a title, priority, and completion status.'''
    
    
    # Class variable shared across all instances
    VALID_PRIORITIES = ['low', 'medium', 'high'] 
    
    def __init__(self, title, priority='medium'):
        self.title = title
        self.completed = False # All tasks star incomplete
        
        # Defensive programing: validate priority before setting it 
        if priority.lower() not in self.VALID_PRIORITIES:
            raise ValueError(f"Priority must be one of {self.VALID_PRIORITIES}")
        self.priority = priority.lower() 
        
    def complete(self):
        '''Mark the task as completed.'''
        self.completed = True
        
    def __repr__(self): # makes the object printable in a human friendly way.
        status = "✅" if self.completed else "⬜️"
        return f"[{status} {self.title} ({self.priority})]"
    
# Quick Test
# task1 = Task("Learn OOP", "high")
# task2 = Task("Review stretch challenge") 

# print(task1)
# print(task2) 
        
# task1.complete()
# print(task1)

# bad_task = Task("Do something", "urgent") 
# print(bad_task) 

class TaskManager:
    '''Manages a collection of tasks.'''
    # Notice How TaskManager uses Task objects internally. This is composition, one class contains instances of another class. 
    # Each class handles its own responsibility. 
    
    def __init__(self):
        self.tasks = [] # Setting the object's initial data. Internal list of Task objects
        
    def add_task(self, title, priority='medium'):
        task = Task(title, priority)
        self.tasks.append(task)
        return task    
    
    def complete_task(self, title):
        '''Mark a task as completed by title. Returns True if found.'''
        for task in self.tasks:
            if task.title == title:
                task.complete()
                return True
        return False 

    def get_pending(self):
        '''Return all incomplete tasks.'''
        return [task for task in self.tasks if not task.completed] 
    
    def get_by_priority(self, priority):
        '''Return all tasks witha given priority.'''
        return [task for task in self.tasks if task.priority == priority]
        
    def summary(self):
        '''Print a summary of all tasks.'''
        total = len(self.tasks)
        done = sum(1 for task in self.tasks if task.completed) 
        print(f"\n Task Summary: {done} / {total} completed") 
        for task in self.tasks:
            print(f" {task}")
            
# Full Demo
manager = TaskManager()
manager.add_task("Set up a virtual environment", "high")
manager.add_task("Read Big O lesson", "high")
manager.add_task("Create Git Repo", "high")
manager.add_task("Write README.md", "low")
manager.add_task("Attempt Stretch Challenge", "low")
manager.add_task("Submit Assignment Presentation", "medium")
manager.add_task("Eat dinner") 

manager.complete_task("Set up a virtual environment")
manager.complete_task("Read Big O lesson") 
manager.complete_task("Create Git Repo")

 

manager.summary() 

print("\n Pending Tasks:")
for task in manager.get_pending():
    print(f" {task}")
    
print("\n High Priority Tasks:")
for task in manager.get_by_priority("high"):
    print(f" {task}")



 

            
