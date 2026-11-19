*This project has been created as part of the 42 curriculum by jyammine*

# LIBFT
## Description

**Libft** is the foundational project in the 42 curriculum. The goal is to build a custom C library (`libft.a`) from scratch by recreating standard C library (`libc`) functions alongside additional utility and linked-list manipulation functions. Because standard library functions are restricted in early 42 projects, this library serves as an essential toolkit for future C assignments.

---

## Instructions

### Compilation

Clone the repository and compile the library using the provided `Makefile`:

```bash
git clone <your-repo-url> libft
cd libft
make
```
### Usage

Include the header file in your C source code and link `libft.a` during compilation:

```c
#include "libft.h"
```

```bash
cc -Wall -Wextra -Werror main.c libft.a -o program
```

## Library Overview

### Part 1 - Libc Functions
Reimplementations of standard C functions prefixed with `ft_`, matching the behavior and prototypes described in their respective `man` pages:

* **Character Checks & Conversions:** `ft_isalpha`, `ft_isdigit`, `ft_isalnum`, `ft_isascii`, `ft_isprint`, `ft_toupper`, `ft_tolower`
* **String Manipulation:** `ft_strlen`, `ft_strlcpy`, `ft_strlcat`, `ft_strchr`, `ft_strrchr`, `ft_strncmp`, `ft_strnstr`, `ft_strdup`
* **Memory Manipulation:** `ft_memset`, `ft_bzero`, `ft_memcpy`, `ft_memmove`, `ft_memchr`, `ft_memcmp`, `ft_calloc`
* **Conversion:** `ft_atoi`, `ft_itoa`

### Part 2 - Additional Functions
Utility functions not included in the standard C library (or found in different forms) for string allocation, iteration, and file descriptor output:

* **String Processing:** `ft_substr`, `ft_strjoin`, `ft_strtrim`, `ft_split`, `ft_itoa`, `ft_strmapi`, `ft_striteri`
* **File Descriptor Output:** `ft_putchar_fd`, `ft_putstr_fd`, `ft_putendl_fd`, `ft_putnbr_fd`

### Part 3 - Linked List Functions
Functions to create and manipulate singly linked lists using the `t_list` structure:

```c
typedef struct s_list
{
    void            *content;
    struct s_list   *next;
}                   t_list;
```
* **Node Creation & Insertion:** `ft_lstnew`, `ft_lstadd_front`, `ft_lstadd_back`
* **List Inspection:** `ft_lstsize`, `ft_lstlast`
* **Deletion & Iteration:** `ft_lstdelone`, `ft_lstclear`, `ft_lstiter`, `ft_lstmap`

---

## Technical Constraints & Standards

* Written in C and compiled with `cc -Wall -Wextra -Werror`.
* Strictly adheres to the **42 Norm** (`norminette`):
* All heap-allocated memory is properly managed without leaks.

## Resources & Testing

* **Documentation:**
  * The official 42 `libft` subject PDF. 
  * Linux `man` pages (`man 3 strlen`, `man 3 memcpy`, etc.). 
  * `geeksforgeeks` 
  
* **AI use:**
  * Asked AI about some edge cases to test some functions.
---
