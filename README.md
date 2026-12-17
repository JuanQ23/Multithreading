# Multithreading and Multiprocessing Projects

## Process

A process is an instance of a program that has its own dedicated memory and resources.

## Thread

A thread is an execution unit that runs a sequence of instructions while sharing memory with its parent process and other threads in that process.

## Analogy

Think of a kitchen as a process. The kitchen has many resources and tasks to process their orders.

A thread is like a chef that is working on a task in the kitchen. He is cooking the meals, baking, and in some kitchens also washing dishes. The chef must use resources in that same kitchen to work on his tasks.


## Multiprocessing
multiprocessing is when you run multiple independent processes to execute seperate tasks in parallel. 

Multiple Processes can run simultaneous with compeletely seperate memory the same way two kitchens can work on the same task with a seperate or equal goal. 

## multithreading 
threads are a units of exectuion that execute sequences of instruction and share the same memory space.

In a single CPU core, a single thread could execute at once, and in this case, threads very quickly switch when one stalls. Some might say that this is so fast it can be considered parallel but functionaly that is not what is happening.  

In modern computers, we have multiple CPUs, and modern OS's automatically schedule threads to run on different processor cores. So, a program may run multiple threads in paraellel. 

## what's the difference?
It's not that one runs in parallel and one doesn't! It's not that one has more resources than the other!

It's in how the memory is managed. threads share the same memory space by default and while processes do not.

also how work is partitioned. ONE process can have 4 threads and processes 10 images. While FOUR processes (ignoring threads), processes 40 images.  

## Analogy
Running multiple processes is like having adjacent kitchens working on seperate tasks (or maybe the same task) at the same exact time. These kitchen have their own resources and their own chefs to accomplish their tasks. Maybe you have one kitchen making burgers and the other making fries.

(single CPU case)
Running multiple threads is like having a super chef who knows how to multitask really well. Say the task is to make a burger with fries and a drink. Well this chef is experienced enough to know that it takes time to cook the beef patty so instead of staring at the beef he starts frying a basket of fries. Then while that's frying, he starts pouring the ice on the automatic but very slow ice machine. While that is happening, he then goes back to flip the patty and so on. See it would be impossible for him to start cooking the meat, pour ice, and start the basket all at the same exact instant. However, the chef instead quickly switches between tasks while they take their time to process (cook or pour).

(in a multi-cpu case, with threads across multiple cores)
Running multiple threads is like having multiple chefs IN THE SAME KITCHEN with a common goal. One might be in charge of a drink, while the others are incharge of the burger and fries. They can work on their tasks indepedently and send it out to the servers from their shared kitchen. 

## use cases

Multi-threading is best used for I/O bound tasks. Easiest ones are:

- API calls
- downloading multiple files.
- web server 

multi-processing is best used for multiple computational expensive tasks

- digital logic simulation
- apply a filter to multiple images
- training seperate models

## ending notes
With the analogy in mind, we can definately have two or more processes running in the same instant. We can also have two or more threads IN SEPERATE CORES running in the same instant (just not in the same core). There are some nuances that I did not cover, like the "Pipe". Pipes are used to share information across processes. So while two processes have completely different memory spaces, they can communicate through a pipe. Like a shared door in between two kitchens. Also, memory leaks and corruption, when playing with the same memory it opens the door for strange things. 

This repo Will be many examples of multiprocessing and multithreading examples. 

