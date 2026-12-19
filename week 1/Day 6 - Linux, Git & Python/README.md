**Linux, Git & Python**  

# Linux  

## Linux fundamentals  

**What is Linux?**  

Linux is an operating system widely used in software development, embedded systems, servers and engineering workflows.  
In drone development, Linux is particularly useful because many development tools, autopilot environments, simulation platforms and embedded development workflows support it.  

**What is a terminal?**  

A terminal is a text-based interface through which you interact with your interface, you can perform these operations by typing commands.  

**Essential Liunx commands**  

|Command|Purpose|Example|  
|-|-|-|  
|pwd|displays current directory|pwd|  
|ls|list files and folders|ls|  
|cd|change direcory|cd pegasus-eVTOL|  
|mkdir|create a directory|mkdir day6|  
|touch|create an empty file|touch readme.md|  
|cat|display file contents|cat readme.md|  


# Git concepts  

**What is Git?**  
Git is a distributed version control system.  
It tracks changes made to your files over time.  
With Git, you can inspect previous versions and recover an earlier working vesion.  

## GitHub  
**What is GitHub?**  
GitHub is an online platform for hosting Git repositories.  
It allows you to:  
• Store your project files online  
• Track projects development  
• Collaborate with team members  
• Review changes  
• Maintain project documentation and source code.  

*NOTE: Git is the version control tool, GitHub is the platform where you can host and share your repositories.* 

## Git terminology  

1. Repository (Repo)  
A repository is a project directory tracked by Git.  

2. Commit  
A commit is a saved snapshot of your project's tracked changes.  
git commit -m  

3. Push  
Push uploads your local commits to the remote GitHub repository.  
git push origin main  

4. Pull  
Pull retrieves and integrates changes from the remote repository into your local branch.  
git pull origin main  

5. Branch  
A branch is an independent line of development.  
This allows multiple people to work on different parts of the project without constantly modifying the same branch.  

# Python fundamentals  

Python is a high-level programming language widely used in engineering automation, data analysis, simulation and embedded system development.  

## Variables  
A variable is a named location used to store a value. 
voltage = 14.8  
current = 20  
battery_capacity = 5000  

## Data types  
Python has several commonly used data types.  

|Data type|Meaning|Example|  
|-|-|-|  
|int|Integer|current=20|  
|float|Decimal number|voltage=14.8|  
|str|Text|name=Rishith|  
|bool|True or false|case=false|  

## Taking user input  

Python allows you to accept information from the user.  
voltage = input("Enter voltage:")  
print(voltage)  

## Conditional statements  
Conditional statements allow a program to make decisions.  
voltage = 14.8

if voltage > 12:
    print("High voltage")

else:
    print("Low voltage")

## Loops  
Loops allow you to repeat instructions.  
There are two commonly used types.  

**For Loop**  
Used when you want to repeat an operation a specified number of times.  
for i in range(5):  
    print(i)  

Output  
0  
1  
2  
3  
4  

**While Loop**  
Repeats as long as condition remains true.  
count = 1  
while count <= 5:  
    print(count)  
    count += 1  

Output  
1  
2  
3  
4  
5  

## Functions  

A function is a reusable block of code designed to perform a particular task.  

def calculatepower():  
    voltage = float(input("Enter voltage: "))  
    current = float(input("Enter current: "))  
    power = voltage * current  
    print("Power:", power)  
calculatepower()  

def: defines a function  
calculatepower : is function name  
voltage and current : parameters  