# Episode 001 — How C# Code Executes

**Working title:** How C# Code Actually Executes — From Source Code to Machine Code  
**Target duration:** 18–22 minutes  
**Format:** 1920 × 1080, 16:9 (if hardware permits); otherwise record at the best stable resolution available.

## Learning outcomes
- Explain the roles of the C# compiler, IL, metadata and .NET runtime.
- Inspect a compiled .NET assembly.
- Explain the usual JIT execution path without claiming every app uses the same path.
- Distinguish managed heap objects from local variables and references.
- Explain garbage collection in terms of reachability.

## Chapters
1. Hook and learning goal
2. C# source and compiler
3. Assembly, IL and metadata
4. Runtime loading and execution
5. JIT and native code
6. Memory and object reachability
7. Live demo
8. Interview recap

## Accuracy notes
- Roslyn compiles C# source to an assembly containing IL and metadata for ordinary managed builds.
- JIT compilation is a common execution path; ReadyToRun and Native AOT are important alternatives.
- Avoid claiming every local variable must be physically stored on a stack. JIT optimization can change storage.
- Avoid claiming garbage collection runs immediately when a variable goes out of scope.
