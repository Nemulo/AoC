# Ownership
let a = &b;   // a borrows b (read-only)
- b still owns the value.
- a can read it, but can’t change it.
-  while a is still in use, b is frozen too. You can’t modify b or move it away, because a would then be looking at something that changed or vanished. Once a is no longer used, b is free again.
- You can have any number of & borrows of the same value at once, since they’re all read-only.

let a = &mut b;
- a now can mutate b

- `*` is dereference

## ELI5

- `let a = 5` : variable a has a value of 5
- `let b = &a` : b points to a

# Unpacking

- `|<what goes in>| <what goes out> `