# Episode 001 — Opening narration

[VISUAL: Dark screen. A short line of C# code appears.]

Every time you write C# code, a sequence of important steps happens before your application does useful work.

The compiler translates your source code into an assembly. That assembly contains Intermediate Language and metadata. The .NET runtime loads and manages execution. In a common execution path, the Just-In-Time compiler translates methods into native machine code.

But what does each part actually do?

In this episode, we'll follow a small C# program from source code to execution. We'll inspect the build output, visualize the main stages, and discuss memory and garbage collection without relying on misleading shortcuts.

Welcome to Inside The Code. Let's get inside the runtime.

[VISUAL: Show the episode roadmap.]

We will move from source code, to compiler, to IL and metadata, and then into runtime execution. After that, we'll look at object references and garbage collection, and finish with a live demonstration.
